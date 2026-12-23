# Sculpt a metaball surface during play

Use the installed Meshes manual alongside [volume setup](volumes.md#establish-the-shape-first). Give each editable field a clear owner. Keep its base sources and settings available for reload.

## Place a single cut

For reversible edits keep the default history on a fresh `MetaballMeshComponent`. Check the installed API before assigning `runtimeSculptMode`. Older versions lack this selector. Start with a bounded source, Automatic bounds, Chunked output, Immediate rebuild and Render Mesh collision. Execute once and check `IsIncrementalSculptReady`.

Convert the world hit with `owner.transform.InverseTransformPoint(hit.point)` where `owner` is the mesh component. With unit scale, use a positive local radius in `MetaballSculptStamp.Sphere(localPoint, radius, MetaballOperation.Difference)`. Call `owner.TryApplySculptStamp(stamp, out var handle, out var error)`. Keep successful handles. On failure report the error and verify the previous surface survived.

## Drag a continuous groove

Spaced sphere stamps can leave untouched ground between pointer samples. For a drag, use the sphere above as a template and keep the stroke state for the whole gesture.

1. Capture the owner's pre-drag history with `CaptureSculptSnapshot()`. Begin with `TryBeginSphereStroke(template, out var stroke, out var initialHandle, out var error)`. This places the first sphere.
2. On each valid hit of the same owner call `TryExtendSphereStroke(ref stroke, localPoint, out var added, out error)`. Check the return value. A stationary sample can succeed with zero additions. A large step can append several connecting capsules. End the gesture at a miss if the brush must leave gaps.
3. Call `EndSphereStroke(ref stroke)` on release or cancellation. Ending closes input and leaves accepted edits in place. Removing just the initial handle can leave the entire groove visible.
4. For whole-gesture undo, [wait for pending rebuilds](#queue-undo-during-a-frame-budgeted-rebuild) before you restore the pre-drag snapshot with `TryRestoreSculptSnapshot(snapshot, out error)` and check success. This replaces the whole history. Serialize edits per owner so another user's or tool's changes cannot disappear. Capture the completed state for redo.

## Queue undo during a frame-budgeted rebuild

With `FrameBudgeted`, accepting a stroke can leave the old collider in place or publish just the first cut. Even equal output and collider revisions can describe that intermediate result. Queue any operation that shortens history. Restoring an empty snapshot, calling `ClearSculptStamps()` or removing one stamp while a rebuild was pending each returned success and then triggered a scheduling exception in tested installations.

End the gesture, pause new edits on that owner and queue the undo. Allow updates to run. With a custom scheduler, follow [chunk rebuild guidance](volumes.md#choose-how-to-rebuild). For Render Mesh collision, wait for all four conditions before removing, clearing or restoring, then wait again before resuming gameplay queries.

- `IsChunkRebuildPending` is false.
- `IsOutputReady` is true.
- `PublishedSculptRevision` equals the requested `SculptRevision`.
- `ColliderRevision` equals `OutputRevision`.

To undo one isolated stamp, remove its handle and confirm a previous edit remains. To reset all brush work, clear the history and verify the underlying source. Keep a snapshot for recovery.

Stop on errors or timeout and retain the saved history. Avoid retrying a failing restore each frame. Keep gameplay that needs the final surface paused until the collision checks below pass.

## Check the result and recover

After physics synchronizes, compare `PublishedSculptRevision` with `SculptRevision` and inspect the shape. Raycast along the drag, especially between pointer samples and across chunk boundaries. Repeat after undo and redo. Keep a second ray over a previous edit outside the brush.

A small Union inside a larger cut can leave a detached ball that still passes a ray test. Inspect the rim and check connected triangles across chunk seams. Overlap surviving material with `TryUpdateSculptStamp` or remove the cut with `RemoveSculptStamp` to undo it. Moving the addition before the cut with `TryMoveSculptStamp` can erase the addition. If a Union fails at a manual limit, a wider box alone can still fail. Test Automatic on a copy if the source is bounded and expansion is acceptable.

For saves, serialize the snapshot with `JsonUtility.ToJson`. Keep the matching base recipe separately. After restarting, regenerate that base, deserialize with `JsonUtility.FromJson<MetaballSculptSnapshot>` and test restoration on a copy. Check an existing cut, then make and undo a new one. Preserve the last good save if the version or handles are rejected.

## Keep plants grounded or leave a groove bare

Once the surface settles, verify the chunk collider layers, synchronize physics and [refresh dependent planting](volumes.md#check-planting-after-runtime-edits). With raycast Scatter, keeping the same candidate sites can put flowers right on the bottom of a new channel. Decide whether the bottom should accept plants.

- For continuous cover, reproject the original candidates. Let slope and miss filters reject unsuitable locations. Check several roots inside the edit against fresh ground hits and compare distant positions. A correct count can change.
- For a bare channel, keep the full candidate list and derive a filtered copy. On upright terrain with unit scale, measure horizontal distance in owner space to the nearest stroke segment, including both ends. Exclude sites within the brush radius plus the widest plant's horizontal reach and a small clearance. Include scale, lean and any wind allowance. This is a project placement rule. Ground projection alone cannot enforce it.

For undo, restore both the sculpt history and the original planting inputs. Wait for surface publication before regenerating Scatter. Check the replacement objects on the following frame and compare positions with the original layout. Exact placement recovery does not guarantee that the same GameObjects survived.
