# Plant on the final painted layer

Use this when planting should follow the visible blend of several paint sources. Start with `Textures/Documentation/manual/texture-painting.md` and inspect a copy of `Textures/Samples/01_SplineTexturePainting/Prefabs/Painted Surface with Foliage.prefab` if installed.

1. Locate `TextureMaskPainterComponent` on Area Mesh. Trace the `TexturePaintSourceComponent` objects to the painter and inspect the zones and material set. Several sources can contribute to one zone. In the sample, five sources target zone 0 and the grass uses material layer 1. Layer 0 is the base. Check these indices in the current project.
2. On Foliage Output, follow `FoliageComponent.Source` to `TextureMaskPointsProvider`. Set the point provider's own `Source` to a `PainterLayerMaskProvider` bound to the painter. For layered data, choose the authored material layer in `SurfaceLayerIndices`. Copying a source's `targetZoneIndex` here can plant the base instead.
3. Choose a candidate source below. Set `MinWeight` to the minimum accepted coverage. Raise it to pull planting back from soft edges. Adjust point spacing to change density across the interior.
4. Preserve painter-before-foliage execution in the [owning hierarchy](scene-composition.md). Both can run in Decorate. Move one source over another and execute the root once. Inspect the vacated patch, overlap and untouched ground. If a second execution fixes stale grass, inspect execution order and listener scope.

## Choose a candidate source

- `GenerateGrid` samples world XZ on the mask's mapped plane. In the painted sample, lifting just the foliage object left all provider points fixed. Raising the whole painted area and regenerating lifted the grid with it. Check world Y before using this on a slope. Start with coarse `Spacing`, then adjust `JitterStrength`. Halving spacing across a fixed area roughly quadruples the candidates. Check `MaxGeneratedCandidates` before increasing density.
- `FilterPoints` takes an upstream provider in `Points`. Use it to retain existing positions, such as a verge with a gap for a path. Keep the upstream provider separate from the filter itself. Confirm that accepted points are a subset of the input and the gap stays empty.

Return to [foliage](../skills/gbros-foliage/SKILL.md) to verify rendering. A passing count alone cannot show whether the right patch moved.

## Keep a trail clear without repainting

For a flat painted grid, retain the configured TextureMaskPointsProvider as the **source** of an inverted SpatialSelectionPointsProvider. Assign the outer selection to the foliage. Follow the [trail settings](forest-path.md#one-route-separate-planting-distances) with the same spline as the ribbon. This removes planting while leaving the underlying painted layer visible.

First sample the painted grid alone. After filtering, compare the accepted positions against those same points outside the route radius. Move the bend, rebuild the root and compare again. Check both the newly cleared strip and the plants returning to the old one. A small change in total count can hide many replacements.

Inspect the path itself. On a level mesh a coplanar ribbon can disappear even when the exclusion works. Keep its full width on supported ground and try a small lift, then inspect from a low angle. Allow room for leaf width and movement beyond the half-width of the ribbon. Center distances alone cannot establish visible clearance.

### Connect planting to a movable entrance

For a straight approach, parent an open linear exclusion spline to the accepted entry assembly. Extend it past both ends of the bed. Give [scatter](../skills/gbros-scatter/SKILL.md) and foliage separate grid providers reading the same painted layer. Use tighter spacing for grass and a higher coverage threshold for flowers. Filter each grid against the shared path with its own clearance. Let the painted surface stay fixed. Move the paving and leave a gap in the bed edging wherever the entrance goes.

Rebuild after positioning the entrance. Execute the painter and foliage root first, then the flower scatter. If project code registers persistent UnityEvent listeners for both editing and startup, check their call states. A Runtime Only listener skipped the Editor rebuild in this setup. Use Editor And Runtime for callbacks that are safe and needed in both contexts. Verify the order after Undo and reopening. Compare surviving positions separately for each grid.

### Measure visible overhang

Check the active render parts before tuning the exclusion. Vertical cards can disappear edge-on from directly above. Confirm the foliage is visible in isolation and inspect an angled view. With **Cross And Top Fill**, a pitched card can extend sideways by much of its height. Include the largest reach across active parts, scales, coverage passes and orientations.

For a static check on a copy, set each part's Wind Influence and Trample Strength to zero. Use the same orthographic camera for an isolated trail image and an isolated foliage image. Check for overlap in their silhouettes. A blank foliage pass invalidates this test. Check the actual camera too, then restore motion and check the extremes separately.

On a flat 0.8-wide AutoSmooth trail with top fill, a 0.76 exclusion still left leaves across the path. With path and influence precision both at 8 and observed horizontal reach near 1.07, a radius of 1.6 cleared both tested bends. This is a starting calculation for that planting, not a universal value. Check the remaining density and painted edges before accepting a wider gap.

Recheck after every change. In the tested Foliage component, scale and twist depend on the accepted point index. Filtering out an earlier point can change a surviving plant at the same position. Even a larger radius can briefly increase visible overlap. If individual positions must keep their exact variants, evaluate a [stable prefab layout](forest-path.md#keep-tree-variants-stable) for those props.
