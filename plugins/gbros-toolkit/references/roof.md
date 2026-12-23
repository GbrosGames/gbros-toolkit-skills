# Generate a roof from the wall footprint

Use [discovery](discovery.md) to locate MeshAdapters and Splines. Inspect `MeshAdapters/Samples/04_StraightSkeletonRoofs/Guides/straight-skeleton-roofs.md` and a project copy of `Prefabs/Straight Skeleton Roof.prefab` in that sample. For a building with [openings](architectural-openings.md), drive the walls and roof from the same closed footprint.

## Give the roof its own outputs

1. Add a `SplineStraightSkeletonComponent` on a separate roof branch under the [owning hierarchy](scene-composition.md). Its `Source` reads the authored footprint via `SplineContainerGeometryProvider`. Wrap the geometry provider in `OffsetSplinesProvider` to extend the eaves.
2. Assign a separate writable SplineContainer through `TargetContainer` for the derived faces. Keep the input intact. Optional `RidgeContainer` and `BaseContainer` can expose additional paths. To render a roof, enable `generateMesh`, check `Output.TargetMeshFilter`, and provide a MeshRenderer with a suitable material on that target.
3. For a flat rectangular plan with sharp corners, start from `SplineOffsetSettings.Default`. Set `EndType` to Polygon, `CornerJoin` to Miter, `AlwaysClosed` and `OverrideTangentMode` to true, and `TangentMode` to Linear. Supply the settings through `SplineOffsetSettingsValueProvider.Create(settings)`. Inspect the offset outline if a shallow ridge or narrow ring appears.

For variable wall height with a fixed roof pitch, bind the eave elevation to the [same height control](doors.md) as the wall extrusion.

## Fit the eaves to the finished wall

Measure the outside face after wall generation. If that face is 0.08 units beyond the spline and you want 0.40 units of overhang, start with `OffsetDistance = 0.48`. Confirm the offset expands the plan on all sides.

For a level rectangle with `ProjectOnPlane` enabled and the roof object at world origin, check the offset spline's elevation before setting the roof's `verticalOffset`. In a setup where the offset path lies at Y = 0, the roof rises by `heightScale` per horizontal unit from its eave. At a wall top of 7.66 and a rise of 0.65 per unit, set the eaves at 7.66 − (0.40 × 0.65) = 7.40. Recalculate if the wall height, pitch, source elevation or overhang changes.

Execute once. Inspect the ridge from above, then view each wall top from the side for gaps. Move both knots of one side and rebuild. Verify overhang, contact and the new ridge. Move one window separately and check the roof stays fixed. Repeat, save, reopen and restore. For a courtyard or compound plan, start with the dedicated sample and check every loop separately.

## Keep the fascia attached when pitch changes

