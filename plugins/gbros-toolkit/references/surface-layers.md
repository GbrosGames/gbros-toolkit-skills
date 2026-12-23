# Shared surfaces, local variations and projected decals

Use [installation discovery](discovery.md) to check which modules and render pipeline are available. Work on project-owned copies. Preserve the existing renderer materials and property blocks.

## Change the surface itself

For generated URP surfaces, [check the built player](verification.md#check-generated-surfaces-in-a-player) for a missing shader or a lost top-to-side transition. Compare the same camera in Editor Play and on the target graphics API.

Inspect `SurfaceLayers/Samples/01_RuntimeSurfaceLayers/Prefabs/Runtime Layered Monoliths.prefab` and `SurfaceLayers/Documentation/manual/surface-layers.md`.

- For a family of objects, assign a common Surface Material via `SurfaceLayerRendererComponent.materialSource`. Point `targetRenderer` to the intended MeshRenderer. The Central Monolith and Left Sentinel share a set. Edit the shared set only for changes intended to reach every consumer.
- For one variation, open Local Overrides on that consumer. Select the layer and enable just the property being changed. The Left Sentinel overrides Top → Maximum Angle on layer 0. Disable the override to inherit again. A directional top treatment on a single mesh can live within layer 0.
- Rebuild after the target exists. This component executes in AfterDecorate. Inspect the edited object and a sibling from the same camera. Disable the component and check that original materials and any preexisting property blocks return. Repeat the material check after reopening.

### Choose what should inherit a tint

For static meshes that should look alike, assign the same project-owned direct Surface Layer material to their renderer slots. Edit Base Tint on that material. Duplicate the material for a finish that should evolve independently.

For a local variation that should still follow other properties, set the renderer on `SurfaceLayerRendererComponent`. For a **single direct material** in a project script, use `SurfaceLayerMaterialDefinitionValueProvider.Create(shared)` as `surface.definition`. Enable only `Overrides.Base.Tint` on that provider and supply its color value. Leave the set source unused. Disable that override to inherit Base Tint again. With live preview off, executing the mesh alone left the previous tint visible. Execute the surface component and compare a direct sibling, an inheriting sibling and the local variation.

**Check the fallback after saving.** Record the original material slots separately. In a saved test scene, a component left enabled displayed its generated finish correctly after rebuilding, yet disabling it after reopening exposed an empty renderer slot. In a copy, disable the component, restore any missing original assignment and save with the component disabled. Reopen, enable and execute it, then disable again to verify restoration. This control changes startup behavior. If the component must start enabled, keep the original asset reference available for explicit recovery and test the delivered startup state.

For a **single-slot** runtime switch, a project component can serialize the original material reference and intended renderer before the first binding. After disabling the surface component, verify that it still targets that renderer, the slot count is still one and the slot is empty. Only then restore the saved material with `sharedMaterials`. Leave a newly assigned material alone. Re-enable and execute the surface component, then disable again to verify the fallback. Compare both states in Play Mode. A correct startup image alone can hide a missing fallback.

## Keep an extruded wall finish after reopening

If an edited wall reverts to its original finish, check the producing modifier. In a copy of the Wall Openings sample, a renderer material assignment survived repeated execution but the brick finish returned after reopening and rebuilding. A roof-only camera missed the change.

Trace `MeshComponent.Source` through the `MeshPipelineProvider` to the wall’s `ExtrudeMeshModifier`. Inspect its `surfaceLayers.Source` for a shared Surface Material. Preserve the existing set if other faces or objects depend on it. On a new, independent extrusion that needs only one local coat, this setup uses `Gbros.SurfaceLayers`, `Gbros.Core.Providers` and `UnityEngine`.

```csharp
var coat = SurfaceLayerDefinition.CreateDefault();
coat.tint = new Color(.53f, .31f, .14f);
coat.smoothness = .04f;
var settings = new SurfaceLayerSettings();
settings.layers[0].definition =
    FlatValueProvider<Transform, SurfaceLayerDefinition>.CreateNonSerializeReference(coat);
extrusion.surfaceLayers = settings;
```

This replaces the entire layer configuration. Use it only where that replacement is intended. Execute the wall, save a copy, reopen and execute again. Compare a side or angled view under fixed lighting. For a boolean wall, check the visible cut result and cap materials separately.

## Add a marking over an existing surface

Check `MeshAdapters/Documentation/manual/decal-projection.md` and `MeshAdapters/Samples/07_SplineDecalProjection/Prefabs/Spline Decal Projection.prefab`.

1. Verify URP and the Decal renderer feature on the renderer used by the active camera and quality level. Ask before changing shared pipeline settings.
2. Keep a closed spline under Authoring. Bind it to `SplineDecalProjectorComponent.splineContainer` under Generated. Assign a compatible decal `sourceMaterial` exposing the configured `maskTextureProperty`. Execution assigns a mask to a material clone on a DecalProjector. Leave the receiving renderer's material in place.
3. On curved ground, inspect the projector volume from the side. Adjust `verticalOffset` and `projectionDepth` to cover the intended elevations. Check adjacent geometry for spill. Moving the receiver alone can break alignment.
4. Toggle the generated DecalProjector to compare the underlying surface and marking. Move one knot, rebuild and verify that the marking changes. An old projection can survive a missing source material. Check the current inputs and mask before accepting a visible decal as evidence of a successful rebuild.

### A white footprint with the right shape

Inspect the material resolved by the projector component. In the **Spline Decal Projection** prefab, the Grass and Sand names can both resolve to the same generic material. On the sample shader, `BaseMap` supplies color and `MaskMap` receives the generated footprint.

On a project-owned copy, assign the sample's `Materials/Decal Grass.mat` to **Source Material** and execute. Check that the generated material has the grass base texture and the current mask. Compare the same camera with the projector off and on. Expect green inside the footprint. Move one knot and check the new edge and the vacated area. Leave the receiving surface and the shipped materials unchanged.

For Editor tools, check native allocation warnings when removing a projector. In batch Edit Mode, destroying an executed sample instance left persistent allocations at shutdown. Repeated execution on one component gave the same warning count as a single execution. Avoid creating a new projector for each preview edit. Verify cleanup separately in Play Mode.
