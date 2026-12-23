# Rivers, shorelines and bank planting

For existing mesh banks, [trace the waterline](#trace-a-waterline-from-a-mesh). For a new river, choose [independent banks](#move-one-bank-of-a-level-river) or a [shared falling course](#carry-a-river-over-a-drop). For [planting around a crossing](#plant-a-bank-around-a-crossing), reserve the approaches before projecting points.

## Carry a river over a drop

Use one open course for both the rock cut and a continuous ribbon. Let the designer edit that spline. Give the fall some forward travel so its tangent never becomes parallel to world up.

1. With SplineAdapters installed, build the [rock volume](volumes.md) first in the source order. Add a child `MetaballSplineSourceComponent` reading the course through `SplineContainerGeometryProvider`. Set its operation to Difference and its execution order after the solid sources. To hide a square upstream water edge, add a final Union rock over the inlet. Check both edge vertices start inside the rock and the water emerges clear of it.
2. On the high shelf try a surface 0.22 below the bank top, a cut radius of 0.94 and a ribbon 2.5 wide. Let the edges extend into the sides. Use the [derived guide](surface-contact.md#reduce-banking-on-a-climbing-walkway) for the water, starting with eight subdivisions per source span. Refresh the guide after each edit. The lower end should enter the pool. Check the center and both sides of the channel against terrain-only hits, including the last supported section before the drop.
3. Check face direction from above on the river and from downstream on the fall. A small height difference across the ribbon can coexist with folded triangles. If the inner edge doubles back, make the bend broader, adjust adjoining handles and align the outgoing segment with the drop. Keep checking both bank edges. More samples alone cannot make a tight bend wide enough. Before adjusting tension on a duplicate, [verify the tangent modes](verification.md#preserve-an-editable-curve). On an AutoSmooth river, moving the knots on either side of the bend cleared folds that persisted after changing tension alone.
4. For a project-owned flowing material, inspect UV0. On a single tested ribbon, U went across each vertex pair from 0 to 1 and V increased downstream. Confirm the ordering on the actual mesh before animating highlights. Verify pool contact, rock collision and the rendered result again after reopening and entering Play Mode.

### Check a bend before rebuilding the banks

For a project-owned preview, copy the course geometry into a separate spline. Build a temporary derived guide and ribbon using the same coordinate frame, width, sampling and orientation as the final water. Give the preview its own mesh target. Check for tiny triangles and faces turning away from the intended surface normal. For a level stream dropping toward negative Z, one useful check was the sign of the triangle cross product dotted with world up plus world back. Choose the reference direction for the local flow and winding. A fixed direction can reject valid faces on other routes.

Move the bend in both directions over the proposed editing range. Compare AutoSmooth and explicit handles at the same knot positions. A handle setup that tolerates a sharper turn to one side can fold sooner on the other. Keep the last accepted course and discard the temporary outputs. A clean ribbon still needs a bank test. After regenerating the terrain, sample the two edges between vertex pairs, inspect the inlet cover and check the pool contact. Test restoring the original bend.

## Plant a bank around a crossing

For individually selectable clumps, use projected Scatter with a ground-level prefab pivot. For dense blades and wind, see [foliage](../skills/gbros-foliage/SKILL.md).

- On a [metaball bank](volumes.md), a directional top layer can give gentle slopes a grassy tint. In a new default layer definition, enable `top.enabled`, set `top.maximumAngle` and adjust `top.surface.tint` and `top.surface.smoothness`. Start with a slightly smaller normal-angle limit on the raycast than on the top surface. A test used 42° for plants and 47° for grass color. Compare the rendered boundary because collider normals and shading can differ.
- For a project-generated planting guide, keep a fixed candidate grid in world space. Apply seeded jitter and yaw **before** filtering so moving a bend does not shift later candidates. In the horizontal plane, reject sites near any segment of the [deck centerline](scene-composition.md#join-a-ribbon-deck-to-changing-banks), including extensions along both approaches. Allow for half the deck width, the plant’s reach and a margin. One 1.6-wide crossing used a 1.36 exclusion radius.
- One way to feed those sites into the raycast is to put each retained point on a dedicated spline as a knot and read only its knots. Do not sample connecting segments. Rebuild the banks first. Check the actual chunk colliders are on the intended ground layer after each rebuild, then project the sites. Use **Preserve** for upright yaw-only inputs and **Drop** for misses and steep slopes.
- Raise one bank. Verify the other bank’s positions stay fixed. Move a bend, then check the new and vacated strips. Compare the player radius with the horizontal distance from each walking lane to the nearest plant renderer bounds, including after opening and entering Play Mode. Inspect actual silhouettes when leaves move.

### Place lamps on the two approaches

For posts beside the stairs with a clear span between them, use a level, open guide along the deck center and extend it along both approaches. A linear guide at identity makes distances easy to check. Keep its plane horizontal so the posts stay upright.

1. Make two `AlongSplinePointsProvider` entries on the same guide. For a pair of lamps per end, set `DistributionMode` to `EvenlyAlongSpline` and `PointCount` to 2. Choose a lateral offset that clears treads, rails and the widest part of the lamp.
2. Measure the guide length L after every edit. For stations a and b measured inward from each tip, use `RangeStart` and `RangeEnd` of a/L and b/L on the first stretch, then 1 − b/L and 1 − a/L on the second. Require both intervals to fit on the approaches without overlap. Old fractions can slide lamps along a stationary approach when a distant bend moves.
3. Join the entries with `UnionPointsProvider.Sources`. Use the union as the input to a downward `RaycastPointsProvider` on the bank layer. Preserve the upright orientation, drop misses and check all four bases against the intended bank. Reserve space around each accepted base before placing plants.
4. Reopen and check in Play Mode. If the lamps look right but masked rays miss, compare direct bank collider rays at the same positions. Check the [regenerated chunk layers](volumes.md#when-bank-plants-vanish-on-play) before changing any lamp position.

### Group plants into stable patches

For clusters of flowers among low and tall leaves, feed the raycast source into a PointDomainComponent and use PointDomainPointsProvider on Scatter. In project code, rebuild the domain and sample a fixed noise field at each projected world XZ. Assign high values to flowers, low values to tall leaves and the rest to low cover. Adjust the field scale for patch size and the thresholds for abundance.

Write one [binary attribute](surface-contact.md#select-props-by-world-height) per type, with exactly one positive per site. Give each prefab rule its own matching `WeightAttribute` and range 0–1. Use fixed scale and preserve the site yaw. Move the approach and compare each surviving location’s mesh. The pattern stays anchored to the world when the route moves.

Expose **density** separately from patch size and flower threshold. For each candidate, hash its world XZ rounded to a fixed grid finer than the site spacing. Compare that stable fraction in [0, 1) with density. Give rejected sites zero in every rule mask. With no fallback rule, lowering density removes a subset while preserving the other meshes. Counts are approximate. Test zero, Undo and restore. For manual tools, reapply planting after each edit or Undo. Reuse ground only while upstream inputs and collision remain valid.

For synchronous startup, give one script responsibility for bank generation and placement. Disable competing startup calls. Check collision, sync physics, rebuild the domain, populate the masks, then execute Scatter. Clear the domain after its last consumer. A saved Editor layout alone left a tested crossing bare on Play.

## Trace a waterline from a mesh

With Mesh Adapters installed, use `SplineShrinkWrapComponent` for a horizontal slice. Assign a readable MeshFilter to `TargetMeshFilter` and a dedicated SplineContainer to `OutputContainer`. Set `height` to (water surface Y − world bounds minimum Y) divided by world bounds height. Reject flat bounds and levels outside the mesh. Use the actual top of the water, which may sit above its pivot.

The default convex hull bridges recesses. Choose `DetailedSplineShrinkWrapContourStrategy` for inlets. For a chunked bank, wait for publication. In project code, combine all visible bank submeshes in a temporary readable mesh at identity using each source’s local-to-world matrix. Recalculate bounds. Exclude water, plants and other banks. Release the temporary mesh after copying the result.

Inspect every loop, including islands and holes. Compare against triangle intersections at both low and high water. In a tested build, XZ coordinates landed on a 0.01-unit grid. Lowering simplification alone did not remove it.

If that grid is too coarse, test a uniformly enlarged scratch mesh and output together about the origin. Keep normalized height fixed and offsets zero. Read **local** knots in the original coordinate frame. Verify again after shape changes. In one bank test, tenfold scale improved the initial fit but returned no contour after moving a rock. Unit scale still returned a loop. Treat missing sections as a failed update when triangles cross the plane. Preserve the previous lines and placement, flag them as stale and check any alternative against the edited mesh before accepting it.

For a stylized edge, draw a wide shallow-water band and a narrow foam line just above it with separate looping LineRenderers. Follow the linear section knots. With TransformZ alignment, check which side is visible from above. In a horizontal test the transform’s forward axis needed to point down.

Test **intermediate levels** in both directions. A bank with one loop at low and high water split into two partway up. Read every closed spline independently. Reuse a pair of renderers per loop and clear and disable surplus lines when loops merge. Save, reopen and repeat in Play Mode. For costly sections, refresh on a committed edit.

When water rises, recompute the section and [plant masks](#group-plants-into-stable-patches). Reject terrestrial sites below the new water level plus a dry margin. Lower the water and verify that the same plants return. In Play Mode [check again after old instances leave](volumes.md#check-planting-after-runtime-edits).

### Preview repeated water-level edits

Start with a full rebuild at the lowest permitted level. For a fixed bank and plain decorative clumps, keep that settled set and toggle each MeshRenderer according to the new dry cutoff. Count visible clumps. Hidden objects still exist. Use full placement when collision, gameplay or object removal matters.

For expensive slicing, make a temporary copy containing only triangles that can reach the entire allowed range. Drop a triangle only when **all three** vertices are below the padded minimum or all three are above the padded maximum. Keep crossing triangles even if every vertex lies outside. Retain the original bounds for height normalization. A project script can pass this readable copy to `SplineShrinkWrap.Wrap` with the original bounds, plane and transforms.

Snapshot inputs when the bank publishes. For sphere sources include their identities, active states, world transforms and radii. A radius edit and a moved rock both left an old bank reporting ready. Check [ground dependencies](volumes.md#refresh-only-the-planting-that-changed), site poses and planting controls before reuse. Invalidate on any upstream edit. Release the copy on disable or full rebuild. Compare against full regeneration in both directions, including loop splits, surviving meshes and visible poses. Measure setup and repeated edits separately before deciding how often to refresh.

## Move one bank of a level river

When a designer wants to reshape one bank without moving the other, let two independent land volumes overlap a continuous, level water ribbon. The visible width comes from their intersection. Keep a separate control for each bank and a fixed water level. Use a [shared course](#carry-a-river-over-a-drop) for a falling stream.

For slow edits, use a [separate coarse preview](volumes.md#preview-a-bank-at-lower-resolution). Restoring the original resolution on the same bank can leave missing ground hits even when every ribbon edge passes.

Check collision on **both** final banks before accepting a curve edit or running placement, including at startup. If a chunk fails, keep the proposed controls separate from the last accepted curves and leave the existing plants alone. The land may already have changed. Rebuild and verify the ground before retrying or saving.

1. For each bank, give a separate chunked `MetaballMeshComponent` a child `MetaballSplineSourceComponent` reading its open bend spline. Add solid masses behind the rim. One flat reach used an 8.2-wide ribbon at Y zero and a radius of 2.35 along rims centered at Y −1.52. Tune against the actual slopes and bend range.
2. After publishing collision, sync transforms and query only the generated ground. Sample **both ribbon edges**, including endpoints and between generated cross sections. Require ground above water there and an open channel down the middle. An exposed edge means the water ends before the shore. Widen it, constrain the bend or restore the last accepted curves and rebuild. Verify the repaired geometry before replacing planting.
3. Use project code to find the visible shoreline. On a straight reach along Z, step outward from midstream at each desired Z until a downward ray first finds land above water. Place wet rocks around that crossing. Move trunks inland and query ground again. This assumes one crossing per side. Inspect islands, overhangs and tight loops separately.
4. Filter [stable planting candidates](#plant-a-bank-around-a-crossing) by ground height at the center **and around the footprint**. For one upright clump, require more than 0.08 above water at the pivot and 0.03 at twelve points on a 0.34-radius ring. Adapt to the prefab, scale and wind. Project accepted sites through Scatter. Check actual leaf extents over dry ground, including after a bend moves.

Keep the last accepted spline geometry separate from pending edits. A project rebuild command can restore the curves after a failed edge check. Test a valid edit, an excessive retreat and a fresh reopen. Saved plants can still be present when the generated water mesh is missing. Rebuild the water, land and collision before placing details. Compare the opposite bank, moved details and vacated strip. These checks and recovery steps require project logic.

For an explicit Editor command, treat **Undo and Redo as new proposals**. Undo can restore the bend while trees and stones still show the last accepted layout. Redo can resurrect a rejected control even after recovery. Reapply the same validation after each history operation and before saving. Compare the control, accepted curve, actual waterline and one tree on each side.

For Play Mode with saved poses and sites, give one project component startup responsibility. Disable competing `ExecuteOnStart` calls on the generators it owns. In `Start`, execute the ribbon and both banks, verify collision readiness and assign the intended ground layer to enabled chunk colliders. Call `Physics.SyncTransforms()`, execute the prop meshes, then run Scatter. Repeat once and compare plant pivots with independent ground hits. A tree or clump can render while the bank beneath it is missing. For runtime bend edits, also recompute shore anchors and candidate sites before using them.
