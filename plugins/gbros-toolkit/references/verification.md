# Verify the delivered scene

Choose the checks that match the requested behavior and available tools.

**With files only**, inspect the scene entry point, serialized provider types, object references, input counts and target bindings. Separate expected behavior from observations. Give the user a specific control to move, expected visible change and recovery action. A script containing a generator or a saved scene path cannot establish that geometry was produced.

**With Unity**, use a new scene or a safe working copy. Respect the available execution interface. In batch mode check the Editor process exit and log, compilation and a positive result from the intended method. A shell returning success can precede Editor failure. If startup fails, record the error and avoid repeating an unbounded launch.

- Open the actual saved scene. Inspect the rendered view and the output objects. For mesh workflows check nonempty vertices and indices, plausible bounds, enabled renderer, material and camera visibility. Exclude unrelated scenery from geometry counts. Inspect the captured image for overlapping copies, missing fills and lost material contrast. If colors collapse in a batch capture, isolate one renderer and compare the result with the full view before diagnosing a material failure.
- Change one authored input through the intended control. Compare the relevant output geometry before and after the edit, and check an unrelated branch. Capture the surface and its dependent details separately. A combined bounding box can change while a detail stays behind. A manual Execute tests generation. For automatic updates let the Editor process its normal update passes after opening and after the edit. Compare settled geometry without calling the listener, forcing a rebuild or using reflection to flush private queues. If batch mode quits before updates run, report automatic behavior as unverified.
- Repeat edits, undo, save a permitted change and reopen. Check input persistence, event wiring, missing scripts, stale objects, duplicate outputs and whether idle rebuilding stops. Follow the proposed handoff from the scene root, including intermediate parents. Confirm the named control exists and that every instruction still works without the setup tool. If reopening requires regeneration, explain exactly how to trigger it and verify that path too.

After transferring a scene, render the actual camera in the target project. If several unrelated objects turn magenta, check which shader they share and read its first compile error. Compare the render pipeline package versions and check whether the shader belongs to the project or an installed dependency. A matching scene file and correct mesh counts can coexist with a broken shader. Recheck the rendered view after repair.

## Check generated surfaces in a player

When runtime delivery matters, run the target build with graphics enabled. Record the graphics API, first player error and a fixed camera view after startup. Compare with Editor Play using the same inputs. A successful build and matching plant counts can still leave every bank magenta.

For URP Surface Layers, look for `Shader 'Gbros/Surface Layers/URP Lit' was not found`. Check whether `Shader.Find("Gbros/Surface Layers/URP Lit")` resolves in the player. A lookup by name can work in the Editor while the build lacks a reference to the shader. If it resolves, check shader support, compile errors and the actual material keywords before changing inclusion.

In a disposable build copy, assign the installed shader to a serialized Shader field on an included scene object. Rebuild and compare the same view. Inspect enabled renderers with nonempty meshes on the generated chunks. An empty parent renderer can have a null slot even when all its chunks draw. Check separately for missing chunks.

Look closely at the transition from cliff sides to grassy tops. In one Windows URP build the shader reference cleared the errors and magenta, yet the tops took the side color. Compare the keyword combinations on the generated materials in Play and in the player. A runtime keyword list alone cannot prove the corresponding variant survived the build.

Keep representative materials for the required combinations in serialized Material fields on an included scene object. In that case, one material enabled `_GBROS_SURFACE_TRIPLANAR` and a second enabled both that keyword and `_GBROS_SURFACE_DIRECTIONAL`. These two materials restored the green tops on Direct3D 11 and 12 without a separate Shader field or replacing generated materials. Match the installed shader and the actual combinations in your scene. Compare top and side colors, build size and compilation cost before adopting the change.

If a build callback supplies references, verify that it ran for this build. Log the actual references in the player. A new output folder can still reuse a processed scene. If the callback was skipped, repeat with a clean build cache and confirm the intended change reached the player.

## Locate a disappearing surface

In a disposable copy, capture the intended camera and a low oblique view across the contact edge. Fix exposure and framing for each comparison. Save the original renderer settings.

