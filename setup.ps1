<#
.SYNOPSIS
    Sets up the AI Video Editor workspace, tools, KokoClone, and agent skills on Windows.
#>

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

Write-Host "[1/6] Creating workspace directories..."
New-Item -ItemType Directory -Force -Path raw, references, done | Out-Null

Write-Host "[2/6] Checking FFmpeg..."
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    if (Get-Command winget -ErrorAction SilentlyContinue) {
        winget install --id Gyan.FFmpeg -e --source winget --accept-source-agreements --accept-package-agreements
        $env:PATH = [System.Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path", "User")
    } else {
        Write-Warning "FFmpeg not found. Install Gyan.FFmpeg (full build with libass) manually."
    }
}

Write-Host "[3/6] Setting up Python .venv (Python 3.12 recommended)..."
if (-not (Test-Path ".venv\Scripts\python.exe")) {
    $PyExe = $null
    if (Test-Path "$env:USERPROFILE\anaconda3\envs\py312\python.exe") {
        $PyExe = "$env:USERPROFILE\anaconda3\envs\py312\python.exe"
    } elseif (Get-Command py -ErrorAction SilentlyContinue) {
        $PyExe = "py"
    } elseif (Get-Command python -ErrorAction SilentlyContinue) {
        $PyExe = "python"
    }

    if ($PyExe -eq "py") {
        & py -3.12 -m venv .venv
    } elseif ($PyExe) {
        & $PyExe -m venv .venv
    } else {
        throw "Python 3.12 not found. Install Python 3.12 and re-run setup.ps1."
    }
}

.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

Write-Host "[4/6] Setting up KokoClone..."
if (-not (Test-Path "kokoclone\cli.py")) {
    git clone https://github.com/Ashish-Patnaik/kokoclone.git kokoclone
}
.\.venv\Scripts\python.exe -m pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install soundfile huggingface_hub gradio kokoro-onnx "misaki[en,zh]" git+https://github.com/frothywater/kanade-tokenizer

Write-Host "[5/6] Installing Node.js dependencies (Remotion & HyperFrames)..."
if (Get-Command npm.cmd -ErrorAction SilentlyContinue) {
    & npm.cmd ci
} elseif (Test-Path "C:\Program Files\nodejs\npm.cmd") {
    $env:PATH = "C:\Program Files\nodejs;" + $env:PATH
    & "C:\Program Files\nodejs\npm.cmd" ci
} else {
    Write-Warning "Node.js / npm not found. Install Node.js LTS and run 'npm ci'."
}

Write-Host "[6/6] Verifying workspace agent skills (.agents/skills/)..."
if (Test-Path ".agents\skills\edit\SKILL.md") {
    Write-Host "Custom editor skills found in .agents/skills/."
}
if ((Test-Path "skills-lock.json") -and (Get-Command npx.cmd -ErrorAction SilentlyContinue)) {
    & npx.cmd --yes skills@1.7.0 experimental_install -y
}

Write-Host "Setup complete."