For an editable pitch, add a second [two-knot ruler](doors.md#share-one-height-across-components) for rise per horizontal unit P. Bind `heightScale` to its length. With the level setup above, wall bottom F, height H and fixed overhang 0.40, use a `MultiplyFloatValueProvider<Transform>` for −0.40 × P and nested `SumFloatValueProvider<Transform>` inputs to form **F + H − 0.40 × P**. Feed this elevation to the roof and the top of the fascia.

For a narrow fascia, use a separate `SplineWallComponent` reading the same offset contour, with manual vertical anchor, mitered corners, width 0.07 and one segment extending down 0.14. In one build the roof sat 0.004 above the calculated elevation and the fascia top 0.010 above it. This small overlap kept the edge covered. Measure your own mesh before applying tolerances.

Raise P from 0.65 to 0.90. Both elevations should drop 0.10. Changing pitch alone can leave daylight above the wall. Lowering only the roof can leave the trim projecting through it. Raise H separately, rebuild and compare the outside wall top, roof surface and fascia on every side. Verify again after reopening.

## Check an L-shaped roof

For a square inside corner, use one closed six-knot Linear footprint. Edit the corner and move its two neighbors along their respective axes so both adjoining edges remain perpendicular. Keep the distant outer sides fixed. Rebuild the wall and the straight skeleton from that same plan.

- Check the **offset** notch from above. The eaves extend into the recess. The remaining open area must stay clear. Sample points inside each wing and inside the remaining notch against actual roof triangles. Compare projected triangle area to the offset plan area and inspect upward face direction. A plausible silhouette can hide narrow reversed faces.
- Check every wall run, including both inside faces. Compare the roof height at the outer wall top against the wall mesh. The inner lip can sit below a sloped roof. Measure eaves from the outside wall faces and account for beveled ends.
- If straight sides produce tiny triangles or excessive ridge segments, try lowering `SplineStraightSkeletonComponent.precision` on a copy. In one six-knot test, 0.5 produced a reversed triangle even with correct coverage. At 0.1 both tested shapes had upward faces and kept the notch open. Recheck curved inputs separately.
- Compare actual ridge positions before and after the edit. The number of ridge points can stay fixed while the ridge moves. Repeat, save, reopen, regenerate and restore. Treat courtyards with separate inner loops as a different case.

## Keep a courtyard open

Inspect the installed `Courtyard Roof.prefab` in the same sample. Follow the offset output as well as the authored control. For independently editable rectangular boundaries, use two closed Linear splines in one input container. Keep the inner loop strictly inside the outer one.

1. For a common overhang use one `OffsetSplinesProvider` over both loops. Start with `SplineOffsetSettings.Default`. Choose `SplineOffsetProcessingMode.CompoundClosedShape` for `ProcessingMode` and `SplineHoleDetectionMode.ByContainmentParity` for `HoleDetectionMode`. Use polygon ends, miter joins and Linear output as above. Processing the loops individually can produce two roofs that cover the courtyard.
2. Check both eaves. A positive offset of 0.4 on a 12 × 10 outer boundary and a 4.4 × 3.6 courtyard should give an outside of 12.8 × 10.8 and an opening of 3.6 × 2.8. The projected roof area is 128.16. Verify the opening directly because a correct total area can hide a misplaced hole.
3. For these straight rectangles, try skeleton precision 0.01 if 0.1 produces no mesh, stale geometry or uneven wall contact. With eave Y 3 and rise 0.65 per unit, check for Y 3.26 along **both** original boundaries. Retest any change in shape, scale or curvature.
4. Move only the inner loop. Check the newly uncovered strip and the strip that must now be covered. Verify the outer knots stayed fixed and the ridges moved. Repeat, save, reopen, regenerate and restore. A completed job message and two base loops can still accompany an old or incorrect mesh.

### Fit the walls and finish the openings

Keep the two plan loops authoritative. When adapting [wall openings](doors.md), use a separate wall and cutter group for each loop. In a project rebuild step, copy each straight loop through world space into its wall path at the correct floor elevation. Place both door volumes on a common sightline. Run each wall source before its Boolean, then regenerate the roof. Moving the court can move an entrance along the outer wall even while the outer footprint stays fixed.

Measure overhang toward open air. On the courtyard wall this means **toward the hole**. With a 0.4 offset from the control line and a centered 0.16 wall, both exposed edges are 0.32 from their eaves. At pitch 0.65 put the eave 0.208 below the wall top. Check each run from below too. The opposite lip can sit 0.104 below the slope. Decide whether the interior needs a soffit or trim.

For a separate finish on the cut faces, set the wall Boolean's `OutputMaterialMode` to `SourceAndBooleanMeshes`. With caps enabled set `Caps.MaterialMode` to `AppendCapMaterial` and supply the finish through `Caps.CapMaterial`. Keep the Boolean renderer visible and hide the uncut source. From inside the court check both jambs and the underside of the lintel. After moving the court and reopening, regenerate and check that the finish still covers those faces, the main wall keeps its own surface and you can see through both doors.

## Make pitch editable without moving the walls

For a level rectangle with a projected outline at Y = 0, keep two independent controls per building. Use the [height ruler](doors.md) for wall height H and a second two-knot ruler for pitch P. The second ruler measures rise per horizontal unit, so enter 0.65 for a 65% slope. Keep both separate from the footprint and generated roof paths.

Bind `heightScale` to a `SplineSizeProvider` reading P. For `verticalOffset`, use a `SumFloatValueProvider<Transform>` to add two terms. The first is a sum of the floor elevation and H. The second is a `MultiplyFloatValueProvider<Transform>` reading P and the **negative** horizontal overhang measured from the outside wall. Give each pitch reader its own provider targeting the same pitch ruler.

With a wall top at 7.66 and 0.40 overhang, changing P from 0.65 to 0.95 lowers the eave from 7.40 to 7.28 as the ridge rises. Execute the building root. Check contact along every wall and verify that the openings and adjacent buildings stay put. If another roof moves, trace both pitch readers and each derived output back to their building. Reopen, execute and restore the old pitch. Measure again if the floor, projection plane or overhang changes.

## Hand off a roof that stays fixed in Play Mode

If only the design team edits the roof, keep a saved procedural source and export a separate scene with a fixed roof. This is a project workflow. Keep live generation for a roof that must respond to runtime edits.

1. Save the source deliberately. In a copy rebuild from the accepted controls, leaving any preview pending. Check coverage and eaves first. A stale roof can still have the expected vertex count.
2. Before disabling the generator, clone the output MeshFilter's `sharedMesh` with `Object.Instantiate`. Clear temporary hide flags and save the clone as a new project mesh asset. Use a separate MeshFilter and MeshRenderer in the same coordinate frame with matching `sharedMaterials`. Keep the original asset and scene intact.
3. In the exported scene disable the roof generator and its original renderer. Remove roof execution from startup. Retain the steps needed for walls and openings. Check the [rendered view in Play Mode](core-diagnostics.md#check-native-allocation-warnings) after reopening. Verify just one roof is visible.
4. Record the source scene with the export. For a simple tiled roof compare the current accepted output against the snapshot by transform, positions, triangle order per submesh, normals, UVs and material assignments. Move the courtyard, save and check that the old export fails comparison. Create a fresh export and check again. A snapshot does not inherit later edits.