1. Toggle only the suspect renderer. Inspect where the image changes. A path can blend into grass over its full length and still change a few pixels where it crosses a street.
2. Assign a temporary contrasting opaque unlit material to that renderer. Leave shared material assets untouched. If the route appears, restore the original material and compare the same view with the key light on and off. Check the actual material slot, shader and contrast against the neighbor.
3. If even the marker disappears, inspect world vertices against the ground, face direction, camera layers and occluders. In a separate check hide just the suspected occluder. Confirm the cause before changing the generator or offset.
4. Restore the scene and compare both views to the originals. After a repair, regenerate and check the whole connection from each endpoint.

## Compare sampling cost and visible quality

For a curved ribbon, vary only `SplinePathsProvider.Precision`. Keep the camera, resolution, width, material and edit sequence fixed. Choose a visible tolerance for the intended view. Check the tightest inside bend for folded or zero-area triangles at both edit positions, including on the dense reference. If it folds, test a narrower strip or gentler bend separately before comparing silhouettes.

1. Warm each setting. Alternate two knot positions and verify the mesh actually changes. Time the same owner’s execution across several edits. Record the median, logging settings, mesh triangles and Toolkit execution batches per edit. Repeat in reverse order.
2. Compare the same settled pose against the reference. Look for clipped corners and lost curvature. Inspect close details separately if the player can approach. Choose the cheapest tested setting that preserves the required shape and clearance.
3. For rendering, compare settled frames with the renderer off, on and off again in a test copy. Check Unity’s `Draw Calls Count` and `Triangles Count` against the returning baseline. Report unresponsive counters as inconclusive. A smaller mesh can take less time to generate while draw calls stay constant. Frame triangles can include multiple passes. Measure target-device frame time separately before claiming a speedup.

## Drag and Undo checks for live edits

Test a burst faster than the listener's quiet period, then pause between edits long enough for an intermediate refresh. Try two controls together and release them in both orders. Count invocations per component and check which branches stayed idle. Measure from the final input to the last completion, then observe a quiet window. A listener can merge its own notifications while two different listeners still rebuild the same branch.

Capture the settled geometry and placements before manually executing the full workflow with the same inputs. Compare those results. After Undo, check the authored input, generated intermediates and visible outputs separately. If a knot returns but its dependent geometry stays stale, execute the smallest owner that regenerates the intermediate and all consumers. Test another edit to see whether automatic updates resume. Distinguish scripted Editor tests from interactive dragging.

Test the designer’s actual edit path. For example, select one knot in spline edit mode and change Position X in the Element Inspector. In a separate run, try the same change through the script that writes the serialized knot. In a shore setup the field refreshed both the fill and rim while the serialized write left both stale. For a Scene view drag, move a knot with the spline Move tool and verify the final coordinate after release. Try both a quick and a slow drag over the same distance. In one test, five moves together produced one execution batch and five spaced moves produced five. Unity recorded one history action either way. Measure regeneration separately from Undo grouping.

For Undo and Redo, record what is selected and which Inspector is active. Verify the history action and the knot coordinate before judging the generated geometry. Changing selection can complicate the comparison. If the coordinate did not revert, inspect the history before issuing another Undo.

Repeat with the spline container Inspector closed. In a serialized position test on Splines 2.9.1 and 2.9.2, keeping its custom editor alive refreshed both meshes on Undo and Redo. Destroying that editor left both stale. A paced Scene view drag still refreshed both after pinning the Inspector to the parent. Check the actual edit path before adding a callback. Provide a manual rebuild action that also works with another object selected.

If a project needs automatic recovery and allows an Editor helper, limit it to known controls and a local execution owner. On `Undo.undoRedoPerformed`, queue one `EditorApplication.update` callback. Unsubscribe it on entry, check that the objects still exist in the loaded scene and skip Play Mode transitions. Compare the restored input with the last successfully rebuilt state. Regenerate only on a difference and update that snapshot after success. Remove both callbacks on teardown and retain a manual rebuild path.

