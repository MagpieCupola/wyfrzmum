"""Local game-frame replay: cursor positions and trigger events are data, not OS input."""
from __future__ import annotations

from dataclasses import dataclass
from math import dist, hypot, isfinite

Point = tuple[float, float]


@dataclass(frozen=True)
class Box:
    left: float
    top: float
    right: float
    bottom: float

    @property
    def center(self) -> Point:
        return ((self.left + self.right) / 2, (self.top + self.bottom) / 2)

    def iou(self, other: Box) -> float:
        w = max(0, min(self.right, other.right) - max(self.left, other.left))
        h = max(0, min(self.bottom, other.bottom) - max(self.top, other.top))
        a = (self.right - self.left) * (self.bottom - self.top)
        b = (other.right - other.left) * (other.bottom - other.top)
        union = a + b - w * h
        return w * h / union if union > 0 else 0

    def inner(self, fraction: float) -> Box:
        x, y = self.center
        w, h = (self.right - x) * fraction, (self.bottom - y) * fraction
        return Box(x - w, y - h, x + w, y + h)

    def contains(self, p: Point) -> bool:
        return self.left <= p[0] <= self.right and self.top <= p[1] <= self.bottom

    def entry(self, start: Point, end: Point) -> float | None:
        """First segment intersection; a fast manual movement need not end inside."""
        lo, hi = 0.0, 1.0
        for x, y, low, high in zip(start, end, (self.left, self.top), (self.right, self.bottom)):
            if x == y:
                if not low <= x <= high:
                    return None
                continue
            a, b = (low - x) / (y - x), (high - x) / (y - x)
            lo, hi = max(lo, min(a, b)), min(hi, max(a, b))
            if lo > hi:
                return None
        return lo


@dataclass(frozen=True)
class Policy:
    slow_radius: float = 22.0
    min_gain: float = 0.28
    release_px: float = 12.0
    snap_radius: float = 7.0
    snap_cap: float = 1.5
    snap_dead_px: float = 0.75
    trigger_fraction: float = 0.65
    dwell_ms: int = 48
    max_gap_ms: int = 100

    def __post_init__(self):
        if not all(isfinite(x) for x in vars(self).values()):
            raise ValueError("non-finite policy")
        if not (self.slow_radius > 0 and 0 < self.min_gain <= 1 and self.release_px > 0
                and 0 <= self.snap_dead_px < self.snap_radius and self.snap_cap >= 0
                and 0 < self.trigger_fraction <= 1 and self.dwell_ms >= 0 and self.max_gap_ms > 0):
            raise ValueError("invalid assist policy")


def cursor_step(p: Point, delta: Point, t: float = 1.0) -> Point:
    return (p[0] + delta[0] * t, p[1] + delta[1] * t)


class Assist:
    def __init__(self, policy: Policy = Policy()):
        self.policy = policy
        self.lock: Box | None = None
        self.escaped: Box | None = None
        self.intent: Point = (0, 0)

    def step(self, mode: str, p: Point, delta: Point, parts: list[Box]) -> Point:
        if mode not in {"off", "stop", "slow", "snap"}:
            raise ValueError("unknown assist mode")
        end = cursor_step(p, delta)
        cfg = self.policy
        if mode != "stop" or not parts:
            self.lock, self.escaped = None, None
            self.intent = (0, 0)
        if mode == "off" or not parts:
            return end
        if mode == "stop":
            if self.lock is not None:
                hits = [b for b in parts if b.iou(self.lock) >= 0.25 and b.contains(p)]
                if hits:
                    self.lock = max(hits, key=self.lock.iou)
                    self.intent = cursor_step(self.intent, delta)
                    if hypot(*self.intent) < cfg.release_px:
                        return p
                    self.escaped, self.lock = self.lock, None
                    return end
                self.lock = None
            if self.escaped is not None and not self.escaped.contains(p):
                self.escaped = None
            candidates = [(t, b) for b in parts if not (self.escaped and b.iou(self.escaped) >= 0.25)
                          if (t := b.entry(p, end)) is not None]
            if not candidates or p == end:
                return end
            t, self.lock = min(candidates, key=lambda item: item[0])
            self.intent = (0, 0)
            return cursor_step(p, delta, t)
        if p == end:
            return p
        part = min(parts, key=lambda b: dist(b.center, end))
        q = part.center
        remaining = dist(q, end)
        if mode == "slow":
            gain = cfg.min_gain + (1 - cfg.min_gain) * min(1, min(dist(p, q), remaining) / cfg.slow_radius)
            return cursor_step(p, delta, gain)
        if remaining >= dist(p, q) or not cfg.snap_dead_px < remaining <= cfg.snap_radius:
            return end
        k = min(cfg.snap_cap, remaining) / remaining
        return cursor_step(end, (q[0] - end[0], q[1] - end[1]), k)


class Dwell:
    """One annotation per continuous stay on one part; a miss re-arms."""
    def __init__(self, policy: Policy = Policy()):
        self.policy = policy
        self.part: Box | None = None
        self.since = 0
        self.last: int | None = None
        self.sent = False

    def observe(self, now: int, p: Point, parts: list[Box]) -> bool:
        if self.last is not None and now <= self.last:
            raise ValueError("timestamps must increase")
        matches = [b for b in parts if b.inner(self.policy.trigger_fraction).contains(p)]
        current = max(matches, key=lambda b: self.part.iou(b) if self.part else -dist(p, b.center), default=None)
        if (self.last is None or now - self.last > self.policy.max_gap_ms or current is None
                or self.part is None or self.part.iou(current) < 0.25):
            self.since, self.sent = now, False
        self.last, self.part = now, current
        if current is not None and not self.sent and now - self.since >= self.policy.dwell_ms:
            self.sent = True
            return True
        return False
