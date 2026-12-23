# Cut an editable window through a wall

Use [discovery](discovery.md) to find MeshAdapters, Meshes and Splines. Inspect project-owned copies of `MeshAdapters/Samples/05_MeshOperations/Prefabs/Wall Base.prefab` and `Wall Openings.prefab`. See `Meshes/Documentation/manual/mesh-boolean.md` before choosing a boolean backend.

For one centered window per straight segment, use [synchronized trim and cutters](trim.md). For an independently placed window, follow the steps below. Both arrangements can share the footprint with a [pitched roof](roof.md).

For a walk-through opening, see [doorways and shared height](doors.md).

## Separate the wall, cutter and result

1. Keep the wall path editable. Trace the base `MeshComponent.Source` to its `MeshPipelineProvider`. In this example a `SplineWallSurfaceProvider`, extrusion, boundary caps and normal recalculation produce a wall with thickness. Confirm both faces exist before cutting.
2. Keep the uncut base MeshFilter as the input to `MeshBooleanComponent.Source` via `MeshFilterMeshProvider`. Use Difference with a separate output MeshFilter. The sample uses Binary Space Partition. Hide the base renderer so it cannot visually fill the opening.
3. For an individually editable window, create a dedicated authored cutter group outside scatter output. Put a closed box mesh under it with its renderer hidden. Check world-space height, align to the wall and extend the box through both faces. Keep it clear of the opposite wall. Leave the MeshFilter available to the boolean.
4. Bind `MeshBooleanComponent.Sources` to a `MeshFiltersCollectionProvider` whose `Sources` is a `MeshFiltersProvider` targeting that group in Child mode. On a copied sample, retarget the existing collection and disable the unused Doors scatter branch if replacing all generated cutters. Preserve any other required openings.
5. Execute the [owning hierarchy](scene-composition.md). Check that all cutter meshes exist **before** the cut. In the example the boolean runs in Edit and scatter in Decorate. A later scatter rebuild can replace children or leave the boolean reading an earlier layout. Inspect cutter bounds and group membership on both first and second execution.

## Prove the opening

Look through the opening from an angle. Test short segments across the wall thickness through its center and corners, then test adjacent solid material. Use mesh triangles or an updated collider on the result only. A long ray can hit the far wall. Move the cutter along the wall and regenerate once. Its old position should be solid again and the base unchanged. Move a different footprint corner, repeat, save and reopen. A free-standing cutter needs a new alignment check whenever its supporting wall moves.

## Shape and finish an opening

For a round window or arch, replace the box with a closed prism. Give the profile consistent winding, reverse the opposite end and join every edge. Extend the foot of an open arch below the wall. Keep the profile, its placement along the segment and its height above the base as project controls. Fit any visible stonework from those same controls. After a footprint edit, rebuild the wall, realign the cutters and trim, then run the cut. Check the backs of the trim against the finished surface.

For a contrasting finish inside the cut, inspect the Boolean's Caps settings. In the BSP example, `SourceAndBooleanMeshes` alone left a single wall finish with hidden cutters. Enable caps, select `AppendCapMaterial` and supply the reveal material through `Caps.CapMaterial`. Check the base renderer's material before cutting. Verify the added material slot **and** the triangles assigned to it around each opening after a full rebuild.

Sample just inside and outside the intended rim at several angles. Allow for the straight edges between profile points. If the short tests pass and the window looks solid, trace the full view ray. For a required sightline across a courtyard, project the opening onto the opposite wall along the viewing direction. Align a separate cutter to that wall, allow for obliquity and wall thickness, and recheck corner clearance. Test the rim from both ends and compare a solid patch above the arch. A clear frontal view can still close at an angle.

## Make a static doorway passable

A hidden wall can still block physics. On a working copy, trace the uncut source and the finished boolean output separately.

1. If the source has a collider across the doorway, confirm what depends on it. If it is redundant, disable it for passage. Preserve the source MeshFilter for the boolean. Keep cutter boxes out of gameplay collision.
2. On the finished output MeshFilter's GameObject, provide a non-convex MeshCollider for a stationary wall. Execute the complete owner and verify the enabled collider's sharedMesh matches the cut mesh. Recheck after moving the doorway. A convex hull spans the opening.
3. Put intended pane, jamb and open leaf colliders on the project-owned visible prefabs so regenerated instances carry them. Check the glazing stops a ray through the window even though the cut wall leaves the center clear. Check floor support separately.
4. Synchronize transforms for immediate Editor queries. Test the cut collider with short rays from both sides through the doorway and against the header and jamb surrounds. Then check **all** relevant colliders with a capsule matching the user’s character. Check for initial overlap before sweeping from each side. Include off-center approaches and identify the object behind any hit.
5. Move the doorway far enough to leave the old center solid. Execute, repeat the physics checks and reopen. A passing capsule test covers only the tested dimensions and route. Verify actual controller movement, stair traversal and navigation separately when required.

### Test the approach with the intended character

In a Play Mode copy, try the actual controller from both sides at the center and slightly off center. Compare against an adjacent solid wall. If using `CharacterController.Move`, measure displacement and side contact. Check ground support throughout. Start at the foot of the steps as well as on the landing.

If the doorway works from the landing but the character stalls below it, compare riser height with the controller’s step offset. Preserve the game's movement settings while testing the geometry. For example, a 0.60 rise with three 0.20 steps blocked a controller with a 0.15 step offset. Five 0.12 steps within the same footprint allowed that controller through. This shortens each tread. Recheck the silhouette, usable footing and full route in your scene.

Walk back down before accepting the stairs. Count consecutive moves without `CollisionFlags.Below` and check `isGrounded` immediately on arrival, before any extra settling moves. A controller can reach the right horizontal position while still airborne. Verify the lower landing has a collider and check the vertical displacement supplied to each move against the drop over that distance. In the five-step example, moving 0.05 forward and 0.02 down lost contact for 28 consecutive moves. Use the actual game's gravity and movement cadence for acceptance. A stronger downward move in a test copy can isolate the cause.

### Compare step colliders with a continuous slope

For a fixed approach, keep the visible stairs and try an inclined BoxCollider on a separate child of the movable entrance. Align its upper face with the lower and upper walking surfaces, account for half the box thickness along its rotated normal, and close any remaining gap at the landing. Disable the competing tread colliders in this version. Keep the two wall colliders on their Boolean results. Rebuild and check both openings in Play Mode.

Hold the movement code fixed. Walk uphill and downhill at the center and near both sides, at several movement intervals. Check side hits, lost support, final position and the character base relative to the **visible** treads. A slope can keep contact continuous while making feet hover or sink. In one three-step approach the controller reached both destinations on the individual steps but briefly lost contact going down. A sloped support kept it grounded with the base up to 0.119 units above the visible steps. Review the actual animation before choosing either treatment.
