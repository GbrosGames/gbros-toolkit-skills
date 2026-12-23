# Choose the owner of each operation

Use the installed sample to check the actual provider settings. A provider belongs in a compatible field. Add the executable component to the GameObject.

| Designer’s intent | Starting point | Tradeoff and local check |
|---|---|---|
| Move knots directly | Author a Unity `SplineContainer` and bind a GBros consumer to that boundary | Preserves hand edits. Check which spline the consumer reads and avoid generators that overwrite the authored container. |
| Derive a path from points or a shape | Splines `SplineFromPointsComponent` with a point provider in `Source` and a dedicated target resolved by `OutputContainer` | Edit the source. Generation replaces target content. In `Samples/02_BuildSplineFromPoints`, inspect `Prefabs/Star.prefab`. Check the populated spline’s knot count, closure and position after execution. |
| Join spline endpoints | Splines `SplineKnotConstraintComponent` | Check [joined paths](plots.md) for driver direction and world alignment. |
| Divide an area around a courtyard | Splines `SplineBooleanOperationsComponent` then `SplineDistributionComponent` | Verify [plot coverage](plots.md) after changing a weight or moving a hole. |
| Blend volumes into one surface | Meshes `MetaballMeshComponent` | Compare [resolution and collision](volumes.md) after moving a source. |
| Fill a closed boundary | Meshes `MeshComponent` with `PolygonMeshProvider` as in the Splines Mesh Adapters product’s `Samples/01_AreaToMesh/Prefabs/Area to Mesh.prefab` | Check the [fill provider chain](scene-composition.md#choose-a-fill-or-a-ribbon) even if the sample is absent. Inspect the generated surface after moving a knot. Use the hole example when the input includes an interior loop. |
| Draw a strip along a path | Meshes `RibbonMeshProvider` reading Splines `SplinePathsProvider` | Check the [ribbon binding](scene-composition.md#choose-a-fill-or-a-ribbon) and move a bend. |
| Generate a stone or a cluster | Meshes `MeshComponent.Source` with `RockMeshProvider` for a single shape or `RockFormationMeshProvider` for grouped shapes | See [procedural meshes](procedural-mesh.md) for materials, collider updates and fixed copies. Compare silhouette and triangle count at the viewing distance. Inspect `Samples/01_ProceduralMeshProviders/Prefabs/Demos/Rock Formation.prefab`. An authored prefab is appropriate when exact art direction matters. Shape generation alone does not distribute objects along a path. |
| Grow a verge or meadow | Foliage `FoliageComponent.Source` | Follow [foliage](../skills/gbros-foliage/SKILL.md) for shared render parts and point inputs. |
| Confine plants to a painted layer | Textures `TextureMaskPointsProvider` | Sample [painted coverage](painted-coverage.md) after the painter rebuilds. |
| Keep a trail clear | Spline influence and inverted selection | Follow [forest path](forest-path.md) for separate crown and ground cover clearances. |
| Vary one surface or project a marking | SurfaceLayers or MeshAdapters | Check [surface layers and decals](surface-layers.md) for shared material ownership and renderer support. |
| Follow changing terrain | MeshAdapters `AlignSplineOnMeshComponent` | Check [surface contact](surface-contact.md) for sample density, projection range and collider timing. |
| Cut a window through a wall | Meshes `MeshBooleanComponent` with separate source and result | Check [architectural openings](architectural-openings.md) for cutter height, build order and real clearance. |
| Keep frames aligned to wall openings | Two matching scatter branches and a boolean difference | See [window trim](trim.md) for midpoint placement and execution order. |
| Generate a pitched roof | MeshAdapters `SplineStraightSkeletonComponent` | Check [roof generation](roof.md) for overhang, eave height and projected offsets. |
| Keep a doorway grounded as a cottage grows taller | Separate door and window selection with one shared height provider | See [doors and shared height](doors.md) for extrusion direction, window lift and roof contact. |
| Rebuild several dependent operations | Core `EmptyExecutableComponent` with executable descendants | Useful for a shared rebuild scope. A single independent generator can execute directly. Check that editing one owner leaves unrelated outputs alone. |

For a mesh, inspect the resolved `Output.TargetMeshFilter`. In the tested configuration the default targets the same object. Supply a renderer and compatible material for visible output. `UpdateExistingCollider` can update an existing MeshCollider on the target. It does not create one. Only enable collision when needed and check the collider mesh after rebuilding.
