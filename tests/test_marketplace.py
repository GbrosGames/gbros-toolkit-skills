import json
import posixpath
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_installed_routes(plugin):
    """Resolve the installed Markdown tree using case-sensitive package names."""
    docs = {p.relative_to(plugin).as_posix(): p.read_text(encoding="utf-8")
            for p in plugin.rglob("*.md")}
    topics = {name for name in docs if name.startswith("references/") and name != "references/README.md"}
    reached = set()
    for source, body in docs.items():
        for ref in re.findall(r"\]\(([^)]+)\)", body):
            if "://" in ref:
                continue
            path, _, fragment = ref.partition("#")
            target = posixpath.normpath(posixpath.join(posixpath.dirname(source), path)) if path else source
            if target not in docs:
                raise AssertionError(f"{source} has no exact installed target for {ref}")
            if fragment and fragment not in anchors(docs[target]):
                raise AssertionError(f"{source} has no installed heading for {ref}")
            if source.startswith("skills/") and source.endswith("/SKILL.md"):
                reached.add(target)
    if not topics or topics - reached:
        raise AssertionError(f"Check direct skill links to installed topics: {sorted(topics - reached)}")
    return len(docs), len(topics)


def anchors(body):
    headings = re.findall(r"^#{1,6} +(.+)$", body, re.M)
    return {re.sub(r"[^\w -]", "", h.lower()).strip().replace(" ", "-") for h in headings}


class Marketplace(unittest.TestCase):
    def test_installed_routes(self):
        check_installed_routes(ROOT / "plugins/gbros-toolkit")

    def test_clients_agree(self):
        a = read(ROOT/".agents/plugins/marketplace.json")
        b = read(ROOT/".claude-plugin/marketplace.json")
        self.assertEqual(a["name"], b["name"])
        [codex], [claude] = a["plugins"], b["plugins"]
        self.assertEqual(codex["source"]["path"], claude["source"])
        package = (ROOT / claude["source"]).resolve()
        self.assertEqual(package, ROOT/"plugins/gbros-toolkit")
        left = read(package/".codex-plugin/plugin.json")
        right = read(package/".claude-plugin/plugin.json")
        self.assertEqual(left["version"], right["version"])
        for entry in (left, right, codex, claude):
            self.assertEqual(entry["name"], package.name)
        self.assertEqual((package/left["skills"]).resolve(), package/"skills")
        self.assertTrue((package/"skills").is_dir())

    def test_license_in_installed_package(self):
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Apache License", license_text)
        self.assertIn("Version 2.0, January 2004", license_text)
        self.assertEqual(license_text, (ROOT/"plugins/gbros-toolkit/LICENSE").read_text(encoding="utf-8"))

    def test_portable_content(self):
        forbidden = re.compile(r"(?i)(?:[a-z]:[\\/]|\.ai/|Assets/Scripts/Modules/|Tools/ReleasePipeline|SampleLab|\.codex/skills/|\.claude/skills/|whatsapp)")
        for p in (ROOT/"plugins").rglob("*"):
            self.assertFalse(p.is_symlink() or p.is_junction())
            if p.is_file():
                if p == ROOT/"plugins/gbros-toolkit/LICENSE":
                    continue
                self.assertIn(p.suffix, {".json", ".md"})
                self.assertNotRegex(p.read_text(encoding="utf-8"), forbidden)

    def test_local_links(self):
        for p in ROOT.rglob("*.md"):
            for ref in re.findall(r"\]\(([^)]+)\)", p.read_text(encoding="utf-8")):
                if "://" in ref:
                    continue
                path, _, fragment = ref.partition("#")
                target = (p.parent/path).resolve() if path else p.resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), ref)
                plugin = ROOT / "plugins/gbros-toolkit"
                if p.is_relative_to(plugin):
                    self.assertTrue(target.is_relative_to(plugin), f"{p} links outside the plugin via {ref}")
                if fragment:
                    self.assertIn(fragment, anchors(target.read_text(encoding="utf-8")), ref)

    def test_installed_indexes(self):
        plugin = ROOT / "plugins/gbros-toolkit"
        for folder, pattern in [("references", "*.md"), ("skills", "*/SKILL.md")]:
            base = plugin / folder
            index = base / "README.md"
            expected = {p.relative_to(base).as_posix() for p in base.glob(pattern) if p != index}
            links = re.findall(r"\]\(([^)]+)\)", index.read_text(encoding="utf-8"))
            self.assertEqual(expected, {link.partition("#")[0] for link in links})

    def test_skill_catalog(self):
        plugin = ROOT / "plugins/gbros-toolkit"
        required = {
            "gbros-toolkit-workflow": {"discovery", "capability-map", "scene-composition", "verification", "values-and-randomness", "surface-layers", "surface-contact", "forest-path", "procedural-mesh", "architectural-openings", "trim", "roof", "doors", "plots", "volumes", "settlement", "sculpting"},
            "gbros-foliage": {"discovery", "scene-composition", "verification", "painted-coverage", "forest-path", "foliage-motion"},
            "gbros-scatter": {"sculpting", "discovery", "forest-path", "scene-composition", "verification"},
            "gbros-scene-diagnostics": {"discovery", "verification", "core-diagnostics", "scene-composition", "volumes"},
            "gbros-spline-surfaces": {"discovery", "scene-composition", "verification"},
        }
        entries = list((plugin / "skills").glob("*/SKILL.md"))
        self.assertTrue(required.keys() <= {p.parent.name for p in entries})
        for entry in entries:
            with self.subTest(skill=entry.parent.name):
                header, body = entry.read_text(encoding="utf-8").split("---\n", 2)[1:]
                fields = dict(line.split(": ", 1) for line in header.splitlines() if line)
                self.assertEqual(fields["name"], entry.parent.name)
                self.assertTrue(fields["description"].strip())
                targets = set()
                for link in re.findall(r"\]\(([^)]+)\)", body):
                    self.assertFalse(Path(link).is_absolute())
                    target = (entry.parent / link.partition("#")[0]).resolve()
                    self.assertTrue(target.is_relative_to(plugin) and target.is_file(), link)
                    targets.add(target)
                if entry.parent.name == "gbros-toolkit-workflow":
                    self.assertTrue(set(entries) - {entry} <= targets)
                for name in required.get(entry.parent.name, set()):
                    self.assertIn(plugin / "references" / (name + ".md"), targets)
