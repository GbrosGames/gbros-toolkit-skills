# First preview

Use this companion with an installed Gbros Toolkit project. Start in a copy or commit the current scene first. Keep generated output separate from your authored controls and ask the agent to demonstrate one edit, undo and reopen before depending on the result.

## Compatibility

| Unity Editor | URP | Unity Splines | Toolkit Core |
| --- | --- | --- | --- |
| 6000.7.0f1 | 17.7.0 | 2.9.2 | 0.4.3 |
| 6000.6.7f1 | 17.6.0 | 2.9.1 | 0.4.0 |

These are Windows configurations used for specific author tests with an Assets installation. Product availability varies. Check the [installed distribution](../plugins/gbros-toolkit/references/discovery.md) before applying a recipe. A relocated install may still generate geometry while Intro Hub reports missing products. UPM, other operating systems and general player compatibility remain unverified.

Local marketplace installation and upgrades were exercised in both clients. Independent end-to-end agent performance remains unverified. No Editor integration is required to read the guides. Direct editing and verification depend on the tools you allow.

## Before you use the result

| Workflow | Check |
| --- | --- |
| [Chunked terrain](../plugins/gbros-toolkit/references/volumes.md#check-the-surface-the-player-touches) | After shrinking and restoring a source or changing resolution, raycast the full walking area. Visible chunks can lose collision. |
| [Runtime sculpting](../plugins/gbros-toolkit/references/sculpting.md#queue-undo-during-a-frame-budgeted-rebuild) | Queue undo, removal and clear until pending chunk work finishes. Changing history early can stall the rebuild. |
| [Surface materials](../plugins/gbros-toolkit/references/surface-layers.md#choose-what-should-inherit-a-tint) | Retain the original material reference. Save, reopen and disable the override on a copy. Check for an empty renderer slot. |
| [Courtyard roofs](../plugins/gbros-toolkit/references/roof.md#keep-a-courtyard-open) | Verify the opening after moving the inner outline. A previous mesh may still be visible after a failed regeneration. |
| [Planting](../plugins/gbros-toolkit/references/volumes.md#check-planting-after-runtime-edits) | Confirm contact on the changed ground. A restored instance count alone can hide a failed edit. |

If a check fails, keep the last good version. Record your Editor and product versions, the smallest steps that reproduce the problem and what you expected to see. Review logs and screenshots for private project details before sharing them.
