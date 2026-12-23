---
name: gbros-scene-diagnostics
description: Diagnose a GBros Toolkit Unity scene with stale, missing, duplicated or expensive output. Use for Core Executable Diagnostics, provider bindings, regeneration loops, memory warnings, visual errors and Play Mode, player or reopen regressions.
---

# Diagnose a GBros scene

**Record the failing state before running diagnostics.** A run executes the target and can refresh stale geometry. For read-only reviews, inspect existing evidence and skip execution. Otherwise reproduce in a safe copy. Identify one edit, the output that should follow it and a neighbor that must stay fixed. [Check the installation](../../references/discovery.md) before assuming a component exists.

## Use Core Executable Diagnostics

When the Core Editor tools are available, start with `Core/Documentation/manual/change-detection-and-diagnostics.md`.

1. Open **Window → Analysis → Executable Diagnostics**. Set the target field to the owning ExecutableComponent. Changing it can leave the previous report visible. Choose **Providers → Aggregated** and **Run Diagnostics**. Compare the root row’s **Path** with the intended hierarchy.
2. [Trace the execution tree](../../references/core-diagnostics.md#check-the-execution-tree) to the affected child. If absent, check scope, order and event wiring. A clean report may cover only the last stage.
   For misplaced props, [separate object movement from provider offsets](../../references/core-diagnostics.md#find-what-moved-a-group-of-props).
3. For stale output, switch to **Per Call**. Select the affected component and expand **Timing Breakdown**. [Inspect the provider tooltip](../../references/core-diagnostics.md#inspect-a-provider-call) for **Resolved** or **Unavailable**. A resolved provider can point at the wrong input. An unavailable spline can leave an old mesh visible without warnings.

Observe automatic updates separately. If the window is unavailable, state that and trace the output through its actual providers to the authored input. Match objects by reference and hierarchy path. Separate scene searches can return different orders.

## Choose a check

| Symptom | Next check |
| --- | --- |
| Mesh ignores an edit | Move each suspected source separately. Check target, search scope and spline index. Compare actual world vertices. |
| Manual rebuild works, live edit fails | Check the [detector and listener](../../references/scene-composition.md#when-one-branch-needs-another-branch-to-finish), serialized event and execution scope. Allow queued updates without forcing execution. |
| Repeated or costly work | [Count callbacks and batches](../../references/core-diagnostics.md#track-repeated-work) during one edit and an idle interval. Isolate competing listeners, preview routes, custom Editor updates and generated children watched by detectors. |
| Growing mesh count | Warm the target, then [interpret Leak Check](../../references/core-diagnostics.md#interpret-leak-check) across equal repeat runs. Check which older meshes still have owners. |
| JobTempAlloc warning | [Inspect allocation stacks](../../references/core-diagnostics.md#check-native-allocation-warnings), including shutdown. Reproduce the original rendering conditions. |
| Pink or missing on reopen | Record each branch’s mesh, material slots and placement counts. Compare the first frame with the [settled scene](../../references/verification.md#reopening). |
| Magenta or incorrect surfaces only in a player | Preserve the first player error. Compare [shader availability and variants](../../references/verification.md#check-generated-surfaces-in-a-player). |
| Geometry exists but looks wrong | Render the intended view and a side view. [Isolate the renderer](../../references/verification.md#locate-a-disappearing-surface). Check elevations, bounds, facing and material slots. |
| Attached details stay behind | Trace placement separately. Check the [entrance segment](../../references/doors.md#preserve-the-entrance-when-knot-order-changes), [courtyard loops](../../references/roof.md#keep-a-courtyard-open) or [bridge supports](../../references/scene-composition.md#preview-a-bank-edit-and-keep-the-bridge-grounded). |
| Plants disappear, float or double | Inspect [chunk layers](../../references/volumes.md#when-bank-plants-vanish-on-play) on Play and [each consumer after replacement](../../references/volumes.md#check-planting-after-runtime-edits). |
| Ground looks intact but rays miss after an edit | Check [collision on every visible chunk](../../references/volumes.md#check-the-surface-the-player-touches), even with matching revisions. Test shrinking and restoring a shape as well as changing resolution. |

## Prove the repair

Compare geometry or placements before and after the edit. Undo the probe, check the neighbor, then reopen a saved test copy. Verify the input, serialized reference and another edit. Capture the restored scene separately. Follow the [verification guide](../../references/verification.md) for batch limitations.

Report the failing path, evidence, smallest repair and what remains unobserved. With files alone, label the diagnosis provisional and give one precise Editor check.
