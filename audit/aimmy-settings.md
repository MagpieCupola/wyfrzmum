# Aimmy settings reference

**Pinned source:** [Babyhamsta/Aimmy at `e79b0d0`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L13). This reference maps app defaults to visible controls and persisted state. It lists setting names, global app defaults, UI ranges/options, and schema mismatches. It does **not** transcribe profile-specific tuning numbers from the distributed game configs.

## State model and persistence

- The default state dictionaries are initialized in [`Dictionary.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L13): bindings, sliders, toggles, minimized-panel state, dropdowns, colors, and file locations.
- Startup and user-config paths load/save those dictionaries through [`MainWindow.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L620) and [`SaveDictionary.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/SaveDictionary.cs#L36). User profiles written by [`ConfigSaver.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L71) combine slider and dropdown state, omitting **Screen Capture Method**. Separate files under `bin\` persist toggles, bindings, colors, dropdowns, minimization and file locations.
- [`PerformanceHelperState.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/PerformanceHelperState.cs#L1) separately persists the performance-helper prompt version/choice/timestamp; it is not an aim setting.
- The `LoadJSON` API defaults to strict loading; current config-load call sites do not override it. Unknown profile keys therefore do not become new slider/toggle settings. See [`SaveDictionary.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/SaveDictionary.cs#L63), [`MainWindow.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L980), and [`FileManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L242.

## Bindings

Defaults are from [`Dictionary.bindingSettings`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L13) and the visible controls are in [`AimMenuControl.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L219) and [`SettingsMenuControl.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L218). Values are key names accepted by the key changer; the source does not define a closed dropdown list.

| Setting | Default | UI |
|---|---|---|
| `Aim Keybind` | `Right` | Aim Assist |
| `Second Aim Keybind` | `LMenu` | Alternate aim binding |
| `Dynamic FOV Keybind` | `Left` | FOV Config |
| `Emergency Stop Keybind` | `Delete` | Settings |
| `Model Switch Keybind` | `OemPipe` | Settings; only active when its toggle is enabled |

## Slider-backed settings

Dictionary defaults come from [`Dictionary.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L23). UI ranges are the arguments at the linked slider registrations in [`AimMenuControl.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L196) and [`SettingsMenuControl.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L185). “UI range” means the visible slider bounds; runtime clamping is called out separately where present.

| Setting | Global default | UI range / status |
|---|---:|---|
| `Suggested Model` | empty string | Config metadata; no slider control |
| `AI FPS Limit` | `0` | `0–240`; `0` means unlimited |
| `FOV Size` | `640` | `10–640` |
| `Dynamic FOV Size` | `200` | `10–640` |
| `Mouse Sensitivity (+/-)` | `0.80` | `0.01–1` |
| `Mouse Jitter` | `4` | `0–15` |
| `Sticky Aim Threshold` | `50` | `0–100` |
| `Sticky Aim Grace` | `150 ms` | `0–500 ms`; default comes from `StickyAimSelector.DefaultGraceMilliseconds` |
| `Lock Strictness` | `2` | `1.2–3.5`; default comes from `StickyAimSelector.DefaultMaxMatchCost` |
| `Lock Rescue Confidence` | `0.50` | `0.25–1`; runtime accessor clamps to this range |
| `NMS IoU Threshold` | `0.55` | No visible slider; runtime accessor clamps to `0.35–0.75` |
| `Y Offset (Up/Down)` | `0` | `−150–150` |
| `Y Offset (%)` | `50` | `0–100`; used with `Y Axis Percentage Adjustment` |
| `X Offset (Left/Right)` | `0` | `−150–150` |
| `X Offset (%)` | `50` | `0–100`; used with `X Axis Percentage Adjustment` |
| `EMA Smoothening` | `0.5` | `0.01–1` |
| `Kalman Lead Time` | `0.10 s` | `0.02–0.30 s` |
| `WiseTheFox Lead Time` | `0.15 s` | `0.02–0.30 s` |
| `Shalloe Lead Multiplier` | `3` | `1–10` |
| `Auto Trigger Delay` | `0.1 s` | `0.01–1 s` |
| `AI Minimum Confidence` | `45` | `1–100`; typed accessor converts percentage to a fraction |
| `AI Confidence Font Size` | `20` | `1–30` |
| `Corner Radius` | `0` | `0–100` |
| `Border Thickness` | `1` | `0.1–10` |
| `Opacity` | `1` | `0–1` |

