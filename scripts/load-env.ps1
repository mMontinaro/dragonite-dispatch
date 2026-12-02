
$ErrorActionPreference = "Stop"

# Resolve the project root independently of the current directory.
$projectRoot = Split-Path -Parent $PSScriptRoot

# Shared environment configuration.
$sharedEnvPath = Join-Path $projectRoot ".env"

function Import-EnvFile {
    param (
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
        throw "Environment file not found: $Path"
    }

    foreach ($line in Get-Content -LiteralPath $Path) {
        $line = $line.Trim()

        if ($line -eq "" -or $line.StartsWith("#")) {
            continue
        }

        if ($line -notmatch '^([A-Za-z_][A-Za-z0-9_]*)=(.*)$') {
            throw "Invalid environment variable definition in ${Path}: $line"
        }

        $name = $Matches[1]
        $value = $Matches[2].Trim()

        # Support matching single or double quotes around values.
        if ($value.Length -ge 2) {
            if (
                ($value.StartsWith('"') -and $value.EndsWith('"')) -or
                ($value.StartsWith("'") -and $value.EndsWith("'"))
            ) {
                $value = $value.Substring(1, $value.Length - 2)
            }
        }

        [Environment]::SetEnvironmentVariable(
            $name,
            $value,
            "Process"
        )
    }
}

# Load shared settings first.
Import-EnvFile -Path $sharedEnvPath

# Determine the active environment.
$activeEnv = [Environment]::GetEnvironmentVariable("APP_ENV", "Process")

if ($activeEnv -notmatch '^[A-Za-z0-9_-]+$') {
    throw "Invalid APP_ENV value: $activeEnv"
}

# Load environment-specific overrides.
$environmentFile = Join-Path $projectRoot "env-$activeEnv"

Import-EnvFile -Path $environmentFile

Write-Host "Environment loaded: $activeEnv"
