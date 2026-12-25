"""Local packaging contract tests; no upload, account access, or personal configuration."""

import json
import os
from pathlib import Path
import shutil
import sys
import subprocess
import tempfile
import unittest
import zipfile


REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts/package-claude-ai-skills.ps1"
PWSH = shutil.which("pwsh")
# Trial mode exercises the same payload and locking checks before a local commit.
# CI uses the default clean-tree contract.
TRIAL = "--allow-dirty" in sys.argv
if TRIAL:
    sys.argv.remove("--allow-dirty")


class PackagingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="codex-claude-kit-package-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.output = self.root / "output"
        self.env = os.environ.copy()
        # The host may filter KEY variables while retaining Git's config count.
        # Isolate test child processes from that incomplete injected configuration.
        for key in list(self.env):
            if key == "GIT_CONFIG_COUNT" or key.startswith(("GIT_CONFIG_KEY_", "GIT_CONFIG_VALUE_")):
                self.env.pop(key)

    def invoke(self, *args, script=SCRIPT):
        if TRIAL and script == SCRIPT:
            args = (*args, "-AllowDirty")
        return subprocess.run([PWSH, "-NoProfile", "-File", str(script),
                               "-OutputRoot", str(self.output), *args],
                              env=self.env, capture_output=True, text=True, encoding="utf-8", timeout=45)

    def assert_success(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_complete_real_payloads_in_both_languages(self):
        for language, source in (("en", REPO / "skills"), ("zh-CN", REPO / "zh-CN/skills")):
            self.assert_success(self.invoke("-Language", language))
            output = self.output / language
            manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
            status = subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--", str(source)],
                                    capture_output=True, check=True, env=self.env, timeout=15)
            self.assertEqual(manifest["uncommittedChanges"], bool(status.stdout))
            expected_names = {p.name for p in source.iterdir() if p.is_dir()}
            self.assertEqual({a["skill"] for a in manifest["archives"]}, expected_names)
            for archive in manifest["archives"]:
                skill = source / archive["skill"]
                expected = {p.relative_to(source).as_posix(): p.read_bytes()
                            for p in skill.rglob("*") if p.is_file()
                            and p.relative_to(skill).parts[0] not in ("agents", "evals")}
                with zipfile.ZipFile(output / archive["archive"]) as zipped:
                    actual = {name: zipped.read(name) for name in zipped.namelist()}
                self.assertEqual(expected, actual)
                self.assertEqual(len(actual), archive["files"])

    def test_changed_mode_removes_old_archives_and_keeps_unmanaged_files(self):
        self.assert_success(self.invoke())
        sentinel = self.output / "en/keep.txt"
        sentinel.write_text("unmanaged", encoding="utf-8")
        retired = ("rd-review", "rd-functional-test")
        synced = self.root / "synced"
        shutil.copytree(REPO / "skills", synced)
        archives = {self.output / "en" / f"{name}.zip" for name in retired}
        for name in retired:
            (synced / name).mkdir()
        for archive in archives:
            archive.write_bytes(b"personal rollback copy")
        result = self.invoke("-Changed", "-SyncedRoot", str(synced))
        self.assert_success(result)
        for name in retired:
            self.assertIn(f"Legacy {name} found", result.stdout)
            self.assertIn(f"Legacy {name}.zip", result.stdout)
        self.assertEqual(set((self.output / "en").glob("*.zip")), archives)
        for archive in archives:
            self.assertEqual(archive.read_bytes(), b"personal rollback copy")
        self.assertEqual(json.loads((self.output / "en/manifest.json").read_text())["archives"], [])
        self.assertEqual(sentinel.read_text(), "unmanaged")

    def test_changed_mode_finds_skills_synced_as_account_plugins(self):
        # An upload stored as a plugin syncs under plugins/synced/<account>/<name>[~g<n>]/skills/<name>/,
        # while skills/synced/<account>/ may hold only other Skills (observed 2026-12-25).
        config = self.root / "config"
        (config / "skills/synced/account/pdf").mkdir(parents=True)
        (config / "skills/synced/account/pdf/SKILL.md").write_text("---\nname: pdf\n---\n", encoding="utf-8")
        plugins = config / "plugins/synced/account"
        names = sorted(p.name for p in (REPO / "skills").iterdir() if p.is_dir())
        for index, name in enumerate(names):
            folder = plugins / (f"{name}~g2" if index % 2 else name)
            shutil.copytree(REPO / "skills" / name, folder / "skills" / name)
            (folder / ".claude-plugin").mkdir()
            (folder / ".claude-plugin/plugin.json").write_text(json.dumps({"name": name}), encoding="utf-8")
        self.env["CLAUDE_CONFIG_DIR"] = str(config)
        result = self.invoke("-Changed")
        self.assert_success(result)
        self.assertIn("no archives selected", result.stdout)
        stale = plugins / "rd-test~g3/skills/rd-test"
        shutil.copytree(REPO / "skills/rd-test", stale)
        with open(stale / "SKILL.md", "a", encoding="utf-8") as handle:
            handle.write("\nStale line.\n")
        result = self.invoke("-Changed")
        self.assert_success(result)
        self.assertIn("Several synced copies of rd-test", result.stdout + result.stderr)
        manifest = json.loads((self.output / "en/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual([(a["skill"], a["status"]) for a in manifest["archives"]], [("rd-test", "changed")])

    @unittest.skipUnless(os.name == "nt", "Windows delete-sharing semantics")
    def test_locked_archive_or_manifest_never_reports_success(self):
        for name in ("rd-requirement.zip", "manifest.json"):
            with self.subTest(name=name):
                self.assert_success(self.invoke())
                wrapper = self.root / "locked.ps1"
                wrapper.write_text("""param($OutputRoot, $Script, $Source, $Name, [switch]$Trial)
$held = [IO.File]::Open((Join-Path $OutputRoot "en/$Name"), 'Open', 'Read', 'None')
try {
    & pwsh -NoProfile -File $Script -OutputRoot $OutputRoot -Changed -SyncedRoot $Source -AllowDirty:$Trial
    exit $LASTEXITCODE
} finally { $held.Dispose() }
""", encoding="utf-8")
                result = self.invoke("-Script", str(SCRIPT), "-Source", str(REPO / "skills"), "-Name", name,
                                     *(["-Trial"] if TRIAL else []), script=wrapper)
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertNotIn("no archives selected", result.stdout)
                if name.endswith(".zip"):
                    self.assertFalse((self.output / "en/manifest.json").exists())

    def test_output_cannot_mutate_canonical_or_synced_inputs(self):
        # An isolated source fixture avoids risking the working repository if this guard regresses.
        (self.root / "scripts").mkdir()
        fixture_script = self.root / "scripts/package-claude-ai-skills.ps1"
        shutil.copyfile(SCRIPT, fixture_script)
        self.output = self.root / "skills"
        self.output.mkdir()
        result = self.invoke(script=fixture_script)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("must not overlap", result.stderr)
        self.assertEqual(list(self.output.iterdir()), [])
        self.output = self.root / "output"
        synced = self.output / "en"
        synced.mkdir(parents=True)
        sentinel = synced / "manifest.json"
        sentinel.write_text("read-only input", encoding="utf-8")
        result = self.invoke("-Changed", "-SyncedRoot", str(synced))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("must not overlap", result.stderr)
        self.assertEqual(sentinel.read_text(), "read-only input")

    def test_unborn_head_is_not_recorded_as_a_source_commit(self):
        (self.root / "scripts").mkdir()
        fixture_script = self.root / "scripts/package-claude-ai-skills.ps1"
        shutil.copyfile(SCRIPT, fixture_script)
        shutil.copytree(REPO / "skills", self.root / "skills")
        initialized = subprocess.run(["git", "init", "-q", str(self.root)], env=self.env,
                                     capture_output=True, text=True, timeout=15)
        self.assertEqual(initialized.returncode, 0, initialized.stderr)
        result = self.invoke("-AllowDirty", script=fixture_script)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("Cannot resolve the source commit", result.stderr)
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
