[CmdletBinding()]
param(
    [ValidateSet("en", "zh-CN")]
    [string]$Language = "en",

    [string]$DestinationRoot = (Join-Path ([Environment]::GetFolderPath("UserProfile")) ".agents/skills"),

    [string]$BackupRoot = (Join-Path ([Environment]::GetFolderPath("UserProfile")) ".agents/backups"),

    [switch]$CheckOnly,

    # Explicitly restore an interrupted operation from its persisted, verified backup.
    [switch]$Recover
)

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$sourceRoot = if ($Language -eq "zh-CN") {
    Join-Path $repoRoot "zh-CN/skills"
}
else {
    Join-Path $repoRoot "skills"
}

$skillNames = @(
    "rd-requirement",
    "rd-feasibility",
    "rd-research",
    "rd-solution",
    "rd-design",
    "rd-specification",
    "rd-writing",
    "rd-doc-review",
    "rd-ui-ux",
    "rd-codebase",
    "rd-dev-plan",
    "rd-diagnose",
    "rd-implement",
    "rd-code-review",
    "rd-test",
    "rd-delivery"
)

function Get-NormalizedFullPath {
    param([Parameter(Mandatory)][string]$Path)

    return [System.IO.Path]::TrimEndingDirectorySeparator([System.IO.Path]::GetFullPath($Path))
}

$pathComparison = if ($IsWindows) { [StringComparison]::OrdinalIgnoreCase } else { [StringComparison]::Ordinal }

function Test-WithinPath {
    param([string]$Path, [string]$Root)
    return [string]::Equals($Path, $Root, $pathComparison) -or
        $Path.StartsWith($Root.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar, $pathComparison)
}

function Assert-NoLinks {
    param([string]$Path, [switch]$Recurse)
    $cursor = $Path
    while ($cursor) {
        if (Test-Path -LiteralPath $cursor) {
            if ((Get-Item -LiteralPath $cursor -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
                throw "Refusing linked installation path: $cursor"
            }
        }
        $cursor = [IO.Path]::GetDirectoryName($cursor)
    }
    if ($Recurse -and (Test-Path -LiteralPath $Path)) {
        foreach ($item in Get-ChildItem -LiteralPath $Path -Force -Recurse) {
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                throw "Refusing linked Skill payload: $($item.FullName)"
            }
        }
    }
}

function Assert-SeparatePaths {
    param([string]$First, [string]$Second)
    if ((Test-WithinPath $First $Second) -or (Test-WithinPath $Second $First)) {
        throw "Installation, backup, and canonical source paths must not overlap: $First ; $Second"
    }
}

function Get-SafeSkillPath {
    param(
        [Parameter(Mandatory)][string]$Root,
        [Parameter(Mandatory)][string]$Name
    )

    if ($skillNames -notcontains $Name) {
        throw "Refusing unmanaged Skill name: $Name"
    }

    $normalizedRoot = Get-NormalizedFullPath -Path $Root
    $candidate = Get-NormalizedFullPath -Path (Join-Path $normalizedRoot $Name)
    $expected = [System.IO.Path]::Combine($normalizedRoot, $Name)
    if (-not [string]::Equals($candidate, $expected, $pathComparison)) {
        throw "Refusing unexpected Skill path: $candidate"
    }

    return $candidate
}

