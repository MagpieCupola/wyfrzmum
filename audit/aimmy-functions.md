# Aimmy function-by-file audit

**Pinned source:** [Babyhamsta/Aimmy at `e79b0d0`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/README.md#L9). The local source manifest is complete (`truncated: false`, 289 tree entries).

## Scope and extraction

This is a navigable declaration index for the first-party C# under `Aimmy2/`, not a copy of implementation bodies. The snapshot contains 79 C# files. An AST scan found 786 method declarations, 42 constructors, 5 local functions, and 1 destructor declarations; event handlers appear as ordinary methods. The scan covered 79 files with zero skipped. Each listed declaration links to its source line; overloads remain separate. Data-only C# files are called out below.

Per-call details are deliberately omitted for device/global-input and stream-visibility boundaries: all `Aimmy2/InputLogic/`, `Aimmy2/MouseMovementLibraries/`, `Aimmy2/WinformsReplacement/`, `Aimmy2/Other/StreamGuardManager.cs`, and `Aimmy2/Class/ClickThroughOverlay.cs`. Those source files are listed by file only, without method signatures or operational walkthroughs.

## Project map

- **Desktop shell:** Windows WPF targeting `net8.0-windows` ([project settings](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Aimmy2.csproj#L25)); startup and main-window wiring are in [App.xaml.cs](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/App.xaml.cs#L1), [StartupWindow.xaml.cs](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L1), and [MainWindow.xaml.cs](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1).
- **AI/runtime components:** capture, ONNX session creation, GPU pipeline, detection decoding/filtering, and stateful selection are divided across [AILogic](https://github.com/Babyhamsta/Aimmy/tree/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic). This index records declarations and file responsibilities only; it does not give a per-frame operational recipe.
- **Settings and UI:** [Dictionary.cs](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L13) owns the state dictionaries; [SaveDictionary.cs](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/SaveDictionary.cs#L36) handles JSON persistence; [ConfigSaver.xaml.cs](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L71) writes user configs; [UISections](https://github.com/Babyhamsta/Aimmy/tree/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections) and [UILibrary](https://github.com/Babyhamsta/Aimmy/tree/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary) build the interface.
- **Assets and automation:** the pinned tree includes 95 `.onnx` model files, 17 `.cfg` profiles, WPF graphics/fonts, and GitHub workflows for desktop builds and asset validation/tests. Workflow sources: [dotnet-desktop.yml](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/.github/workflows/dotnet-desktop.yml#L1), [validate-assets.yml](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/.github/workflows/validate-assets.yml#L1), and [asset-submission-tests.yml](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/.github/workflows/asset-submission-tests.yml#L1); validator code is under [`.github/scripts/asset-submissions/`](https://github.com/Babyhamsta/Aimmy/tree/e79b0d0846e6a8f0346871a4e629574997ca7f86/.github/scripts/asset-submissions).
- **Reuse notice:** the README describes the project as source-available, not open source ([README lines 15–17](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/README.md#L15)); consult the repository license before reuse.

## Function index

### Inference and prediction components

#### [`Aimmy2/AILogic/AIManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1)

Coordinates model/session lifetime and the per-frame AI work; this index lists declarations only, not the control flow.

- method: [`public void RequestSizeChange(int newSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L37)
- method: [`private void ResetMotion()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L131)
- method: [`private BenchmarkScope Benchmark(string name)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L162)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L168)
- method: [`private void RecordBenchmark(string name, double elapsedMs)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L171)
- method: [`private void PrintBenchmarks()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L187)
- constructor: [`public AIManager(string modelPath)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L223)
- method: [`private async Task<bool> InitializeModel(string modelPath)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L239)
- method: [`private Task<bool> LoadModelAsync(string modelPath, bool useDirectML)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L264)
- method: [`private void DisposeLoadedModel()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L357)
- method: [`private void DisableGpuCapture(string reason)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L371)
- method: [`private bool ValidateOnnxShape(IReadOnlyDictionary<string, NodeMetadata> inputMetadata)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L378)
- method: [`private void LoadClasses()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L496)
- method: [`[MethodImpl(MethodImplOptions.AggressiveInlining)] private static bool ShouldPredict()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L544)
- method: [`[MethodImpl(MethodImplOptions.AggressiveInlining)] private static bool ShouldProcess()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L552)
- method: [`private async Task AiLoopAsync(CancellationToken cancellationToken)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L559)
- method: [`private static async Task ApplyFpsLimitAsync(Stopwatch iterationStopwatch, CancellationToken cancellationToken)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L729)
- method: [`private void UpdateTrigger(Prediction? selected, CancellationToken token)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L745)
- method: [`private void HideDetection()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L770)
- method: [`private void UpdateOverlay(DetectedPlayerWindow overlay, Prediction closestPrediction, CancellationToken cancellationToken)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L785)
- method: [`private void UpdateDetectionOverlay(Prediction closestPrediction, CancellationToken cancellationToken)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L887)
- method: [`private void HandleAim(PointF measured, PointF observed)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L903)
- method: [`private Vector2 GetFrameAimPoint(RectangleF bounds)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L934)
- method: [`internal static float DecodeConfidence(bool sticky, bool hadLock, float minConfidence, float rescueRatio)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L937)
- method: [`private Prediction? DetectAndSelect(out Prediction? displayDetection, out PointF? measured, out PointF observed, bool useMousePosition = true)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L943)
- method: [`private Rectangle CreateDetectionBox(bool useMousePosition = true)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1114)
- method: [`public async Task<PerformanceBenchmarkReport> RunPerformanceBenchmarkAsync( IProgress<PerformanceBenchmarkProgress>? progress = null, CancellationToken cancellationToken = default, PerformanceGoal goal = PerformanceGoal.Balanced)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1139)
- method: [`private static void ThrowIfBenchmarkFailed(Exception? benchmarkException, Exception? restoreException)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1294)
- method: [`private async Task RunBenchmarkWarmupAsync( CancellationToken cancellationToken, IProgress<PerformanceBenchmarkProgress>? progress, int stepIndex, int totalSteps, int imageSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1309)
- method: [`private static bool IsBenchmarkWarmupStable(IReadOnlyCollection<double> recentFrameTimes)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1365)
- method: [`private void ConfigureBenchmarkImageSize(int imageSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1375)
- method: [`private void EnsureInferenceBuffers(InferenceSession session)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1382)
- local function: [`T[] Bind<T>(T[] buffer) where T : unmanaged`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1402)
- method: [`private void ReleaseInferenceBuffers()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1420)
- method: [`private void RestoreBenchmarkState( int originalImageSize, int originalDetections, InferenceSession? originalSession, List<string>? originalOutputNames, bool originalUsingDirectML)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1430)
- method: [`private void ReloadBenchmarkModelSession(InferenceSession? preservedSession)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1455)
- method: [`private async Task<PerformanceBenchmarkSizeResult> RunBenchmarkSampleAsync( TimeSpan duration, bool collectMetrics, CancellationToken cancellationToken, IProgress<PerformanceBenchmarkProgress>? progress = null, int stepIndex = 0, int totalSteps = 0, int imageSize = 0, string phase = "")`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1468)
- method: [`internal static double CalculateBenchmarkAverageFps(int frameCount, TimeSpan sampleElapsed)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1569)
- method: [`private void SaveFrame(Bitmap frame, TensorBase output, Rectangle crop)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1582)
- method: [`private void StopAiLoop()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1620)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1651)
- method: [`private void DisposeResources()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AIManager.cs#L1671)

#### [`Aimmy2/AILogic/AimCoordinates.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AimCoordinates.cs#L1)

Converts prediction geometry into configured screen/aim coordinates.

- method: [`internal static Point Error(RectangleF box, int cropSize, bool percentX, double xPercent, double xOffset, bool percentY, double yPercent, double yOffset, string alignment)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AimCoordinates.cs#L8)
- method: [`internal static Vector2 AimPoint(RectangleF box, bool percentX, double xPercent, double xOffset, bool percentY, double yPercent, double yOffset, string alignment)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AimCoordinates.cs#L15)

#### [`Aimmy2/AILogic/AimProcessingDecisions.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AimProcessingDecisions.cs#L1)

Small decision helpers used to gate AI-side processing.

- method: [`internal static bool ShouldRunPrediction( bool showDetectedPlayer, bool constantAiTracking, bool aimKeyHeld, bool secondAimKeyHeld)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AimProcessingDecisions.cs#L5)
- method: [`internal static bool ShouldProcessFrame( bool aimAssist, bool showDetectedPlayer, bool autoTrigger)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AimProcessingDecisions.cs#L15)
- method: [`internal static bool ShouldAttemptAutoTrigger( bool autoTrigger, bool aimKeyHeld, bool secondAimKeyHeld, bool constantAiTracking)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/AimProcessingDecisions.cs#L23)

#### [`Aimmy2/AILogic/CaptureManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L1)

Owns screen-frame capture setup, capture paths, and resource cleanup.

- method: [`private static long ObservationTime(long present, long acquired)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L52)
- constructor: [`public CaptureManager()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L69)
- method: [`private void OnDisplayChanged(object? sender, DisplayChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L75)
- method: [`public bool HandlePendingDisplayChanges()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L81)
- method: [`internal static (IDXGIAdapter1, IDXGIOutput1) FindDisplayOutput()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L93)
- method: [`public void InitializeDxgiDuplication()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L127)
- method: [`internal void PrepareDirectX(int size)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L200)
- method: [`private void BindGpuCapture(DirectMlGpuContext context, int size)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L209)
- method: [`internal bool TryCaptureToGpu(Rectangle detectionBox, int imageSize, DirectMlGpuContext gpuContext, bool isFp16, out Rectangle capturedBox)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L235)
- method: [`private void ReleaseGpuCapture()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L299)
- method: [`[System.Diagnostics.CodeAnalysis.MemberNotNull(nameof(directXBitmap), nameof(_stagingTex))] private void EnsureReadbackBuffers(int width, int height)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L320)
- method: [`private bool DirectX(Rectangle detectionBox, Array? inputBuffer, bool allowStaleCache, out Rectangle capturedBox)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L347)
- method: [`private bool DeferReadback(long capturedAt)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L469)
- method: [`private unsafe bool FinishReadback(Rectangle requestedCrop, Array? inputBuffer, out Rectangle capturedBox)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L477)
- method: [`private void CopyToBitmap(MappedSubresource map, Rectangle detectionBox, Rectangle visible, System.Drawing.Point destination)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L565)
- method: [`private bool HasCachedFrame(Rectangle detectionBox, bool allowStaleCache)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L633)
- method: [`private static Rectangle DisplayBounds()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L645)
- method: [`private Bitmap GDIScreen(Rectangle detectionBox)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L648)
- method: [`internal Bitmap? BorrowFrame(Rectangle detectionBox, out Rectangle capturedBox, bool allowStaleCache = false)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L695)
- method: [`internal bool TryCaptureToTensor(Rectangle detectionBox, float[] inputBuffer, int imageSize, out Rectangle capturedBox)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L703)
- method: [`internal bool TryCaptureToTensor(Rectangle detectionBox, Float16[] inputBuffer, int imageSize, out Rectangle capturedBox)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L706)
- method: [`private bool TryCaptureToTensorCore(Rectangle detectionBox, Array inputBuffer, int imageSize, out Rectangle capturedBox)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L709)
- method: [`private string PrepareCaptureMethod()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L718)
- method: [`public void DisposeDxgiResources()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L759)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureManager.cs#L802)

#### [`Aimmy2/AILogic/CaptureTargetSelector.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureTargetSelector.cs#L1)

Selects capture/display regions from current screen and target-window state.

- method: [`internal static (Rectangle Source, Point Destination) VisibleRegion(Rectangle crop, Rectangle display)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureTargetSelector.cs#L7)
- method: [`internal static Rectangle SelectDetectionBox( string detectionAreaType, int imageSize, Rectangle displayBounds, Point mousePosition, bool mouseOnCurrentDisplay)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/CaptureTargetSelector.cs#L13)

#### [`Aimmy2/AILogic/DirectMlGpuPipeline.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L1)

DirectML/D3D GPU pipeline setup and lifetime helpers.

- method: [`private static bool? QueryNativeFp16(ID3D12Device device)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L39)
- method: [`internal static (Luid Adapter, bool? Supported) QueryDefaultInferenceAdapter()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L46)
- constructor: [`private DirectMlGpuContext()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L56)
- method: [`internal static DirectMlGpuContext Create(Func<ID3D12Device, bool?>? queryNativeFp16 = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L59)
- method: [`private DirectMlGpuContext Initialize(IDXGIAdapter1 adapter, Func<ID3D12Device, bool?> queryNativeFp16)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L67)
- method: [`internal void AppendExecutionProvider(SessionOptions options)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L112)
- method: [`internal OrtValue GetInputTensor(int imageSize, bool isFp16)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L117)
- method: [`internal void BindSharedResources(nint textureHandle, nint fenceHandle)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L147)
- method: [`internal unsafe void EnqueuePreprocess(ulong waitFenceValue, int imageSize, Rectangle visible, Point destination, bool maskThirdPerson, bool isFp16)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L159)
- method: [`private void SignalCompletion()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L186)
- method: [`private void WaitForCompletion()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L193)
- method: [`internal void Drain()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L202)
- method: [`internal void ReleaseSharedResources()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L215)
- method: [`private void ReleaseTensor()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L228)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L241)
- method: [`[DllImport("DirectML.dll", ExactSpelling = true)] private static extern int DMLCreateDevice(nint device, uint flags, in Guid iid, out nint dmlDevice)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L266)
- method: [`[DllImport("d3dcompiler_47.dll", ExactSpelling = true, CharSet = CharSet.Ansi)] private static extern int D3DCompile(byte[] source, nuint length, string? name, nint defines, nint include, string entry, string target, uint flags, uint effectFlags, out nint code, out nint errors)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L269)
- method: [`[DllImport("onnxruntime", ExactSpelling = true)] private static extern nint* OrtGetApiBase()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L321)
- constructor: [`static DmlInterop()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L324)
- method: [`internal static void AppendExecutionProviderDml1(SessionOptions options, nint device, nint queue)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L335)
- method: [`internal static nint CreateGpuAllocation(ID3D12Resource resource)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L341)
- method: [`internal static void FreeGpuAllocation(nint allocation)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L348)
- method: [`internal static OrtValue CreateGpuInputTensor(nint allocation, nuint bytes, long[] shape, bool isFp16)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L351)
- method: [`private static void Check(nint status)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/DirectMlGpuPipeline.cs#L358)

#### [`Aimmy2/AILogic/FixedModelBuffers.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/FixedModelBuffers.cs#L1)

Model input/output buffer allocation and binding helpers.

- method: [`internal void BindGpuInput(OrtValue input)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/FixedModelBuffers.cs#L14)
- method: [`internal static FixedModelBuffers? TryCreate<T>(InferenceSession session, int size, T[] input, int[]? resolvedOutputShape = null) where T : unmanaged`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/FixedModelBuffers.cs#L16)
- local function: [`FixedModelBuffers BindOutput<TOutput>() where TOutput : unmanaged`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/FixedModelBuffers.cs#L50)
- constructor: [`private FixedModelBuffers(string inputName, OrtValue input, string outputName, OrtValue output, TensorBase tensor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/FixedModelBuffers.cs#L66)
- method: [`internal TensorBase Run(InferenceSession session, RunOptions options, bool useGpuInput = false)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/FixedModelBuffers.cs#L75)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/FixedModelBuffers.cs#L83)

#### [`Aimmy2/AILogic/Fp16Notice.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/Fp16Notice.cs#L1)

FP16 capability/status notice helpers.

- method: [`internal bool ShouldWarn(bool directMl, bool halfInput, (Luid Adapter, bool? Supported)? context, Func<(Luid Adapter, bool? Supported)> queryDefault)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/Fp16Notice.cs#L9)

#### [`Aimmy2/AILogic/MathUtil.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/MathUtil.cs#L1)

Numeric and tensor-shape utility methods.

- method: [`private static ushort[] CreateByteToHalfTable()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/MathUtil.cs#L16)
- method: [`public static int CalculateNumDetections(int imageSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/MathUtil.cs#L24)
- method: [`public static unsafe void BitmapToFloatArrayInPlace(Bitmap image, float[] result, int IMAGE_SIZE)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/MathUtil.cs#L34)
- method: [`internal static unsafe void BgraToFloatArrayInPlace(byte* scan0, int stride, Rectangle visible, Point destination, bool maskThirdPerson, float[] result, int imageSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/MathUtil.cs#L55)
- method: [`public static unsafe void BitmapToHalfArrayInPlace(Bitmap image, Float16[] result, int IMAGE_SIZE)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/MathUtil.cs#L104)
- method: [`internal static unsafe void BgraToHalfArrayInPlace(byte* scan0, int stride, Rectangle visible, Point destination, bool maskThirdPerson, Float16[] result, int imageSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/MathUtil.cs#L125)
- method: [`[MethodImpl(MethodImplOptions.AggressiveInlining)] private static Vector128<ushort> NormalizedByteToHalfBits(Vector256<uint> channel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/MathUtil.cs#L197)

#### [`Aimmy2/AILogic/OnnxModelSessionFactory.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/OnnxModelSessionFactory.cs#L1)

Creates ONNX inference sessions and provider options.

- method: [`private static SessionOptions CreateDefaultOptions(bool useDirectML)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/OnnxModelSessionFactory.cs#L9)
- method: [`internal static OnnxModelLoadResult Load(string modelPath, bool useDirectML, DirectMlGpuContext? gpuContext = null, int imageSize = 0, IReadOnlyDictionary<string, NodeMetadata>? sourceInputs = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/OnnxModelSessionFactory.cs#L22)
- local function: [`InferenceSession OpenSession(Dictionary<string, long>? dimensions = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/OnnxModelSessionFactory.cs#L59)
- method: [`private static Dictionary<string, long>? InputOverrides(NodeMetadata input, int imageSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/OnnxModelSessionFactory.cs#L76)

#### [`Aimmy2/AILogic/PerformanceBenchmark.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L1)

Measures model/runtime performance and records benchmark output.

- method: [`internal static PerformanceRecommendationSet BuildChoices( IReadOnlyList<PerformanceBenchmarkSizeResult> results, int currentImageSize, bool isFixedSizeModel, PerformanceGoal goal = PerformanceGoal.Balanced)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L81)
- method: [`private static PerformanceBenchmarkSizeResult FindBestThroughput( IReadOnlyList<PerformanceBenchmarkSizeResult> validResults)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L197)
- method: [`private static PerformanceBenchmarkSizeResult ChooseQuality( IReadOnlyList<PerformanceBenchmarkSizeResult> validResults, PerformanceBenchmarkSizeResult bestThroughput)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L206)
- method: [`private static PerformanceBenchmarkSizeResult ChooseBalanced( IReadOnlyList<PerformanceBenchmarkSizeResult> validResults, PerformanceBenchmarkSizeResult bestThroughput, PerformanceBenchmarkSizeResult quality, PerformanceBenchmarkSizeResult highSpeed)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L237)
- method: [`private static PerformanceBenchmarkSizeResult? ChooseMiddleFallback( IReadOnlyList<PerformanceBenchmarkSizeResult> validResults, PerformanceBenchmarkSizeResult quality, PerformanceBenchmarkSizeResult highSpeed, double minimumUsefulFps)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L291)
- method: [`private static PerformanceBenchmarkSizeResult ChooseHighSpeed( IReadOnlyList<PerformanceBenchmarkSizeResult> validResults, PerformanceBenchmarkSizeResult bestThroughput)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L309)
- method: [`private static PerformanceBenchmarkSizeResult ChooseLowestResources( IReadOnlyList<PerformanceBenchmarkSizeResult> validResults)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L339)
- method: [`internal static bool HasHighLoad(PerformanceBenchmarkSizeResult result)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L367)
- method: [`private static bool HasMeaningfulEfficiencyGain( PerformanceBenchmarkSizeResult quality, PerformanceBenchmarkSizeResult candidate)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L374)
- method: [`private static double EstimateResourceScoreAtCap(PerformanceBenchmarkSizeResult result, int cap)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L392)
- method: [`private static bool HasMeaningfulLoadDrop(double baseline, double candidate)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L406)
- method: [`private static PerformanceRecommendation CreateRecommendation( PerformanceBenchmarkSizeResult result, int currentImageSize, bool isFixedSizeModel, string label, PerformanceRecommendationMode mode, string summary, PerformanceGoal capGoal = PerformanceGoal.Balanced)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L416)
- method: [`private static string DescribeFastest( PerformanceBenchmarkSizeResult result, bool isFixedSizeModel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L434)
- method: [`private static string DescribeQuality( PerformanceBenchmarkSizeResult result, int currentImageSize, bool isFixedSizeModel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L444)
- method: [`private static string DescribeBalanced( PerformanceBenchmarkSizeResult balanced, PerformanceBenchmarkSizeResult quality, int currentImageSize, bool isFixedSizeModel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L457)
- method: [`private static string DescribeHighSpeed( PerformanceBenchmarkSizeResult highSpeed, PerformanceBenchmarkSizeResult quality, bool isFixedSizeModel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L474)
- method: [`private static string DescribeLowestResources( PerformanceBenchmarkSizeResult lowestResources, bool isFixedSizeModel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L487)
- method: [`private static string BuildHardwareWarning( IReadOnlyList<PerformanceBenchmarkSizeResult> validResults, PerformanceBenchmarkSizeResult bestThroughput)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L499)
- method: [`internal static int BuildFpsCap(double measuredFps)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L522)
- method: [`internal static int BuildFpsCap(PerformanceBenchmarkSizeResult result, PerformanceGoal goal)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L533)
- method: [`private static int BuildFastestFpsCap(double measuredFps)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L543)
- method: [`private static int BuildLowestResourceFpsCap(PerformanceBenchmarkSizeResult result)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L554)
- method: [`private static int RoundToNearestFive(double value)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L581)
- method: [`private static int RoundDownToNearestFive(double value)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L582)
- method: [`private static int Clamp(int value, int min, int max)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L584)
- constructor: [`internal ResourceUsageSampler()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L608)
- method: [`internal void Start()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L618)
- method: [`internal async Task<ResourceUsageSummary> FinishAsync()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L627)
- method: [`private async Task SampleLoopAsync(CancellationToken cancellationToken)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L649)
- method: [`private ResourceUsageSummary Finish()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L659)
- method: [`private void SampleCpuInterval()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L679)
- method: [`private void SampleGpu()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L701)
- method: [`private static double TicksToMilliseconds(long ticks)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L744)
- method: [`private double CalculateCpuPercent(double cpuMilliseconds, double wallMilliseconds)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L747)
- method: [`private static double AverageOrZero(List<double> values)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L755)
- method: [`private static double MaxOrZero(List<double> values)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L758)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PerformanceBenchmark.cs#L761)

#### [`Aimmy2/AILogic/PredictionFilter.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionFilter.cs#L1)

Decodes detections and applies configured class, confidence, FOV, and overlap filtering.

- constructor: [`internal FrameBuffer(int detections, int classes, IReadOnlyDictionary<int, string> names)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionFilter.cs#L23)
- method: [`internal static List<Prediction> CreatePredictions( TensorBase outputTensor, Rectangle detectionBox, int imageSize, int numDetections, int numClasses, IReadOnlyDictionary<int, string> modelClasses, float minConfidence, string selectedClass, float fovMinX, float fovMaxX, float fovMinY, float fovMaxY, bool clipToBounds = false, Rectangle? capturedPixels = null, float nmsIouThreshold = DefaultNmsIou, FrameBuffer? buffer = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionFilter.cs#L35)
- local function: [`List<Prediction> Decode<T>(Tensor<T> tensor) where T : unmanaged`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionFilter.cs#L60)
- method: [`private static List<Prediction> DecodePredictions<T>(Tensor<T> outputTensor, Rectangle detectionBox, int imageSize, int numDetections, int numClasses, IReadOnlyDictionary<int, string> modelClasses, float minConfidence, string selectedClass, float fovMinX, float fovMaxX, float fovMinY, float fovMaxY, bool clipToBounds, Rectangle? capturedPixels, float nmsIouThreshold, FrameBuffer? buffer) where T : unmanaged`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionFilter.cs#L66)
- local function: [`float Read(int channel, int box)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionFilter.cs#L88)
- method: [`internal static float IntersectionOverUnion(RectangleF a, RectangleF b)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionFilter.cs#L244)
- method: [`internal static int ResolveSelectedClassId(IReadOnlyDictionary<int, string> modelClasses, string selectedClass)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionFilter.cs#L253)

#### [`Aimmy2/AILogic/PredictionManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L1)

Owns predictor selection and predictor state.

- method: [`internal void Reset()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L12)
- method: [`internal PointF Update(PointF point, long timestamp, double lead)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L14)
- method: [`private static float LimitLead(float current, float previous, float estimate, long time, ref long lastChange)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L35)
- method: [`protected abstract void Initialize(PointF point, long timestamp)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L48)
- method: [`protected abstract PointF Estimate(PointF point, long timestamp, double dt, double lead)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L49)
- method: [`protected override void Initialize(PointF point, long timestamp)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L58)
- method: [`protected override PointF Estimate(PointF point, long timestamp, double dt, double lead)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L67)
- method: [`protected override void Initialize(PointF point, long timestamp)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L93)
- method: [`protected override PointF Estimate(PointF point, long timestamp, double dt, double lead)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L100)
- method: [`protected override void Initialize(PointF point, long timestamp)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L115)
- method: [`protected override PointF Estimate(PointF point, long timestamp, double dt, double multiplier)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/PredictionManager.cs#L121)

#### [`Aimmy2/AILogic/StickyAimSelector.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L1)

Stateful target association/selection component; no algorithm walkthrough is included.

- method: [`internal void Predict(float dt, float processNoise)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L21)
- method: [`internal void Observe(float measurement, float measurementVar, float maxVelocity)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L31)
- method: [`internal void Coast(float retention)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L43)
- method: [`internal void Predict(float dt)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L65)
- method: [`internal void Coast(float retention)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L76)
- method: [`internal void Observe(Prediction detection, long time, bool sticky)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L84)
- method: [`internal bool ExpireLock(long time, double graceMilliseconds)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L130)
- method: [`internal Vector2? ObservedLockCenter()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L148)
- method: [`internal Prediction? ForDisplay(Prediction? selected, IReadOnlyList<Prediction> detections, Vector2 crosshair, Func<RectangleF, Vector2> aimPoint, float fovSize, float minConfidence = 0)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L155)
- method: [`private static Vector2 BoxCenter(RectangleF box)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L162)
- method: [`private static bool ImprovesAcquisition(Prediction prediction, Vector2 crosshair, Func<RectangleF, Vector2> aimPoint, float radiusSquared, ref float best)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L164)
- method: [`internal static Prediction? NearestToCenter(IReadOnlyList<Prediction> detections, Vector2 crosshair, Func<RectangleF, Vector2> aimPoint, float fovSize, float minConfidence = 0)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L173)
- method: [`internal Prediction? SelectTarget(bool stickyAimEnabled, float stickyThreshold, IReadOnlyList<Prediction> predictions, long observationTime, Vector2 crosshair, Func<RectangleF, Vector2> aimPoint, double graceMilliseconds = DefaultGraceMilliseconds, Rectangle? captureBounds = null, float fovSize = float.PositiveInfinity, float minConfidence = 0, float maxMatchCost = DefaultMaxMatchCost)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L188)
- method: [`private void Associate(IReadOnlyList<Prediction> detections, long time, float radius, float minConfidence, float maxCost)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L253)
- method: [`private int MatchPass(IReadOnlyList<Prediction> detections, long time, float radius, float minConfidence, float maxCost, Pass pass)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L291)
- method: [`private void MatchNonSticky(IReadOnlyList<Prediction> detections, long time, float radius, float minConfidence)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L346)
- method: [`internal float Cost(in Candidate p, float radius, bool sticky, bool rescue)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L388)
- method: [`private static void EnsureCapacity<T>(ref T[] buffer, int count)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L409)
- method: [`private static int GrownCapacity(int current, int needed)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L414)
- method: [`internal void Reset()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L417)
- method: [`internal static void Solve(float[,] costs, int rows, int columns, Span<Node> nodes)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/StickyAimSelector.cs#L438)

#### [`Aimmy2/AILogic/TrainingLabels.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/TrainingLabels.cs#L1)

Reads/writes model training-label metadata.

- method: [`internal static void Write(string path, IReadOnlyList<Prediction> boxes, int width, int height)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/TrainingLabels.cs#L5)
- method: [`private static IEnumerable<string> Format(IReadOnlyList<Prediction> boxes, int width, int height)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/TrainingLabels.cs#L8)

### Application and state components

#### [`Aimmy2/App.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/App.xaml.cs#L1)

WPF application startup and application-level exception/resource wiring.

- method: [`protected override void OnStartup(StartupEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/App.xaml.cs#L9)
- method: [`private void InitializeTheme()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/App.xaml.cs#L47)

#### [`Aimmy2/Class/AimSettings.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/AimSettings.cs#L1)

Typed accessors, unit conversions, and runtime bounds for settings.

- method: [`public static double GetSlider(string key)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/AimSettings.cs#L66)
- method: [`private static double BoundedSlider(string key, double fallback, double minimum, double maximum)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/AimSettings.cs#L69)
- method: [`public static bool GetToggle(string key)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/AimSettings.cs#L75)
- method: [`public static string GetDropdown(string key)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/AimSettings.cs#L78)
- method: [`private static void SetDropdown(string key, string value)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/AimSettings.cs#L81)

#### [`Aimmy2/Class/Animator.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Animator.cs#L1)

Reusable WPF animation helpers.

- method: [`public static void ObjectShift(Duration speed, DependencyObject Object, Thickness Get, Thickness Set)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Animator.cs#L14)
- method: [`public static void WidthShift(Duration speed, FrameworkElement element, double originalSize, double newSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Animator.cs#L30)
- method: [`public static void HeightShift(Duration speed, FrameworkElement element, double originalSize, double newSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Animator.cs#L43)

#### [`Aimmy2/Class/PropertyChanger.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/PropertyChanger.cs#L1)

WPF resource/property update helpers.

- method: [`public static void PostNewFOVSize(double newsize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/PropertyChanger.cs#L9)
- method: [`public static void PostColor(System.Windows.Media.Color newcolor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/PropertyChanger.cs#L14)
- method: [`public static void PostDPColor(System.Windows.Media.Color newcolor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/PropertyChanger.cs#L19)
- method: [`public static void PostDPFontSize(int newint)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/PropertyChanger.cs#L24)
- method: [`public static void PostDPWCornerRadius(int newint)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/PropertyChanger.cs#L29)
- method: [`public static void PostDPWBorderThickness(double newdouble)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/PropertyChanger.cs#L34)
- method: [`public static void PostDPWOpacity(double newdouble)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/PropertyChanger.cs#L39)
- method: [`public static void PostNewConfig(string path, bool load)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/PropertyChanger.cs#L44)

#### [`Aimmy2/Class/SaveDictionary.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/SaveDictionary.cs#L1)

JSON-backed dictionary persistence and config compatibility behavior.

- method: [`public static void EnsureDirectoriesExist()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/SaveDictionary.cs#L11)
- method: [`public static void WriteJSON(Dictionary<string, dynamic> dictionary, string path = "bin\\configs\\Default.cfg", string SuggestedModel = "", string ExtraStrings = "")`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/SaveDictionary.cs#L36)
- method: [`public static void LoadJSON(Dictionary<string, dynamic> dictionary, string path = "bin\\configs\\Default.cfg", bool strict = true)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/SaveDictionary.cs#L63)

#### [`Aimmy2/MainWindow.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1)

Main desktop window: settings, state wiring, overlays, and application orchestration.

- constructor: [`public MainWindow()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L76)
- method: [`private async void Window_Loaded(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L81)
- method: [`private void InitializeMenus()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L108)
- method: [`private void InitializeFileManagerEarly()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L116)
- method: [`private void LoadInitialMenu()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L124)
- method: [`private void InitializeApplication()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L131)
- method: [`private void CheckRunningFromTemp()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L150)
- method: [`private void InitializeWindows()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L161)
- method: [`private void EnsureRequiredFiles()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L176)
- method: [`private async Task LoadConfigurationsAsync()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L194)
- method: [`private void ApplyThemeColorFromConfig()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L222)
- method: [`private void SetupKeybindings()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L240)
- method: [`private void ConfigurePropertyChangers()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L254)
- method: [`private void ApplyInitialSettings()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L259)
- method: [`private void UpdateAboutSpecs(AboutMenuControl aboutMenu)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L289)
- method: [`private void ShowError(string message, Exception ex)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L300)
- method: [`private void ApplyThemeGradients()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L305)
- method: [`private void InitializeFileManager(ModelMenuControl modelMenu)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L336)
- method: [`private void OnModelLoaded(AIManager manager)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L359)
- method: [`internal void ShowPerformanceHelper()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L375)
- method: [`private void ShowPerformanceHelper(AIManager manager, PerformanceHelperWindow.LaunchMode launchMode)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L393)
- method: [`internal async Task<bool> ChangeImageSizeAsync(string newSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L417)
- method: [`internal async Task<bool> ApplyPerformanceRecommendationAsync(PerformanceRecommendation recommendation)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L554)
- method: [`private void Window_MouseLeftButtonDown(object sender, MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L577)
- method: [`private void Minimize_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L578)
- method: [`private void Exit_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L579)
- method: [`private void Window_Closing(object sender, System.ComponentModel.CancelEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L581)
- method: [`private void DisableAllFeatures()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L608)
- method: [`private void CloseWindows()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L617)
- method: [`private void CleanupDrivers()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L623)
- method: [`private void SaveAllConfigurations()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L632)
- method: [`private UserControl GetOrCreateMenuControl(string menuName)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L654)
- method: [`private UserControl CreateMenuControl(string menuName)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L683)
- method: [`private void LoadMenu(string menuName)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L692)
- method: [`private void MenuSwitch(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L702)
- method: [`internal void Toggle_Action(string title)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L726)
- method: [`private static void UpdateSliderVisibility(UI uiManager)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L770)
- method: [`private Visibility GetToggleVisibility(string title, bool collapsed = false)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L789)
- method: [`private static void ShowHideDPWindow()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L794)
- method: [`public void UpdateToggleUI(AToggle toggle, bool isEnabled)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L812)
- method: [`public ComboBoxItem AddDropdownItem(ADropdown dropdown, string title)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L823)
- method: [`private void ListenForKeybinds()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L847)
- method: [`private void HandleKeybindPressed(string bindingId)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L853)
- method: [`private void HandleKeybindReleased(string bindingId)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L865)
- method: [`private void HandleModelSwitch()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L875)
- method: [`private void ApplyDynamicFOV(bool apply)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L890)
- method: [`private void AnimateFOVSize(double targetSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L906)
- method: [`private void HandleEmergencyStop()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L916)
- method: [`private void Main_Background_Gradient(object sender, MouseEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L934)
- method: [`private double CalculateSmoothedAngle(double targetAngle)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L948)
- method: [`private void LoadDropdownStates()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L966)
- method: [`internal static void ApplyConfigLoadDefaults(IDictionary<string, dynamic> sliderSettings)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L975)
- method: [`private void LoadConfig(string path = "bin\\configs\\Default.cfg", bool loading_from_configlist = false)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L984)
- method: [`private void ShowSuggestedModelIfSpecified()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1008)
- method: [`private void ApplyConfigToSliders()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1022)
- method: [`private void ApplyConfigToDropdowns()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1050)
- method: [`public void UpdatePredictionSliderVisibility()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1059)
- method: [`public void UpdateAimAssistSliderVisibility()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1095)
- method: [`private static void UpdateStickySliderVisibility(UI uiManager)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1097)
- method: [`public void UpdateAimConfigSliderVisibility()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1107)
- method: [`private void ApplySliderValues((string key, ASlider? slider, double defaultValue)[] configs, Dictionary<string, dynamic> source)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1134)
- method: [`private void RestoreCommonDropdowns()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1149)
- method: [`private static string? GetProcessorName()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1162)
- method: [`private static string? GetVideoControllerName()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1163)
- method: [`private static string? GetFormattedMemorySize()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1164)
- method: [`public static T GetValueOrDefault<T>(this Dictionary<string, T> dictionary, string key, T defaultValue)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1178)
- method: [`public static T GetValueOrDefault<T>(this Dictionary<string, dynamic> dictionary, string key, T defaultValue)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MainWindow.xaml.cs#L1181)

### Application services

#### [`Aimmy2/Other/DisplayManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L1)

Enumerates displays and persists the selected display index.

- method: [`public static void Initialize()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L51)
- method: [`private static async void OnDisplaySettingsChanged(object? sender, EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L68)
- method: [`public static void ForceRefresh()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L80)
- method: [`public static void RefreshDisplays()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L92)
- method: [`private static void EnumerateDisplays()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L108)
- method: [`private static int DefaultIndex()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L116)
- method: [`public static bool SetDisplay(int displayIndex)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L122)
- method: [`private static DisplayChangedEventArgs? Snapshot()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L137)
- method: [`private static void Publish(DisplayChangedEventArgs? change)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L146)
- method: [`public static DisplayInfo? GetDisplay(int index)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L154)
- method: [`public static List<DisplayInfo> GetAllDisplays()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L165)
- method: [`public static Point ScreenToDisplay(Point screenPoint)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L190)
- method: [`public static Point DisplayToScreen(Point displayPoint)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L201)
- method: [`public static bool IsPointInCurrentDisplay(Point screenPoint)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L212)
- method: [`public static int GetDisplayIndexFromPoint(Point screenPoint)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L221)
- method: [`public static void LoadSavedDisplay()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L237)
- method: [`private static void SelectSavedDisplay()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L250)
- method: [`public static void ForceUpdateWindows()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L261)
- method: [`public static void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L296)
- method: [`[DllImport("user32.dll")] private static extern bool EnumDisplayMonitors(IntPtr hdc, IntPtr lprcClip, EnumMonitorsDelegate lpfnEnum, IntPtr dwData)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L329)
- method: [`[DllImport("user32.dll", CharSet = CharSet.Auto)] private static extern bool GetMonitorInfo(IntPtr hMonitor, ref MonitorInfoEx lpmi)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L332)
- method: [`public Rect ToRect()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L345)
- method: [`public static List<DisplayInfo> GetMonitors()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/DisplayManager.cs#L364)

#### [`Aimmy2/Other/FileManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L1)

Local model/config discovery, file selection, and config load entry points.

- constructor: [`public FileManager(ListBox modelListBox, Label selectedModelNotifier, ListBox configListBox, Label selectedConfigNotifier)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L31)
- method: [`private void CheckForRequiredFolders()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L48)
- method: [`private async void ModelListBox_SelectionChanged(object sender, SelectionChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L73)
- method: [`private static async Task<AIManager?> CreateLoadedManagerAsync(string modelPath)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L170)
- method: [`private async Task<bool> RestorePreviousModelAsync(string previousModel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L182)
- method: [`private void MarkNoModelLoaded()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L202)
- method: [`private static void DisposeManager(AIManager? manager, string warningPrefix)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L210)
- method: [`private void RestoreModelSelection(string previousModel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L222)
- method: [`private void ConfigListBox_SelectionChanged(object sender, SelectionChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L233)
- method: [`public void InitializeFileWatchers()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L248)
- method: [`private void InitializeWatcher(ref FileSystemWatcher watcher, string path, string filter)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L257)
- method: [`public void LoadModelsIntoListBox(object? sender, FileSystemEventArgs? e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L279)
- method: [`public void LoadConfigsIntoListBox(object? sender, FileSystemEventArgs? e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L303)
- method: [`public static async Task<HashSet<string>> RetrieveAndAddFiles(string repoLink, string localPath, HashSet<string> allFiles)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/FileManager.cs#L328)

#### [`Aimmy2/Other/GetSpecs.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/GetSpecs.cs#L1)

Reads machine/runtime capability information for display in the app.

- method: [`public static string? GetSpecification(string HardwareClass, string Syntax)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/GetSpecs.cs#L11)
- method: [`private static string GetActiveGpuName()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/GetSpecs.cs#L32)

#### [`Aimmy2/Other/GithubManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/GithubManager.cs#L1)

Remote repository metadata and asset download helpers.

- constructor: [`public GithubManager()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/GithubManager.cs#L11)
- method: [`public async Task<(string tagName, string downloadUrl)> GetLatestReleaseInfo(string owner, string repo)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/GithubManager.cs#L23)
- method: [`public async Task<IEnumerable<string?>> FetchGithubFilesAsync(string url)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/GithubManager.cs#L39)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/GithubManager.cs#L56)

#### [`Aimmy2/Other/KeybindNameManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/KeybindNameManager.cs#L1)

Maps key values to user-facing binding labels.

- method: [`public static string ConvertToRegularKey(string keyName)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/KeybindNameManager.cs#L41)

#### [`Aimmy2/Other/LogManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/LogManager.cs#L1)

Central log formatting and delivery helpers.

- method: [`public static void Log(LogLevel lvl, string message, bool notifyUser = false, int waitingTime = 4000)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/LogManager.cs#L20)

#### [`Aimmy2/Other/PerformanceHelperState.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/PerformanceHelperState.cs#L1)

Persists the performance-helper prompt choice and version.

- method: [`internal static bool ShouldPrompt()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/PerformanceHelperState.cs#L16)
- method: [`internal static bool ShouldPromptForState(int promptVersion, string? choice)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/PerformanceHelperState.cs#L26)
- method: [`internal static void SaveChoice(string choice)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/PerformanceHelperState.cs#L32)
- method: [`private static void Load()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/PerformanceHelperState.cs#L41)
- method: [`private static void ResetDefaults()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/PerformanceHelperState.cs#L64)
- method: [`private static int ReadInt(string key, int fallback)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/PerformanceHelperState.cs#L71)
- method: [`private static string ReadString(string key, string fallback)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/PerformanceHelperState.cs#L87)

#### [`Aimmy2/Other/RequirementsManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/RequirementsManager.cs#L1)

Checks application runtime/dependency requirements.

- method: [`public static bool IsVCRedistInstalled()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/RequirementsManager.cs#L10)
- method: [`public static bool IsMemoryIntegrityEnabled() // false if enabled true if disabled, you want it disabled`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/RequirementsManager.cs#L27)
- method: [`public static bool CheckForGhub()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/RequirementsManager.cs#L41)
- method: [`private static void ShowLGHubNotRunningMessage()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/RequirementsManager.cs#L76)
- method: [`private static void ShowLGHubImproperInstallMessage()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/RequirementsManager.cs#L87)

#### [`Aimmy2/Other/ThemeManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L1)

Applies theme colors/resources across WPF controls.

- constructor: [`static ThemeManager()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L45)
- method: [`public static void SetThemeColor(Color baseColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L87)
- method: [`public static void SetThemeColor(string hexColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L113)
- method: [`public static void SetMediaBackground(string filePath, double brightness = 1.0)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L126)
- method: [`private static void SaveMediaSettings(string path, double brightness)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L159)
- method: [`public static void LoadMediaSettings()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L175)
- method: [`public static void InitializeMediaBackground()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L203)
- method: [`private static LinearGradientBrush CreateThemeGradientBrush(Window window)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L229)
- method: [`public static void UpdateWindowBackgrounds(Color? color = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L270)
- method: [`public static void TrackWindow(Window window)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L296)
- method: [`public static void ExcludeWindowFromBackground(Window window)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L310)
- method: [`private static void UpdateWindowBackground(Window window)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L318)
- method: [`private static Brush ApplyBrightnessToBrush(Brush originalBrush, double brightness)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L364)
- method: [`public static void UpdateMediaBrightness(double brightness)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L415)
- method: [`public static void ClearMediaBackground()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L446)
- method: [`public static void RotateGradientBasedOnMouse(object sender, MouseEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L489)
- method: [`private static void CleanupWindowBrightnessOverlay(Window window)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L508)
- method: [`public static void RegisterElement(FrameworkElement element)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L524)
- method: [`public static void UnregisterElement(FrameworkElement element)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L573)
- method: [`public static void UpdateAllThemedElements(bool skipBackground = false)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L588)
- method: [`public static void UpdateMainWindowGradients()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L624)
- method: [`private static void UpdateDynamicResources()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L654)
- method: [`public static void LoadThemeFromSettings(string hexColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L676)
- method: [`public static string GetThemeColorHex()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L684)
- method: [`private static void CalculateThemeColors(Color baseColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L691)
- method: [`private static void FindThemedChildren(DependencyObject parent, List<ThemeElementInfo> elementInfoList)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L707)
- method: [`private static void ApplyThemeToElement(FrameworkElement element, List<ThemeElementInfo> elementInfos)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L746)
- method: [`private static string GetPropertyPathFromTag(string tag)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L809)
- method: [`private static ThemeType GetThemeTypeFromTag(string tag)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L816)
- method: [`private static Color GetColorForThemeType(ThemeType type)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L833)
- method: [`private static Color DarkenColor(Color color, double factor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L847)
- method: [`private static Color LightenColor(Color color, double factor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L856)
- method: [`private static void CleanupDeadReferences(object sender, EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L865)
- method: [`public static bool GetAutoRegister(DependencyObject obj)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L920)
- method: [`public static void SetAutoRegister(DependencyObject obj, bool value)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L925)
- method: [`public static string GetTheme(DependencyObject obj)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L930)
- method: [`public static void SetTheme(DependencyObject obj, string value)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L935)
- method: [`private static void OnAutoRegisterChanged(DependencyObject d, DependencyPropertyChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L940)
- method: [`private static void OnThemeChanged(DependencyObject d, DependencyPropertyChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/ThemeManager.cs#L957)

#### [`Aimmy2/Other/UpdateManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/UpdateManager.cs#L1)

Version/release update-check helpers.

- constructor: [`public UpdateManager()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/UpdateManager.cs#L13)
- method: [`private int CompareVersions(string currentVersion, string latestVersion)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/UpdateManager.cs#L18)
- method: [`public async Task CheckForUpdate(string currentVersion)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/UpdateManager.cs#L40)
- method: [`private async Task DoUpdate(string latestZipUrl)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/UpdateManager.cs#L71)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/UpdateManager.cs#L113)

### Application and state components

#### [`Aimmy2/StartupWindow.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L1)

Startup/preflight UI and initial model/config selection.

- constructor: [`public StartupWindow()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L43)
- method: [`private async void Window_Loaded(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L50)
- method: [`protected override void OnClosed(EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L72)
- method: [`private void ApplyStartupTheme()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L80)
- method: [`private void UpdateDynamicResources(Color baseColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L96)
- method: [`private void UpdateStartupGradients(Color baseColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L104)
- method: [`private void UpdateGradientStop(string name, Color color)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L116)
- method: [`private void UpdateLoadingDots(Color baseColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L122)
- method: [`private void UpdateDropShadow(string name, Color color)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L129)
- method: [`private void UpdateParticleColors(Color baseColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L135)
- method: [`private void UpdateCentralGlow(Color baseColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L149)
- method: [`private void GenerateParticles()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L171)
- method: [`private void CreateRandomParticle(Canvas canvas)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L185)
- method: [`private Point GenerateParticlePosition()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L206)
- method: [`private bool IsInExclusionZone(double x, double y, Point center)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L232)
- method: [`private Point GetCornerPosition(double offsetX, double offsetY)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L240)
- method: [`private Color GetRandomParticleColor()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L251)
- method: [`private void AnimateParticle(Ellipse particle)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L263)
- method: [`private void StartupAnimations()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L288)
- method: [`private async Task PreloadMainWindowAsync()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L298)
- method: [`private async Task StartSmoothTransition()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L340)
- method: [`private void SetupTransitionGeometry()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L359)
- method: [`private void OnRendering(object? sender, EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L387)
- method: [`private void UpdateRevealClip(double eased)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L403)
- method: [`private void UpdateFadeTransition(double progress)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L417)
- method: [`private void CompleteTransition()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L437)
- method: [`private void ShowMainWindowDirect()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L453)
- method: [`protected override void OnPreviewMouseLeftButtonDown(System.Windows.Input.MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L485)
- method: [`protected override void OnPreviewKeyDown(System.Windows.Input.KeyEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L492)
- method: [`private static Color DarkenColor(Color color, double factor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L502)
- method: [`private static Color LightenColor(Color color, int amount)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L511)
- method: [`private static Color BlendColors(Color color1, Color color2, double ratio)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L520)
- method: [`private static double EaseOutExpo(double t)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L529)
- method: [`private static double EaseInOutQuart(double t)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L530)
- method: [`private static double EaseOutQuint(double t)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/StartupWindow.xaml.cs#L531)

### UI controls and sections

#### [`Aimmy2/UILibrary/AColorChanger.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorChanger.xaml.cs#L1)

Color value control wrapper.

- constructor: [`public AColorChanger(string title)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorChanger.xaml.cs#L8)

#### [`Aimmy2/UILibrary/AColorWheel.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L1)

Color-wheel rendering, selection, and interaction.

- method: [`private static void OnTitleChanged(DependencyObject d, DependencyPropertyChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L40)
- constructor: [`public AColorWheel()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L66)
- method: [`private async void AColorWheel_Loaded(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L72)
- method: [`private static ImageBrush CreateColorWheel()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L97)
- method: [`private void ColorWheel_MouseDown(object sender, MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L147)
- method: [`private void ColorWheel_MouseMove(object sender, MouseEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L154)
- method: [`private void ColorWheel_MouseUp(object sender, MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L162)
- method: [`private void UpdateColorFromPosition(Point position)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L174)
- method: [`private void BrightnessSlider_ValueChanged(object sender, RoutedPropertyChangedEventArgs<double> e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L215)
- method: [`private void BrightnessSlider_DragCompleted(object sender, System.Windows.Controls.Primitives.DragCompletedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L235)
- method: [`private void UpdateColorPreview(Color color)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L247)
- method: [`private void UpdateBrightnessGradient()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L262)
- method: [`private void SaveThemeColor(Color color)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L278)
- method: [`private void PositionSelectorForColor(Color color)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L294)
- method: [`public void LoadSavedThemeColor(string hexColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L332)
- method: [`private static Color HsvToRgb(double hue, double saturation, double value)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L355)
- method: [`private void RgbToHsv(Color color, out double hue, out double saturation, out double value)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L377)
- method: [`bool isValidHex(string Hex)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L422)
- method: [`private void HexValue_TextChanged(object sender, TextChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L428)
- method: [`private void BrightnessValue_TextChanged(object sender, TextChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L443)
- method: [`private void BrightnessValue_KeyDown(object sender, KeyEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L452)
- method: [`public Color GetCurrentPreviewColor()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L463)
- method: [`public void SetInitialColor(Color color)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L471)
- method: [`private void DragDropView_DragEnter(object sender, DragEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L480)
- method: [`private void DragDropView_DragLeave(object sender, DragEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L494)
- method: [`private void DragDropView_Drop(object sender, DragEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L500)
- method: [`private bool IsValidDragData(IDataObject data)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L530)
- method: [`private void LoadMediaPreview(string filePath)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L541)
- method: [`private void InitializeMediaBrightnessControls()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L584)
- method: [`public void SyncWithThemeManager()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L599)
- method: [`public void ClearMediaPreview()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L618)
- method: [`private void ArrowButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L642)
- method: [`private void BrightnessMediaSlider_ValueChanged(object sender, RoutedPropertyChangedEventArgs<double> e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L684)
- method: [`private void BrightnessMediaSlider_DragCompleted(object sender, System.Windows.Controls.Primitives.DragCompletedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L699)
- method: [`private void BrightnessMediaValue_TextChanged(object sender, TextChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L708)
- method: [`private void BrightnessMediaValue_KeyDown(object sender, KeyEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L721)
- method: [`private void Clear_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L746)
- method: [`private void ApplyMediaBrightness()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L782)
- method: [`private void ApplyImageBrightness()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L791)
- method: [`public void SyncBrightnessWithThemeManager()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AColorWheel.xaml.cs#L837)

#### [`Aimmy2/UILibrary/ADisplaySelector.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L1)

Display picker UI and selected-display accessors.

- constructor: [`public ADisplaySelector()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L19)
- method: [`private void ADisplaySelector_Loaded(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L29)
- method: [`private void OnThemeChanged(object? sender, Color newThemeColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L34)
- method: [`private void OnDisplayManagerChanged(object? sender, DisplayChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L40)
- method: [`public void RefreshDisplays()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L53)
- method: [`private void CreateDisplayVisuals()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L64)
- method: [`private void CreateDisplayVisual(DisplayInfo display)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L73)
- method: [`private void UpdateGridLayout()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L169)
- method: [`private void DisplayVisual_MouseEnter(object sender, MouseEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L198)
- method: [`private void DisplayVisual_MouseLeave(object sender, MouseEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L206)
- method: [`private void DisplayVisual_MouseLeftButtonDown(object sender, MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L214)
- method: [`private void SelectDisplay(int index)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L223)
- method: [`private void UpdateUI()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L235)
- method: [`public int GetSelectedDisplayIndex()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L289)
- method: [`public DisplayInfo? GetSelectedDisplay()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L291)
- method: [`public Rect GetSelectedDisplayBounds()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L293)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADisplaySelector.xaml.cs#L296)

#### [`Aimmy2/UILibrary/ADownloadGateway.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADownloadGateway.xaml.cs#L1)

Download-gateway card/control behavior for model/config listings.

- constructor: [`public ADownloadGateway(string Name, string Path)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADownloadGateway.xaml.cs#L16)
- method: [`private static void SetupHttpClientHeaders()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADownloadGateway.xaml.cs#L44)
- method: [`private static async Task<bool> DownloadFileAsync(Uri uri, string path, string name)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADownloadGateway.xaml.cs#L56)
- method: [`private void RemoveFromParent() // lol`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADownloadGateway.xaml.cs#L74)

#### [`Aimmy2/UILibrary/ADropdown.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADropdown.xaml.cs#L1)

Dropdown restore/select and state persistence.

- constructor: [`public ADropdown(string title, string dictionary_path, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADropdown.xaml.cs#L14)
- method: [`internal void RestoreSelection()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADropdown.xaml.cs#L29)
- method: [`internal void SelectOption(string value)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADropdown.xaml.cs#L35)
- method: [`private void DropdownBox_SelectionChanged(object sender, SelectionChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ADropdown.xaml.cs#L47)

#### [`Aimmy2/UILibrary/AFileLocator.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AFileLocator.xaml.cs#L1)

File-path chooser and path-state persistence.

- constructor: [`public AFileLocator(string title, string dictionary_path, string FileFilter = "All files (*.*)|*.*", string DLExtension = "")`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AFileLocator.xaml.cs#L18)
- method: [`private void OpenFileB_Click(object sender, System.Windows.RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AFileLocator.xaml.cs#L30)

#### [`Aimmy2/UILibrary/AKeyChanger.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AKeyChanger.xaml.cs#L1)

Key-binding capture control.

- constructor: [`public AKeyChanger(string Text, string Keybind, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AKeyChanger.xaml.cs#L10)

#### [`Aimmy2/UILibrary/APButton.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/APButton.xaml.cs#L1)

Reusable button visual/interaction control.

- constructor: [`public APButton(string Text, string? tooltip = null, string iconGlyph = "\uE8B0")`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/APButton.xaml.cs#L8)

#### [`Aimmy2/UILibrary/ARectangleBottom.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ARectangleBottom.xaml.cs#L1)

Section divider visual.

- constructor: [`public ARectangleBottom()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ARectangleBottom.xaml.cs#L8)

#### [`Aimmy2/UILibrary/ASlider.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ASlider.xaml.cs#L1)

Reusable slider control and value persistence.

- constructor: [`public ASlider(string Text, string NotifierText, double ButtonSteps, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ASlider.xaml.cs#L15)
- method: [`private void UpdateSliderValue(double change)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ASlider.xaml.cs#L46)
- method: [`public void SetValueFormatter(Func<double, string> valueFormatter)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ASlider.xaml.cs#L51)
- method: [`private void UpdateNotifier()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ASlider.xaml.cs#L57)
- method: [`private void Slider_MouseUp(object sender, MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ASlider.xaml.cs#L62)
- method: [`private void Slider_MouseUp_1(object sender, MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ASlider.xaml.cs#L66)

#### [`Aimmy2/UILibrary/ASpacer.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ASpacer.xaml.cs#L1)

Layout spacer visual.

- constructor: [`public ASpacer()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ASpacer.xaml.cs#L8)

#### [`Aimmy2/UILibrary/ATitle.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ATitle.xaml.cs#L1)

Section title/minimize control.

- constructor: [`public ATitle(string Text, bool MinimizableMenu = false)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/ATitle.xaml.cs#L10)

#### [`Aimmy2/UILibrary/AToggle.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AToggle.xaml.cs#L1)

Reusable toggle visual/state control.

- constructor: [`public AToggle(string Text, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AToggle.xaml.cs#L18)
- method: [`private void OnThemeChanged(object sender, Color newThemeColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AToggle.xaml.cs#L41)
- method: [`private void RefreshThemeColors()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AToggle.xaml.cs#L46)
- method: [`private Color GetCurrentColor()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AToggle.xaml.cs#L58)
- method: [`internal void SetInitialState(bool enabled)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AToggle.xaml.cs#L63)
- method: [`public void EnableSwitch()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AToggle.xaml.cs#L70)
- method: [`public void DisableSwitch()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AToggle.xaml.cs#L79)
- method: [`private void SetColorAnimation(Color fromColor, Color toColor, TimeSpan duration)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UILibrary/AToggle.xaml.cs#L87)

#### [`Aimmy2/UISections/AboutMenuControl.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L1)

Builds the About/info section and its navigation actions.

- constructor: [`public AboutMenuControl()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L47)
- method: [`public void Initialize(MainWindow mainWindow)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L52)
- method: [`private void LoadCoreTeam()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L68)
- method: [`private StackPanel CreateCoreTeamMember(string name, string role, string? github)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L79)
- method: [`private async void LoadGitHubAvatar(string username, Border avatarBorder, TextBlock fallbackText)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L155)
- method: [`private void LoadContributors()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L203)
- method: [`private Border CreateContributorChip(string name, string? github, bool highlighted)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L219)
- method: [`private static void OpenGitHubProfile(string username)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L266)
- method: [`private async void CheckForUpdates_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L279)
- method: [`private void GitHubButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L290)
- method: [`private void DiscordButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L303)
- method: [`private void VersionBorder_Click(object sender, System.Windows.Input.MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AboutMenuControl.xaml.cs#L316)

#### [`Aimmy2/UISections/AimMenuControl.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L1)

Builds the aim, prediction, trigger, FOV, and ESP settings panels.

- constructor: [`public AimMenuControl()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L46)
- method: [`public void Initialize(MainWindow mainWindow)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L51)
- method: [`private void LoadMinimizeStatesFromGlobal()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L77)
- method: [`private void SaveMinimizeStatesToGlobal()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L88)
- method: [`private void ApplyMinimizeStates()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L96)
- method: [`private void ApplyPanelState(string stateName, StackPanel panel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L106)
- method: [`private void SetPanelVisibility(StackPanel panel, bool isVisible)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L114)
- method: [`private void TogglePanel(string stateName, StackPanel panel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L127)
- method: [`private void LoadAimAssist()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L146)
- method: [`private void LoadAimConfig()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L225)
- method: [`private void AddConfigSliders(SectionBuilder builder, UI uiManager)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L305)
- method: [`private void LoadPredictions()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L359)
- method: [`private void LoadTriggerBot()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L421)
- method: [`private void LoadFOVConfig()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L444)
- method: [`private void LoadESPConfig()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L535)
- method: [`private void OnImageSizeChanged(int imageSize)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L626)
- method: [`private void UpdateFovSizeSlider(ASlider slider, int imageSize = 640)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L637)
- method: [`private async Task ResetToMouseEvent()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L647)
- method: [`private void HandleColorChange(AColorChanger colorChanger, string settingKey, Action<Color> updateAction)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L653)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L665)
- constructor: [`public SectionBuilder(AimMenuControl parent, StackPanel panel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L680)
- method: [`public SectionBuilder AddTitle(string title, bool canMinimize, Action<ATitle>? configure = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L686)
- method: [`public SectionBuilder AddToggle(string title, Action<AToggle>? configure = null, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L694)
- method: [`public SectionBuilder AddKeyChanger(string title, Action<AKeyChanger>? configure = null, string? defaultKey = null, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L702)
- method: [`public SectionBuilder AddSlider(string title, string label, double frequency, double buttonSteps, double min, double max, Action<ASlider>? configure = null, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L711)
- method: [`public SectionBuilder AddDropdown(string title, Action<ADropdown>? configure = null, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L720)
- method: [`public SectionBuilder AddColorChanger(string title, Action<AColorChanger>? configure = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L728)
- method: [`public SectionBuilder AddButton(string title, Action<APButton>? configure = null, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L736)
- method: [`public SectionBuilder AddFileLocator(string title, Action<AFileLocator>? configure = null, string filter = "All files (*.*)|*.*", string dlExtension = "")`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L744)
- method: [`public SectionBuilder AddSeparator()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L753)
- method: [`private AToggle CreateToggle(string title, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L765)
- method: [`private AKeyChanger CreateKeyChanger(string title, string keybind, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L783)
- method: [`private ASlider CreateSlider(string title, string label, double frequency, double buttonSteps, double min, double max, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L809)
- method: [`private ADropdown CreateDropdown(string title, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L823)
- method: [`private AColorChanger CreateColorChanger(string title)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/AimMenuControl.xaml.cs#L825)

#### [`Aimmy2/UISections/ModelMenuControl.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L1)

Builds model/config browsing, search, selection, and download views.

- constructor: [`public ModelMenuControl()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L23)
- method: [`public void Initialize(MainWindow mainWindow)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L28)
- method: [`protected override void OnPropertyChanged(DependencyPropertyChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L52)
- method: [`private async Task LoadStoreMenuAsync()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L62)
- method: [`private async Task PopulateStoreAsync(StackPanel scroller, List<string> items, string folder, TextBox search)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L137)
- method: [`private void OpenFolderB_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L171)
- method: [`private void SearchBox_TextChanged(object sender, TextChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L194)
- method: [`private void CSearchBox_TextChanged(object sender, TextChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L199)
- method: [`private void LocalModelSearchBox_TextChanged(object sender, TextChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L204)
- method: [`private void LocalConfigSearchBox_TextChanged(object sender, TextChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L209)
- method: [`private void FilterListBoxBySearch(ListBox listBox, TextBox searchBox)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L214)
- method: [`private void UpdateVisibilityBasedOnSearchText(TextBox textBox, Panel panel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L229)
- method: [`private void ModelListBox_DragOver(object sender, DragEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L247)
- method: [`private void ModelListBox_Drop(object sender, DragEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L262)
- method: [`private void ConfigsListBox_DragOver(object sender, DragEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L306)
- method: [`private void ConfigsListBox_Drop(object sender, DragEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/ModelMenuControl.xaml.cs#L322)

#### [`Aimmy2/UISections/SettingsMenuControl.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L1)

Builds model, data, display, theme, and general-settings panels.

- constructor: [`public SettingsMenuControl()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L35)
- method: [`public void Initialize(MainWindow mainWindow)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L40)
- method: [`private void LoadMinimizeStatesFromGlobal()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L74)
- method: [`private void SaveMinimizeStatesToGlobal()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L85)
- method: [`private void ApplyMinimizeStates()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L93)
- method: [`private void ApplyPanelState(string stateName, StackPanel panel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L101)
- method: [`private void SetPanelVisibility(StackPanel panel, bool isVisible)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L109)
- method: [`private void TogglePanel(string stateName, StackPanel panel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L122)
- method: [`private void LoadModelSettings()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L140)
- method: [`private void LoadSettingsConfig()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L227)
- method: [`private void LoadDisplaySelectMenu()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L256)
- method: [`private void LoadThemeMenu()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L304)
- method: [`private void OnDisplayChanged(object? sender, DisplayChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L335)
- method: [`private void UpdateDisplayRelatedSettings(DisplayChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L350)
- method: [`private async Task ResetToMouseEvent()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L355)
- method: [`public void UpdateImageSizeDropdown(string newSize, bool suppressSelectionChanged = true)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L361)
- method: [`private void OnClassesChanged(Dictionary<int, string> classes)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L385)
- method: [`private void OnDynamicModelStatusChanged(bool isDynamic)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L396)
- method: [`private void UpdateDynamicModelDropdownsVisibility(bool isDynamic)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L404)
- method: [`private void UpdateTargetClassDropdown(ADropdown dropdown, Dictionary<int, string>? _classes = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L416)
- method: [`public void Dispose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L458)
- method: [`private AToggle CreateToggle(string title, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L472)
- method: [`private AKeyChanger CreateKeyChanger(string title, string keybind, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L491)
- method: [`private ASlider CreateSlider(string title, string label, double frequency, double buttonSteps, double min, double max, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L517)
- method: [`private ADropdown CreateDropdown(string title, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L531)
- constructor: [`public SectionBuilder(SettingsMenuControl parent, StackPanel panel)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L542)
- method: [`public SectionBuilder AddTitle(string title, bool canMinimize, Action<ATitle>? configure = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L548)
- method: [`public SectionBuilder AddToggle(string title, Action<AToggle>? configure = null, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L556)
- method: [`public SectionBuilder AddKeyChanger(string title, Action<AKeyChanger>? configure = null, string? defaultKey = null, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L564)
- method: [`public SectionBuilder AddSlider(string title, string label, double frequency, double buttonSteps, double min, double max, Action<ASlider>? configure = null, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L573)
- method: [`public SectionBuilder AddDropdown(string title, Action<ADropdown>? configure = null, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L582)
- method: [`public SectionBuilder AddButton(string title, Action<APButton>? configure = null, string? tooltip = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L590)
- method: [`public SectionBuilder AddSeparator()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/UISections/SettingsMenuControl.xaml.cs#L599)

### Overlay and utility windows

#### [`Aimmy2/Visuality/ColorPicker.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L1)

Color picker window/controller.

- constructor: [`public ColorPicker(Color initialColor, string title = "Theme Color")`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L19)
- method: [`private void OnThemeChanged(object sender, Color newColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L56)
- method: [`private void UpdateThemeColors()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L61)
- method: [`private void ColorWheelControl_MouseLeftButtonUp(object sender, MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L66)
- method: [`private T GetPrivateField<T>(string fieldName)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L92)
- method: [`private Color HsvToRgb(double hue, double saturation, double value)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L99)
- method: [`private void Exit_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L123)
- method: [`private void Header_MouseDown(object sender, MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L128)
- method: [`protected override void OnClosed(EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L136)
- method: [`private void MainBorder_MouseMove(object sender, MouseEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ColorPicker.xaml.cs#L143)

#### [`Aimmy2/Visuality/ConfigSaver.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L1)

Save-config UI and combined slider/dropdown serialization.

- method: [`public void SetColorAnimation(Color fromColor, Color toColor, TimeSpan duration)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L29)
- constructor: [`public ConfigSaver()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L37)
- method: [`private void OnThemeChanged(object sender, Color newColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L52)
- method: [`private void UpdateThemeColors()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L60)
- method: [`private void WriteJSON()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L71)
- method: [`private void DownloadableModelChecker_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L83)
- method: [`private void SaveButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L99)
- method: [`protected override void OnClosed(EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L109)
- method: [`private void Exit_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L119)
- method: [`private void Border_MouseLeftButtonDown(object sender, MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L124)
- method: [`private void Main_Background_Gradient(object sender, MouseEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/ConfigSaver.xaml.cs#L131)

#### [`Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L1)

Detected-target overlay window and visual updates.

- method: [`[DllImport("user32.dll", SetLastError = true)] private static extern bool SetWindowPos(IntPtr hWnd, IntPtr hWndInsertAfter, int X, int Y, int cx, int cy, uint uFlags)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L15)
- constructor: [`public DetectedPlayerWindow()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L23)
- method: [`protected override void OnSourceInitialized(EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L43)
- method: [`private void OnDisplayChanged(object? sender, DisplayChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L58)
- method: [`public void ForceReposition()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L68)
- method: [`private void UpdateDPColor(Color NewColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L130)
- method: [`private void UpdateDPFontSize(int newint)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L137)
- method: [`private void ChangeCornerRadius(int newint)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L139)
- method: [`private void ChangeBorderThickness(double newdouble)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L141)
- method: [`private void ChangeOpacity(double newdouble)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L147)
- method: [`private void Window_Closing(object sender, System.ComponentModel.CancelEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L149)
- method: [`protected override void OnClosed(EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/DetectedPlayerWindow.xaml.cs#L156)

#### [`Aimmy2/Visuality/FOV.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L1)

FOV overlay window and shape updates.

- method: [`[DllImport("user32.dll", SetLastError = true)] private static extern bool SetWindowPos(IntPtr hWnd, IntPtr hWndInsertAfter, int X, int Y, int cx, int cy, uint uFlags)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L15)
- constructor: [`public FOV()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L24)
- method: [`protected override void OnSourceInitialized(EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L40)
- method: [`private void OnDisplayChanged(object? sender, DisplayChangedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L50)
- method: [`public void ForceReposition()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L60)
- method: [`internal void SetCenter(System.Drawing.Point center)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L76)
- method: [`private void UpdateCursorTracking()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L86)
- method: [`private void FollowCursor(object? sender, EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L97)
- method: [`private void UpdateFOVColor(Color newColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L103)
- method: [`public void UpdateFOVSize(double newdouble)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L111)
- method: [`protected override void OnClosed(EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/FOV.xaml.cs#L119)

#### [`Aimmy2/Visuality/NoticeBar.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L1)

Notice/status bar window and notification lifecycle.

- method: [`protected override void OnSourceInitialized(EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L23)
- constructor: [`public NoticeBar(string text, int waitingTime = 4000, NoticeType type = NoticeType.Info) : this(false)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L29)
- constructor: [`private NoticeBar(bool isContainer)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L34)
- method: [`private async void CreateStandaloneNotice(string text, int waitingTime, NoticeType type)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L59)
- method: [`private void OnThemeChanged(object? sender, Color newColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L67)
- method: [`private static void CleanupExpiredNotices(object? sender, EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L81)
- method: [`private async void AnimateRemoval(NoticeItem notice)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L93)
- method: [`public static void Show(string message, int duration = 4000, NoticeType type = NoticeType.Info)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L119)
- method: [`private void ProgressBar_Loaded(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L148)
- method: [`protected override void OnClosed(EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L159)
- constructor: [`public NoticeItem(string message, int duration, NoticeType type)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L205)
- method: [`public void UpdateThemeColors()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L235)
- method: [`public bool IsExpired(DateTime now)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L266)
- method: [`protected virtual void OnPropertyChanged([CallerMemberName] string? propertyName = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/NoticeBar.xaml.cs#L270)

#### [`Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L1)

Performance helper window, settings, and benchmark interaction.

- constructor: [`internal PerformanceHelperWindow(MainWindow mainWindow, AIManager aiManager, LaunchMode launchMode = LaunchMode.CompactPrompt)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L63)
- method: [`private void Window_Loaded(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L83)
- method: [`internal static LaunchBehavior ResolveLaunchBehavior(LaunchMode launchMode)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L106)
- method: [`private void PrepareCompactNotice(bool showPrompt)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L116)
- method: [`private async void AutoExpandAfterLoad()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L156)
- method: [`private void PrepareFullHelper()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L169)
- method: [`internal static CompactPromptAction ResolveCompactPromptAction(bool openRequested, bool skipRequested)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L193)
- method: [`private void MiniOpenButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L203)
- method: [`private void MiniSkipButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L214)
- method: [`private void MiniCloseButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L223)
- method: [`private void BeginExpandAnimation()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L228)
- method: [`internal static ExpansionAnimationPlan CreateExpansionAnimationPlan( double currentLeft, double currentTop, double currentWidth, double currentHeight, double compactWidth, double compactHeight, double expandedWidth, double expandedHeight, double? workAreaLeft = null, double? workAreaTop = null, double? workAreaWidth = null, double? workAreaHeight = null)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L273)
- method: [`private static DoubleAnimation CreateAnimation(double from, double to, TimeSpan duration, IEasingFunction ease)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L322)
- method: [`private static DoubleAnimation CreateOpacityAnimation( double from, double to, int durationMilliseconds, int beginMilliseconds)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L330)
- method: [`private void CompleteExpandAnimation()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L343)
- method: [`private void OnThemeChanged(object? sender, Color newColor)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L362)
- method: [`private void UpdateThemeColors()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L367)
- method: [`private void GoalButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L379)
- method: [`private void UpdateGoalButtons()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L392)
- method: [`private static void UpdateGoalButton(Button button, bool selected)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L406)
- method: [`private async void RunTestButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L414)
- method: [`private void UpdateProgress(PerformanceBenchmarkProgress progress)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L468)
- method: [`private void ShowResults(PerformanceBenchmarkReport report)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L485)
- method: [`private void UpdateCompletedRunButtons(PerformanceBenchmarkReport report)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L516)
- method: [`private void AddResultRow(PerformanceBenchmarkSizeResult result, bool selected)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L525)
- method: [`private void SelectResult(PerformanceBenchmarkSizeResult result)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L558)
- method: [`private void RefreshResultRows()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L574)
- method: [`private void UpdateSelectedResultSummary()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L591)
- method: [`private void AddPairCell(Grid grid, PerformanceBenchmarkSizeResult result, int column)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L634)
- method: [`private int GetSuggestedCap(PerformanceBenchmarkSizeResult result)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L669)
- method: [`private void AddBadgeCell(Grid grid, PerformanceBenchmarkSizeResult result, bool selected, int column)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L678)
- method: [`private IEnumerable<ResultBadge> GetResultBadges(PerformanceBenchmarkSizeResult result, bool selected)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L696)
- method: [`private static ResultBadge CreateModeBadge(PerformanceRecommendationMode mode)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L727)
- method: [`private static Border CreateBadge(ResultBadge badge)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L739)
- method: [`private static void AddCell(Grid grid, string text, int column, bool strong)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L761)
- method: [`private static string GetSelectionTitle(PerformanceBenchmarkSizeResult result, PerformanceBenchmarkReport report)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L778)
- method: [`private static PerformanceRecommendation? GetMatchingRecommendation( PerformanceBenchmarkSizeResult result, PerformanceBenchmarkReport report)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L790)
- method: [`private static bool AllRecommendationModesUseSameResult(PerformanceBenchmarkReport report)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L815)
- method: [`private static bool SameRecommendationPair( PerformanceRecommendation left, PerformanceRecommendation right)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L821)
- method: [`private static bool MatchesRecommendation( PerformanceBenchmarkSizeResult result, PerformanceRecommendation recommendation)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L829)
- method: [`private static PerformanceGoal GetGoalForMode(PerformanceRecommendationMode mode)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L837)
- method: [`private static string FormatPercent(double value)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L847)
- method: [`private async void ApplyButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L858)
- method: [`private static PerformanceRecommendation CreateSelectionRecommendation( PerformanceBenchmarkSizeResult result, PerformanceBenchmarkReport report)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L878)
- method: [`private static PerformanceRecommendationMode GetSelectedMode(PerformanceGoal goal)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L909)
- method: [`private void NoThanksButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L919)
- method: [`private void CloseButton_Click(object sender, RoutedEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L929)
- method: [`private void Header_MouseLeftButtonDown(object sender, MouseButtonEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L934)
- method: [`private static bool IsInsideButton(DependencyObject source)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L944)
- method: [`protected override void OnClosed(EventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L958)
- method: [`protected override void OnClosing(CancelEventArgs e)`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L969)
- method: [`private void RequestBenchmarkCancelAndClose()`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Visuality/PerformanceHelperWindow.xaml.cs#L981)

## Boundary-only source files

These files are included in the source inventory, but their call-level APIs and behavior are intentionally not enumerated.

- [`Aimmy2/Class/ClickThroughOverlay.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/ClickThroughOverlay.cs#L1) — window-style/control boundary; no per-call walkthrough.
- [`Aimmy2/InputLogic/InputBindingManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/InputLogic/InputBindingManager.cs#L1) — input/control boundary; no per-call walkthrough.
- [`Aimmy2/InputLogic/MouseManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/InputLogic/MouseManager.cs#L1) — input/control boundary; no per-call walkthrough.
- [`Aimmy2/InputLogic/MovementPaths.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/InputLogic/MovementPaths.cs#L1) — input/control boundary; no per-call walkthrough.
- [`Aimmy2/InputLogic/PointerMotion.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/InputLogic/PointerMotion.cs#L1) — input/control boundary; no per-call walkthrough.
- [`Aimmy2/InputLogic/TriggerButton.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/InputLogic/TriggerButton.cs#L1) — input/control boundary; no per-call walkthrough.
- [`Aimmy2/MouseMovementLibraries/GHubSupport/LGDownloader.xaml.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MouseMovementLibraries/GHubSupport/LGDownloader.xaml.cs#L1) — movement-driver boundary; no per-call walkthrough.
- [`Aimmy2/MouseMovementLibraries/GHubSupport/LGHubMain.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MouseMovementLibraries/GHubSupport/LGHubMain.cs#L1) — movement-driver boundary; no per-call walkthrough.
- [`Aimmy2/MouseMovementLibraries/GHubSupport/LGMouse.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MouseMovementLibraries/GHubSupport/LGMouse.cs#L1) — movement-driver boundary; no per-call walkthrough.
- [`Aimmy2/MouseMovementLibraries/GHubSupport/dist/Properties.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MouseMovementLibraries/GHubSupport/dist/Properties.cs#L1) — movement-driver boundary; no per-call walkthrough.
- [`Aimmy2/MouseMovementLibraries/GHubSupport/dist/Struct.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MouseMovementLibraries/GHubSupport/dist/Struct.cs#L1) — movement-driver boundary; no per-call walkthrough.
- [`Aimmy2/MouseMovementLibraries/GHubSupport/dist/WinAPI.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MouseMovementLibraries/GHubSupport/dist/WinAPI.cs#L1) — movement-driver boundary; no per-call walkthrough.
- [`Aimmy2/MouseMovementLibraries/RazerSupport/RZMouse.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MouseMovementLibraries/RazerSupport/RZMouse.cs#L1) — movement-driver boundary; no per-call walkthrough.
- [`Aimmy2/MouseMovementLibraries/SendInputSupport/SendInputMouse.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MouseMovementLibraries/SendInputSupport/SendInputMouse.cs#L1) — movement-driver boundary; no per-call walkthrough.
- [`Aimmy2/MouseMovementLibraries/ddxoftSupport/ddxoftMain.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MouseMovementLibraries/ddxoftSupport/ddxoftMain.cs#L1) — movement-driver boundary; no per-call walkthrough.
- [`Aimmy2/MouseMovementLibraries/ddxoftSupport/ddxoftMouse.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/MouseMovementLibraries/ddxoftSupport/ddxoftMouse.cs#L1) — movement-driver boundary; no per-call walkthrough.
- [`Aimmy2/Other/StreamGuardManager.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Other/StreamGuardManager.cs#L1) — stream-visibility boundary; no per-call walkthrough.
- [`Aimmy2/WinformsReplacement/GetScalingFactor.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/WinformsReplacement/GetScalingFactor.cs#L1) — low-level Windows API boundary; no per-call walkthrough.
- [`Aimmy2/WinformsReplacement/NativeMethods.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/WinformsReplacement/NativeMethods.cs#L1) — low-level Windows API boundary; no per-call walkthrough.
- [`Aimmy2/WinformsReplacement/WinAPICaller.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/WinformsReplacement/WinAPICaller.cs#L1) — low-level Windows API boundary; no per-call walkthrough.

## Data-only C# sources

- [`Aimmy2/AILogic/Prediction.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AILogic/Prediction.cs#L1) — Prediction data record (no method declarations).
- [`Aimmy2/AssemblyInfo.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/AssemblyInfo.cs#L1) — Assembly metadata (no method declarations).
- [`Aimmy2/Class/Dictionary.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/Dictionary.cs#L1) — Central state dictionaries and initial defaults (no method declarations).
- [`Aimmy2/Class/UI.cs`](https://github.com/Babyhamsta/Aimmy/blob/e79b0d0846e6a8f0346871a4e629574997ca7f86/Aimmy2/Class/UI.cs#L1) — Shared UI state/delegates (no method declarations).

## Verification limits

This is a source-only documentation audit. No Windows app build, runtime test, or UI session was performed in this workspace. The index is based on the pinned manifest and parser output; it does not establish that every code path is reachable or correct.
