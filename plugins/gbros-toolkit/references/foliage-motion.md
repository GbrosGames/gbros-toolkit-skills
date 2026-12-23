# Wind and trampling

Start with [visible foliage](../skills/gbros-foliage/SKILL.md) and check the installed Foliage manual. In a working copy, establish a fixed camera and a still reference. Record the blade count. Test wind and contact separately in Play Mode. These effects use global shader state, so inspect existing controllers before adding another.

## Wind across a patch

Use one active `FoliageAmbientWindComponent`. For each participating render part, start with `WindInfluence` at 1 and rebuild the patch. Set the global direction in world XZ. Adjust strength and speed, then limit the bend with `MaxWindBendDegrees`. Compare successive frames with the same camera as well as against the still reference. A patch can stay visibly bent for several frames with little motion. If that happens, lower the strength while holding speed and bend limit fixed, then check the silhouette again. Disable the wind controller and check that still foliage returns. A moving patch can keep the same blade count. Avoid regenerating it every frame to animate it.

## Leave a footprint

1. Use one `FoliageTrampleMapComponent` covering the interaction area. Assign `FoliageTrampleStamp.shader` and `FoliageTrampleFade.shader` from the installed Foliage runtime shaders to their corresponding fields. Keep the map centered on the action using its transform or Follow Target. A size of 12 at resolution 256 gives about 0.047 world units per texel.
2. Start the receiving part's `TrampleStrength` at 1 and rebuild. Add `FoliageTramplerComponent` to the moving object. For a simple radial stamp, leave the mask source empty. Set Scale for its XZ footprint and start with Tint Strength at zero to isolate bending.
3. For a short test set the map's `TrampleFadePerSecond` to zero. Move the stamp between two visible clumps. Both should remain bent. Disable the trampler, then move the map a little while keeping both clumps inside it. Check the marks stay at their world positions.
4. Restore a positive fade rate and check recovery with the trampler disabled. An enabled stamp can keep refreshing the same spot. Disabling the map clears the shared effect, so avoid using that as a test of natural recovery.

## When a footprint stays bent

Check shader assignments, the part multiplier, the active map's coverage and any other nearby tramplers. Test recovery at the intended frame intervals. In one Editor Play Mode test, a fade of 0.6 cleared the mark within three seconds at a simulated 60 Hz. At 144 Hz the center stayed bent after three seconds. A fade of 3 cleared it within one second at 144 Hz. That setting changes the artistic timing. Verify it on the target device before relying on it.

Finally, compare [trail clearance](painted-coverage.md#measure-visible-overhang) in still, windy and trampled views. Check the path at the largest intended bend and allow for motion beyond the static footprint.
