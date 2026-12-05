$ErrorActionPreference = "Stop"

$Repo = "dotursul/acro-scale-fsaspb"
$Owner = "dotursul"

if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    throw "Install GitHub CLI using: winget install --id GitHub.cli -e"
}

gh auth status --hostname github.com

if ($LASTEXITCODE -ne 0) {
    gh auth login --hostname github.com --git-protocol https --web

    if ($LASTEXITCODE -ne 0) {
        throw "GitHub authentication failed."
    }
}

$Login = gh api user --jq '.login'

if ($LASTEXITCODE -ne 0 -or $Login -ne $Owner) {
    throw "Unexpected GitHub account. Expected: $Owner"
}

gh auth setup-git

if ($LASTEXITCODE -ne 0) {
    throw "Git credential setup failed."
}

gh repo view $Repo --json nameWithOwner,visibility,viewerPermission

if ($LASTEXITCODE -ne 0) {
    throw "Repository access failed."
}

Write-Host "GitHub authentication successful." -ForegroundColor Green

gh auth status --hostname github.com
