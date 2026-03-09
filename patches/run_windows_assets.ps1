$ErrorActionPreference = 'Stop'

$repo = Split-Path -Parent $PSScriptRoot
$conda = Join-Path $env:USERPROFILE 'anaconda3\Scripts\conda.exe'
$envPrefix = Join-Path $env:USERPROFILE 'anaconda3\envs\py310'
$logDir = Join-Path $repo 'artifacts\logs'

New-Item -ItemType Directory -Force -Path $logDir | Out-Null

& $conda run -p $envPrefix python (Join-Path $repo 'patches\run_dash_simulation.py') 2>&1 |
  Tee-Object -FilePath (Join-Path $logDir 'run_dash_simulation_windows.log')

& $conda run -p $envPrefix python (Join-Path $repo 'dash_main_for_paper.py') 2>&1 |
  Tee-Object -FilePath (Join-Path $logDir 'run_dash_main_for_paper_windows.log')
