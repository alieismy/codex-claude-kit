"""Exercise the real installer in isolated directories; no personal installation is used."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
NAMES = sorted(p.name for p in (REPO / "skills").iterdir() if p.is_dir())
PWSH = shutil.which("pwsh")


class InstallationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="codex-claude-kit-install-")
        self.root = Path(self.temp.name).resolve()
        self.addCleanup(self.temp.cleanup)
        (self.root / "scripts").mkdir()
        self.script = self.root / "scripts/install-rd-skills.ps1"
        shutil.copyfile(REPO / "scripts/install-rd-skills.ps1", self.script)
        for language in ("skills", "zh-CN/skills"):
            for name in NAMES:
                target = self.root / language / name / "SKILL.md"
                target.parent.mkdir(parents=True)
                target.write_text(f"{language}: {name}\n", encoding="utf-8")
        self.destination = self.root / "installed"
        self.backups = self.root / "backups"

    def invoke(self, *args, script=None):
        return subprocess.run(
            [PWSH, "-NoProfile", "-File", str(script or self.script),
             "-DestinationRoot", str(self.destination), "-BackupRoot", str(self.backups), *args],
            capture_output=True, text=True, encoding="utf-8", timeout=45,
        )

    def assert_success(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def snapshot(self):
        return {str(p.relative_to(self.destination)): p.read_bytes()
                for name in NAMES for p in (self.destination / name).rglob("*") if p.is_file()}

    def interrupt_wrapper(self):
        # Kill the actual child process after the first destination replacement.
        # The production script contains no failure-injection flags.
        wrapper = self.root / "interrupt.ps1"
        wrapper.write_text("""param($DestinationRoot, $BackupRoot)
