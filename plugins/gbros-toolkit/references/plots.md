# Join paths and divide land around a courtyard

Use [discovery](discovery.md) to locate Splines. The examples below are project copies under its `Samples` folder. Choose the operation by what needs to move.

## Keep two endpoints together

Start from `08_KnotConnections/Prefabs/Joined Segments.prefab`. Keep the authored driver and writable follower in separate spline containers. In `SplineKnotConstraintComponent`, use the last driver knot as Source and the first follower knot as Target. Each filter must resolve exactly one knot. Use zero position offset for coincidence. Execute the sample root after moving the driver.

Compare the endpoints in **world space**, especially when the containers have different origins. Check the next follower knot stays fixed. Coincidence alone leaves two paths and no junction mesh. For a smooth join, inspect the curve on both sides. Rotation alignment preserves follower tangent lengths. If it fails, check the target tangent mode against `Documentation/manual/knot-constraints.md`.

## Keep an interior area empty

Start from `03_BooleanShapeOperations/Prefabs/Boolean Shape Operations.prefab`. For straight plot edges, use closed linear contours in XZ and set the boolean component's tangent override to Linear. Keep the subject, cutters and result in separate containers. The sample's `SplineBooleanOperationsComponent` combines the base first and subtracts the courtyard next. The result is replaced on execution.

Move the cutter fully inside the base and execute the boolean. Inspect both loops in Boolean Result. Move the cutter again. The old location should fill and the new one should clear. If the cutter crosses an outer edge, expect a different boundary topology. Check the result before partitioning.

For existing buildings, check [setbacks and access](settlement.md) whenever the boundaries move.

## Allocate the remaining ground

1. Inspect `04_DistributeInsideArea/Prefabs/Weighted Power Diagram.prefab`. Set `SplineDistributionComponent.Source` to a `SplineContainerGeometryProvider` reading the **entire boolean result** through a `SplineContainerProvider`. Reading only the outer loop loses the courtyard.
2. Keep a separate writable container per target. Start with Linear output tangents and zero padding for shared boundaries. Set relative weights on the target entries. Execute the boolean first and the distribution second. If using the sample for setup, check the binding on the component itself. Its original Source Area can still be present.
3. For a 12 by 8 rectangle with a 2 by 2 courtyard, the usable area is 92 square units. Weights of 1, 2 and 1 request approximately 23, 46 and 23. Change the middle weight to 1 and expect three areas near 30.67. Shared edges can move across several plots. Keep dependent fences and paths downstream.

Check points inside each plot, across shared edges and in the courtyard. Each usable point away from a boundary should belong to exactly one plot. Area totals alone can hide overlapping regions and compensating gaps. If coverage fails, inspect the boolean loops, target bindings, padding and tangent modes before increasing precision. Repeat, save, reopen, execute and restore the inputs.