For one editable contour, [snapshot the spline](#preserve-an-editable-curve). Compare closure, count, ordered knots including rotation and handles, tangent modes and AutoSmooth tensions. Include other relevant inputs separately. Test a tension edit without moving a knot. In a closed shoreline test a position check missed both Undo and Redo, leaving the fill and cliff stale. Comparing the complete contour refreshed each once and skipped an unrelated camera Undo.

Count executions as well as checking the result. A second repair path doubled the rebuilds after a drag. For a known history state in a test copy, compare both outputs with the saved vertices and triangle indices for that input before running recovery. Skip the repair if they already match. Use the same coordinate space and a stated precision. Avoid assuming that any completed batch means both outputs are current.

### Preserve an editable curve

For an AutoSmooth knot, use the spline API to change its position. Read the knot, update its Position and call `spline.SetKnot(index, knot)`. Record the container for Undo before writing. A direct serialized coordinate change can leave old handles in place. Rebuilding the mesh then faithfully reproduces a different curve. Compare the edited knot and its neighbors, including rotation, tangents, mode and tension. Sample the curve between knots as well.

For a geometry snapshot on Splines 2.9.1 and 2.9.2, use `var snapshot = new Spline(); snapshot.Copy(source);` and restore with `source.Copy(snapshot);`. In a tested AutoSmooth loop, `new Spline(source)` kept the visible geometry but the copied knot reported Broken. Verify closure, count, modes and tension before editing a copy. This check covers spline geometry only. Preserve embedded data and container links separately. Calling SetKnot on a previously inconsistent curve can change its shape even with the same position. Keep the original until the designer accepts the result.

## Reopening

Test opening and editing separately in a fresh Editor process. Record generated mesh vertex counts and placed child counts immediately after opening, then after a stated interval of normal Editor updates. Saved trim can be present while the wall and roof still have zero vertices. A populated scene after startup can still ignore the next edit.

Move one control and observe another interval without forcing a rebuild. If the result stays stale, execute the named owner once and check that the changed geometry matches the control. Include the manual action in the handoff. Check again in a fresh open after saving prefab overrides. If output is missing, trace from the populated input through the resolved source, execution scope and output target. If geometry exists but looks empty, inspect bounds, face orientation, renderer and material before changing the generator. Report untested behavior explicitly.

If the first frame is pink or incomplete, preserve it and let normal Editor updates run without invoking any commands. Compare the settled state with a separate run of the complete rebuild. Check mesh vertices, collider bindings, material slots, foliage counts and representative placements on **each** branch. Use the same camera. A missing deck can recover while its saved railings never disappear. Distinguish a transient startup gap from output that stays broken. If immediate export is required, verify the outputs before capture. An elapsed delay alone is insufficient.

## Give the designer one rebuild action

Use the smallest complete executable owner when it already orders all dependencies. If project-owned steps must also run and the project permits scripts, provide one explicit Editor command on the selected owner. Keep its references serialized on the scene component and the menu code in an Editor folder. Include both in a handoff that depends on the command.

1. Before writing, check the selection, scene, required references, supported coordinate frames and output ownership. Reject an output spline bound to the artist’s input. Never clear a shared parent to replace a few generated objects. Track the generated parts and leave unowned siblings alone.
2. Follow the actual dependencies. For a [crossing](scene-composition.md#join-a-ribbon-deck-to-changing-banks), rebuild bank collision and the derived guide, execute the deck, then fit the frame and planting exclusions to that deck. Refresh point consumers after their colliders and guides exist. Stage replacement parts before removing the old ones. Report failures and any partially updated outputs.
3. Test the command the designer will invoke. Rename the inputs and place unrelated objects under their former names in a copy. Add an unrelated marker beside the generated parts. Run twice. Verify positions, counts and the marker’s identity.
4. Record the artist’s control edit for Undo. Undo and Redo the edit, invoking the same rebuild after each if the workflow is manual. Check the control and all affected branches. This tests regeneration from restored inputs. Undoing the entire rebuild as a single transaction requires separate support.
5. Save, restart and make a different edit with the same command. Give the designer its selection, menu path, expected result and limitations. State whether regenerated objects may be replaced and where to put hand edits.

### Undo a replacement without losing collision

If Apply replaces a generated hierarchy, Undo can restore the old objects with an empty collider. Even two builds with the same input can have different mesh owners.

1. Build the replacement under its own root. Validate geometry and collision before switching references. Keep the existing result if a check fails or if someone added an unowned child. For a [ramp](surface-contact.md#join-a-straight-ramp-to-a-level-threshold), regenerate its supports and edge trim along with the guide.
2. In a project Editor command, group the replacement with `Undo.RegisterCreatedObjectUndo` for the new root, `Undo.RegisterCompleteObjectUndo` for the persistent controller before switching its references, and `Undo.DestroyObjectImmediate` for the previous owned root. Collapse just that group. Store a fresh serialized build ID on the controller for each successful replacement.
3. Use the history check below with the accepted build ID. If it changes, validate the restored bindings and regenerate the restored mesh from its own guide. For a ribbon with an existing MeshCollider, enable `UpdateExistingCollider` before execution. Avoid invoking Apply from the callback.

Test Undo and Redo for a changed length and a same-length rebuild. Compare vertices and raycast the restored surface. Undo a proposal-only change too. It should leave the accepted output untouched.

### Keep pending edits out of Undo callbacks

For an explicit Apply workflow, separate the preview handle from the accepted value. For example, moving a [courtyard](roof.md#keep-a-courtyard-open) can change two entrances and the roof. Validate the preview first. Record the owner with `Undo.RegisterCompleteObjectUndo` before updating its serialized accepted center. Generate from that center.

If project code uses `Undo.undoRedoPerformed`, compare the restored accepted value with a nonserialized value on that owner. Rebuild only when the accepted value changes. Subscribe on enable and unsubscribe on disable. Initialize the comparison value only when absent. Overwriting it on every enable can hide the change during Undo.

Test both directions after Apply. Check the walls and roof as well as the field. Then move the preview without applying it, edit an unrelated object and undo that edit. The proposal should stay pending. Repeat after reopening. Tell the designer whether undoing Apply leaves the preview handle in place.

For several editable contours, keep each draft alongside a [copy of its starting curve](#preserve-an-editable-curve). During Undo, rebuild from the restored scene input. Calling Apply from the history callback can overwrite that input with the next draft. Before Apply, compare the draft’s starting curve with the current accepted curve. If they differ, preserve the draft and flag the conflict. Test that an independent draft remains usable and that Redo restores eligibility only when the starting state matches again. In-memory drafts need separate persistence if they must survive a reload.

When a proposal can survive Undo, give the designer separate actions for **Apply preview** and **Rebuild accepted**. Test saving with a pending proposal. Reopen, regenerate from the accepted value and verify the proposal is still pending. Calling Apply during recovery silently accepts the other layout.

Check the same view in Play Mode before timing it. A roof visible in the Editor can be absent on startup. If project scripts are appropriate and the accepted wall paths and cutters persist, a project startup component can call `ExecuteSelf()` on each wall source, then its Boolean, then the independent roof generator. Verify the mesh, eave positions and clear entrances. Use the complete owner instead if this would skip required events or upstream work.

## Verify a handoff without the setup tool

When the designer needs a portable scene, use a separate project with the same licensed installation and dependency versions. Review `AssetDatabase.GetDependencies(scenePath, true)` for the saved scene. Identify project-owned prefabs, meshes, materials and scripts. Check for setup-only dependencies and dynamically loaded content. Preserve asset GUIDs when transferring permitted project assets. Keep installed products separate.

Open the copy without the authoring utility. Look for missing scripts, references and unexpected empty outputs. Run the saved owner, make one edit, undo it and inspect the control and dependent outputs separately. Save an edited copy, restart the Editor and make another edit from the documented hierarchy.

For example, after moving a gate, Undo can restore the transform while its generated approach still ends at the old location. Execute the owner that rebuilds the opening and route, then check the gate, both rail ends, path and adjacent plot. Tell the designer which control to move, which owner to run, what should remain fixed and how to recover after Undo or reopening. State which steps you actually tested.