function Move-Item {
    [CmdletBinding()] param($LiteralPath, $Destination, [switch]$Force)
    Microsoft.PowerShell.Management\\Move-Item @PSBoundParameters
    if ((Split-Path -Leaf $Destination) -eq 'rd-requirement' -and
        (Split-Path -Parent $Destination) -eq $DestinationRoot) {
        Stop-Process -Id $PID -Force
    }
}
& (Join-Path $PSScriptRoot 'scripts/install-rd-skills.ps1') -Language zh-CN -DestinationRoot $DestinationRoot -BackupRoot $BackupRoot
""", encoding="utf-8")
        return wrapper

    def test_install_both_languages_check_and_preserve_unmanaged(self):
        # Exercise the actual shipped nested payload as well as the small failure fixtures.
        for language_root in ("skills", "zh-CN/skills"):
            for name in NAMES:
                shutil.copytree(REPO / language_root / name, self.root / language_root / name, dirs_exist_ok=True)
        self.destination.mkdir()
        sentinel = self.destination / "unmanaged.txt"
        sentinel.write_text("keep", encoding="utf-8")
        for language in ("en", "zh-CN"):
            self.assert_success(self.invoke("-Language", language))
            self.assert_success(self.invoke("-Language", language, "-CheckOnly"))
        self.assertEqual(sentinel.read_text(), "keep")

    def test_legacy_review_is_preserved_and_recoverable(self):
        self.check_retired_skill("rd-review", "rd-doc-review")

    def test_legacy_functional_test_is_preserved_and_recoverable(self):
        self.check_retired_skill("rd-functional-test", "rd-test")

    def check_retired_skill(self, retired, replacement):
        legacy = self.destination / retired / "SKILL.md"
        legacy.parent.mkdir(parents=True)
        legacy.write_text("personal edits", encoding="utf-8")
        for args in ((), ("-CheckOnly",)):
            result = self.invoke(*args)
            self.assert_success(result)
            self.assertIn(f"Legacy {retired}", result.stdout)
            self.assertEqual(legacy.read_text(), "personal edits")
        self.assertTrue((self.destination / replacement / "SKILL.md").is_file())

        # Reproduce a v1 record interrupted after replacing the retired directory.
        old = self.root / "scripts/old.ps1"
        source = self.script.read_text(encoding="utf-8")
        start = source.index("$skillNames = @(")
        end = source.index("\n)", start)
        old.write_text(source[:start] + f'$skillNames = @(\n    "{retired}"' + source[end:], encoding="utf-8")
        upstream = self.root / "zh-CN/skills" / retired / "SKILL.md"
        upstream.parent.mkdir()
        upstream.write_text("previous distribution", encoding="utf-8")
        wrapper = self.interrupt_wrapper()
        wrapper.write_text(wrapper.read_text(encoding="utf-8").replace(
            "install-rd-skills.ps1", "old.ps1").replace("rd-requirement", retired), encoding="utf-8")
        self.assertNotEqual(self.invoke(script=wrapper).returncode, 0)
        record = json.loads((self.destination / ".rd-skills-operation.json").read_text(encoding="utf-8"))
        self.assertEqual((record["status"], record["touched"]), ("replacing", [retired]))
        self.assertEqual(legacy.read_text(), "previous distribution")
        self.assert_success(self.invoke("-Recover"))
        self.assertEqual(legacy.read_text(), "personal edits")

    def test_canonical_source_cannot_be_destination(self):
        self.destination = self.root / "skills"
        before = self.snapshot()
        result = self.invoke("-Language", "zh-CN")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertEqual(before, self.snapshot())

    def test_check_only_can_compare_canonical_source_without_writes(self):
        self.destination = self.root / "skills"
        before = self.snapshot()
        self.assert_success(self.invoke("-CheckOnly"))
        self.assertEqual(before, self.snapshot())
        self.assertFalse((self.destination / ".rd-skills-install.lock").exists())
        self.assertFalse(self.backups.exists())

    def test_backup_parent_can_contain_separate_source_and_destination_trees(self):
        self.backups = self.root
        self.assert_success(self.invoke())
        self.assert_success(self.invoke("-CheckOnly"))
        self.assertEqual(len(list(self.root.glob("rd-skills-*/manifest.sha256.json"))), 1)

    def test_backup_cannot_be_inside_managed_tree(self):
        self.assert_success(self.invoke())
        before = self.snapshot()
        self.backups = self.destination / NAMES[0] / "backups"
        result = self.invoke("-Language", "zh-CN")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(before, self.snapshot())

    def test_forced_termination_requires_explicit_persisted_recovery(self):
        self.assert_success(self.invoke())
        # Include an originally absent tree, so recovery must preserve absence too.
        absent = self.destination / NAMES[-1]
        self.assertTrue(absent.resolve().is_relative_to(self.root))
        shutil.rmtree(absent)
        before = self.snapshot()
        interrupted = self.invoke(script=self.interrupt_wrapper())
        self.assertNotEqual(interrupted.returncode, 0)
        self.assertNotEqual(before, self.snapshot())
        blocked = self.invoke("-Language", "zh-CN")
        self.assertNotEqual(blocked.returncode, 0, "A restart silently accepted a partial installation")
        self.assertIn("Recover", blocked.stdout + blocked.stderr)
        self.assert_success(self.invoke("-Recover"))
        self.assertEqual(before, self.snapshot())
        self.assertFalse(absent.exists())
        self.assert_success(self.invoke("-Recover"))

    def test_recovery_preserves_original_absence_and_ignores_changed_source(self):
        self.destination.mkdir()
        interrupted = self.invoke(script=self.interrupt_wrapper())
        self.assertNotEqual(interrupted.returncode, 0)
        (self.root / "zh-CN/skills/rd-requirement/SKILL.md").write_text("new upstream", encoding="utf-8")
        self.assert_success(self.invoke("-Recover"))
        self.assertEqual(self.snapshot(), {})

    def test_recovery_requires_an_existing_destination(self):
        result = self.invoke("-Recover")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("Recovery destination does not exist", result.stderr)
        self.assertFalse(self.destination.exists())
        self.assertFalse(self.backups.exists())
        self.destination.mkdir()
        self.assert_success(self.invoke("-Recover"))
        self.assertEqual(self.snapshot(), {})

    def test_recovery_can_itself_be_interrupted_and_repeated(self):
        self.assert_success(self.invoke())
        before = self.snapshot()
        wrapper = self.interrupt_wrapper()
        self.assertNotEqual(self.invoke(script=wrapper).returncode, 0)
        wrapper.write_text(wrapper.read_text(encoding="utf-8").replace("-Language zh-CN", "-Recover"), encoding="utf-8")
        self.assertNotEqual(self.invoke(script=wrapper).returncode, 0)
        self.assertTrue((self.destination / ".rd-skills-operation.json").exists())
        self.assert_success(self.invoke("-Recover"))
        self.assertEqual(before, self.snapshot())

    def test_recovery_rejects_damaged_backup_before_changing_targets(self):
        self.assert_success(self.invoke())
        self.assertNotEqual(self.invoke(script=self.interrupt_wrapper()).returncode, 0)
        record = json.loads((self.destination / ".rd-skills-operation.json").read_text(encoding="utf-8"))
        backup = Path(record["backupSet"]) / "rd-requirement/SKILL.md"
        backup.write_text("corrupt", encoding="utf-8")
        interrupted = self.snapshot()
        result = self.invoke("-Recover")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("backup verification failed", result.stderr)
        self.assertEqual(interrupted, self.snapshot())
        self.assertTrue((self.destination / ".rd-skills-operation.json").exists())

    def test_recovery_refuses_to_overwrite_later_user_edit(self):
        self.assert_success(self.invoke())
        self.assertNotEqual(self.invoke(script=self.interrupt_wrapper()).returncode, 0)
        (self.destination / "rd-requirement/SKILL.md").write_text("user edit", encoding="utf-8")
        before = self.snapshot()
        result = self.invoke("-Recover")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Recovery conflict", result.stderr)
        self.assertEqual(before, self.snapshot())

    def test_ordinary_failure_restores_previous_state(self):
        self.assert_success(self.invoke())
        before = self.snapshot()
        wrapper = self.interrupt_wrapper()
        wrapper.write_text(wrapper.read_text(encoding="utf-8").replace(
            "function Move-Item {", "$global:failedOnce = $false\nfunction Move-Item {").replace(
            "Stop-Process -Id $PID -Force",
            "if (-not $global:failedOnce) { $global:failedOnce = $true; throw 'Injected replacement failure' }"), encoding="utf-8")
        result = self.invoke(script=wrapper)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("restored and verified", result.stderr)
        self.assertEqual(before, self.snapshot())
        self.assertFalse((self.destination / ".rd-skills-operation.json").exists())

    def test_installation_never_recursively_removes_live_targets(self):
        self.assert_success(self.invoke())
        wrapper = self.root / "partial-removal.ps1"
        wrapper.write_text("""param($DestinationRoot, $BackupRoot)
