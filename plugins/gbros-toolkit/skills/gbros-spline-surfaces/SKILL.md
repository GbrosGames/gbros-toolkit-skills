---
name: gbros-spline-surfaces
description: Build or repair GBros Unity surfaces from spline outlines, including path ribbons, rivers and waterfalls, bridge decks, straight skeleton roofs, raised platforms, rocky shorelines, cliff rims and details attached to an editable boundary. Use for banked paths, gaps, recessed fills or edges that stay behind after an edit.
---

# Fit a surface and its edge to one outline

For a bridge over changing ground, [join the deck and banks](../../references/scene-composition.md#join-a-ribbon-deck-to-changing-banks).

For water crossing a cliff edge, [cut a channel and check the waterfall](../../references/riverbanks.md#carry-a-river-over-a-drop).
For a level river with independently editable banks, [check the waterline and planting](../../references/riverbanks.md#move-one-bank-of-a-level-river).
For a mesh that already meets flat water, [trace the actual intersection](../../references/riverbanks.md#trace-a-waterline-from-a-mesh).

For unwanted roll on a rising walkway, [check banking on bends](../../references/surface-contact.md#reduce-banking-on-a-climbing-walkway).

For trails over changing terrain, [align the path and check both edges](../../references/surface-contact.md).

For a courtyard, [keep the inner roof opening clear](../../references/roof.md#keep-a-courtyard-open). For a roof above an inside corner, [check the notch and ridges](../../references/roof.md#check-an-l-shaped-roof).

For windows, arches, colored cut faces or a clear sightline through two walls, follow [architectural openings](../../references/architectural-openings.md).

Start with the intended cross section. Is the surface flush with the rim, intentionally recessed, or open in the middle? For an existing scene preserve the authored shape, materials and unrelated objects. For advice alone, explain the relevant checks without editing.

## Build one working section

1. [Locate the installed products](../../references/discovery.md). For a dimension-driven plaza without Toolkit Splines, [share a polygon between the fill and border](../../references/scene-composition.md#share-a-polygon-between-a-fill-and-a-border). For a simple fill or ribbon, check the [provider chain](../../references/scene-composition.md#choose-a-fill-or-a-ribbon). If installed, inspect Splines Mesh Adapters `Samples/01_AreaToMesh/Prefabs/Area to Mesh.prefab`. For an intentional interior loop inspect the adjacent `Area Mesh with Hole.prefab`. Keep the customer's source spline editable. When another generator owns the outline, edit its inputs.
2. Use the [shared spline bindings](../../references/scene-composition.md) for the outputs the user wants. Trace the fill from `MeshComponent.Source` through `PolygonMeshProvider.Source` and `SplinesPolygonProvider.Source` to the boundary. For continuous rock use the cliff example from Meshes Spline Adapters. For separate stones use a placement provider that reads the boundary. A stone shape alone cannot follow a knot.
3. Execute one owner. Before duplicating it, inspect the intended camera and a low side view. Compare the surface and cliff at the same point along the edge. For a flush top, estimate the vertical gap there in world space. Check the local up axis, transform scale and base offset before changing the fill offset or cliff height. A single global offset may fail on sloping terrain. Check a bend and a second elevation.

### Example for a flat rocky shelf

Start from an instance of the closed cliff sample. Retain its authored path, local execution owner and listener. Add a sibling fill under Generated and target the existing path explicitly. With level knots, upright unit-scale transforms and a common origin, begin with `PolygonMeshProvider.Settings.VerticalOffset` near `CliffMeshProvider.Shape.Height`. Use `Shape.Depth` to adjust the width of the rock band separately. Inspect the joined top at the intended viewing distance. If raised facets poke through the fill, adjust the offset by a small amount relative to the relief and check for a floating edge from the side.

After generating a cliff, let the Editor advance several frames and check the log. The installed open and closed cliff examples produced visible meshes and [temporary allocation warnings](../../references/core-diagnostics.md#check-native-allocation-warnings) in batch tests. Record any warning before enabling frequent regeneration.

## Add a lower shoreline

For a level island, keep the cliff and top bound to the artist's closed spline. Add a second `MeshComponent` with its own filter and sand material. In its `PolygonMeshProvider`, use a `SplinesPolygonProvider` reading an `OffsetSplinesProvider` on that same outline. This produces a full lower surface beneath the plateau. It works for a visible beach where a walkable slope or a hollow underside is unnecessary.

- At path elevation zero, try `SplineOffsetSettings.Default` with ProjectOnPlane, AlwaysClosed, Polygon end type, Round corners, Linear tangent override and OffsetDistance 1.15. Pass it through `SplineOffsetSettingsValueProvider.Create`. With water at 0.23, try the lower polygon's vertical offset at 0.30. The visible width depends on how far the cliff extends past the line.
- For shoreline stones, use [scatter](../gbros-scatter/SKILL.md) with `AlongSplinePointsProvider`. Check the side on a short stretch before filling the loop. Left was outside on a clockwise XZ outline viewed from above with positive Z up. Recheck after reversing it. Try a lateral offset near half the beach width and place the stone bases slightly into the sand.
- For a grove on top, filter a fixed grid with `SpatialSelectionPointsProvider` using a spline influence with FillInside enabled and a small radius. Feed that result into a second inverted selection with FillInside disabled and a radius larger than the largest crown. Use a hard cutoff for both. Lift the retained points to the actual top elevation. For multiple prefabs, check [variation after edits](../../references/forest-path.md#keep-tree-variants-stable).

If the stones read as a continuous curb, lower scatter `Settings.SpawnChance` to open stretches of sand. Inspect adjacent survivors too. Reducing the count can leave the deepest overlap intact. Try smaller stones and vary their distance from the cliff. For example, on a 1.15-wide offset try spacing 0.57, lateral offset 0.53, `RandomLateralOffset` 0.23, spawn chance 0.62 and final stone radii 0.13–0.43. Adapt these to the exposed sand and actual prefab bounds.

Move one bend inward and another outward. Tree counts can stay constant while sites change. Match survivors by position and compare prefab and scale. For stable variation, put the full grid in a point domain **before both selections** and rebuild it before scattering.

Check usable land near the edge and inspect tight inlets for merged offsets. For uneven stones, raycast down from above both the pivot and the lowest transformed mesh vertex against the regenerated sand alone. Verify that the low point reaches just into the sand. Inspect from a low angle for overhangs and compare a separate island after regeneration.

## Diagnose the visible result

| Symptom | First check | Next action |
| --- | --- | --- |
| The center appears empty | Inspect the fill's mesh, renderer and bounds with the edge temporarily hidden in a working copy. | If the fill exists below the rim, correct the cross section. If absent, trace the populated closed spline and execute its owner. Check winding if visible from only one side. |
| Land, edge and background blend together | Compare individual renderers with the combined camera capture. | Check material slots, shader compatibility and lighting. Preserve relief and shadow detail when restoring contrast. |
| Small gaps appear along bends | Compare the sampled fill contour with the edge in plan view. | Change one sampling setting and compare the same view. Check the installed provider's precision semantics before choosing a direction. |
| Dragging a knot stalls the Editor | Check which branches rebuild and time the expensive component. | Narrow the listener scope first if neighbors rebuild. For a costly procedural cliff, compare a coarser face cell size at the same scale and retain it only if the silhouette and relief hold up. |

## Check the saved result

In a disposable copy, move a knot near a visible detail and allow queued Editor work to finish. Compare both the surface and edge against their previous positions and check an unrelated branch. Pair outputs by owner and source reference. Separate object searches can return different orders.

After Undo, check both the knot and the two generated meshes. If the knot returned but the meshes still show the edit, execute the local owner once and compare again. Report a manual recovery separately from automatic Undo.

Follow the [verification checks](../../references/verification.md). Restore the test edit and reopen the saved scene before capturing the delivery view. State which changes ran automatically, which needed Execute and what remains unobserved. Include the full hierarchy path to the control.
