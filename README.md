# Gbros Toolkit Agent Skills

**[Gbros Toolkit website](https://www.gbrosgames.com/toolkit/)** · [Install](#install-from-github) · [Choose a workflow](#choose-a-workflow) · [Browse the guides](plugins/gbros-toolkit/references/README.md) · [Update](#update-the-plugin)

Five free skills help **Codex** and **Claude Code** build editable Unity scenes with Gbros Toolkit. Draw a path, plant its edges, connect generators or diagnose a scene that stopped updating.

[![Watch the Gbros Toolkit for Unity 6 promo on YouTube](https://i.ytimg.com/vi/r3DjojAWssA/maxresdefault.jpg)](https://www.youtube.com/watch?v=r3DjojAWssA)

[▶ Watch *From spline to scene* on YouTube](https://www.youtube.com/watch?v=r3DjojAWssA)

**Public preview.** You need a licensed Gbros Toolkit installation from the Unity Asset Store. The plugin provides instructions and examples. It does not install Unity, the Toolkit or an Editor connection.

We tested specific workflows on Windows with Unity 6000.7.0f1 and 6000.6.7f1. Check [compatibility and known issues](docs/preview.md) before editing a project. Results depend on the installed products and the agent's access to Unity.

## Install from GitHub

**Recommended.** Register the marketplace once, then install the plugin. Your client downloads and manages its own copy. You don't need to clone the repository or download a ZIP.

Run the commands for your client in a terminal.

### Codex

~~~sh
codex plugin marketplace add GbrosGames/gbros-toolkit-skills
codex plugin add gbros-toolkit@gbros-toolkit-skills
codex plugin list
~~~

### Claude Code

~~~sh
claude plugin marketplace add GbrosGames/gbros-toolkit-skills
claude plugin install gbros-toolkit@gbros-toolkit-skills
claude plugin list
~~~

Check that `gbros-toolkit@gbros-toolkit-skills` is enabled. Both installation paths were tested on Windows with Codex CLI 0.147.0 and Claude Code 2.1.207.

Already using a local copy? To switch to GitHub, [remove the old registration](#remove-or-roll-back) first. To stay on a specific release, use the [ZIP instructions](#install-from-a-local-checkout).

## Try it in Unity

Open a new conversation in a Unity project with the Toolkit installed. Try “Use Gbros Toolkit Workflow to identify my installed products and versions. Find a shipped example for an editable path and tell me which controls I can move. Leave the project unchanged.” Check the reported paths against your installation.

For a first edit, work in a disposable scene or a version-controlled copy. Try “Create a short editable path with a border using my installed Toolkit. Show me which spline to move. Verify that the fill and border update together, then undo the change.” If the agent cannot reach the Editor, ask for Inspector steps. Review generated code before running it.

## Update the plugin

For a GitHub installation, refresh the marketplace and install the latest plugin from the registered source. Restart your client and check the version.

**Codex**

~~~sh
codex plugin marketplace upgrade gbros-toolkit-skills
codex plugin add gbros-toolkit@gbros-toolkit-skills
codex plugin list
~~~

**Claude Code**

~~~sh
claude plugin marketplace update gbros-toolkit-skills
claude plugin update gbros-toolkit@gbros-toolkit-skills
claude plugin list
~~~

## Install from a local checkout

For a fixed version, download the marketplace ZIP from [Releases](https://github.com/GbrosGames/gbros-toolkit-skills/releases). Compare its SHA-256 with the published checksum. Extract it to a permanent folder and keep the hidden catalog folders. You can also use an existing checkout.

Open PowerShell in the folder containing `.agents`, `.claude-plugin` and `plugins`. Choose one client.

**Codex**

~~~powershell
codex plugin marketplace add (Get-Location).Path
codex plugin add gbros-toolkit@gbros-toolkit-skills
codex plugin list
~~~

**Claude Code**

~~~powershell
claude plugin marketplace add (Get-Location).Path
claude plugin install gbros-toolkit@gbros-toolkit-skills
claude plugin list
~~~

### Update a local installation

Keep a backup. Replace the local checkout with the complete newer version at the same path. For Codex, repeat the plugin add and list commands above. For Claude Code, use the [update commands](#update-the-plugin). Restart the client.

## Remove or roll back

These commands remove the plugin and its standalone marketplace registration from the client profile. They leave your Unity project and any manually extracted folder in place. Use only the block for the client you installed.

**Codex**

~~~powershell
codex plugin remove gbros-toolkit@gbros-toolkit-skills
codex plugin marketplace remove gbros-toolkit-skills
~~~

**Claude Code**

~~~powershell
claude plugin uninstall gbros-toolkit@gbros-toolkit-skills --keep-data
claude plugin marketplace remove gbros-toolkit-skills
~~~

To roll back, extract the previous version into a separate folder. Repeat the [installation](#install-from-a-local-checkout) from that folder. Confirm the previous version is enabled, then start a fresh session. Reverting the plugin does not undo scene edits.

## Choose a workflow

| Task | Start with |
| --- | --- |
| Discover components, connect generators and expose controls | [Toolkit workflow](plugins/gbros-toolkit/skills/gbros-toolkit-workflow/SKILL.md) and [values and randomness](plugins/gbros-toolkit/references/values-and-randomness.md) |
| Join paths or divide land around a courtyard | [Paths and plots](plugins/gbros-toolkit/references/plots.md) |
| Blend editable volumes and check collision | [Metaballs](plugins/gbros-toolkit/references/volumes.md) |
| Sculpt terrain during play and undo brush strokes | [Runtime sculpting](plugins/gbros-toolkit/references/sculpting.md) |
| Fit fences and gates to neighboring plots | [Settlement fences](plugins/gbros-toolkit/references/settlement.md) |
| Fit a fill and rim to an editable outline | [Spline surfaces](plugins/gbros-toolkit/skills/gbros-spline-surfaces/SKILL.md) |
| Place objects along paths and keep exclusion zones clear | [Scatter](plugins/gbros-toolkit/skills/gbros-scatter/SKILL.md) |
| Grow grass or flowers along a spline or on painted ground | [Foliage](plugins/gbros-toolkit/skills/gbros-foliage/SKILL.md) |
| Add wind and footprints to grass | [Foliage motion](plugins/gbros-toolkit/references/foliage-motion.md) |
| Keep a trail clear through trees and grass | [Forest path](plugins/gbros-toolkit/references/forest-path.md) |
| Customize a shared material or project a spline marking | [Surface layers and decals](plugins/gbros-toolkit/references/surface-layers.md) |
| Fit planting and foam to changing water levels | [Rivers and banks](plugins/gbros-toolkit/references/riverbanks.md) |
| Make a trail follow an edited ridge | [Surface contact](plugins/gbros-toolkit/references/surface-contact.md) |
| Generate editable rocks, trees or crystals and reuse fixed copies | [Procedural meshes](plugins/gbros-toolkit/references/procedural-mesh.md) |
| Cut and move a window through a wall | [Architectural openings](plugins/gbros-toolkit/references/architectural-openings.md) |
| Attach frames and pitched roofs to an editable building | [Window trim](plugins/gbros-toolkit/references/trim.md) and [roof generation](plugins/gbros-toolkit/references/roof.md) |
| Keep a doorway at floor level while raising windows and the roof | [Doors and shared height](plugins/gbros-toolkit/references/doors.md) |
| Trace stale, missing or expensive output | [Scene diagnostics](plugins/gbros-toolkit/skills/gbros-scene-diagnostics/SKILL.md) |

## License and scope

The original companion guides, examples and marketplace files are available under the [Apache License 2.0](LICENSE). The license covers this companion only. Your separate Toolkit license governs the Unity products and assets. This checkout contains no Toolkit implementation or sample assets.

## Project notes

- [Product vision](docs/vision.md)
- [Architecture](docs/architecture.md)
- [Customer boundary](docs/customer-boundary.md)
- [Evaluation strategy](docs/evaluation.md)
- [Implementation roadmap](docs/roadmap.md)

With Python 3.12 or newer, run `python -m unittest discover -s tests -v` to check the catalog wiring and content boundary. A passing structural check alone does not establish client compatibility or scene quality.
