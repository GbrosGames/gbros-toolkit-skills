# Generate an editable prop or reuse a fixed mesh

Use [discovery](discovery.md) to locate Meshes. Read `Meshes/Documentation/manual/mesh-generation.md`. The examples below are project copies of prefabs under `Meshes/Samples/01_ProceduralMeshProviders/Prefabs/Demos`. Start with the requested edit.

| What should change? | Starting point |
| --- | --- |
| Exact block dimensions | `BoxPrimitiveMeshProvider.Size` takes the full positive dimensions. |
| One rock's silhouette | Boulder uses `RockMeshProvider.Shape.Size`. Check the generated bounds because facets affect the result. |
| A group of rocks | Rock Formation uses `RockFormationMeshProvider`. |
| One crystal or a grouped arrangement | Compare Crystal with `CrystalMeshProvider` and Crystal Bundle with `BundleMeshProvider`. Mesh Asset Bundle also shows how to combine existing shapes. |
| A pine's form | Tree Stylized Pine uses `TreeMeshProvider`. Preserve the two material slots for its two submeshes. |
| Only the positions of identical copies | Use an authored prefab or a saved mesh snapshot with [scatter](../skills/gbros-scatter/SKILL.md). Keep a live generator separately if the shape might need revision. |

## Connect and verify one prop

1. Set `MeshComponent.Source` to the mesh provider. For a visible local result, check the MeshFilter, MeshRenderer and material slots. Execute the component or its [owning hierarchy](scene-composition.md). Inspect `MeshComponent.Mesh` and the target filter's `sharedMesh`.
2. For a separate target, bind `Output.TargetMeshFilter` to its filter. Use a distinct filter for each independent generator. Geometry is converted to target space. Moving the target away from the generator can shift local vertices while preserving the world silhouette. A rotated target can have much larger renderer bounds with an unchanged shape. Compare vertices transformed into world space and a collider hit at the same point before correcting the size or adding offsets.
3. For collision, add a MeshCollider to the target and enable `UpdateExistingCollider` on the generator. This option only updates an existing collider. After a height edit, check a ray hit at the same world location. If later stages reshape the mesh, review [surface contact](surface-contact.md) before relying on that hit.
4. For a fixed snapshot, copy the generated mesh into a separate project mesh asset and preserve the matching materials and transform in a prefab. Pointing a second filter at the live output leaves it dependent on the generator. Check the original and the copy side by side, then change only the live shape.
5. Verify the edited mesh, collider and neighboring copy after a repeat execution and after reopening. On a disposable copy disable the generator and check restoration of previous mesh references. A visible old mesh alone does not establish a successful rebuild.

## Change a repeated shape

Keep separate generators where designers need independent shapes. For a finite choice of identical shapes, save one mesh asset per shape in the same local frame. In a 24-rock Editor comparison, switching prepared assets took much less time than regenerating every rock, even with one parent rebuild. Asset creation and saving were outside that timing.

For a copy whose collision should match its visible mesh, assign the selected asset to both `MeshFilter.sharedMesh` and `MeshCollider.sharedMesh`. Changing only the filter can leave the old contact height. Preserve any intentionally simpler collision proxy. For scripted scene prefab overrides, call `PrefabUtility.RecordPrefabInstancePropertyModifications` on each changed component before saving. Reopen, check the selected assets and raycast a changed point. Verify an unselected neighbor stayed put.

To revise only part of a set, create a new mesh asset once and leave the old asset intact. Group the selected instances into one Undo operation. Record both components with `Undo.RecordObjects` before assigning the mesh, then record the prefab overrides. Check Undo and Redo against an unchanged neighbor. This reverses the assignments and keeps the new asset available for Redo.

## Reuse a group in another scene

Save the fixed copies under a parent prefab. Inspect `AssetDatabase.GetDependencies(prefabPath, true)` for the nested prefabs, both mesh assets and material dependencies. A renderer override can still leave the original material and texture library referenced through a nested prefab. To remove that link when a new look is acceptable, create a separate base prefab from the saved mesh, collider and project material. Rebuild the group from that base and check dependencies again. This list describes asset references, not runtime memory.

Place the group at a new position and rotation in a fresh scene. Save and reopen. Check the revised and unchanged shapes, material slots and world-space contacts without the generator present.

For a project transfer, preserve asset GUIDs and include the nested dependencies you have permission to move. A missing mesh can leave every GameObject present with empty filter and collider references. Restore the original asset and matching `.meta` in a disposable copy, reopen and retest before rebuilding. If contact and geometry match but brightness differs, compare project color space under identical lighting before editing materials. Test any project-wide setting change on a copy.
