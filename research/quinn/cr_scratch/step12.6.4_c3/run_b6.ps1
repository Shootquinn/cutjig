# Lane C3 B6: serial jobs; a launch row (PID, log, expected finish) goes into the lane file at start; exit row into exits.txt; stop on a missing sentinel.
$root = "C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig"
$fc = "C:\Users\Quinn Morley\AppData\Local\Programs\FreeCAD 1.1\bin\freecadcmd.exe"
$logs = "$root\research\quinn\cr_scratch\step12.6.4_c3\logs"
$lane = "$root\research\quinn\cr_scratch\step12.6.5_engineer_lane_c3.md"
Remove-Item Env:STEP8_PD_REBUILD -ErrorAction SilentlyContinue
$jobs = @(
  @{n="te_ring_out"; s="build_parts/pd_te_ring_out.py"; e=""; m=2; ok=@("STEP8_PD_OK ","TE_C3_RECORD_OK ")},
  @{n="te_ring_in"; s="build_parts/pd_te_ring_in.py"; e=""; m=2; ok=@("STEP8_PD_OK ","TE_C3_RECORD_OK ")},
  @{n="te_sun_shaft"; s="build_parts/pd_te_sun_shaft.py"; e=""; m=2; ok=@("STEP8_PD_OK ","TE_C3_RECORD_OK ")},
  @{n="export_te_ring_out"; s="build_parts/te_export_step.py"; e="te_ring_out"; m=2; ok=@("TE_EXPORT_OK te_ring_out")},
  @{n="export_te_ring_in"; s="build_parts/te_export_step.py"; e="te_ring_in"; m=2; ok=@("TE_EXPORT_OK te_ring_in")},
  @{n="export_te_sun_shaft"; s="build_parts/te_export_step.py"; e="te_sun_shaft"; m=2; ok=@("TE_EXPORT_OK te_sun_shaft")},
  @{n="check_c3"; s="research/quinn/cr_scratch/step12.6.4_c3/run_check.py"; e=""; m=20; ok=@("C3_CHECK_OK","C3_RENDER_OK")}
)
foreach ($j in $jobs) {
  $log = "$logs\b6_$($j.n).log"
  if ($j.e) { $env:TE_EXPORT_PART = $j.e } else { Remove-Item Env:TE_EXPORT_PART -ErrorAction SilentlyContinue }
  $t0 = Get-Date
  $p = Start-Process -FilePath $fc -ArgumentList $j.s -WorkingDirectory $root -RedirectStandardOutput $log -RedirectStandardError "$log.err" -PassThru -NoNewWindow
  $null = $p.Handle
  $row = "| $($j.n) | $($p.Id) | research/quinn/cr_scratch/step12.6.4_c3/logs/b6_$($j.n).log | $($t0.ToString('HH:mm:ss')) | $($t0.AddMinutes($j.m).ToString('HH:mm')) |"
  for ($i = 0; $i -lt 30; $i++) { try { Add-Content $lane $row -ErrorAction Stop; break } catch { Start-Sleep 2 } }
  $peak = 0
  while (-not $p.HasExited) { try { $p.Refresh(); if ($p.PeakWorkingSet64 -gt $peak) { $peak = $p.PeakWorkingSet64 } } catch {}; Start-Sleep -Milliseconds 500 }
  $p.WaitForExit()
  $txt = Get-Content $log -Raw
  $good = $true; foreach ($k in $j.ok) { if (-not $txt.Contains($k)) { $good = $false } }
  $line = "b6 $($j.n) exit $($p.ExitCode) sentinels $good $([math]::Round(((Get-Date) - $t0).TotalSeconds)) s peak $([math]::Round($peak/1GB,2)) GB"
  for ($i = 0; $i -lt 30; $i++) { try { Add-Content "$logs\exits.txt" $line -ErrorAction Stop; break } catch { Start-Sleep 2 } }
  Write-Output "QUEUE $line"
  if (-not $good) { Write-Output "QUEUE STOP at $($j.n)"; exit 1 }
}
Write-Output "QUEUE DONE"
