# Product vision

A customer describes a world. The agent turns that description into a Unity scene the customer understands, can edit and can regenerate without the agent.

Imagine asking for an archipelago with five distinct islands, rocky shores and editable coastlines. A useful result includes a working scene, a short explanation of the controls, and proof that editing an outline updates the intended geometry without leaving stale objects. A convincing screenshot alone cannot demonstrate that.

## Who this serves

A designer needs handles and useful defaults. A developer needs an explainable hierarchy and predictable regeneration cost. Both should be able to keep working through the Inspector after closing the chat.

The free plugin teaches use of existing Toolkit capabilities. Building new framework components, maintaining the product and distributing paid content are outside its scope. Start with one complete task. Add coverage when it improves a customer outcome.

## Levels of assistance

1. With read access, identify installed capabilities and explain exact Inspector steps.
2. With project write access, prepare approved project assets or small setup scripts using public APIs. Keep generated work separate from installed product files.
3. With an authorized Editor connection, build the scene, change a control, verify the result and explain how to undo the changes.

Report exactly which steps were executed. An unavailable Editor should lead to a usable manual verification procedure.
