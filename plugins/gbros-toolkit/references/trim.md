# Keep trim and cuts attached to a moving wall

Start with [a wall and a working opening](architectural-openings.md). For an opening that stays centered on each straight edge of a closed footprint, let two [scatter](../skills/gbros-scatter/SKILL.md) branches read the same authored spline. One produces cutters and one produces frames. Keep both generated containers separate from the controls.

To include a [roof](roof.md), keep its generator under the wall root and feed it the same footprint. Use a separate target for derived roof splines. After a footprint edit, check opening placement and overhang in the same execution. Recheck both the opening lift and eave elevation after any height change.

To reserve one segment for a doorway and center the remaining frames as the wall grows taller, use [doors and shared height](doors.md).

## Align the two outputs

1. Make a cutter prefab with an identity root and a centered closed box child. Hide its renderer and keep the MeshFilter. Make a second prefab with the same pivot, four visible pieces for a sill, two jambs and a lintel, and an empty center. Give the frame a small overlap with the cut edge and enough depth to project beyond both wall faces. Keep frame geometry out of the boolean source collection.
2. On each ScatterComponent use one fixed-scale prefab rule, no random offsets and a dedicated output container. Wrap an AlongSplinePointsProvider in a TransformPointsProvider. Bind both inner providers to the wall spline through SplineContainerGeometryProvider. Use EvenlyBetweenKnots, one point per segment and AlignToSpline. For prefabs whose local X spans the opening and local Z passes through the wall, use a 90° Y rotation offset on the inner provider. Check the facing on every edge.
3. Set both outer providers' Offset to the same vertical lift from the path to the window center. Measure that distance on the generated wall. Recheck it when changing wall height. Bind MeshBooleanComponent.Sources only to the cutter output via MeshFiltersCollectionProvider and MeshFiltersProvider in Child mode.
4. Adding a knot changes the number of openings. Check the shortest segment has space for the entire trim and corner clearance. For a free-standing control that does not follow a segment, use the [authored cutter approach](architectural-openings.md).

## Execute in dependency order

In the installed wall example the boolean runs in Edit and scatter in Decorate. ExecutionOrder only sorts within a layer. To refresh the cuts in a single manual action, use the following [execution arrangement](scene-composition.md).

- Create a top-level EmptyExecutableComponent set to Self. Put the two scatters under one child EmptyExecutableComponent and the wall with its boolean under a second. Set the two child roots to SelfAndChildren.
- On the top root's AfterExecuted event, add two persistent calls in order. Call Execute on the placement root, then Execute on the wall root. Choose Editor And Runtime for both so they run during authoring. Disable any replaced sample scatter branch. Keep these stages out of duplicate traversal.
- Move the two endpoints of a supporting wall, execute the top root once and inspect all openings. Move just one corner and check rotation, jamb contact and a clear center from an oblique view. Test short wall-normal segments through the result, along with a solid control beside each frame. Repeat after saving and reopening. Report whether the root requires explicit execution.

## Slide one glazed window along its wall

Start with the [entrance and shared height](doors.md) setup. Keep the segment order fixed. A separate control can move a window without moving the footprint.

1. Reserve the second edge. In both new branches feed the midpoint stream through Skip 1, then Take 1, then the existing TransformPointsProvider with the floor lift. Change the general window branches to Skip 2. Keep the entrance on the first edge. Include the new cutter in the same boolean source.
2. Add a second positive X ruler like the height ruler. Call its length S. For each of the frame and cutter rules give MinimumOffset and MaximumOffset identical local values. Set `MultiplyVector3ValueProvider<Transform>.Input` to **one** so X survives multiplication. Set X to S minus 1 with a SumFloatValueProvider, Y to half the height and Z to zero. Check which way the rotated prefab's right axis points. It can oppose the direction of the knots.
3. Put the pane inside the visible frame prefab. Keep glass and bars outside the cutter collection. Check the wall mesh alone for a clear opening and the pane mesh separately for coverage.
4. Try S of 0.55 and 1.45 for offsets of −0.45 and +0.45 on a long edge. Limit travel to leave room for jambs and adjacent openings. Execute the root after each change. Check solid wall in the vacated strip, matching cutter and frame rotation, and an unchanged roof. Move one corner and recheck alignment, then reopen and repeat the edit. Reassign edges if the knot order changes.

## Space several windows around a moving entrance

When the entrance slides along a straight facade, the available lengths on either side change independently. For a fixed number of windows and project-owned Editor code, use [one rebuild action](verification.md#give-the-designer-one-rebuild-action) with separate references to each frame and its cutter.

1. Reserve the full portico width and subtract the corner trim at both ends. Measure the widest window assembly including open shutters. Validate **both** remaining runs before changing anything. For N windows on a run of length L, require L/N to fit that full width plus the desired clearance. If a side is too short, keep the previous layout and report which side needs space.
2. Starting at the reserved entrance edge, place centers at half a spacing, one and a half spacings and so on toward the corner. Use the same positions and facing for paired cutters and frames. Keep the two plinth strips clear of the doorway. Move the steps and approach with the entrance. Leave independent walls alone.
3. For example, on a 12-unit front reserve 0.16 at each corner and 1.2 on each side of the door center. Moving the entrance 1.1 right leaves 3.54 on the right. Two windows get 1.77 each. Shutters spanning 1.678 fit with 0.046 at the corner. Ignoring the corner strip puts a shutter inside the trim even with a clear opening.
4. Execute the wall and Boolean. Check the holes on the result mesh with the panes excluded. View from the street for overlapping shutters and from above for the route, steps and roof. Move, Undo, Redo and reopen. Check the untouched bays as well.

## Decide whether to combine repeated trim

Keep parts when designers edit individual shutters or panes. For many identical rigid bays with opaque materials, a shared mesh can simplify the hierarchy. Keep a separate editable source prefab. Exclude cutters, custom variants, animated parts and objects with independent behavior.

For simple single-material pieces in project Editor code, group by shared material. For each group use Unity's `Mesh.CombineMeshes` with `mergeSubMeshes` and `useMatrices` enabled. Set each input matrix to `bay.worldToLocalMatrix * part.localToWorldMatrix`. Combine those group meshes with both options disabled to preserve one submesh per material. Assign matching shared materials in the same order. Save one mesh asset, share it across the existing bay roots and release temporary meshes. Rebuild the asset when the source changes.

Compare the material on each face, openings, silhouettes and [repeated edits](verification.md#give-the-designer-one-rebuild-action) from the same camera. Measure rebuild time, memory and Play Mode draw calls separately. Alternate the two versions several times with a trim-hidden baseline. In a 16-window example, combining 288 renderers into 16 kept the vertex count unchanged and increased draw calls on later passes. The first comparison favored the opposite choice.
