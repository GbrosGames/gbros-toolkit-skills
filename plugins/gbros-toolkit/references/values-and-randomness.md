# Values and reproducible variation

Check the installed Core product’s `Documentation/manual/providers.md` and `Documentation/manual/randomness.md`. This example uses Core 0.4.0 with Meshes 0.2.0. Look for `Samples/01_ProceduralMeshProviders/Prefabs/Demos/Mushroom.prefab` under Meshes. Use a project-owned test object with MeshFilter, MeshRenderer and MeshComponent. Assigning a new source replaces any existing binding.

## Choose a control

Read the field’s input and output types. `MushroomMeshProvider.Shape.CapRadius` accepts `IValueProvider<Transform, float>`. Resolve it against the mesh owner’s transform. Check the success flag separately from the value. `FallbackValueProvider<Transform, float>` uses its alternative for a missing source. A successful zero stays zero. Check the shape’s valid dimensions separately.

For one fixed radius use a flat value. If an artist expects width to follow height, derive it. This setup fragment uses `UnityEngine`, `Gbros.Core.Providers`, `Gbros.Core.Rng` and `Gbros.Meshes` with an existing `MeshComponent owner`.

```csharp
var height = FlatValueProvider<Transform, float>.CreateNonSerializeReference(0.24f);
var mushroom = new MushroomMeshProvider();
mushroom.Shape.CapHeight = height;
mushroom.Shape.CapRadius = new MultiplyFloatValueProvider<Transform> {
    ValueA = height,
    ValueB = FlatValueProvider<Transform, float>.CreateNonSerializeReference(1.5f)
};
mushroom.Shape.Random = new MathRandomProvider {
    Seed = FlatValueProvider<Transform, ulong>.CreateNonSerializeReference(101UL)
};
owner.Source = mushroom;
owner.ExecuteSelfButton();
```

The two fields share one height provider within that component. Change its inner `Source` to `InputNonSerializeReferenceValueProvider<float>.Create(0.29f)` and execute again. Radius should move from 0.36 to 0.435. Replacing just `CapHeight` leaves the multiplier pointing at the old provider. Reopen, resolve both fields again and compare the mesh.

## Share a width across components

Two components can point at the same managed flat value in code and end up with independent copies after a scene reload. For a visible width control with Splines 0.5.0, give the designer a separate two-knot guide along local X. Each [ribbon](scene-composition.md#choose-a-fill-or-a-ribbon) keeps its own travel path.

1. For each linked `RibbonMeshProvider.Settings.Width`, use a separate `SplineSizeProvider`. Set its Source to `SplineContainerGeometryProvider` with a `SplineContainerProvider` targeting the same guide in Self mode.
2. Edit the guide's second knot from local X 1 to 1.6 with the first at zero. Execute both consumers and measure their strips. The scalar uses the larger X or Z extent in the source frame. Scaling or turning this guide in the scene leaves that local dimension unchanged.
3. For an independent path, replace only its Width with a flat value. Reopen, shorten the guide and execute again. Check the linked path narrows while the override holds. To rejoin, restore the guide binding and test another edit.

## Select every other knot within a range

For an ordered subset, give `SplineKnotsPointsProvider.KnotFilter` a `PredicateGroup<KnotContext>` set to **All**. Combine `EveryNthKnotPredicate` (Step 2, Offset 3) with `KnotRangePredicate` (Min Index 3, Max Index 7). Count forward from zero. On nine knots, expect 3, 5 and 7. Offset sets the repeating pattern. Lowering the minimum to zero also selects 1.

Test by feeding the points to an open `SplineFromPointsComponent` with a separate output container. Execute and compare world positions in order after changing the range and reopening. Inserting a knot changes later indices, so check the selected landmarks again.

## Choose what should vary

- **Repeat a shape after reopening.** Give each independent shape a fixed `MathRandomProvider.Seed`. Keep inputs and ordering constant. Change one seed and compare its vertices and a neighbor’s. Restore it and regenerate both. Counts alone miss deformation changes.
- **Advance a sequence.** `RngStreamRandomProvider` or `RngStreamByIdProvider` consumes a draw on resolution. Give each sequence a distinct stable stream ID. Create streams in a consistent order using `RngManager.GetOrCreateStream` before unrelated draws. In this Core version a new child consumes its parent’s state. Reversing first use can change which sequence each name receives.
- **Resume a sequence.** In an isolated test, take a `RngManager.SaveState()` snapshot after creating both streams, sample each, then restore with `LoadState` and compare the next draws. This affects the whole manager. Avoid resetting a customer’s active random system just to inspect a value. A scene save alone is insufficient evidence of a restored draw position.

## Vary trees without moving the planting grid

Give `InsideSplineJitteredGridPointsProvider.Random` and `ScatterComponent.Random` their own `MathRandomProvider` with separate fixed seeds. Keep the outline and exclusions fixed.

- To rearrange candidate positions, change the grid seed. Some candidates may move across an exclusion, so the eligible count can change too.
- To vary prefabs and scales, change the scatter seed. With one tree per eligible point, keep `Settings.SpawnChance` at 1, use zero placement offsets and disable overlap rejection. Compare sorted world positions as well as mesh assets and scales. With partial spawning the same seed change can also alter which sites are occupied.
- Change one seed at a time, then both. Reopen, execute and restore the seeds in reverse order. Compare a neighboring grove and any shared route. If a route edit changes unrelated trees, check [point identity before filtering](forest-path.md#keep-tree-variants-stable).
