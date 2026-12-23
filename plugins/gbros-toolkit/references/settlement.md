# Fit planted fences to neighboring plots

For level plots with fixed buildings, let [plot allocation](plots.md) own the parcel boundaries. Keep each [building footprint](doors.md) independent. A larger area weight can push the next fence through an existing house. Confirm the whole roof, planting width and entrance still fit after every allocation change.

When reusing a building, duplicate the whole execution root including its controls, cutters and output containers. Check references that cross the root, especially landing and ground objects. Move and turn the copy at unit scale. Rebuild just the copy after sliding a window, then just the original after moving a corner. Compare both roofs, openings, trim and colliders after each edit and again after reopening. Recheck each doorway from both sides.

Inspect the terrace in profile. A clear doorway and a solid threshold can both pass above empty space. Check ground beneath the outer corners of the lowest step and extend the foundation into the slope where needed.

Use Splines for the plot and gate shapes, Core scatter for posts and MeshAdapters for the rails. Check `MeshAdapters/Documentation/manual/path-structures.md` before using `SplineWallComponent`. If that adapter is absent, offer a row of individual posts and explain that the continuous rails need another solution.

## Rebuild in three stages

Use a [staged owner](scene-composition.md#when-one-branch-needs-another-branch-to-finish) with persistent calls to the following groups in order. A wall runs in Create, before the inset in BeforeDecorate. Putting everything into one flat batch can leave the fence behind by one edit.

1. **Plots and planting.** For two anchored lots, use Weighted Power Diagram with `useTargetPositions` enabled. Give each output container a distinct position inside the land. Leave partition padding at zero. For each plot, use a separate `SplineOffsetComponent` with its own writable target. Try a negative lateral offset of 0.65, Polygon end type, Miter corners and Linear tangents for a rectangle. This yields two inset rows along a shared edge. Use a single owner for a shared fence instead.
2. **Gate openings.** Center a closed rectangular cutter across the front inset. For each `SplineBooleanOperationsComponent`, start with the inset as Union and subtract the cutter as Difference. Enable `treatClosedAsOpen`, set `openSplineMode` to Outside and override tangents to Linear. Write to a separate container. Inspect every open run, because the spline start can split the result.
3. **Rails.** Feed all open runs to a `SplineWallComponent` per rail height. Set `alwaysClosed` false and use Butt ends to keep the passage open. For a path projected to Y zero, try Manual vertical anchor, top offset at floor elevation plus 1.03 and one extrusion segment 0.12 high. Check the bottom is 0.91 above the floor. If a renderer material assignment disappears on regeneration, set the tint in the wall's local surface layer definition and inspect the resulting material.

## Keep the path usable

For a 3.2-wide gate, parent two authored end posts to the cutter at local X ±1.6. In the first stage use [scatter](../skills/gbros-scatter/SKILL.md) along the inset with an inverted spherical selection centered on the cutter transform. For posts with shrubs of radius 0.45 and end posts 0.26 wide, try a 2.25 exclusion radius. Filter in the same plane as the cutter before lifting the points to floor level. This keeps planting clear when the gate slides along a straight frontage.

Change one weight and execute once. Compare both setback rows against the adjacent eaves. If a plot becomes too small, restore the previous weights or revise the authored layout. Move one gate and verify both rail ends touch the posts, no shrub crosses the approach and the door remains reachable. Authored paths need their own alignment check. Repeat, save, reopen and execute the building and boundary owners. Verify collision separately if the scene requires it.

## Connect a moving doorway and gate

For a level approach, drive the path from the same controls as the door and the opening. This example assumes a centered door on the first straight footprint segment, facing world +Z, with a parallel fence 4.35 units away. If the entrance moves independently, the wall midpoint will miss it.

1. In a fourth stage, give each approach its own open AutoSmooth `SplineFromPointsComponent` and writable output container. Feed it a `UnionPointsProvider` in walking order.
2. Start with three copies of the doorway point. In each, use `AlongSplinePointsProvider` on the footprint with EvenlyBetweenKnots and one point per segment. Take the first with `TakePointsProvider` and apply a `TransformPointsProvider` offset. Lift to paving level and offset along +Z by 0, 0.45 and 1.55 respectively. These points keep the landing square to the door.
3. On the gate control, author a separate three-knot guide at paving level through the opening, from 1.10 inside to the center to 0.65 outside. Append its points with `SplineKnotsPointsProvider`. Check all six generated knots in world space.
4. In a fifth stage, feed the generated container through `SplinePathsProvider` to a `RibbonMeshProvider` on a separate `MeshComponent`. Start with precision 5 and width 1.2. Both the path and mesh run in Create, so keep the two calls ordered.

**For a rotated house**, keep the elevation lift in `TransformPointsProvider.Offset` and remove its horizontal offset. That offset stays in world axes when the house turns. Instead set `AlongSplinePointsProvider.LateralOffset` to the landing distance on each copy before taking the first point. With a first segment running from local +X toward −X and the door facing local +Z, `Sides = Side.Right` placed the landing outside. Check a short offset in the scene before choosing the side. Verify the first point still matches the door and the next two run perpendicular to the wall after turning or resizing it. Keep the final approach relative to the gate.

Execute the buildings before the boundary stages after a house edit. For a gate slide, execute the boundary stages alone. Try both extremes and widen one house on one side. Check [ribbon width and direction](scene-composition.md#check-ribbon-width-and-direction) at both landings and inside the turn. If the strip folds, try moving the gate toward the line projected out of the doorway. Shortening the landing can sharpen the turn or send the walker through the open leaf. Check for reversed triangles and test clearance before accepting the change. Compare the neighboring path after reopening. Walk both ways with the intended controller and check the ground, open door and fence colliders separately. The visible paving can sit over a continuous walkable ground collider.

### Ease a turn between fixed endpoints

When both ends must stay put, preserve a straight first step and start turning at the third point. In the level example, moving the second point to 0.8 from the door and shifting the third point 16% toward the first gate guide point worked across several house rotations. Treat these values as starting guesses.

1. Compute the unshifted third point A at 1.55 along the current outward normal. Read the inside gate point B in world space.
2. Compute `Vector3 shift = 0.16f * (B - A);` and assign its X and Z to the third copy's `TransformPointsProvider.Offset`. Preserve the vertical lift. Recalculate from the original controls after each edit. A stored vector will go stale as the house or gate moves.
3. Check both edges and the walking line separately. In the tightest turns the paving passed while the controller hit the open door. If the design permits a larger opening angle, adjust the hinge and leaf on a project-owned prefab copy. Keep its collider and check the jamb, wall and passage again. An animated door also needs clearance throughout its swing.

## Share one divider between fields

For touching, level plots with linear outlines, rebuild the distribution first. Compare endpoints in world XZ. A shared segment appears twice with opposite directions when both loops have consistent winding and matching subdivisions. Emit it once and share the corner posts. Check the paired edges against the layout. Padding separates the two outlines. Keep intentional setbacks and use a separate common boundary in that case.

For a winding road, finish routing and planting before generating the dividers. Leave gaps across the actual verge and bridge widths. Include post thickness and rail overhang. Split the remaining spans into bays with a post at each end. Test a reroute and a site move separately, then restore both and check the openings after reopening.

One option for decorative timber is a custom Editor step combining post and rail boxes into separate meshes. Make that step part of the rebuild command. A route change alone can leave a saved fence across the new road. If distance checks are slow, reject distant road triangles by their horizontal bounds first and compare the resulting geometry against an unfiltered pass.

For an automatic Editor preview, listen to the plot and route change events that actually rebuild the inputs. Have both request one pending refresh. On the next Editor update, read the current geometry and rebuild the preview. Keep preview meshes separate from saved assets and remove temporary listeners on teardown. Before saving, run the full rebuild command from the current controls through routing, planting and finally the fence. Check the opening before accepting the result. A saved road can be current while its fence is stale.

For independent scene variants, write changed post and rail geometry to new mesh assets and bind those to the edited scene. Reuse unchanged assets. Saving a scene copy alone can leave both scenes pointing at the same meshes. Reopen without the preview listener and inspect both variants before regenerating.

If the fence rebuilds on every drag step, try restarting a short timer on each request. In one five-step Scene view drag, a 0.25-second quiet period reduced five fence builds to one. The fence can still cross the road during that wait. Mark the preview as pending and rebuild explicitly before saving. Measure the effect on the custom step separately from the Toolkit work upstream.

Test a drag, Undo and Redo through the Editor as well as a direct scripted edit. Check the opening after Redo even when Undo restored the original scene. Test Undo while a refresh is pending. A second upstream change can require another update. Once settled, compare the road and fence vertices against a full rebuild for the same controls. Check the visible gap too. This tests the final result only. Avoid relying on deferred updates for same-frame collision.
