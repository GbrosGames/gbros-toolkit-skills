# Architecture

One marketplace distributes one plugin, `gbros-toolkit`. Separate client manifests point at a shared skill tree. The version belongs to the plugin. Each workflow separately records the product versions and installation layouts it was tested against.

## Route by task

Begin with discovery and scene composition. Add domain guidance as specific mistakes recur. A customer asking for a coastline should not need to know which assembly owns a spline. Keep repeated material in references and load only the sections needed for the task.

| Layer | Responsibility | Example |
| --- | --- | --- |
| Discovery | Establish product versions, capabilities and missing prerequisites | Is geometry generation available? |
| Composition | Plan ownership, data flow and execution | Separate authored inputs from generated output |
| Domain | Choose components and explain tradeoffs | Sampling density versus regeneration time |
| Recipe | Combine verified patterns for a customer outcome | Editable islands |
| Review | Verify observable behavior and explain repairs | Detect regeneration loops |

## Authoring contract

Each entry point describes when it applies, prerequisites, choices, steps, verification and recovery. Each recommendation includes its scope, rationale and exception. Link to resources inside the installed plugin using paths relative to the entry point. Resolve product references from the customer's installation. Verify links in both installed clients.

A recipe should give alternatives for missing optional integrations. When the required product is absent, explain the limitation before planning changes. Avoid editing installed assets to make a recipe work.

## Example decision

For a scene that reacts to authored outlines, identify who owns the inputs and who owns regenerated meshes. A listener watching its own outputs can retrigger generation. Keep the two sets separate and verify that editing one input settles after the rebuild. Verify the exact listener and event API against the installed version.