function Get-TreeManifest {
    param([Parameter(Mandatory)][string]$Root)

    if (-not (Test-Path -LiteralPath $Root -PathType Container)) {
        throw "Missing Skill directory: $Root"
    }
    Assert-NoLinks -Path $Root -Recurse

    $manifest = @{}
    foreach ($file in Get-ChildItem -LiteralPath $Root -Recurse -File -Force) {
        $relative = $file.FullName.Substring($Root.Length).TrimStart(
            [System.IO.Path]::DirectorySeparatorChar,
            [System.IO.Path]::AltDirectorySeparatorChar
        ).Replace("\", "/")
        $manifest[$relative] = (Get-FileHash -Algorithm SHA256 -LiteralPath $file.FullName).Hash
    }
    return $manifest
}

function Compare-SkillTree {
    param(
        [Parameter(Mandatory)][string]$Source,
        [Parameter(Mandatory)][string]$Target
    )

    if (-not (Test-Path -LiteralPath $Target -PathType Container)) {
        return @("missing target directory")
    }

    $sourceManifest = Get-TreeManifest -Root $Source
    $targetManifest = Get-TreeManifest -Root $Target
    $differences = [System.Collections.Generic.List[string]]::new()

    foreach ($relative in $sourceManifest.Keys) {
        if (-not $targetManifest.ContainsKey($relative)) {
            $differences.Add("missing: $relative")
        }
        elseif ($sourceManifest[$relative] -ne $targetManifest[$relative]) {
            $differences.Add("changed: $relative")
        }
    }
    foreach ($relative in $targetManifest.Keys) {
        if (-not $sourceManifest.ContainsKey($relative)) {
            $differences.Add("unexpected: $relative")
        }
    }

    return @($differences)
}

function Test-Manifest {
    param([hashtable]$Expected, [string]$Tree)
    if (-not (Test-Path -LiteralPath $Tree -PathType Container)) { return $false }
    $actual = Get-TreeManifest $Tree
    if ($actual.Count -ne $Expected.Count) { return $false }
    foreach ($key in $Expected.Keys) {
        if (-not $actual.ContainsKey($key) -or $actual[$key] -ne $Expected[$key]) { return $false }
    }
    return $true
}

function Write-Operation {
    param([hashtable]$Record, [string]$Path)
    $temporary = "$Path.$([guid]::NewGuid().ToString('N')).tmp"
    try {
        $bytes = [Text.Encoding]::UTF8.GetBytes(($Record | ConvertTo-Json -Depth 10) + "`n")
        $stream = [IO.File]::Open($temporary, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
        try { $stream.Write($bytes); $stream.Flush($true) } finally { $stream.Dispose() }
        [IO.File]::Move($temporary, $Path, $true)
    }
    finally {
        if (Test-Path -LiteralPath $temporary) { Remove-Item -LiteralPath $temporary -Force }
    }
}

function Restore-Operation {
    param([hashtable]$Record)
    # Validate every recovery input before removing any destination content.
    if ($Record.version -ne 1 -or $Record.id -notmatch '^[a-f0-9]{32}$' -or
        $Record.destination -ne $destination -or $Record.originals -isnot [hashtable] -or
        $Record.replacements -isnot [hashtable] -or $Record.touched -isnot [array] -or
        $Record.status -notin @('replacing', 'restored', 'completed')) {
        throw 'Invalid installation recovery record; no automatic recovery was performed.'
    }
    $expectedStage = Join-Path ([IO.Path]::GetDirectoryName($destination)) ".rd-skills-stage-$($Record.id)"
    if ($Record.backupSet -isnot [string] -or
        $Record.backupSet -ne (Get-NormalizedFullPath $Record.backupSet) -or
        $Record.stageRoot -ne $expectedStage -or
        (Split-Path -Leaf $Record.backupSet) -ne "rd-skills-$($Record.id)") {
        throw 'Unexpected recovery paths; no automatic recovery was performed.'
    }
    Assert-SeparatePaths $destination $Record.backupSet
    Assert-NoLinks $Record.backupSet -Recurse
    Assert-NoLinks $Record.stageRoot -Recurse
    foreach ($canonical in $canonicalRoots) { Assert-SeparatePaths $Record.backupSet $canonical }
    foreach ($name in @($Record.originals.Keys) + @($Record.replacements.Keys) + @($Record.touched)) {
        if ($name -notin $skillNames) { throw "Unmanaged recovery Skill: $name" }
    }
    # Unrelated Skill directories may have appeared since the interrupted install.
    foreach ($name in $Record.touched) {
        Assert-NoLinks (Get-SafeSkillPath $destination $name) -Recurse
    }
    foreach ($name in $Record.originals.Keys) {
        $backup = Get-SafeSkillPath $Record.backupSet $name
        if (-not (Test-Manifest $Record.originals[$name] $backup)) {
            throw "Recovery backup verification failed: $name. Retain the operation and repair the backup before recovery."
        }
    }
    if ($Record.status -eq 'replacing') {
        foreach ($name in $Record.touched) {
            $target = Get-SafeSkillPath $destination $name
            if ((Test-Path -LiteralPath $target) -and
                -not (Test-Manifest $Record.replacements[$name] $target) -and
                -not ($Record.originals.ContainsKey($name) -and (Test-Manifest $Record.originals[$name] $target))) {
                throw "Recovery conflict in $name; destination differs from both recorded trees. Preserve it and resolve manually."
            }
        }
        [IO.Directory]::CreateDirectory($Record.stageRoot) | Out-Null
        foreach ($name in $Record.touched) {
            $target = Get-SafeSkillPath $destination $name
            if ($Record.originals.ContainsKey($name) -and (Test-Manifest $Record.originals[$name] $target)) { continue }
            $restoreStage = Join-Path $Record.stageRoot "restore-$name"
            if (Test-Path -LiteralPath $restoreStage) { Remove-Item -LiteralPath $restoreStage -Recurse -Force }
            if ($Record.originals.ContainsKey($name)) {
                Copy-Item -LiteralPath (Get-SafeSkillPath $Record.backupSet $name) -Destination $restoreStage -Recurse
                if (-not (Test-Manifest $Record.originals[$name] $restoreStage)) { throw "Recovery staging verification failed: $name" }
            }
            if (Test-Path -LiteralPath $target) {
                # Move the complete tree aside; interruption during recursive deletion is not recoverable by a full-tree hash.
                $discard = Join-Path $Record.stageRoot "discard-$name-$([guid]::NewGuid().ToString('N'))"
                Move-Item -LiteralPath $target -Destination $discard
            }
            if ($Record.originals.ContainsKey($name)) { Move-Item -LiteralPath $restoreStage -Destination $target }
        }
        foreach ($name in $Record.touched) {
            $target = Get-SafeSkillPath $destination $name
            if ($Record.originals.ContainsKey($name)) {
                if (-not (Test-Manifest $Record.originals[$name] $target)) { throw "Recovery verification failed: $name" }
            }
            elseif (Test-Path -LiteralPath $target) { throw "Recovery failed to restore absence: $name" }
        }
        $Record.status = 'restored'
        Write-Operation $Record $operationPath
    }
    Write-Operation $Record (Join-Path $Record.backupSet 'operation.json')
    if (Test-Path -LiteralPath $Record.stageRoot) { Remove-Item -LiteralPath $Record.stageRoot -Recurse -Force }
    Remove-Item -LiteralPath $operationPath -Force
}

if ($CheckOnly -and $Recover) { throw '-CheckOnly and -Recover are mutually exclusive.' }
$destination = Get-NormalizedFullPath $DestinationRoot
$canonicalRoots = @((Get-NormalizedFullPath (Join-Path $repoRoot 'skills')), (Get-NormalizedFullPath (Join-Path $repoRoot 'zh-CN/skills')))
Assert-NoLinks $destination
$operationPath = Join-Path $destination '.rd-skills-operation.json'
$lockPath = Join-Path $destination '.rd-skills-install.lock'
Assert-NoLinks $operationPath
Assert-NoLinks $lockPath
$retiredSkills = [ordered]@{ 'rd-review' = 'rd-doc-review'; 'rd-functional-test' = 'rd-test' }
# Retired names are valid only for recovery of a previous operation.
if ($Recover) {
    $skillNames += @($retiredSkills.Keys)
}
else {
    foreach ($old in $retiredSkills.Keys) {
        if (Test-Path -LiteralPath (Join-Path $destination $old)) {
            Write-Warning "Legacy $old is outside the managed set. Back it up, migrate calls to $($retiredSkills[$old]) and archive the old directory outside Skill discovery."
        }
    }
    foreach ($name in $skillNames) { Assert-NoLinks (Get-SafeSkillPath $destination $name) -Recurse }
}

if ($CheckOnly) {
    if (Test-Path -LiteralPath $operationPath) { throw 'Pending installation operation; run with -Recover before checking or installing.' }
    $readLock = $null
    try {
        if (Test-Path -LiteralPath $lockPath) {
            $readLock = [IO.File]::Open($lockPath, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::None)
        }
        $failures = foreach ($name in $skillNames) {
            foreach ($difference in Compare-SkillTree (Get-SafeSkillPath $sourceRoot $name) (Get-SafeSkillPath $destination $name)) {
                "$name - $difference"
            }
        }
        if ($failures) { throw "RD Skill installation differs from the $Language source: $($failures -join '; ')" }
        Write-Host "RD Skill installation matches all $($skillNames.Count) $Language source trees." -ForegroundColor Green
    }
    finally { if ($readLock) { $readLock.Dispose() } }
    exit 0
}

foreach ($canonical in $canonicalRoots) { Assert-SeparatePaths $destination $canonical }
$normalizedBackupRoot = Get-NormalizedFullPath $BackupRoot
if (-not $Recover) {
    $id = [guid]::NewGuid().ToString('N')
    $backupSet = Join-Path $normalizedBackupRoot "rd-skills-$id"
    Assert-SeparatePaths $destination $backupSet
    foreach ($canonical in $canonicalRoots) { Assert-SeparatePaths $backupSet $canonical }
    Assert-NoLinks $normalizedBackupRoot
}
if ($Recover -and -not (Test-Path -LiteralPath $destination -PathType Container)) {
    throw "Recovery destination does not exist: $destination"
}
[IO.Directory]::CreateDirectory($destination) | Out-Null
try {
    $installLock = [IO.File]::Open($lockPath, [IO.FileMode]::OpenOrCreate, [IO.FileAccess]::ReadWrite, [IO.FileShare]::None)
}
catch { throw 'Another installer/check holds this destination lock, or the lock is inaccessible; installation was not started.' }

$stageRoot = $null
try {
    if (Test-Path -LiteralPath $operationPath) {
        if (-not $Recover) { throw 'Pending installation operation; run with -Recover before checking or installing.' }
        $record = Get-Content -LiteralPath $operationPath -Raw | ConvertFrom-Json -AsHashtable
        Restore-Operation $record
        Write-Host "Recovered the recorded operation ($($record.status)); verified backup retained: $($record.backupSet)" -ForegroundColor Green
        exit 0
    }
    if ($Recover) {
        Write-Host 'No pending installation operation; nothing to recover.'
        exit 0
    }
    $stageRoot = Join-Path ([IO.Path]::GetDirectoryName($destination)) ".rd-skills-stage-$id"
    [IO.Directory]::CreateDirectory($backupSet) | Out-Null
    [IO.Directory]::CreateDirectory($stageRoot) | Out-Null
    $record = @{ version = 1; id = $id; destination = $destination; backupSet = $backupSet; stageRoot = $stageRoot
        language = $Language; status = 'replacing'; originals = @{}; replacements = @{}; touched = @() }
    # Finish and verify all backups and staged trees before publishing the recovery record.
    foreach ($name in $skillNames) {
        $source = Get-SafeSkillPath $sourceRoot $name
        $target = Get-SafeSkillPath $destination $name
        $stage = Get-SafeSkillPath $stageRoot $name
        $record.replacements[$name] = Get-TreeManifest $source
        Copy-Item -LiteralPath $source -Destination $stage -Recurse
        if (-not (Test-Manifest $record.replacements[$name] $stage)) { throw "Staging verification failed: $name" }
        if (Test-Path -LiteralPath $target) {
            $record.originals[$name] = Get-TreeManifest $target
            $backup = Get-SafeSkillPath $backupSet $name
            Copy-Item -LiteralPath $target -Destination $backup -Recurse
            if (-not (Test-Manifest $record.originals[$name] $backup)) { throw "Backup verification failed: $name" }
        }
    }
    # Keep the former manifest interface for manual inspection of verified backups.
    $manifest = @(
        foreach ($name in $record.originals.Keys | Sort-Object) {
            foreach ($relative in $record.originals[$name].Keys | Sort-Object) {
                @{ skill = $name; path = $relative; sha256 = $record.originals[$name][$relative] }
            }
        }
    )
    [IO.File]::WriteAllText((Join-Path $backupSet 'manifest.sha256.json'), (ConvertTo-Json -InputObject $manifest -Depth 4) + "`n")
    Write-Operation $record (Join-Path $backupSet 'operation.json')
    Write-Operation $record $operationPath
    try {
        foreach ($name in $skillNames) {
            $target = Get-SafeSkillPath $destination $name
            # Detect an external edit since backup before declaring this tree ours to replace.
            if ($record.originals.ContainsKey($name)) {
                if (-not (Test-Manifest $record.originals[$name] $target)) { throw "Destination changed since backup: $name" }
            }
            elseif (Test-Path -LiteralPath $target) { throw "Destination appeared since backup: $name" }
            $record.touched += $name
            Write-Operation $record $operationPath
            if (Test-Path -LiteralPath $target) {
                Move-Item -LiteralPath $target -Destination (Join-Path $stageRoot "displaced-$name")
            }
            Move-Item -LiteralPath (Get-SafeSkillPath $stageRoot $name) -Destination $target
        }
        foreach ($name in $skillNames) {
            if (-not (Test-Manifest $record.replacements[$name] (Get-SafeSkillPath $destination $name))) {
                throw "Installed RD Skills failed verification: $name"
            }
        }
        $completed = $record.Clone()
        $completed.status = 'completed'
        Write-Operation $completed $operationPath
        $record = $completed
        Write-Operation $record (Join-Path $backupSet 'operation.json')
        Remove-Item -LiteralPath $operationPath -Force
    }
    catch {
        $installError = $_.Exception.Message
        if ($record.status -eq 'completed') {
            throw "Installation was verified, but finalization failed: $installError. Run -Recover to finalize the recorded completed operation."
        }
        try { Restore-Operation $record }
        catch { throw "Installation failed: $installError. Recovery incomplete: $($_.Exception.Message). Retain backups and run -Recover after resolving the conflict." }
        throw "Installation failed; the recorded previous state was restored and verified: $installError"
    }
    Write-Host "Installed and verified all $($skillNames.Count) $Language RD Skills in $destination" -ForegroundColor Green
    Write-Host "Verified backup: $backupSet" -ForegroundColor Green
    Write-Host 'Restart the client and verify Skill discovery separately.'
}
finally {
    # Never discard staging or recovery evidence while an operation is unresolved.
    try {
        if ($stageRoot -and -not (Test-Path -LiteralPath $operationPath) -and (Test-Path -LiteralPath $stageRoot)) {
            Assert-NoLinks $stageRoot -Recurse
            Remove-Item -LiteralPath $stageRoot -Recurse -Force
        }
    }
    finally { $installLock.Dispose() }
}
