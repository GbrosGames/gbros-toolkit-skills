---
name: gbros-foliage
description: Grow grass, wildflowers or dense ground cover in Unity with Gbros Foliage. Use for spline verges, planting on painted texture layers, filtering plant points by coverage, adding wind or trampling, and diagnosing missing blades or persistent footprints.
---

# Grow editable ground cover

Choose the input by asking what the planting should follow when the designer edits the scene. For individually selectable prefab trees, rocks or markers, use [scatter](../gbros-scatter/SKILL.md).

Use [installation discovery](../../references/discovery.md) to locate Foliage and the modules for the requested input. Check `Foliage/Documentation/manual/foliage.md`. Work on a project-owned copy and preserve the original assets. If an optional sample is absent, inspect the installed types and existing bindings.

For ground cover beside a trail through trees, use [forest path](../../references/forest-path.md) to give trees and plants different clearances. [Measure visible overhang](../../references/painted-coverage.md#measure-visible-overhang) when leaves reach into the trail or a top view looks empty.

For moving grass or footprints that persist, follow [wind and trampling](../../references/foliage-motion.md).

## Connect the input

- **Sloping banks.** [Exclude a crossing in plan view before projecting to ground](../../references/surface-contact.md#grow-moving-cover-on-uneven-banks). Check moving tips and both approaches.
- **Path or verge.** Inspect `Foliage/Samples/01_SplineDrivenFoliage/Prefabs/Foliage Wildflower Verge.prefab`, including inherited settings. Trace `Authoring/Spline Path` to the `AlongSplinePointsProvider` on `Generated/Foliage`. Bind the provider to the intended spline and tune point spacing. Keep the spline editable. Leave sample interaction props out of the result unless requested.
- **Painted meadow.** Follow [painted coverage](../../references/painted-coverage.md). Generate candidates across a flat area or filter an existing point stream. Check the blended edge and the spaces between patches.
- **Existing points.** Reuse the provider that already owns placement and exclusions. Verify its output in the foliage transform's context before adding another placement step.

## Configure and verify the renderer

1. Assign the point provider to `FoliageComponent.Source` in C#. The manual calls this input Points. Preserve the sample's `CullingCompute` binding even with `EnableCulling` off. Provide at least one enabled entry in `Parts` with a working mesh provider and compatible material. Multiple parts can share the same positions, as with leaves and flowers.
2. Follow [scene composition](../../references/scene-composition.md) to rebuild upstream inputs before foliage. Execute the owning hierarchy once. Compare `BladeCount` with the supplied point count. Two parts at one point still give one blade record. Counting child objects won't measure coverage.
3. For zero records, inspect the source, compute binding and enabled parts. For positive counts with invisible plants, inspect the material, scale, camera and culling settings. Use `FoliageContentBoundsValueProvider` with the component in `Sources` to locate generated content.
4. Move one knot or paint source. Inspect the old and new locations from the same camera after one rebuild. Restore the input, repeat and reopen the saved scene. Follow [verification](../../references/verification.md) and report separately what regenerated and what was visible. Test wind and trampling separately if requested.
