# Wire one editable branch

For linked operations, if Splines Mesh Adapters is installed, inspect its sample `Samples/01_AreaToMesh/Prefabs/Area to Mesh.prefab`. Its root has an `EmptyExecutableComponent` and a `ChangeDetectionListenerComponent`. The control is `Authoring/Ground Boundary` and the output is `Generated/Generated Surface`. This is a useful pattern when the designer owns the boundary. The names are optional.

1. Choose one source of truth. For hand edits, bind the consumer to the authored spline. For points driving a spline, watch the point inputs and give the generator its own writable container. A generated spline is a poor place to store persistent manual edits. Inspect every spline’s knot count and verify which one the consumer uses. Unity Splines can start with an empty spline. Appending a populated one can leave index zero empty.
2. Resolve inputs and targets in the context of each executable’s transform. Check explicit targets, provider search mode and scope in the installed example. Avoid a broad parent search that could select another branch. For `SplineFromPointsComponent`, point poses are in world space and knots are written in target-local space. Check a translated instance for offsets.
3. Execute the smallest complete owner manually first. On an executable, `Execute()` follows `ExecutionMode`. Use `SelfAndChildren` for a local group. `Root` can reach a higher executable ancestor. In a batch, layer takes priority, followed by ascending `ExecutionOrder`, then hierarchy traversal. An order value cannot move work across layers. Inspect the resolved output after each stage before enabling automatic updates.
4. For reactive edits, configure the listener’s `Detectors` and narrow their `Sources` to authored inputs. Use `SplineChangeDetector` for knot changes and `TransformChangeDetector` for moved controls. A transform alone can stay fixed while its knots move. Connect `Changed` to the intended owner’s `Execute` using a persistent Inspector event or equivalent serialized binding. Inspect the event target again after reopening.
5. Make one edit and allow the Editor to process changes. Zero `DebounceDuration` still queues work. If manual generation succeeds but edits do nothing, check detector sources and event targets. If generation repeats while idle, first exclude generated outputs from observation and check for duplicate preview or event paths. Increasing debounce can hide a loop.

When scripting setup, preserve the concrete serialized provider types and scene references. Check the saved instance after reopening. Avoid copying sample motion drivers or depending on transient event subscriptions for persistent edits.

## Choose a fill or a ribbon

For the simple chains below, check Core 0.4.0 or 0.4.3, Splines 0.5.0, Meshes 0.2.0 and SurfaceLayers 0.2.0. The sample prefabs live in adapter products. These two chains can run without those products when the listed providers and dependencies are available. Follow the installer for the actual distribution. Leave installed products intact.

- **Closed area.** In `MeshComponent.Source`, select `PolygonMeshProvider`. Its Source takes `SplinesPolygonProvider`, whose Source takes `SplineContainerGeometryProvider`. Resolve the authored container through `SplineContainerProvider` with an explicit target and Self search.
- **Open strip.** In a separate `MeshComponent.Source`, select `RibbonMeshProvider`. Its Source takes `SplinePathsProvider`, whose Source takes the same kind of geometry binding to the open path. If available, inspect Meshes Spline Adapters `Samples/01_RibbonAndDeformation/Prefabs/Ribbon Mesh.prefab`.

Provide a separate mesh filter, renderer and material for each visible output. Execute the owner and check the fill covers its boundary and the ribbon follows a moved bend. Compare both in world space.

When generating the outline, keep the point settings editable and give `SplineFromPointsComponent.OutputContainer` its own target. In Create, run the generator before the mesh consumers. With `StarPointsProvider`, Closed enabled and Linear tangents, changing VertexCount from five to seven gives ten then fourteen knots. Hand edits on that output disappear on regeneration. If the artist wants to edit knots directly, bind the consumer to an independent authored container.

