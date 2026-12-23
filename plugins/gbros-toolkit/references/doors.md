# Add an entrance and coordinate building height

Start from [attached window trim](trim.md), a [boolean wall](architectural-openings.md) and a [roof](roof.md). This arrangement fits a level, closed, straight-edged footprint with a fixed starting knot. It builds an open doorway with a static door leaf. For physical access, follow the [static doorway collision checks](architectural-openings.md#make-a-static-doorway-passable). Animation and navigation require separate work.

Keep the footprint editable. To widen one side, move both knots of that wall while keeping the opposite side fixed. Rebuilding must preserve those knots. Leave the height ruler independent.

## Reserve one edge for the entrance

1. Use the same ordered midpoint distribution for all four scatter branches. Between the AlongSplinePointsProvider and TransformPointsProvider, insert a `TakePointsProvider` with Count 1 for the door cutter and door frame. Use `SkipPointsProvider` with Count 1 for the two window branches. The entrance follows the first segment. Recheck it if the spline start or direction changes.
2. Keep the two cutter outputs under one dedicated parent. Resolve all child MeshFilters there for the boolean difference. Keep the visible door and window frames in separate containers. Run all placement before building the wall, as in the trim guide.
3. Give both door prefabs a floor-level pivot. For a 1.6-wide, 2.45-high opening, a box 2.55 high centered 1.175 above the pivot reaches 0.10 below the floor. Extend it through both wall faces. Leave out the sill. Add jambs, a header and a static open leaf at one jamb. Confirm the bottom of the wall really opens, with solid wall above the header.

## Preserve the entrance when knot order changes

Take and Skip follow segment order. Splitting the first straight edge in half puts the door a quarter of the way along the original wall. Reversing the loop can move it to a different facade even when knot zero stays fixed. Record the intended threshold, facing and window positions before editing. For an accidental change, restore the original ordered knots and rebuild the owner.

If the wall needs extra collinear knots or a different winding while the openings must stay put, copy the original closed spline into a separate, explicitly named opening guide at the same pose. Point **every** door, window, trim and cutter midpoint source at this guide. Keep the wall and roof on the edited footprint. This adds a second control. Moving the wall alone now leaves the openings behind. Keep the guide aligned manually or retain the single footprint when edits must propagate automatically.

Test the original threshold from both sides. At the center and near each side of each pane, check that a short line through the wall crosses the uncut shell and clears the finished wall. A frame and cutter can coincide beyond a corner in empty space. Repeat after reopening and rebuilding.

## Share one height across components

For an editable scene handle, add a separate two-knot linear SplineContainer at identity with knots (0,0,0) and (H,0,0). Keep the first knot fixed and edit the second knot's positive X. Use `SplineSizeProvider` in float fields with a `SplineContainerGeometryProvider` targeting this ruler. The float reads the larger of X and Z bounds, so moving a knot vertically will not change H. Give each consumer its own provider referencing the same ruler. Keep the roof and wall shape sources bound to the footprint.

For the Wall Openings example, let F be the finished wall bottom and L its height above the path. Measure these in your scene. One setup has path Y 3.63, F 3.66 and L 0.03. With fixed pitch and overhang, bind the following.

| Consumer | Value |
| --- | --- |
| Single ExtrusionSegment.Height in ExtrudeMeshModifier.segments | H |
| ExtrudeMeshModifier.manualVerticalOffset in Manual mode | H + L, since the extrusion extends down from the top |
| TransformPointsProvider.Offset for all four branches | (0,L,0) |
| Both window rules, MinimumOffset and MaximumOffset | (0,H × 0.5,0) |
| Door rule offsets | Zero, to keep the threshold fixed |
| SplineStraightSkeletonComponent.verticalOffset with projected outline at Y 0 | F + H − overhang × heightScale |

Use `SumFloatValueProvider<Transform>` to add fixed offsets to H. For windows, set `MultiplyVector3ValueProvider<Transform>.Input` to up and Y to a `MultiplyFloatValueProvider<Transform>` reading H and 0.5. Keep the offsets identical on cutters and frames. Recalculate the roof constant when changing pitch, floor level or overhang.

Execute the building root once. Increase H, verify the floor stays fixed, check the window centers and inspect roof contact along all walls. Move both endpoints of the entrance edge, then one corner alone. Inspect the threshold, headroom and adjacent solids after each edit. Save, reopen, execute and lower H again to verify all consumers still read the same ruler.

## Check the assembled building

- On the project copy, find the extrusion by modifier type and inspect the actual boolean and roof output targets. Trace each generated child back to its owner. For a four-sided plan, count one door and three window cutters before the boolean operation and again after a second execution. If any are missing, check placement order and the child filter target. Change placement inputs instead of moving generated children that the next execution can replace.
- Measure world-space bounds after execution. For the example above with H = 4, expect a wall spanning 3.66 to 7.66, window centers at 5.66 and eaves at 7.40. Place any ground surface at the finished floor. If the roof cuts through the walls, check the path elevation, floor and roof origin before moving the roof group.
- Raise H to 5.25. Expect the same floor, window centers at 6.285 and eaves at 8.65. Verify clear openings through both faces and solid wall beside them. Check the same measurements after reopening and executing the root. Give the user the saved scene, exact control names and rebuild action.
