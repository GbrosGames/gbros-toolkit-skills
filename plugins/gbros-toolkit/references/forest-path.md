# Keep an editable trail clear through a forest

Use [scatter](../skills/gbros-scatter/SKILL.md) for tree prefabs and [foliage](../skills/gbros-foliage/SKILL.md) for smaller ground cover. Confirm Core, Splines, Meshes and any foliage installation with [discovery](discovery.md).

For a GBros scene, use the installed components for trail generation, tree scatter and foliage. A Unity spline alone provides only the input. Use an Editor script for setup. Before writing custom generation code, compile the bindings below and check the actual installed types if compilation fails. If a necessary product is missing or incompatible, explain the specific gap and agree on a fallback with the user.

## One route, separate planting distances

1. Put an open spline, trail, tree scatter and ground cover under one [executable root](scene-composition.md). Bind all consumers to the same route. If an avoidance stage computes the path, use its solved spline and rebuild it first.
2. For a visible trail, give a `MeshComponent` a `RibbonMeshProvider` reading a `SplinePathsProvider` bound through `SplineContainerGeometryProvider`. Set `Settings.Width` to the full trail width and check both sides at bends. Use a project material and keep the ribbon above the ground. [Check actual width and face direction](scene-composition.md#check-ribbon-width-and-direction) before setting clearance.
3. Give trees and ground cover separate `GridPointsProvider` inputs. Anchor each grid to the planting area. Hold its transform, `Size`, `Step`, `JitterStrength` and random seed fixed while editing the route. On the tested Core versions, `Size` and `Step` determine the point count even when the `GridSize` field differs. A smaller step gives denser candidates. Measure spacing between actual points because the grid spans both ends. Keep the candidate extent independent of the path bounds.
4. For each grid, set `SpatialSelectionPointsProvider.Source` to that grid and `InfluenceSource` to a `SplineSpatialInfluenceProvider` reading the route. On flat ground use WorldXZ, both sides, zero offset, `FillInside = false` and `FalloffMode = PolylineInfluenceFalloffMode.None`. On the selection use `Threshold = 0.5` and `Invert = true`. DistanceField falloff can admit plants inside the requested radius at that threshold.
5. Connect the two selections to `ScatterComponent.Source` and `FoliageComponent.Source`. Give scatter a dedicated output container. Start with one fixed-scale prefab rule and `Settings.SpawnChance = 1` on scatter. Add variants only after confirming placement.

For grass that follows a painted layer, [filter the painted candidates](painted-coverage.md#keep-a-trail-clear-without-repainting) in place of the second grid.

On uneven ground, check [surface contact](surface-contact.md) for the trail. Verify tree and ground cover height separately. A horizontal exclusion test alone does not align plants to the slope.

## Wire the scene from an Editor setup method

Use UnityEngine, UnityEngine.Splines, Gbros.Core, Gbros.Core.Execution, Gbros.Core.Points, Gbros.Core.Providers, Gbros.Core.Rng, Gbros.Splines, Gbros.Meshes and Gbros.Foliage. Pass these existing project objects into the example.

- `root` is a new EmptyExecutableComponent whose descendants include the route SplineContainer, a MeshComponent on a trail object with MeshFilter and material-equipped MeshRenderer, a ScatterComponent and a configured FoliageComponent. Use identity transforms for this first check.
- `output` is an empty child of the scatter object reserved for generated trees. `pine` is a prefab asset with a visible mesh and a crown radius of at most one unit. See [procedural meshes](procedural-mesh.md) to create a fixed copy from Tree Stylized Pine.
- Preserve the foliage part and compute bindings from a project copy of [Wildflower Verge](../skills/gbros-foliage/SKILL.md). Keep only the needed foliage branch. Match the example's grid size and margins to the actual ground.

```csharp
static void Wire(EmptyExecutableComponent root, SplineContainer route,
    MeshComponent trail, ScatterComponent trees, Transform output,
    GameObject pine, FoliageComponent plants)
{
    FlatValueProvider<Transform,T> V<T>(T value) =>
        FlatValueProvider<Transform,T>.CreateNonSerializeReference(value);

    SpatialSelectionPointsProvider Outside(float radius, float step, ulong seed) =>
        new SpatialSelectionPointsProvider {
            Source = new GridPointsProvider {
                Size = V(new Vector2(30, 18)), Step = step,
                JitterStrength = V(.65f), Random = new MathRandomProvider { Seed = V(seed) }
            },
            InfluenceSource = new SplineSpatialInfluenceProvider {
                Source = new SplineContainerGeometryProvider {
                    Source = new SplineContainerProvider {
                        Target = route.transform, Mode = ComponentProviderSearchMode.Self
                    }
                },
                Radius = V(radius), Precision = V(.1f), FillInside = false,
                FalloffMode = PolylineInfluenceFalloffMode.None
            },
            Invert = true, Threshold = V(.5f)
        };

    trail.Source = new RibbonMeshProvider {
        Source = new SplinePathsProvider {
            Source = new SplineContainerGeometryProvider {
                Source = new SplineContainerProvider {
                    Target = route.transform, Mode = ComponentProviderSearchMode.Self
                }
            },
            Precision = V(.25f)
        },
        Settings = new RibbonMeshSettings { Width = V(2f) }
    };
    trees.Container = output;
    var rule = new ScatterRule { Content = new PrefabScatterContent { Prefab = V(pine) } };
    trees.Rules = new ListValueCollectionProvider<Transform, ScatterRule> { Values = { rule } };
    trees.Source = Outside(2.15f, 2.4f, 64);
    plants.Source = Outside(1.35f, .65f, 88);
    root.Execute();
}
```

Before dressing the scene, verify a nonempty trail mesh, tree children in the output and a positive foliage blade count. Save and reopen. Select the route, move one knot and execute the root. Give the user the actual hierarchy path.

For tree rule and container setup see [scatter](../skills/gbros-scatter/SKILL.md). For plant parts and compute bindings see [foliage](../skills/gbros-foliage/SKILL.md). Keep position generation independent of random scale and style draws. A fixed seed still allows distant positions to shift if a rejected plant skips a draw in the position stream.

## Check the generated trees

For [GPU instances](../skills/gbros-scatter/SKILL.md#choose-objects-or-gpu-instances), verify a render and the instance count. For object output, inspect a child of the generated tree container after the first execution and after a rebuild. A renderer with empty bounds and a MeshFilter with zero vertices can still count as an instance. A live tree generator in a prefab may run before scatter replaces its children. Executing the entire root twice can repeat that replacement. For repeated identical trees, generate the shape once, save an independent mesh and materials in a project prefab and scatter that prefab. Verify the replacement has visible geometry after reopening.

## Budget for the whole plant

For a centered trail, start with half the width plus the largest horizontal plant extent from its pivot at the intended scale, plus clearance. A two-unit path with a one-unit crown radius and 0.15 extra clearance needs a tree exclusion radius of 2.15. Use a separate radius for low plants. Account for random offsets, overhangs, wind and wider joins where applicable. WorldXZ also excludes plants above or below the trail.

Check both layers together. Use a fixed overhead camera to capture the ribbon alone, the crowns alone and the crowns with ground cover. Hide the ground during these checks. Check that the last image adds visible foliage and that neither layer crosses the ribbon. Repeat with [wind](foliage-motion.md) at several frames. Check an oblique view too. If grass appears tree-sized, tune the foliage scale range against the actual tree height before widening the exclusion. Recheck clearance after changing scale.

## Match curved paths and placement

The binding example is a starting point for a simple route. For tight bends, compare the rendered ribbon and exclusion area at the same sampling density. On the installed Splines 0.5.0 per-curve path, increasing `Precision` produces more samples. Set `SplinePathsProvider.Precision` and both `SplineSpatialInfluenceProvider.Precision` values together. Try 8 on a sharp bend and measure the resulting mesh size and edit cost before choosing the lowest adequate value. Coarse chords can move the exclusion band onto a different line from the visible trail.

Allow space outside the grid for jitter and the whole plant. A grid as large as the ground can put first and last row centers beyond the surface. Measure actual extrema, then enlarge the ground or shrink the grid before locking placement.

## Break up rows with Poisson disk sampling

Inspect `Meshes/Samples/03_ScatterWorkflow/Prefabs/Demos/04 - Organic distribution.prefab`. Try `PoissonDiskSamplerRectanglePointsProvider` in place of the tree grid. Set Size to the planting patch, StartPoint to its local center and MinimumDistance to the desired separation between **centers**. Leave room around the patch for the largest crown. On flat ground at unit scale, a 6.7 × 6.7 patch with minimum distance 1.01, 30 points per iteration and seed 64 gave 31 candidates. Measure spacing on the resulting trees and review density from the intended camera.

Keep the sampler and its seed fixed when moving the path. For multiple tree types or sizes, put the entire sampled set in the point domain below and filter afterward. In one bend edit, 12 of 13 surviving trees changed appearance with direct filtering. All 13 kept their appearance with the domain. Introducing the domain itself changed 16 of 20 initial trees. Compare the first layout before committing the change.

### Resize a planting patch

Measure center spacing and crown size separately. Scaling only the output container changed prop size in both rendering modes while the centers stayed fixed. Scaling the sampler's transform compressed the points too. A separate unit-scale output restored prop size while the nearest centers were still only 0.53 units apart.

For world-space spacing on level ground, keep both hierarchies at unit scale, use position and yaw to place the patch and set the sampler's Size directly. Changing the 6.7 square to 3.35 × 8.04 this way retained at least 1.01 units of separation with 20 points. Expect a new layout when resampling. Check the boundary, crown clearance and saved result again.

## Keep tree variants stable

A fixed seed can reproduce the same layout yet change the appearance of surviving trees after a path edit. When the filtered list changes length, a tree can occupy a different slot. Even with one fixed-scale prefab, a spawn chance below 1 can make distant trees appear or disappear. To isolate this, compare the same edit with `ScatterComponent.Settings.SpawnChance` at 1. If all eligible positions stay occupied, the random spawn decision contributed to the change.

For a fixed ordered grid with random occupancy, multiple variants or variable scale, establish identities **before** filtering.

1. Add a dedicated Core `PointDomainComponent` on the tree scatter object. Give its Source the original unfiltered grid. Keep the grid origin, dimensions, spacing, jitter, point order and seed fixed.
2. Replace the first selection's grid input with `PointDomainPointsProvider`. When several exclusions wrap one another, follow Source inward to the grid and keep every exclusion downstream of the domain. Bind that provider's Source to the domain. For example, use `FlatValueProvider<Transform, PointDomainComponent>.CreateNonSerializeReference(domain)`. Keep scatter's seed and rule order fixed. Introducing the domain can change the initial choices. Preview on a copy before adopting it.
3. For manual Editor regeneration, rebuild the domain before executing the grove. Its buffers must be rebuilt after opening the scene. Clear them after the last synchronous consumer. In Core 0.4.0, closing a batch scene with a populated domain can leave persistent allocation warnings.

For an authorized Editor setup, put this menu action in a static class under an Editor folder. Import System.Linq, UnityEditor, Gbros.Core.Execution and Gbros.Core.Points. Select a scene root with one EmptyExecutableComponent and exactly one dedicated domain beneath it. Use this action for each edit, including the first rebuild after reopening. Keep automatic preview off for this arrangement. Do not clear a domain shared with deferred or asynchronous consumers.

```csharp
[MenuItem("Tools/Woodland/Regenerate selected grove")]
static void Regenerate()
{
    var selected = Selection.activeGameObject;
    var owner = selected ? selected.GetComponent<EmptyExecutableComponent>() : null;
    if (!owner || !selected.scene.IsValid())
        throw new System.InvalidOperationException("Select the grove scene root");
    var domain = owner.GetComponentsInChildren<PointDomainComponent>().Single();
    try
    {
        if (!domain.Rebuild() || domain.Count == 0)
            throw new System.InvalidOperationException("Empty tree grid");
        owner.Execute();
    }
    finally
    {
        domain.Clear();
    }
}
```

Compare all positions eligible before and after the edit, including unoccupied ones. Record occupancy first, then compare survivors by position. Check prefab asset, rotation and scale separately. Restore the bend and repeat after opening the saved scene. This protects grid-based variation under filtering. Changing the underlying candidate order or random settings requires a new comparison.

### Reopen a complete grove

When a grove has one synchronous rebuild root, the trail and grass can return automatically while the trees remain empty. Check all three outputs after the Editor settles. If the scene uses the menu above, deliver that Editor script alongside the scene and identify the root to select. A dependency list made from the scene alone can miss a menu that no component references.

For automatic startup, the [domain helper](surface-contact.md#keep-domain-props-after-reopening) can also wrap a dedicated `EmptyExecutableComponent` set to SelfAndChildren. In a tested flat grove the path, field and GPU tree scatter were children of that root. Only the trees used the domain. Attach the helper beside the trees and bind the domain. Put the two Editor And Runtime listeners on the **root**. Enable its `ExecuteOnStart` for Play Mode. Use the root's **Execute** after editing the path. Avoid preparing the same domain twice with both the menu and the listeners.

Restart in a fresh process and verify the mesh, tree instances and blade counts before manual recovery. Test a bend edit and restoration. This setup assumes all inputs are available before root execution.

## Keep hand-placed trees through terrain edits

For a small grove, use `SplineKnotsPointsProvider` as the domain source. Place one knot per candidate and keep knot order fixed. Apply the corridor exclusion to the domain points, then raycast survivors onto the intended ground layer. Preserve upright rotation and reject steep hits. Give a landmark tree its own site and scatter owner if the corridor should never remove it. Check its clearance separately.

If the ground regenerates at startup, wait for current colliders, restore the query layer on rebuilt children and synchronize transforms before executing the planting owners. For a dedicated synchronous domain, use the [persistent execution listeners](surface-contact.md#keep-domain-props-after-reopening) in place of the manual wrapper above. Use **Execute** so both listeners run. Restart the Editor and enter Play Mode without a manual rebuild. Count grove trees, landmarks and grass separately. A healthy grass count can hide an empty grove.

## Check the edit

Check that the ground supports both trail ends and the outermost jittered plants. Inspect a render for floating objects and visible bends. Execute once and record positions. Move a middle knot, execute again and check the new corridor and the vacated strip. Compare positions outside **both** exclusion bands. Every surviving candidate there should stay in place. Check variants, rotations and scales separately because selecting a different number of points can shift later random choices. Repeat, save and reopen. Check what is visible immediately and again after executing the root. If generated meshes or foliage buffers need an explicit rebuild on open, include that step in the handoff. Restore the knot. Check the visible path edges as well as point distances, especially at sharp turns. Report whether edits require manual execution.
