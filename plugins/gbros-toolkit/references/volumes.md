# Blend editable volumes and verify collision

Use [discovery](discovery.md) to confirm Meshes. Start with `Meshes/Documentation/manual/metaballs.md` and `Meshes/Samples/02_MetaballMesh/Guides/metaball-mesh.md`. Choose a metaball field when moving one volume should reshape a shared skin. For independently replaceable rocks, see [procedural meshes](procedural-mesh.md).

## Establish the shape first

1. Place a `MetaballMeshComponent` on a new output object. Under it, add two children with `MetaballPrimitiveSourceComponent`. The default hierarchy collector finds both. Keep unrelated sources outside this hierarchy.
2. Start with the default smooth union and two radius-one spheres at local X −0.7 and +0.7. Assign a compatible material for inspection. Start in SingleMesh. Execute the generator and look for a connected waist. Raise one child by 0.55. The upper silhouette should rise on that side. Keep the other source fixed.
3. Compare two values of `meshing.cellSize` at the intended viewing distance. Try 0.16 and 0.08 at this scale. The smaller cell reduces visible facets but can multiply triangle count and editing time. Measure an actual source move separately from an unchanged repeat.

For a persistent bank color, set the generator’s [surface layer](surface-layers.md#change-the-surface-itself). In a new setup with one default layer, store `SurfaceLayerDefinition.CreateDefault()` in a local variable, change its `tint` and assign the definition through `surfaceLayers.layers[0].definition` using a flat value provider. Preserve existing project layers. Direct material assignments to generated chunk renderers disappeared during a Play Mode rebuild. Compare the view after changing one source, reopening and entering Play Mode. Also check [contact with any crossing](scene-composition.md#join-a-ribbon-deck-to-changing-banks).

## Sculpt at runtime

For brush cuts, continuous grooves, undo and save recovery, see [runtime sculpting](sculpting.md).

## Keep a branch attached to a moving trunk

For a continuous bark surface, place trunk and branch spline sources under one metaball owner with SplineAdapters installed. Give each its own open `SplineContainer` and `MetaballSplineSourceComponent` with a smooth union. Start each branch inside the trunk at a chosen trunk knot. Let designers move the tips independently.

Coincident knots on separate containers can drift apart. Store which trunk knot drives each branch root. When moving the junction, read the edited knot in world space with the trunk’s `TransformPoint`, then use each branch’s `InverseTransformPoint` to write its first knot. Preserve the rest of each knot and assign it back to the spline. Update every branch sharing the junction before executing the owner. Recheck the mapping after inserting or deleting knots.

Verify two things after an edit and after reopening. The source endpoints should still coincide, and the generated bark should run continuously from the intended tip to the trunk. Blending can hide a misplaced root. Inspect thin ends from another angle and compare a smaller cell size if they break into flecks. Finer sampling may still leave fragments. Check the resulting vertex cost before keeping it.

For a root that must meet a different object, [anchor it to the moving pier](scene-composition.md#attach-a-root-to-a-movable-stone-pier).

## Cut a rounded doorway through a solid wall

For a metaball wall, evaluate the solid first. Follow it with two `MetaballPrimitiveSourceComponent` cutters using `MetaballOperation.Difference`. Put a RoundedBox below a Cylinder whose axis passes through the wall. Align the cylinder center with the box top and extend both cutters beyond both faces. For a wall facing local Z, rotate the cylinder 90° around local X.

Expose width, bottom and apex in one local space. With unscaled sources and a semicircular crown, set the radius to half the width. Subtract the radius from the apex to get the box top. Set box height to top minus bottom and center Y to their average. Reject a nonpositive height. With `MetaballDynamicShapeProvider`, update the box’s `Size`, cylinder’s `Radius` and both transforms together.

Widening just the box leaves a narrow crown. Increasing the radius at a fixed center eats into the stone above. For example, widening by 0.5 while preserving both endpoints lowers the cylinder by 0.25, shortens the box by 0.25 and lowers its center by 0.125.

Rebuild and measure the actual opening and remaining stone on the current collider. Field sampling can shift the edge. Walk the intended controller both ways down the center and each side at the finished floor height. Check side contacts even when the walker reaches the exit. A higher floor can make the curved shoulders catch.

## Shape a stone arch above a walk

With SplineAdapters installed, use a separate `MetaballMeshComponent` for the arch so it can have collision without becoming ground for the planting or approach. Under it put a `MetaballSplineSourceComponent` with `spline.Source` reading an open SplineContainer through `SplineContainerGeometryProvider`. Keep the two feet unconnected across the bottom.

1. For a 1.6-wide stair, try feet 1.41 units either side of the centerline. Run the spline up one leg, over a rounded crown about 3.1 above the landing, then down the other leg. Start with seven AutoSmooth knots, a radius of 0.39, spline precision 0.16 and meshing cell size 0.085. Inspect the inner opening because blending can narrow it.
2. To follow a moving bank, use project-owned placement logic. Rebuild the bank first, then cast down against its current colliders at each foot independently. Reject missing ground. In this example the spline endpoints extend 0.23 into the rock. Keep the crown relative to the landing. Rebuild the arch after writing the guide and inspect the actual mesh for gaps.
3. Use SingleMesh and RenderMesh collision for this small arch. Raycast upward into the crown and test a character through the center and both sides of the stairs. Check again in Play Mode. If the guide is saved and fixed at runtime, test `ExecuteOnStart` on the arch. Runtime bank edits would also need the placement logic.

For a designer-adjustable crown, expose a proposed vertical offset from the landing and store the last accepted offset separately. Keep the two foot positions fixed during a height-only edit. Raising one AutoSmooth knot also reshapes the shoulders. Measure headroom on the rebuilt collider and sweep the intended travel lanes with a character-sized capsule.

Before trying the edit, [snapshot the full guide](verification.md#preserve-an-editable-curve). If clearance fails, restore the guide, rebuild the arch, synchronize physics and check the previous clearance again. Show the rejected value as pending. Use only the accepted offset when regenerating the entire crossing. Save and reopen with a rejected proposal still present to catch accidental reapplication.

## When bank plants vanish on Play

Inspect the **active MeshCollider objects** at runtime. In a chunked test the bank roots kept the ground layer while newly created chunk objects used Default. The bank was visible and a masked raycast returned no planting points. Widening the mask can also pick up the bridge or nearby props.

1. In a copy, compare the owner layer, each collider’s layer and the raycast mask before and after entering Play Mode. Record the point count and `BladeCount` separately.
2. For immediate rebuilds, execute each bank and check `IsOutputReady`, no pending chunks and matching `OutputRevision` and `ColliderRevision`. Confirm actual ground hits. A budgeted build needs a completion check before proceeding.
3. If the project has a dedicated ground layer and these generated objects belong exclusively to that ground, put the active chunk collider objects on that layer after generation. Layer assignment affects rendering and collision too. Preserve unrelated objects and confirm the camera and collision settings include the layer.
4. Call `Physics.SyncTransforms()`, then execute the [projected foliage](surface-contact.md#grow-moving-cover-on-uneven-banks). Restoring the point stream alone can leave zero blades.
5. For a scripted handoff, put this sequence under one project-owned startup method. Disable competing `ExecuteOnStart` calls on those banks and the dependent foliage. Run the same sequence after edits that replace chunks. Check a fresh scene open, Play Mode and a repeat refresh. Keep independent generators on their own schedules.

## Check planting after runtime edits

After restoring collider layers and synchronizing physics, execute each dependent Scatter group as well as foliage. Check the changed state before restoring it. In a Windows player, lowering a shelf changed the grass while eight flower roots lost contact. The original flower count looked correct again after restoring the shelf.

For a dedicated container of replaceable instances, compare its children immediately after execution and again on the next frame. One synchronous refresh showed 331 children on return, then the expected 166 as the old 165 disappeared. A same-frame count can include both sets. Avoid a second cleanup based on that count. For deferred work, wait for generation to finish first.

Repeat the intended site rays against the active ground colliders with the same mask, slope filter and miss policy. Compare accepted hits to settled roots, allowing for intentional offsets and a small tolerance at scene scale. Check for missing sites, duplicates and unsupported instances. Verify both the moved and restored states. Time actual source edits separately from calls with unchanged inputs.

## Choose how to rebuild

SingleMesh is a useful starting point for small volumes and broad edits. For localized edits in a larger field, try Chunked on a separate copy. Use Immediate rebuilds for a synchronous comparison. Inspect generated child meshes across boundaries. Check `LastRebuiltChunkCount`, `LastReusedChunkCount` and `LastFailedChunkCount` after a change. A fast repeat that reuses every chunk tells you little about moving a source.

### Refresh only the planting that changed

Matching mesh and collider revisions describe the last published output. With preview off, moving a source can leave both revisions unchanged and the bank still reporting ready.

For a tree-site edit, reuse the ground only after a successful full build in this session. Check the source transforms and settings, carving splines, bank settings, output revision, collider bindings and layers against that build. If any dependency changed or cannot be checked, rebuild in dependency order. A river edit can change the bank, water and multiple planting masks together.

When only tree sites moved, synchronize physics, execute the [grove owner](forest-path.md#keep-hand-placed-trees-through-terrain-edits) and check tree support and clearance. Keep unrelated grass checks out of the timed command. During validation compare tree positions, variants, rotation and scale against a full rebuild for the same edit and restore. Verify unchanged neighboring outputs separately.

### If a large field fails or edits are slow

Check `LastError`, `BuildPhase`, `IsOutputReady` and the Console together. A layout can exceed `maximumChunkCount` before any individual chunk fails. In a long field with cell size 0.12, changing `chunkSizeInCells` from 12 to 16 on all axes brought the layout under the cap without coarsening the cells. Larger chunks can make each publication more expensive.

If the edit range is known, compare Automatic bounds with Manual bounds that contain the full shape and its planned movement. Set `boundsCenter` and `boundsSize` in the owner's frame. Check for clipping at the extremes. Compare a local edit with a fresh build at the same settings. Count changed visible meshes separately from rebuilt chunks, since a chunk may contain no visible surface.

### Spread work across updates

With `FrameBudgeted`, execution can return while the surface is changing. For an existing custom scheduler with `automaticChunkUpdates` off, call `ProcessChunkRebuild()` once per update while `IsChunkRebuildPending` is true. Let the Editor or player advance between calls. Check completion and errors before using the result. For RenderMesh collision, compare `ColliderRevision` with `OutputRevision` and test actual hits.

Measure the longest update as well as total latency. A one-millisecond budget can still produce a longer update. Test `maximumChunksPerBatch` with the intended chunk size. Compare a source move, an unchanged execution and the first rebuild after reopening.

### Preview a bank at lower resolution

Give the preview a separate owner with its own bend spline and matching sources. Keep each owner's cell size fixed. Activate just one bank at a time so preview collision cannot intercept final rays. Copy the curve geometry into the preview, edit there, then transfer the accepted curve back and execute the final owner. Sync physics, check distributed hits and recompute [shore details and plant sites](riverbanks.md#move-one-bank-of-a-level-river) on the final ground.

On one level reach, a 0.28 preview took about 0.4 seconds to generate against roughly 2 seconds at 0.14. Shore samples moved up to 0.013 units and the preview admitted extra plants. Check the final result before saving. Measure the tradeoff on your scene.

## Check the surface the player touches

If collision is required, set `colliderMode` to RenderMesh for this comparison. After execution, inspect the enabled MeshColliders and their shared meshes. In Chunked mode, check across the generated children. Synchronize transforms before physics queries. Cast short rays from outside the surface toward each lobe, the join and both sides of chunk boundaries. Confirm the hit object and height. For the raised pair, downward hits near the centers should be close to Y 1 and 1.55 at identity.

Test a **round trip** on the installed distribution. Some builds of Meshes 0.2.0 report ready output and matching revisions while visible chunks have a MeshCollider with a null `sharedMesh`. Inspect the bindings and raycast the restored surface. Repeating unchanged can preserve the fault.

Shrink and restore the terrain footprint even at fixed resolution. For a dedicated **RenderMesh** bank, start from active, enabled renderers with nonempty MeshFilters. Require at least one such chunk. On each, check for an enabled, non-trigger MeshCollider on the projection layer sharing the filter's mesh. Counting colliders alone misses absent bindings. Separate collision meshes need their own checks. After physics sync, sample across the planting area, including ground far from the water.

- Shrink a shape and expand it again. With Chunked mode and 0.08 cell size held fixed, changing one sphere radius from 1 to 0.25 and back left 24 of 32 visible chunks without bound collider meshes in one distribution. This occurred in Edit Mode, Play Mode and Windows players on D3D11 and D3D12. Another distribution with the same Meshes version passed. Check before resuming movement or projecting plants onto the restored surface.
- Try fine → coarse → fine on a disposable owner. A one-way change can pass. Returning to Chunked at a different cell size after a SingleMesh build can also lose collision. Keep the failing setup for diagnosis.

When testing a player, record the initial hits, restore the original shape and sample the same positions **before any repair**. Inspect missed rays and hit heights even if the player exits successfully. Keep live actors off unverified ground.

On an isolated Edit Mode copy using Immediate rebuilds, try a collider refresh. This temporarily removes collision.

1. Keep the final chunk settings and sources fixed. Set `colliderMode` to Disabled and **execute**. Confirm that the test surface no longer receives hits.
2. Set it back to RenderMesh and **execute again**. Simply toggling both values before one execution can preserve the fault.
3. Compare the hit heights with a fresh generator using equivalent sources and the same final settings. Repeat after moving a source, restoring it and reopening the scene. If coverage still fails, test a separate SingleMesh build if its cost is acceptable.

This recovered both tested resolutions on two distributions reporting Meshes 0.2.0. Recheck the installed distribution before applying it elsewhere.
