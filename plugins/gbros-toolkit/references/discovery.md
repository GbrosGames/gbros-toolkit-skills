# Find the installed workflow

## Identify the product layout

In an Assets installation, search the project for `Distribution.json` with schema `gbros.customer-distribution/1`. For each relevant entry in `products`, resolve its `root` from the Unity project and compare `name` and `version` with that directory’s `Product.json`. If relocated, search by product name and verify the actual directory. Resolve ambiguities before wiring components. Use the distribution’s `Installation.md` and the project package lock for prerequisites. A product manifest alone does not install dependencies.

If Intro Hub reports every module missing, check the folder location before adding packages. Intro Hub 0.1.0 on Unity 6000.7.0f1 found zero Assets products outside `Assets/Gbros` even though a relocated spline cliff still generated. Check for duplicate manifests, match each product by name and version and test a sample in a disposable scene. Report the layout mismatch and pause setup until the owner reviews restoring the documented layout. Avoid importing a second copy.

For a Package Manager installation, check resolved packages and imported samples separately. This layout has not been tested with this workflow. If a needed adapter is missing, offer the closest supported workflow or explain which operation is unavailable. Avoid silently installing dependencies or editing vendor files.

## Work in an already connected Editor

Optional path tested with Unity 6000.7.0f1, Unity CLI 1.4.0 and Pipeline 1.0.1. If unavailable, use the Inspector or inspect files read-only. Keep the designer’s Editor open and avoid a second batch process on that project.

1. Set `$project` to the absolute project root. Run `unity command editor status --project-path "$project" --format json`. Match the returned path and version. Wait for compilation and domain reload to finish and Play Mode to stop.
2. For a reviewed static inspection method in a project-root file outside Assets, adapt `unity command script run --file Inspect.cs --entry Inspect.Check --project-path "$project" --format json`. Confirm the loaded scenes, unsaved changes and target ownership before editing. Preserve unrelated work.
3. Keep the same explicit project path on every command. After a timeout, reconnect and inspect the actual result before retrying. After an authorized save, check the scene path and dirty flag again. Verify generated geometry and collision when reopening is safe. A successful CLI exit alone cannot establish that an edit persisted or that an Editor closed.

## Check Inspector setup with Intro Hub

For the full Assets distribution, resolve compilation errors against the shipped prerequisites first. Once the project compiles, open **Tools → Gbros → Intro Hub → Open Intro Hub**. Check the target and the module’s reasons. A module marked `needsSetup` can still generate meshes while Unity shows a generic Inspector. The Assets Hub can configure first-party defines. Use Unity Package Manager for missing prerequisites.

For automation, see `Introhub/Documentation/manual/command-line.md`. In a closed project run Unity in batch mode with `-executeMethod Gbros.IntroHub.Editor.IntroHubCommands.RunBatch`, `-introHubRequest` and `-introHubResult` each followed by a separate file path. Omit `-quit`. Start with this read-only request, substituting the intended targets.

```json
{"schema":"gbros.introhub.request/1","operation":"inspectProject","targets":["Standalone","Android"]}
```

Read each module's `state` and `reasons` even when inspection succeeds. For `needsRepair`, trace `dependency-repair` to its subject and check `project.assetsProducts[].problems`. One missing sample and its metadata caused five modules to report repair while the command exited successfully.

For `assets-partial`, compare each entry in the product's `requiredPaths` in `Distribution.json` against files under that product's root, including `.meta` files. Report the missing paths. Follow the shipped installation guide for a complete reimport with a backup and the user's authorization. Reinspect before continuing. Inspector symbols cannot replace missing files.

Check the actual symbols per target. Modules can show ready for the active target while another inspected target still lacks both symbols. To preview the Gbros Inspector profile for Standalone only, use a separate request.

```json
{"schema":"gbros.introhub.request/1","operation":"planDefines","defines":{"profile":"gbros-inspector","targets":["Standalone"]}}
```

Review blockers, additions and removals. Apply only an authorized change. For a ready plan, use `applyPlan` with the same defines and a `plan` object containing the returned `kind` and `hash`. If the plan is stale, review a fresh preview. Wait through recompilation and check the final status and verification results. Reinspect the intended target and reopen a generator’s Inspector. Check that the same preview now returns `noop`.

## Find a working example

Search the relevant product’s `Samples` for a guide, then inspect one prefab or scene and its referenced component types. In text assets, resolve script GUIDs through the installed .meta files when class names are absent. Follow serialized provider types, object references, execution order and event targets. Confirm field names in local declarations or the Inspector. Keep sample presentation, motion and gallery controls out of the customer scene unless requested.

## Tested Assets layouts

Resolve paths from the relevant installed product root. Some examples include the product folder name. Check the actual distribution and dependency lock before applying a recipe.

| Unity | URP | Unity Splines | Toolkit Core |
| --- | --- | --- | --- |
| 6000.6.7f1 | 17.6.0 | 2.9.1 | 0.4.0 |
| 6000.7.0f1 | 17.7.0 | 2.9.2 | 0.4.3 |

Both installations included Toolkit Splines 0.5.0, Meshes 0.2.0, SurfaceLayers 0.2.0, Textures 0.1.0, Foliage 0.1.0 and both adapter products at 0.1.0. Selected Editor checks on both included [shared controls](values-and-randomness.md#share-a-width-across-components), [slope contact](surface-contact.md), [chunked volumes](volumes.md), [moving approaches](settlement.md#connect-a-moving-doorway-and-gate) and [foliage motion](foliage-motion.md).

Record the distribution identifier alongside product versions. Two distributions can carry different files with the same product version. Check the local example and run a small edit before relying on a workflow. Individual Editor checks do not establish player compatibility or cover every recipe.
