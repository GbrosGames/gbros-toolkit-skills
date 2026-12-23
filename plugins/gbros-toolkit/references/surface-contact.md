# Keep a path in contact with an edited surface

Use [installation discovery](discovery.md) to locate Meshes, Splines and MeshAdapters. Check `MeshAdapters/Documentation/manual/surface-workflows.md`. Inspect project copies of `Elevation Open Above.prefab` and `Align Spline on Mesh.prefab` under `MeshAdapters/Samples/03_SurfaceConforming/Prefabs`.

## Make the surface ready for projection

1. Start with the generated mesh and enough vertices to describe the slope. Inspect `ElevationComponent` and its influence and height providers. Keep the authored ridge separate from the path that will follow it.
2. For a mesh target, place a MeshCollider alongside the MeshFilter. Enable `UpdateExistingCollider` on the elevation stage that publishes the changed positions. Check the [execution sequence](scene-composition.md). In the installed example elevation runs in Edit, alignment in BeforeDecorate and vertex paint in AfterDecorate. Refreshing only on the later paint pass can leave the first projection reading an empty or stale collider.
3. For slope coloring, inspect the sample's `VertexPaintComponent`. Check mesh vertex colors after the edit and confirm the receiving shader displays those colors. A later color change alone cannot establish that the collider was current during alignment.

## Bind and check the path

- Give `AlignSplineOnMeshComponent` a spline provider in `Source`, MeshFilter mode with a matching `TargetMeshFilter`, and a separate writable `OutputContainer`. Bind the downstream path to that output. Keep the author's spline intact.
- Check samples across the ridge. A long straight span can produce only two endpoints. Add intermediate source knots where the underlying slope changes. Verify the intervals between projected knots, particularly on steep ridges.
- In mesh mode the installed implementation casts down from half `maxRaycastDistance` above each source sample, covering half that distance below. Keep the surface inside this range. On a hit, `verticalOffset` follows the surface normal, so it can also shift XZ. A miss can leave the point at source height plus its offset using world up.
- Move the ridge and execute the owning root **once**. Compare the projected points and their up directions with fresh ray hits on the changed surface. Include a point outside the surface as a miss check. Repeat, save and reopen. A second execution fixing the path is a reason to check collider publication order. For wide trails, inspect both rendered edges separately.

## Check the full width

