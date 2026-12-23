# Read Core Executable Diagnostics

Save the failing state first. Run these checks in a working copy. For a read-only review, use existing reports and state what remains unobserved.

## Check the execution tree

1. In a working copy open **Window → Analysis → Executable Diagnostics**. Set the target field to the owning ExecutableComponent. Check the component reference, especially when several share an object. Changing the field can leave a zero-warning report from the previous target on screen. Start with **Providers → Aggregated** and **Run Diagnostics**. Select the root row and compare **Path** with the intended parent and object. Two branches can use the same object name. Check the changed output and an untouched neighbor before trusting the result.
2. Follow the execution tree from the owner to the expected child. If it is absent, check scope, order and event wiring. To isolate one step, prepare its upstream inputs first, then set the exact child component in the target field. Verify the report names that target.
3. Check execution scope with one edit. A clean report can cover just the last stage. For example, after moving a [gate](settlement.md#connect-a-moving-doorway-and-gate), running the paving alone can redraw the old path. Running the path and paving together can still leave the fence opening behind. Select the owner that also rebuilds the opening. Compare the route and fence positions against a full rebuild and verify a neighboring path stays fixed. Equal knot counts can hide a moved opening.

### Find what moved a group of props

Count the actual generators under each root, including nested prefabs. A tree can own a mesh and contain a separately generated island. Match the full report paths to the scene hierarchy. Run an unchanged control before attributing a neighbor’s movement to your edit. A full diagnostics run can advance a [random stream](values-and-randomness.md#choose-what-should-vary) and change vertex positions without changing their count. Once inputs are ready, target just the suspect component.

Compare the owner transform, a fixed child marker and mesh-local vertices before and after the edit. Two different controls can produce the same world-space image.

- If the child moved with the owner and local vertices stayed fixed, check placement on the object or its parents.
- If the child stayed put and local vertices shifted together, inspect the mesh source. For a `BundleMeshProvider`, check `Placement.CenterOffset`. To test a world displacement on a rotated, scaled mesh owner, use `InverseTransformVector` to convert the displacement to local space and add it to the existing offset in a copy.

After executing the bundle, compare `LastRequestedCount` and `LastAcceptedCount` before interpreting `LastPlacementRejections`. Rejected candidate positions can be retried. One five-element example rejected 61 positions and still placed all five.

## Inspect a provider call

Switch to **Per Call** for individual provider evaluations. Select the affected component row. Expand **Timing Breakdown** to the relevant provider call and inspect its row tooltip for **Resolved** and **Unavailable**. Match the provider path to the failing output. With **Off**, provider resolution is unobserved.

A missing spline can leave the last good mesh visible with zero warnings. Check the fill’s own provider row even if a collider in the same report resolves successfully. If the required provider was unavailable, check its target and search mode. If it resolved, check which boundary actually controls the result.

For example, on a polygon fill inspect `MeshComponent.Source` and follow `PolygonMeshProvider.Source`. A `SplinesPolygonProvider` may be nested inside a composite. If the geometry provider uses a `SplineContainerProvider`, inspect its resolved target in that instance. After correcting a crossed reference, repeat both edits. The intended control should affect the fill and the unrelated control should leave it unchanged.

## Track repeated work

For repeated work, log each suspect callback invocation separately from the global batch count. A single root call can finish several batches. Compare equal quiet windows before and after detaching just that callback in a test copy. Verify a real edit still regenerates through the intended action. Restore temporary instrumentation and unsubscribe observers when finished.

For cost symptoms, count batches per edit and during a stated idle interval. On versions exposing `ExecutableComponent.ExecutionBatchFinished`, scope the observation to a quiet test scene and unsubscribe after testing. The event is global and can fire during error cleanup. Check logs and output too. Report a median of warmed trials, geometry counts and timing boundaries. Separate direct `Execute()` duration from edit-to-settled latency. For costly curves, [compare sampling and visible quality](verification.md#compare-sampling-cost-and-visible-quality). Toolkit execution batches count regeneration work. Unity draw calls describe rendering.

## Interpret Leak Check

For suspected object growth, warm the workflow and use **Leak Check** with a small run count on a repeatable target. It executes the target repeatedly. Compare a second equal run and inspect which objects persist before attributing a warning to the generator. Editor diagnostics add overhead. Measure player cost separately.

Read the **Mesh** column on the **Leak** rows as net object count and byte changes per run. A repeated +1 deserves investigation. Count the live meshes attached to the intended outputs and check whether older meshes still have owners. A zero delta can mean reuse, replacement or a temporary allocation released before the snapshot. Compare mesh references and vertices separately. Counts include nonpersistent objects outside the selected hierarchy. Use a quiet scene and compare with an unrelated control.

## Check native allocation warnings

Read through Editor shutdown. Unity can report remaining allocations on the JobTempAlloc after a successful scene check and still exit with code zero. Record shutdown messages separately from warnings during regeneration. Count warning lines separately from individual allocations.

A stable Mesh count can coexist with expired temporary job allocations. For a Unity `JobTempAlloc` warning, isolate one generator in a working copy. Compare an empty scene with one generation followed by idle frames. When launching a separate Editor for diagnostics, add `-diag-job-temp-memory-leak-validation` and inspect the Editor log for `state=EXPIRED` and the allocation stacks. Record the component, installed versions, execution count and first Toolkit frames. An expired allocation identifies a lifetime problem. Establish whether memory keeps growing separately. Avoid releasing generated data that other components may still use.

Match the original rendering conditions. In a straight-skeleton roof test, 100 idle frames in a batch Editor produced no warning until the test included a camera rendering to a texture. Compare the same camera with generation disabled. Test a single mesh build at startup and another run with it delayed. Check the stack even if Unity exits successfully and the mesh remains visible. Keep the affected installation and a small reproduction for the product owner.
