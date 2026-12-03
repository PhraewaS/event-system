$ErrorActionPreference = 'Stop'
$recoveryBase = $PSScriptRoot
$recoveryOut = Join-Path $recoveryBase 'activation-live-20261203'
$recoveryPython = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe'
& $recoveryPython -X utf8 (Join-Path $recoveryBase 'manual-recovery-readback.py') before
if ($LASTEXITCODE -ne 0) { throw 'Fresh readback failed; no process action' }
$fresh = Get-Content -LiteralPath (Join-Path $recoveryOut 'manual-recovery-fresh-before-stop.json') -Raw | ConvertFrom-Json
if (-not $fresh.conditionsPassed -or ([DateTimeOffset]::UtcNow - [DateTimeOffset]::Parse($fresh.barrierObservedAt)).TotalSeconds -ge 60) { throw 'Fresh evidence invalid/stale' }
if ([DateTimeOffset]::UtcNow -ge [DateTimeOffset]::Parse('2026-12-04T00:15:00+07:00')) { throw 'Recovery deadline passed' }
$executor = Get-CimInstance Win32_Process -Filter 'ProcessId=45968'
if (-not $executor -or $executor.CreationDate.ToString('o') -ne '2026-12-03T23:17:49.2311970+07:00') { throw 'Executor identity mismatch' }
$normalizedCommand = $executor.CommandLine.Replace('\','/')
if ($normalizedCommand -notmatch 'activation-tools/round.py' -or $normalizedCommand -notmatch '\bexecute\b') { throw 'Executor command mismatch' }
$claim = Get-Content -LiteralPath (Join-Path $recoveryOut 'stage-claim.json') -Raw | ConvertFrom-Json
if ($claim.pid -ne 45968 -or $claim.claimId -ne 'd44b792e2afe4ced84a9553ca40b3f1d' -or $claim.state -ne 'ACTIVE' -or $claim.stage -ne 'execute') { throw 'Claim mismatch' }
$sqlSockets = @(Get-NetTCPConnection -OwningProcess 45968 -State Established | Where-Object { $_.RemotePort -eq 3307 })
if ($sqlSockets.Count -ne 1 -or $sqlSockets[0].RemoteAddress -ne '34.126.167.136') { throw 'SQL transport attribution mismatch' }
$intent = @{ observedAt=[DateTimeOffset]::UtcNow.ToString('o'); planHash=$fresh.planHash; processId=45968; creationDate=$executor.CreationDate.ToString('o'); commandLine=$executor.CommandLine; claim=$claim; sqlRemoteAddress=$sqlSockets[0].RemoteAddress; sqlRemotePort=3307; action='STOP_EXACT_APPROVED_LOCAL_EXECUTOR_ONCE'; sqlTerminationUsed=$false }
$intentPath = Join-Path $recoveryOut 'manual-recovery-process-stop-intent.json'
$intentStream = [System.IO.File]::Open($intentPath,[System.IO.FileMode]::CreateNew)
try { $bytes=[System.Text.Encoding]::UTF8.GetBytes(($intent | ConvertTo-Json -Depth 8)); $intentStream.Write($bytes,0,$bytes.Length) } finally { $intentStream.Dispose() }
Stop-Process -Id 45968 -Force
Start-Sleep -Seconds 3
if (Get-Process -Id 45968 -ErrorAction SilentlyContinue) { throw 'Executor still present; no further process action' }
@{ observedAt=[DateTimeOffset]::UtcNow.ToString('o'); processId=45968; processGone=$true; sqlTerminationUsed=$false; otherProcessesStopped=$false; planHash=$fresh.planHash } | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $recoveryOut 'manual-recovery-process-stop-result.json') -Encoding utf8
& $recoveryPython -X utf8 (Join-Path $recoveryBase 'manual-recovery-readback.py') after
if ($LASTEXITCODE -ne 0) { throw 'Post-stop barrier/state check failed; retain maintenance' }
