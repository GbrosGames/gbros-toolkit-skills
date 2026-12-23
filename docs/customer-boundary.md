# Customer boundary

The customer project, its installed Toolkit, the installed plugin and explicitly available Editor tools define what an agent can use. Assume no additional workspace, global skills, network access or automation service.

## Discover before planning

- For an Assets installation, find the distribution manifest and compare each product's name and version with its Product.json. Check the actual installed types, documentation and samples. Allow for a relocated product folder.
- For package installations, inspect resolved package metadata, dependencies and available samples. An optional sample may still need importing. Treat this layout as unverified until separately tested.
- Check integration adapters explicitly. Two installed domains alone do not prove that the adapter between them is available.
- On inconsistent evidence report the discrepancy. Never silently substitute guidance from a newer release.

## Allowed content

Original explanations, component selection guidance, performance heuristics, public API usage and instructions for locating shipped examples belong here. Keep licensed implementation files, sample assets, internal tooling, private discussions, unpublished paths and evaluator answers out of the plugin.

Distinguish required constraints from starting values. A density that works for one world scale may fail at another. Give a visible quality check and a cost check.

## Release review

Test with no optional Editor tooling, then separately with a supported integration. Check that the instructions work from an installed plugin in a new project. Search for machine paths, hidden dependencies and references outside the plugin. Review content rights before distribution.
