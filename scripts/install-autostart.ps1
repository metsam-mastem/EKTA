$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$TaskName = "EKTA Local Runtime"
$Confirm = Read-Host "Install EKTA as a current-user logon task? Type YES to continue"
if ($Confirm -cne "YES") { Write-Host "Cancelled; no changes made."; exit 0 }
$Python = Join-Path $Root ".venv\Scripts\python.exe"
if (-not (Test-Path $Python)) {
    py -3 -m venv (Join-Path $Root ".venv")
    $Python = Join-Path $Root ".venv\Scripts\python.exe"
    & $Python -m pip install -e $Root
}
$Arguments = '-m uvicorn ekta_runtime.api:app --app-dir "' + (Join-Path $Root "runtime") + '" --host 127.0.0.1 --port 8000'
$Action = New-ScheduledTaskAction -Execute $Python -Argument $Arguments -WorkingDirectory $Root
$Trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$Settings = New-ScheduledTaskSettingsSet -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1) -ExecutionTimeLimit ([TimeSpan]::Zero)
Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Settings $Settings -Description "EKTA local-first knowledge runtime for current user" -Force | Out-Null
Start-ScheduledTask -TaskName $TaskName
Write-Host "EKTA autorun installed. Open http://127.0.0.1:8000/assets/ekta-companion.html"
Write-Host "Remove with: Unregister-ScheduledTask -TaskName 'EKTA Local Runtime' -Confirm:$false"
