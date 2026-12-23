---
name: gbros-scatter
description: Place Gbros prefab markers, props or tree prefabs along a Unity spline, keep forest paths clear, exclude points around an obstacle, or diagnose scatter that drifts, overlaps or stays behind when the route changes. Use for placement, elevation bands, attribute filters and GPU instancing of repeated prefab meshes. Leave surface generation to the spline surfaces workflow.
---

# Place markers on an editable route

If props disappear on open or stay in place after Undo, [check the point domain and execution order](../../references/surface-contact.md#keep-domain-props-after-reopening).

For elevation bands, [select props by world height](../../references/surface-contact.md#select-props-by-world-height). For ground contact and slope limits, see [project individual props](../../references/surface-contact.md#project-individual-props-and-reject-steep-ground).

For prefab planting beside a bridge, [keep both approaches clear](../../references/riverbanks.md#plant-a-bank-around-a-crossing).
For lamps or posts at both ends of a route, [measure inward from each tip](../../references/riverbanks.md#place-lamps-on-the-two-approaches).
For clumps near a river, [check leaf clearance at the edited waterline](../../references/riverbanks.md#move-one-bank-of-a-level-river).

For a path through trees, use [forest path](../../references/forest-path.md) for concrete grid and spline bindings. Prove one installed scatter rule follows the exclusion before building the rest of the woodland.

For irregular planting with a minimum spacing, [sample a fixed patch before excluding the trail](../../references/forest-path.md#break-up-rows-with-poisson-disk-sampling).

For dense grass or flowers rendered from shared points, use [foliage](../gbros-foliage/SKILL.md).

To generate one prop and keep a reusable prefab copy, see [procedural meshes](../../references/procedural-mesh.md).

Identify what owns placement. A guide spline, the route after avoidance and the edge of a generated surface can diverge. Ask which one to follow only when the intended behavior is ambiguous. Use [installation discovery](../../references/discovery.md) to locate Core and Splines. See the Splines sample `Samples/06_PathModifiers/Prefabs/Obstacle Avoidance.prefab` for separate input and output. If Meshes is installed, inspect `Samples/03_ScatterWorkflow/Prefabs/Demos/03 - Follow the spline.prefab` for a marker example.

1. For a route that detours around colliders, give `SplineObstacleAvoidanceComponent` an authored `Source` and a separate writable `targetContainer`. Match `horizontalObstacleLayerMask` to the obstacle colliders. Keep generated marker colliders off that layer. Choose `horizontalOffset` for the required clearance.
2. Place the solver and `ScatterComponent` under one `EmptyExecutableComponent` with `SelfAndChildren`. Avoidance runs in BeforeDecorate and scatter in Decorate. Bind placement to the solver's output. For a path without avoidance bind directly to the authored spline.
3. Give scatter a dedicated empty `Container`. Its children are replaced. Keep authored controls outside it. Use one prefab rule at unit scale with no offsets until the positions are correct.
4. To remove candidate centers around a moving obstacle, wrap the point source in `SpatialSelectionPointsProvider`. With a hard sphere and the default threshold, `Invert = true` retains points outside. This removes placements without bending the route. Account for the prefab footprint if the whole prop must clear the obstacle.

The sphere center uses world position. Wrap `TransformPositionValueProvider` in `FlatValueProvider<Transform, Vector3>` to satisfy the context-aware Center field while still reading the obstacle on every execution.

## Choose objects or GPU instances

Keep `ScatterComponent.Settings.UseGpuInstancing` off when designers need individual children or prefab colliders. Regeneration can replace those children. Save intentional changes in the inputs.

For repeated visual props, first confirm placement with objects. In a working copy use a static mesh prefab with a MeshRenderer and instancing enabled on every material. Turn on `UseGpuInstancing` and execute the same owner. The container can now be empty even when `InstanceCount` is positive. Prefab colliders do not appear at the rendered positions.

- Compare the two views from the same camera. If only GPU output disappears, check that the camera includes `Settings.RenderingLayer` and the materials support instancing.
- Read `DrawCallCount` as the component’s active instance batches. Object output can report zero while fully visible. Use [frame counters](../../references/verification.md#compare-sampling-cost-and-visible-quality) for rendering cost.
- Save and reopen. Check the image before executing. If the setting persisted but the instances did not, execute the owner and verify the image again. Include that rebuild in the handoff.
- For a self-contained route with all inputs ready at startup, enable `ExecuteOnStart` on the owner that solves the route and runs scatter. Leave child startup calls off. Check a fresh player before any manual rebuild. If another system prepares the inputs later, execute after it finishes.
- When switching from objects to GPU instances at runtime, check collision again on the next frame. In a Windows player, every old prefab collider still answered rays immediately after the switch, even with transforms synchronized. The next update had none.

## Example binding

For an existing `ScatterComponent scatter`, `SplineContainer route`, obstacle `Transform obstacle`, positive floats `spacing` and `radius`, and a project `GameObject prefab`, use UnityEngine, UnityEngine.Splines, Gbros.Core, Gbros.Core.Points, Gbros.Core.Providers and Gbros.Splines.

```csharp
var candidates = new AlongSplinePointsProvider {
    Source = new SplineContainerGeometryProvider {
        Source = new SplineContainerProvider {
            Target = route.transform, Mode = ComponentProviderSearchMode.Self
        }
    },
    DistributionMode = SplineDistributionMode.BySpacing,
    Spacing = FlatValueProvider<Transform, float>.CreateNonSerializeReference(spacing)
};
scatter.Source = new SpatialSelectionPointsProvider {
    Source = candidates,
    InfluenceSource = new SphereSpatialInfluenceProvider {
        Center = FlatValueProvider<Transform, Vector3>.Create(
            TransformPositionValueProvider.Create(obstacle)),
        Radius = FlatValueProvider<Transform, float>.CreateNonSerializeReference(radius)
    },
    Invert = true
};
var rule = new ScatterRule {
    Content = new PrefabScatterContent {
        Prefab = FlatValueProvider<Transform, GameObject>.CreateNonSerializeReference(prefab)
    }
};
scatter.Rules = new ListValueCollectionProvider<Transform, ScatterRule> {
    Values = { rule }
};
```

For unfiltered placement assign `candidates` directly. For fixed knot anchors see [scene composition](../../references/scene-composition.md).

To reroll tree appearance on the same sites, [separate the grid and scatter seeds](../../references/values-and-randomness.md#vary-trees-without-moving-the-planting-grid). If a route edit changes which distant props appear or what they look like, check [variant stability on a fixed grid](../../references/forest-path.md#keep-tree-variants-stable).

## Verify what moved

For runtime planting on changing ground, [check contact and replacement timing](../../references/volumes.md#check-planting-after-runtime-edits) before accepting the instance count. For brush edits, [choose whether to plant the groove](../../references/sculpting.md#keep-plants-grounded-or-leave-a-groove-bare).

- Execute the owner. Translate the whole branch including the obstacle. Each marker should move by the same world delta once.
- Move the obstacle onto the path. Execute scatter alone to check the exclusion on the old path. Then execute the owner and check that markers follow the detour. A changed count alone cannot show this.
- Repeat, save, reopen, execute and move the obstacle back. Compare world positions, clearance and duplicates. For automatic updates wire a listener to authored controls and verify an edit without pressing Execute. Report the selection path, regeneration action and any [unverified behavior](../../references/verification.md).