function Remove-Item {
    [CmdletBinding()] param($LiteralPath, [switch]$Recurse, [switch]$Force)
    if ($LiteralPath -eq (Join-Path $DestinationRoot 'rd-requirement')) {
        Set-Content -LiteralPath (Join-Path $PSScriptRoot 'live-removal-reached') -Value 'reached'
        throw 'Live target must be displaced intact, not recursively removed'
    }
    Microsoft.PowerShell.Management\\Remove-Item @PSBoundParameters
}
& (Join-Path $PSScriptRoot 'scripts/install-rd-skills.ps1') -Language zh-CN -DestinationRoot $DestinationRoot -BackupRoot $BackupRoot
""", encoding="utf-8")
        result = self.invoke(script=wrapper)
        self.assertFalse((self.root / "live-removal-reached").exists(), result.stderr)
        self.assert_success(result)
        self.assert_success(self.invoke("-Language", "zh-CN", "-CheckOnly"))

    def test_stage_cleanup_failure_reports_error_without_rolling_back_verified_installation(self):
        self.assert_success(self.invoke())
        wrapper = self.root / "cleanup-failure.ps1"
        wrapper.write_text("""param($DestinationRoot, $BackupRoot)
function Remove-Item {
    [CmdletBinding()] param($LiteralPath, [switch]$Recurse, [switch]$Force)
    if ((Split-Path -Leaf $LiteralPath) -like '.rd-skills-stage-*') {
        Set-Content -LiteralPath (Join-Path $PSScriptRoot 'cleanup-reached') -Value 'reached'
        throw 'Injected stage cleanup failure'
    }
    Microsoft.PowerShell.Management\\Remove-Item @PSBoundParameters
}
& (Join-Path $PSScriptRoot 'scripts/install-rd-skills.ps1') -Language zh-CN -DestinationRoot $DestinationRoot -BackupRoot $BackupRoot
""", encoding="utf-8")
        result = self.invoke(script=wrapper)
        self.assertTrue((self.root / "cleanup-reached").exists(), result.stdout + result.stderr)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Injected stage cleanup failure", result.stderr)
        self.assert_success(self.invoke("-Language", "zh-CN", "-CheckOnly"))

    def test_same_destination_is_locked_across_processes(self):
        self.assert_success(self.invoke())
        before = self.snapshot()
        wrapper = self.root / "locked.ps1"
        wrapper.write_text("""param($DestinationRoot, $BackupRoot)
$lock = [IO.File]::Open((Join-Path $DestinationRoot '.rd-skills-install.lock'), 'Open', 'ReadWrite', 'None')
try {
    & pwsh -NoProfile -File (Join-Path $PSScriptRoot 'scripts/install-rd-skills.ps1') -Language zh-CN -DestinationRoot $DestinationRoot -BackupRoot $BackupRoot
    exit $LASTEXITCODE
} finally { $lock.Dispose() }
""", encoding="utf-8")
        result = self.invoke(script=wrapper)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("destination lock", result.stderr)
        self.assertEqual(before, self.snapshot())

    def make_link(self, link, real):
        real.mkdir()
        if os.name == "nt":
            # Windows junctions do not require symbolic-link privilege.
            wrapper = self.root / "link.ps1"
            wrapper.write_text("param($Link, $Target)\nNew-Item -ItemType Junction -Path $Link -Target $Target\n", encoding="utf-8")
            result = subprocess.run([PWSH, "-NoProfile", "-File", str(wrapper), str(link), str(real)],
                                    capture_output=True, text=True, timeout=15)
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            link.symlink_to(real, target_is_directory=True)

    def test_recovery_ignores_unmanaged_legacy_link(self):
        self.destination.mkdir()
        real = self.root / "personal"
        self.make_link(self.destination / "rd-review", real)
        self.assertNotEqual(self.invoke(script=self.interrupt_wrapper()).returncode, 0)
        self.assertTrue((self.destination / ".rd-skills-operation.json").is_file())
        self.assert_success(self.invoke("-Recover"))
        self.assertEqual(self.snapshot(), {})
        self.assertTrue((self.destination / "rd-review").samefile(real))
        self.assertEqual(list(real.iterdir()), [])

    def test_linked_destination_is_rejected(self):
        real = self.root / "actual"
        self.make_link(self.destination, real)
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("linked installation path", result.stderr)
        self.assertEqual(list(real.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