`AimSettings` performs the percentage conversion and bounded runtime reads for confidence, lock strictness/rescue, and NMS IoU ([`AimSettings.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/AimSettings.cs#L28)); default sticky/NMS constants are in [`StickyAimSelector.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L11) and [`PredictionFilter.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionFilter.cs#L13).

## Toggle settings

Defaults are from [`Dictionary.toggleState`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L54). `true` means enabled at first run; all unmarked entries default to `false`. Visible controls are in the Aim and Settings menus ([Aim](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L161), [Settings](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L218)).

| Toggle key | Default | Surface / note |
|---|---|---|
| `Aim Assist` | off | Aim Assist |
| `Sticky Aim` | off | Aim Assist |
| `Constant AI Tracking` | off | Aim Assist |
| `Predictions` | off | Predictions |
| `EMA Smoothening` | off | Predictions |
| `Enable Model Switch Keybind` | **on** | Settings |
| `Auto Trigger` | off | Auto Trigger |
| `FOV` | off | FOV Config |
| `Dynamic FOV` | off | FOV Config |
| `Third Person Support` | off | FOV Config |
| `Masking` | off | No non-dictionary literal use found in this snapshot |
| `Show Detected Player` | off | ESP Config |
| `Cursor Check` | off | Auto Trigger |
| `Spray Mode` | off | Auto Trigger |
| `Show FOV` | **on** | Legacy/default key; see mismatch note below |
| `Show AI Confidence` | off | ESP Config |
| `Show Tracers` | off | ESP Config |
| `Collect Data While Playing` | off | Settings |
| `Auto Label Data` | off | Settings |
| `LG HUB Mouse Movement` | off | No non-dictionary literal use found in this snapshot |
| `Mouse Background Effect` | **on** | Settings |
| `Debug Mode` | off | Settings |
| `UI TopMost` | off | Settings |
| `StreamGuard` | off | Screen Settings |
| `X Axis Percentage Adjustment` | off | Aim Config |
| `Y Axis Percentage Adjustment` | off | Aim Config |

`Only When Held` is commented out in both the UI chain and dictionary; it is not an active setting. `Masking` and `LG HUB Mouse Movement` have no non-dictionary literal references in this pinned source scan; that is a static-source observation, not a runtime test.

## Dropdowns and options

Dictionary defaults are in [`Dictionary.dropdownState`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L101). UI option construction is in the [aim menu](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L240) and [settings menu](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L150).

| Setting | Default | UI options / behavior |
|---|---|---|
| `Prediction Method` | `Kalman Filter` | `Kalman Filter`; `Shall0e's Prediction`; `wisethef0x's EMA Prediction` |
| `Detection Area Type` | `Closest to Center Screen` | `Closest to Center Screen`; `Closest to Mouse` |
| `Aiming Boundaries Alignment` | `Center` | `Center`; `Top`; `Bottom` |
| `Mouse Movement Method` | `Mouse Event` | `Mouse Event`; `SendInput`; `LG HUB`; `Razer Synapse (Require Razer Peripheral)`; `ddxoft Virtual Input Driver` |
| `Screen Capture Method` | `DirectX` | `DirectX`; `GDI+` |
| `Tracer Position` | `Bottom` | `Top`; `Middle`; `Bottom` |
| `Movement Path` | `Cubic Bezier` | `Cubic Bezier`; `Exponential`; `Linear`; `Perlin Noise` |
| `Image Size` | `640` | `640`; `512`; `416`; `320`; `256`; `160`. Models with fixed input shapes may update it automatically. |
| `Target Class` | `Best Confidence` | `Best Confidence` plus the loaded model’s classes |
| `FOV Style` | No dictionary default | UI options `Circle`; `Rectangle`. The combo box starts at index `0`, so `Circle` is the initial UI item; selection changes write the key to dropdown state. |

The four legacy `Movement Path` labels `Adaptive`, `Precision`, `Smooth Acceleration`, and `Smooth` are mapped to `Cubic Bezier` when restored ([`SaveDictionary.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/SaveDictionary.cs#L63)). The generic dropdown restores only keys present in state and saves a selected item’s label ([`ADropdown.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADropdown.xaml.cs#L29).

## Other defaults and UI state

- **Colors** ([`Dictionary.colorState`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L114)): `FOV Color` `#FF8080FF`; `Detected Player Color` `#FF00FFFF`; `Theme Color` `#FF722ED1`.
- **File location** ([`Dictionary.filelocationState`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L121)): `ddxoft DLL Location` starts empty; the selected path is stored separately from profile slider values.
- **Collapsed panels** ([`Dictionary.minimizeState`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L86)): `Aim Assist`, `Aim Config`, `Predictions`, `Auto Trigger`, `FOV Config`, `ESP Config`, `Model Settings`, `Settings Menu`, `X/Y Percentage Adjustment`, `Theme Settings`, and `Screen Settings`; all default expanded (`false`).
- **Display selection:** `SelectedDisplay` is stored dynamically in `sliderSettings`, but is absent from its initial dictionary. `DisplayManager` restores a valid saved index or chooses its default display; the selector itself is in [`ADisplaySelector.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L1).

## Source-level mismatches and profile schema

- The dictionary contains `Show FOV = true`, but the active UI/runtime key is `FOV`; `AimSettings.ShowFov` reads `FOV`, whose dictionary default is `false`. The literal `Show FOV` key has no external reference in this source snapshot. Compare [`Dictionary.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L54) with [`AimSettings.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/AimSettings.cs#L49) and the [FOV toggle](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L455).
- `Suggested Model` and `NMS IoU Threshold` are in the slider dictionary but do not have visible slider controls; the former is config metadata, the latter is only consumed by runtime accessors.
- `FOV Style` is a visible dropdown not declared in the initial dropdown dictionary. Its control begins with the first item and selection handling stores its key later.
- `SelectedDisplay` is an added runtime slider-state entry rather than an initialized default. `Only When Held` is commented out. The minimize key `X/Y Percentage Adjustment` is initialized but has no external literal use in the source scan.
- The repository includes 17 profile files in [`configs/`](https://github.com/Babyhamsta/Aimmy/tree/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs). Each contains the 13 canonical profile keys listed below; profile-specific numeric values are intentionally not reproduced in this reference. Some files also contain legacy/unknown spellings, including `Mouse Sensitivity`, `Suggested_Model`, `FOV_Size`, `Mouse_Sens`, `Mouse_Jitter`, `Y_Offset`, `X_Offset`, `Trigger_Delay`, `AI_Min_Conf`, `TopMost`, `Mouse_Sensitivity`, `Auto_Trigger_Delay`, and `AI_Minimum_Confidence`. These names do not match the current space/punctuation keys and are ignored by strict loading unless explicitly present in the destination dictionary.

  Canonical profile keys: `Suggested Model`; `FOV Size`; `Dynamic FOV Size`; `Mouse Sensitivity (+/-)`; `Mouse Jitter`; `Y Offset (Up/Down)`; `X Offset (Left/Right)`; `Auto Trigger Delay`; `AI Minimum Confidence`; `AI Confidence Font Size`; `Corner Radius`; `Border Thickness`; `Opacity`.

### Distributed profile names

- [`Apex Legends [V2] by Ricky`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Apex%20Legends%20%5BV2%5D%20by%20Ricky.cfg#L1)
- [`Apex Legends by eza`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Apex%20Legends%20by%20eza.cfg#L1)
- [`Arsenal by eza`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Arsenal%20by%20eza.cfg#L1)
- [`Bad Business by apraxo`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Bad%20Business%20by%20apraxo.cfg#L1)
- [`Combat Master by Djayson`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Combat%20Master%20by%20Djayson.cfg#L1)
- [`Da Hood [V4] by eza`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Da%20Hood%20%5BV4%5D%20by%20eza.cfg#L1)
- [`Da Hood by icedfusion`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Da%20Hood%20by%20icedfusion.cfg#L1)
- [`ENFORCEMENT_config_by_NervigeMuecke`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/ENFORCEMENT_config_by_NervigeMuecke.cfg#L1)
- [`Everspace`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Everspace.cfg#L1)
- [`Everspace2`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Everspace2.cfg#L1)
- [`Fortnite [Soft-Aim] (GeForce Now only] by n1k0fr`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Fortnite%20%5BSoft-Aim%5D%20%28GeForce%20Now%20only%5D%20by%20n1k0fr.cfg#L1)
- [`PUBG Mobile [V2] by Ricky`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/PUBG%20Mobile%20%5BV2%5D%20by%20Ricky.cfg#L1)
- [`Phantom Forces [V2.7] [Semi-Blatant] by n1k0fr`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Phantom%20Forces%20%5BV2.7%5D%20%5BSemi-Blatant%5D%20by%20n1k0fr.cfg#L1)
- [`Pixel Gun 3D [V3] [Semi-Blatant] by n1k0fr`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/Pixel%20Gun%203D%20%5BV3%5D%20%5BSemi-Blatant%5D%20by%20n1k0fr.cfg#L1)
- [`R6 (1x Scope) by revertings`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/R6%20%281x%20Scope%29%20by%20revertings.cfg#L1)
- [`R6 (acog Scope) by revertings`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/R6%20%28acog%20Scope%29%20by%20revertings.cfg#L1)
- [`R6 by Crayon`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/configs/R6%20by%20Crayon.cfg#L1)


## Verification

The references above are source-checked against the pinned tree and UI registrations. No app build or live UI session was run; this workspace is Linux and the project targets Windows WPF. The index documents the source state, not the safety or correctness of use in any particular application.