To link several path widths or select a range of knots, see [shared controls](values-and-randomness.md#share-a-width-across-components).

### Check ribbon width and direction

For a flat strip, test the actual travel direction. With **Linear** knots a path running along Z can produce triangles with zero area even when the vertex count looks plausible. Reversing an X path can flip faces. Higher `SplinePathsProvider.Precision` can add good triangles between bad ones while leaving collapsed ends.

On a copy, try **AutoSmooth** when the path may curve. For a generated spline set the tangent mode on its producer. Check the first and last cross sections perpendicular to travel, then inspect sharp bends for folds. On a level upward-facing ribbon, a zero or negative Y component of a triangle’s world-space edge cross product flags a degenerate or reversed face. Compare both edges against the desired width, especially near knots. A curved replacement changes the route, so recheck clearance and all consumers. Preserve exact corners where required and report any remaining failure.

For a sharp change of slope without a turn, [join two straight runs at the threshold](surface-contact.md#join-a-straight-ramp-to-a-level-threshold).

## Join a ribbon deck to changing banks

Give the designer a route and two independent banks. Use an open ribbon for the deck. Check [banking on bends](surface-contact.md#reduce-banking-on-a-climbing-walkway). The following approach uses project-owned placement logic for the supports, rails and stairs.

1. Rebuild both [banks](volumes.md) and wait for the intended colliders to match the surface. Keep their colliders separate from the water, deck and old supports. For a walking surface, put a MeshCollider on the deck mesh target and enable `MeshComponent.UpdateExistingCollider`. Check with downward rays after moving a bend. Assigning the same mesh again left stale hits in a test.
2. On the plain ribbon, inspect successive pairs of world-space edge vertices. Use their midpoints to accumulate distance along the route. Choose the closest pair to each desired post station, rejecting duplicate pairs. Place upright posts with their **bases** at the edges. Recompute stations when sampling or route length changes.
3. For each pier, cast down against just the bank colliders and use the highest valid hit. Reject missing ground, buried decking and unsupported feet before replacing existing work. Measure the endpoint drop to the approach and fit [steps](architectural-openings.md#test-the-approach-with-the-intended-character) to the intended controller. Check the center and both sides of each tread.
4. Move a middle knot. Both banks should stay fixed while posts follow the new edges. Raise one bank. Its pier lengths should respond while the other bank and deck stay fixed. Rebuild twice, save, reopen and inspect both ends. Look back up the stairs for daylight below the deck edge. A shallow end beam can cover a visible gap. For an overhead feature, check [arch clearance](volumes.md#shape-a-stone-arch-above-a-walk) separately.
5. Check the actual collider mesh again in Play Mode. With independent generators reading saved inputs, enabling **Execute On Start** on the deck and banks restored missing collision in a test. With dependent stages, arrange ordered execution on a common owner and check for duplicate runs. Walk both ways, including entry and descent. Rails need their own collision if meant to contain the player.

Test a lateral **endpoint** move too. A changed approach direction can put the landing on a different slope even at the same deck height. Resample ground, refit the stairs and extend the [planting exclusion](riverbanks.md#plant-a-bank-around-a-crossing) along the new approach. Compare step poses and plant positions at the untouched end. For a precise revert, [restore the full route](verification.md#preserve-an-editable-curve). Setting one AutoSmooth knot back changed its neighbor slightly in a crossing test.

### Check a moving bridge joint

Share the landing control between the span and its approach. Move the landing and a route obstacle together. Check the actual deck and approach triangles across the intended travel width, including the outside of each bend. A small gap in the deck footprint can be covered by the adjoining path. Check heights and collision separately. Keep a continuous surface beneath spaced decorative boards.

On reopening, check whether the generated meshes are ready before measuring them. If startup is deferred, wait for the outputs with a timeout and record what loaded before any manual rebuild. Compare the settled route, board and support positions and nearby fences against an explicit refresh. An immediate empty filter alone cannot distinguish a startup delay from a broken reference.

For a straight, level span with flat planks, compare the deck collider height with the plank tops. If the character sinks into the boards, try a separate BoxCollider aligned with the span. Center it between the endpoints, set its top at plank height and extend it slightly onto each approach. Disable the competing deck collider. Refit after the span rebuilds. Check the step at both ends against the intended controller. A single box can cut across bends or mask intentional openings.

Check Play Mode from a fresh start. If the route colliders are empty, verify the startup owner runs layout before mesh generation and that its persistent calls run at runtime. Reverse the landing angle, then restore it. Raycast across the width and walk both directions. A character can cross a gap that narrower probes still detect.

### Check the view from the deck

Render both approaches and the midpoint at player eye height with the intended camera. Look for an entrance hidden by the arch, gaps under a landing and posts covering a landmark. A landmark can project inside the frame and still disappear behind a rail. Compare nearby walkable positions between posts. Test sightlines to the top, center and base against visible geometry, including decorative pieces without colliders. Renderer bounds can overestimate obstruction, so inspect the actual image. Keep the railing intact and report any remaining obstruction. Label wider presentation views separately.

### Preview a bank edit and keep the bridge grounded

When rebuilding during a drag is expensive, move a separate wire outline of the proposed source. Keep it out of the generator hierarchy and collision queries. Explain that it shows the source extent. The blended terrain can have a different boundary. On cancel, hide the outline and verify the source transform, bank revision and dependent positions stayed fixed.

On release, keep the last accepted input, apply the proposal once and wait for current bank collision. **Check beneath the crossing even when the walk passes.** A character crossed a lowered bank while a pier ended 0.23 scene units above ground. Cast against the banks at the pier bases, across each tread bottom and at the arch feet. A hit below the base still leaves a gap.

For upright box supports under a fixed deck, preserve each top face. Compute all depths before writing. Use the top height minus the lowest sampled ground height plus the intended inset. For a centered pivot, move the center down from the top by half the new depth. Account for parent scale. Leave unaffected supports alone. Sync physics and recheck contact, landing height, overhead clearance and traversal both ways.

If the supports must stay fixed and contact fails, restore the last accepted input and refresh its dependents. For synchronous banks this can happen before the next render. Other callbacks can still see the intermediate state. If consumers must never see it, validate a separate candidate before switching. Check [settled planting](volumes.md#check-planting-after-runtime-edits) again after recovery.

### Reject an unsupported landing before moving the deck

For a project-owned stair builder on an open spline, check each approach after the banks publish collision and **before writing the derived guide or deck**. Project the endpoint tangent onto the horizontal plane, reverse it at the start and normalize. Reject a near-zero direction. Use world coordinates. Cast against the banks at the end of the proposed stair run and check for a usable landing.

For a descending approach, divide the vertical drop by the design’s maximum riser height and round up. Check that the run can accommodate that many usable treads. Report the affected end, required count and design limit. Recheck support across each actual tread after generating it. A center hit alone cannot establish full contact.

In one crossing, raising an endpoint by 1.3 units called for 18 steps in a design limited to 12. Checking during stair generation preserved the old rails but left the new deck 1.3 units above them. Moving the check earlier preserved the deck too. Test a rejected edit, verify which outputs changed, restore the input, then [rebuild twice](verification.md#give-the-designer-one-rebuild-action) before saving.

## Share a polygon between a fill and a border

For a plaza controlled by dimensions, Core and Meshes with SurfaceLayers can supply both outputs without Toolkit Splines. This gives the designer size and corner controls. If they need freely editable knots or a repeating cliff, check the spline workflow and its required products. Keep the distribution’s full installation intact.

1. Under a local owner, give `PolygonComponent.Source` a `RoundedRectanglePolygonProvider`. Set Size, CornerRadius and CornerSegments. Start with a 6 by 4 rectangle, radius 0.85 and eight segments per corner.
2. On two sibling mesh objects create separate `ComponentPolygonProvider` bindings to this same component. For Editor setup, set each Source to `FlatValueProvider<Transform, PolygonComponent>.CreateNonSerializeReference(producer)`. The component and binding are in `Gbros.Core.Execution.GeometryAdapters`.
3. Assign one binding directly to `PolygonMeshProvider.Source`. Wrap the other in `PolygonPathsProvider` and assign it to `RibbonMeshProvider.Source`. Try width 0.3 and vertical offset 0.03 on the border to separate it from the fill.
4. Execute the polygon before both mesh consumers. All three run in Create. Use execution order 0 then 2 under a SelfAndChildren owner. Change the rectangle’s X size to 9 and verify both edges. Running only a consumer can reuse an earlier polygon. Rebuild the whole branch after reopening.

For a dedicated synchronous batch tool, call `producer.ClearOutput()` after the last consumer finishes and before scene replacement or exit. Rebuild the polygon before reading it again. Keep the output alive if other tools still depend on it.

## Attach a root to a movable stone pier

Trace the existing root’s inputs before moving it. A points source can follow a spline on a different object. For example, inspect `MetaballPointsSourceComponent.points.Source` through `TransformPointsProvider`, `AlongSplinePointsProvider` and `SplineContainersGeometryProvider` to the actual container target. Copying one owner can leave that target on the prefab asset. If the guide should be editable in the scene, bind the provider to the intended scene instance and compare the rebuilt shape.

If another object still needs that guide, add a separate [branch spline](volumes.md#keep-a-branch-attached-to-a-moving-trunk) for the pier. Use project-owned placement logic.

1. Rebuild the pier first. Store a point beside the opening in pier-local space. Transform it to world space and raycast from outside both faces toward it along the pier’s depth axis, against its current collider only. Use this method for a single solid section. Reject a miss or inadequate thickness before changing the guide.
2. Aim the last knot halfway between the hits. Start inside the trunk and lift a middle knot to control the curve. Convert all three positions to the guide’s local space. Rebuild the tree after a pier move or rotation.
3. Check from the side. Sample several rays through the joint to confirm the two solids overlap in depth and check the root connects back to the trunk. Sweep a character-sized capsule through the opening from both sides. Aim one test at the solid pier to confirm the sweep sees it.

### Follow a stone span with a visible root

When the stone and root read the same spline, rebuild both owners after a knot edit. Rebuilding the stone alone can bury the previous root. A shared centerline does not constrain the root to the finished surface.

For a root running over a solid crest, sample the edited section and both shoulders. At each station cast down against stone and wood separately, then up into the underside of the wood from below the root. Use the current owner colliders and avoid other branches on that vertical line. The stone top should fall between the underside and crown of the root. A higher stone hides it, a lower stone leaves a gap. Adjust the vertical component of the root’s `TransformPointsProvider.Offset` in small steps and recheck all stations. If no single offset fits, give the root its own shaped guide.

Repeat nearby clearance tests with the terrain present. For a level landing, sample the ground across the full width and length, including both ends. Fit the floor above the highest obstruction, move the doorway with it and refresh any attached roots. A clear capsule sweep still leaves the floor support and approach slopes to verify.

## When one branch needs another branch to finish

Start with one `EmptyExecutableComponent` using `SelfAndChildren` if the layer order fits. In Core 0.4.0 a batch sorts all active descendants together and calls their self operations. A nested empty owner does not create a separate batch. Its own `Execute()` events are skipped during that traversal. A later layer producing input for an earlier layer can leave a mesh one edit behind even when decorations look current.

For a dependency that crosses layers backwards, use explicit stages.

1. Put an `EmptyExecutableComponent` at the top. Set its mode to `Self`. Add persistent `AfterExecuted` entries calling each stage owner's **Execute** in dependency order. Enable calls in the Editor for authoring. Use `SelfAndChildren` for each stage whose internal layer order works. A stage can itself use `Self` and forward to smaller stages.
2. Keep the chain acyclic. A child called by the root must never forward back to that root. Avoid registering a second path to the same output. Connect each listener to the smallest owner that can refresh all dependent outputs with current inputs. Include a sibling in that work if its filters still read the edited control.
3. Use **Execute** on the top owner. **Execute Children** flattens the descendants. **Execute Root** on the top owner also runs a descendant batch in this version. **Execute Root** from a descendant calls the top owner's configured `Execute()`.
4. Reopen, change an input once and check both the intermediate data and final output after one pass. Repeat unchanged. If only the second pass looks right, inspect the producer and consumer order. Trace invocations as well as output changes to spot unnecessary rebuilds. Check Undo and idle activity separately.

## When two listeners can reach the same output

Trace each listener through the owner's events. If one calls the parent and another calls a child, simultaneous edits can rebuild the child twice. One debounce timer per listener cannot merge work across both paths.

When several edits arrive in one frame and only the final state matters, mark the shared owner dirty. Refresh it once after the last input writer and before the first consumer that needs current output. In a planted terrain test, three successive source positions followed by one refresh preserved ground contact and walkability at the final position. Executing after every position roughly tripled synchronous work and left more [temporary children](volumes.md#check-planting-after-runtime-edits) until the next frame. Keep the intermediate refreshes if collision, events or other consumers depend on those states. Time the final refresh too. Even one can exceed the frame budget.

For expensive shared outputs, consider a single pending request per output group. In Core 0.4.0 an upstream listener can call the prerequisite stage's `Execute()`, then each dependent listener's `OnChangeDetected()` through persistent events. The dependent listener schedules its own `Changed` event. Keep manual full execution synchronous. Never route a request back upstream.

If one control can keep moving after another stops, have the dependent listener observe that shared authored control as well. This can postpone previously queued work during the drag. Give each listener its own detector instances. Check the [drag and Undo cases](verification.md#drag-and-undo-checks-for-live-edits) with both release orders. Queuing successive stages adds latency, and a broader owner can do extra work for simple edits. Keep the simpler wiring when those costs outweigh duplicate work.

## Drive several outputs from one editable spline

For a filled surface with attached details, keep the Area to Mesh owner and listener above. Put each additional executable under that owner. Give each consumer its own geometry provider targeting the same authored `SplineContainer boundary`. With `Gbros.Core` and `Gbros.Splines` the binding is

```csharp
var geometry = new SplineContainerGeometryProvider {
    Source = new SplineContainerProvider {
        Target = boundary.transform, Mode = Gbros.Core.ComponentProviderSearchMode.Self
    }
};
```

- **Continuous edge.** See Meshes Spline Adapters `Samples/02_SplineCliffs/Prefabs/Closed Spline Cliff.prefab`. Use the generated child with its filter, renderer and `SplineMeshComponent` configured with `CliffMeshProvider`. Assign `SplineMeshComponent.Source = geometry` on that instance. The example lives in Meshes Spline Adapters. Check for the repeating component in Splines Mesh Adapters and the cliff shape provider in Meshes. Keeping the entire second example can leave the edge bound to a separate spline.
- **Discrete objects.** See the Route markers in Meshes `Samples/03_ScatterWorkflow/Prefabs/Demos/03 - Follow the spline.prefab`. Set `ScatterComponent.Source` to `new AlongSplinePointsProvider { Source = geometry, DistributionMode = SplineDistributionMode.AtKnots }` for editable anchors. Spacing then follows the knots. Give `Container` a dedicated empty transform because scatter replaces its children. For generated rocks, use this rule with a project material and imports for `UnityEngine`, `Gbros.Core.Points`, `Gbros.Core.Providers` and `Gbros.Meshes`.

```csharp
var rule = new ScatterRule {
    Content = new MeshScatterContent {
        Mesh = new RockMeshProvider(),
        Materials = FlatValueProvider<Transform, Material[]>
            .CreateNonSerializeReference(new[] { material })
    }
};
scatter.Rules = new ListValueCollectionProvider<Transform, ScatterRule> {
    Values = { rule }
};
```

Reopen and move one knot. Compare world positions or mesh contact near the edit and check an unaffected anchor. A mesh can regenerate at the same fixed position on every edit. If that happens, trace the placement input back to the spline. Keep intentionally independent details outside this dependency.

### Fit the surface to a raised edge

Sharing a path constrains the plan view. Check the vertical cross section too. Compare the world bounds of the two renderers, then look across the seam at a low angle. A fill near the foot of a tall wall can look like an empty enclosure. For a flush top, inspect `CliffMeshProvider.Shape.Height` and `PolygonMeshProvider.Settings.VerticalOffset` on the instance. Both accept float providers such as `FlatValueProvider<Transform, float>.CreateNonSerializeReference(value)`. Account for the base height, local transforms and relief. Recheck bends for gaps and intersections after moving a knot.

If the cliff dominates edit time, compare a larger `CellSize` on the procedural faces under `Shape.Faces`. Expect coarser blocks. Measure before keeping the change. Segment length alone can leave triangle counts nearly unchanged.
