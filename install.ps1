# Antigravity Full-Stack Agent Core (AFAC) reproducible Windows installer.
# Usage: iwr -useb https://raw.githubusercontent.com/kondwani0099/antigravity-fullstack-agent-core/v2.0.0/install.ps1 | iex

$ErrorActionPreference = "Stop"
$AfacRef = "v2.0.0"
if ($env:AFAC_REF) { $AfacRef = $env:AFAC_REF }
$Repository = "https://github.com/kondwani0099/antigravity-fullstack-agent-core.git"
$TargetDir = if ($env:AFAC_TARGET_DIR) {
    $env:AFAC_TARGET_DIR
} elseif ($env:AAC_TARGET_DIR) {
    $env:AAC_TARGET_DIR
} else {
    (Get-Location).Path
}
$TmpDir = Join-Path $env:TEMP ([System.Guid]::NewGuid().ToString())
$BackupDir = Join-Path $TargetDir (".agents-backups/" + (Get-Date).ToUniversalTime().ToString("yyyyMMddTHHmmssZ"))

function Resolve-PythonCommand {
    $candidates = @()
    foreach ($name in @("python", "python3", "py")) {
        $cmds = Get-Command $name -All -ErrorAction SilentlyContinue | Where-Object { $_.CommandType -eq "Application" }
        foreach ($cmd in $cmds) {
            if ($cmd.Source -and ($cmd.Source -notlike "*\Microsoft\WindowsApps\*")) {
                $candidates += $cmd.Source
            }
        }
    }
    foreach ($candidate in ($candidates | Select-Object -Unique)) {
        try {
            & $candidate --version *> $null
            if ($LASTEXITCODE -eq 0) {
                return $candidate
            }
        } catch {
            continue
        }
    }
    throw "Working Python executable not found (Microsoft Store App Execution Alias stubs are skipped). Install Python 3 and ensure it is on PATH."
}

if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw "Required command not found: git" }
$PythonExe = Resolve-PythonCommand

function Copy-ManagedFile($Source, $RelativeDestination) {
    $Destination = Join-Path $TargetDir $RelativeDestination
    if (Test-Path -LiteralPath $Destination) {
        $BackupDestination = Join-Path $BackupDir $RelativeDestination
        New-Item -ItemType Directory -Force -Path (Split-Path $BackupDestination) | Out-Null
        Copy-Item -LiteralPath $Destination -Destination $BackupDestination -Recurse -Force
    }
    New-Item -ItemType Directory -Force -Path (Split-Path $Destination) | Out-Null
    if (Test-Path -LiteralPath $Source -PathType Container) {
        New-Item -ItemType Directory -Force -Path $Destination | Out-Null
        Get-ChildItem -LiteralPath $Source | Copy-Item -Destination $Destination -Recurse -Force
    } else {
        Copy-Item -LiteralPath $Source -Destination $Destination -Force
    }
}

try {
    New-Item -ItemType Directory -Force -Path "$TargetDir/.agents/incidents", "$TargetDir/.agents/locks", "$TargetDir/.agents/plans", "$TargetDir/.agents/scratch", "$TargetDir/scripts" | Out-Null
    git clone --depth 1 --branch $AfacRef $Repository $TmpDir | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "git clone failed" }
    & $PythonExe "$TmpDir/scripts/validate.py"
    if ($LASTEXITCODE -ne 0) { throw "python validation failed" }

    Copy-ManagedFile "$TmpDir/AGENTS.md" "AGENTS.md"
    Copy-ManagedFile "$TmpDir/GEMINI.md" "GEMINI.md"
    if (-not (Test-Path -LiteralPath "$TargetDir/.env.example")) {
        Copy-Item -LiteralPath "$TmpDir/.env.example" -Destination "$TargetDir/.env.example"
    }
    Copy-ManagedFile "$TmpDir/.agents/config.json" ".agents/config.json"
    Copy-ManagedFile "$TmpDir/.agents/TASK_TEMPLATE.md" ".agents/TASK_TEMPLATE.md"
    Copy-ManagedFile "$TmpDir/.agents/antigravity-settings.example.json" ".agents/antigravity-settings.example.json"
    Copy-ManagedFile "$TmpDir/.agents/antigravity-compatibility.json" ".agents/antigravity-compatibility.json"
    Copy-ManagedFile "$TmpDir/.agents/mcp_config.json.example" ".agents/mcp_config.json.example"
    Copy-ManagedFile "$TmpDir/.agents/brain" ".agents/brain"
    Copy-ManagedFile "$TmpDir/.agents/common" ".agents/common"
    Copy-ManagedFile "$TmpDir/.agents/agents" ".agents/agents"
    Copy-ManagedFile "$TmpDir/.agents/skills" ".agents/skills"
    Copy-ManagedFile "$TmpDir/scripts/validate.py" "scripts/validate.py"
    Copy-ManagedFile "$TmpDir/scripts/verify.py" "scripts/verify.py"
    Copy-ManagedFile "$TmpDir/scripts/security_check.py" "scripts/security_check.py"
    Copy-ManagedFile "$TmpDir/scripts/pre_push.py" "scripts/pre_push.py"
    Write-Host "AFAC $AfacRef installed into $TargetDir"
    Write-Host "Copy .agents/antigravity-settings.example.json into the global Antigravity CLI settings profile."
}
catch {
    if (Test-Path -LiteralPath $BackupDir) { Get-ChildItem -LiteralPath $BackupDir | Copy-Item -Destination $TargetDir -Recurse -Force }
    throw
}
finally {
    if (Test-Path -LiteralPath $TmpDir) { Remove-Item -LiteralPath $TmpDir -Recurse -Force }
}