Execute alignment before the ribbon and scatter consumers. For a flush contact test, set lift to zero and keep the path out of the ground query. At each cross section, compare the center and both world-space edge vertices against downward hits on the same collider. Measure the signed vertical gap. Positive means floating and negative means buried. Check [width and face direction](scene-composition.md#check-ribbon-width-and-direction) separately.

A ribbon spans the slope in a straight line across its width. On a bank that curves across the trail, the center can touch while both edges float over a crest or disappear into a hollow. In a curved test, raising path precision from 5 to 24 left a 0.14-unit maximum gap. Reducing width from 1.2 to 0.3 brought it below 0.012. Choose a tolerance for the scene. If width is fixed, consider grading the route or a [projected marking](surface-layers.md#add-a-marking-over-an-existing-surface) for a purely visual trail. A decal supplies no walking surface.

For markers following the aligned knots, use `SplineKnotsPointsProvider` on the aligned output. Put the prefab pivot at the intended ground contact. Inspect its base corners too. On a curved surface even a normal-aligned flat base can leave gaps.

## Reduce banking on a climbing walkway

Check the height difference between left and right vertices at each station. Divide its absolute value by the measured cross-section length and take the arcsine for the bank angle. Check width, upward faces and ground contact separately. A level deck across a hillside may need supports.

For a gentle open curve, start with Auto Smooth knots aligned to the route with world Y as the up hint. Inspect the steepest turn after moving a knot. Intermediate frames can still roll. On a 1.2-wide climbing bend, the edges differed by 0.179 units even with oriented knots.

If that exceeds the design tolerance and a project-side setup method is appropriate, keep the editable spline and derive a second spline for the ribbon. This example assumes smooth, nonvertical tangents and both containers at identity transforms.

1. For each original cubic from `Spline.GetCurve(i)`, use Unity Splines `CurveUtility.Split` on the remaining curve at `1f / remainingParts`. Keep the left span and repeat on the right, ending with the final remainder. Start with four or eight spans per curve.
2. At each join keep the shared position. The incoming handle is the previous span’s P2 minus that position. The outgoing handle is the next P1 minus the position. Use zero for the missing handle at each end.
3. Build the knot rotation with `quaternion.LookRotationSafe` using the normalized outgoing handle and world up. At the final knot use the negated incoming handle. Rotate **both** handles by the inverse of that rotation before constructing the `BezierKnot`. Use `TangentMode.Broken` to preserve those handles. Reject zero or near-vertical directions where this frame is ambiguous.
4. Bind `SplinePathsProvider` to the derived container and feed it to `RibbonMeshProvider`. Rebuild the derived spline before executing the mesh after edits. Keep props tied to the original controls if their count depends on knot count.

Compare both curves at equivalent parameters and inspect the deck from above and the side. With eight spans per curve and precision 3, the same bend stayed below 0.4° of bank. This is an approximation. Recheck after changing the slope, width or sampling. Save, reopen, regenerate from the original controls and verify the restored route.

For a waterfall, bridge planting or shifting waterline, see [rivers and banks](riverbanks.md).

### Join a straight ramp to a level threshold

When a grade change must stay sharp and the path continues in the same horizontal direction, try two open splines in one `SplineContainer`. Make each a straight two-knot AutoSmooth segment. Derive the ramp end and landing start from the same editable point. Keep both runs pointed in travel order and give them the same ribbon width. The ends can coincide without being welded or linked.

Feed the container through `SplineContainerGeometryProvider` and `SplinePathsProvider` into `RibbonMeshProvider`. Enable `UpdateExistingCollider` on the mesh owner with a MeshCollider already present. Check both pairs of edge positions at the join, perpendicular width throughout and upward triangle winding. In one angled approach, a single three-knot path with explicit handles still banked into a folded face. Splitting at the grade change preserved the full width.

Sample the actual terrain across both ends. Extend each end just into the ground, check the steepest grade and support any exposed edges. Test entry, the seam and exit in both directions with the [intended controller](architectural-openings.md#test-the-approach-with-the-intended-character). A horizontal turn at the join needs a separate corner treatment.

## Project individual props and reject steep ground

When only the placements need ground contact, set `ScatterComponent.Source` to Core's `RaycastPointsProvider`. Feed its Source the candidate points, for example `SplineKnotsPointsProvider` on an authored guide. See Core's `Documentation/manual/points-and-attributes.md`.

1. Set **Target Layer** to the intended ground colliders. Exclude overhead objects and spawned props. A nearer canopy can capture a point even when the final count looks right.
2. Start in **World** direction space, with a downward ray and an upward origin offset. Measure **Max Distance** from the shifted origin. A point at Y 2 with offset +1 needs to reach at least 3 units to hit Y 0. Try 5 to leave margin.
3. For a slope limit, enable **Filter By Normal Angle**, use world up as the reference and try 0–25 degrees. Choose **Drop** to omit misses and rejected slopes. **Keep Original** can leave both kinds of point suspended at the original guide height.
4. Choose **Align To Normal** for flush bases on flat banks. **Preserve** keeps the input rotation, which can suit upright posts if the source is upright. Check embed depth and exposed corners.

Place test points over level, gentle and steep ground and one beyond the edge. Rebuild, flatten the steep patch, then repeat after reopening. Inspect each position and up axis. A shorter ray or different layer mask can change the result without any change to the guide.

### Place rock formations on a cliff face

Use a separate guide with one knot per proposed site in front of the cliff. For a face looking toward negative Z, cast along world +Z from outside the surface. Restrict hits to current cliff colliders. Disable an upward slope test meant for floors. With **Preserve**, orient the prefab so the base faces into the cliff and part of the mesh sits behind its pivot. Try the installed Rock Formation example for a cluster and Boulder for a single accent.

Before replacing accepted work, check every required site for a hit and reserve the full rotated and scaled rock width around a waterfall. **Drop** can remove a site and shift later choices. After execution check the actual meshes against the water. A valid pivot hit can leave small disconnected rocks floating. Sample each piece along the same ray direction for points behind the face and check that enough of the cluster remains exposed. Move the affected site or adjust the prefab and repeat. Inspect from the approach and the side, then reopen and check again after collision rebuilds.

## Grow moving cover on uneven banks

When a bridge rises above the terrain, define whether the planting must clear its **horizontal footprint** or only the physical deck. For a clear footprint, do the exclusion before projecting to ground.

1. Make a separate open guide in the candidate grid’s plane. Project deck midpoints onto that plane, include the walk-up sections at both ends and use Linear knots for the sampled polyline. Regenerate the guide after moving the route. Keep the original three-dimensional route for the actual deck.
2. Feed a seeded, jittered `GridPointsProvider` to an inverted `SpatialSelectionPointsProvider`. Use a `SplineSpatialInfluenceProvider` bound to the flat guide with no fill, no falloff and a 0.5 selection threshold. For a 1.6-wide route try a 1.35 radius, then check the largest moving parts.
3. Feed the survivors through the [downward raycast](#project-individual-props-and-reject-steep-ground) and use that provider as `FoliageComponent.Source`. Confirm that the ground colliders are current before executing. Check blade count, contact and minimum horizontal distance from the input points to the route.
4. Isolate foliage and check [wind](foliage-motion.md#wind-across-a-patch) over several frames against the entire footprint. On a copy, temporarily shrink the radius to confirm the check detects overlap. Restore and rebuild. Verify still blades from an angle too. Vertical cards can be almost invisible in plan view.
5. For a cost comparison, hold camera and resolution fixed. Warm the scene with no planting, with each pass alone, with both and again with neither. Compare rendered frames and draw calls. In one test the indirect foliage pass visibly added thousands of blades while the reported triangle count stayed unchanged. Record that limitation and measure GPU time separately before making a performance claim.

## Select props by world height

Use a [point domain](forest-path.md#keep-tree-variants-stable) when a scatter rule needs an attribute. Its built-in `height` is the point’s world Y. Move the domain owner to move its grid. A separately positioned scatter consumer should preserve those world poses. Start with one rule, unit scale, no offsets and spawn chance 1.

`ScatterRule.WeightAttribute` multiplies the rule weight by the positive part of the attribute inside `AttributeRange`. Setting it to `height` can select positive elevations, but a range spanning zero still gives zero or negative heights no weight. Tiny positive rounding errors on a rotated grid can qualify. For sites strictly above a plane, choose a positive lower bound appropriate to scene precision.

For a band that includes low or negative positions, write a separate 0/1 attribute. In a synchronous Editor tool, after a successful `domain.Rebuild()` and before executing scatter, use `Gbros.Core.Attributes`, `Gbros.Core.Providers` and `UnityEngine`. Here `rule` is the actual scatter rule and `low` and `high` are world elevations.

```csharp
if (!domain.TryGetHeights(out var heights))
    throw new System.InvalidOperationException("Missing point heights");
var eligible = domain.Data.GetOrCreate(new AttributeId<float>("plantable"));
for (int i = 0; i < domain.Count; i++)
    eligible[i] = heights[i] >= low && heights[i] <= high ? 1f : 0f;
rule.WeightAttribute = "plantable";
rule.AttributeRange = FlatValueProvider<Transform, Vector2>
    .CreateNonSerializeReference(new Vector2(0, 1));
```

Recreate the attribute on every rebuild, including after reopening. Clear a dedicated domain in a finally block after its last synchronous consumer. Check accepted and rejected rows, world positions and up directions. With several rules, the mask affects only the rule that reads it. A second unfiltered rule can populate every remaining site. To keep the band empty for all props, use the same binary mask on a rule with `Exclude` enabled and leave the ordinary prefab rule unfiltered. A positive exclusion weight vetoes that point. Test a point inside and outside the band after restoring the scene.

## Keep domain props after reopening

If props appear briefly and disappear, check again after the Editor finishes opening the scene. The saved children can load before Core executes Scatter against an empty point domain. This happened even with realtime preview off. Compare the source transform, domain positions and generated children separately. After moving the source, Undo or Redo, rebuild the domain **then** execute Scatter. Either step alone can leave every prop in the wrong place. For a manually rebuilt grove, use the [root action](forest-path.md#keep-tree-variants-stable).

For automatic recovery on open, this setup covers one standalone active ScatterComponent using a dedicated PointDomainComponent with built-in attributes and synchronous prefab output. If project scripts are allowed, put this project-owned helper in `PrepareScatterDomain.cs` outside Editor folders.

```csharp
using Gbros.Core.Points;
using UnityEngine;

public sealed class PrepareScatterDomain : MonoBehaviour
{
    public PointDomainComponent domain;

    public void Prepare()
    {
        if (!domain || !domain.Rebuild())
            Debug.LogError("Scatter point domain could not rebuild.", this);
    }
}
```

1. Attach the helper beside Scatter. Assign the **same** domain used by the PointDomainPointsProvider. Keep realtime preview off. Check a manual rebuild succeeds before wiring events.
2. On Scatter under Execution, add persistent listeners to `BeforeExecuted` → helper `Prepare()` and `AfterExecuted` → domain `Clear()`. Set both to **Editor And Runtime**. Preserve existing listeners and check for conflicting work. The cleanup assumes this is the last consumer.
3. Use **Execute** after each edit, Undo and Redo. **Execute Self** bypasses these events. This wiring prepares data when the owner executes. It does not watch transform changes. A failed prepare logs an error and execution can still replace the output. Check the Console and positions.
4. Save a copy, restart the Editor and wait for queued work before checking. Verify positions and count against the edited input. An empty domain after cleanup is expected. Test another edit and restore.

Keep the manual workflow for shared or deferred consumers, or when a script is unsuitable. Custom masks require their own population step before Scatter reads the domain.
