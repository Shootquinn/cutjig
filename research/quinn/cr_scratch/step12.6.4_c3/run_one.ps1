# Lane C3: run one pd_te build under freecadcmd, record exit, sentinels, wall time and peak working set (polled every 5 s).
param([string]$part)
$root = "C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig"
$fc = "C:\Users\Quinn Morley\AppData\Local\Programs\FreeCAD 1.1\bin\freecadcmd.exe"
$log = "$root\research\quinn\cr_scratch\step12.6.4_c3\logs\pd_$part.log"
$t0 = Get-Date
$p = Start-Process -FilePath $fc -ArgumentList "build_parts/pd_$part.py" -WorkingDirectory $root -RedirectStandardOutput $log -RedirectStandardError "$log.err" -PassThru -NoNewWindow
$null = $p.Handle   # keeps ExitCode readable after exit
$peak = 0
while (-not $p.HasExited) { try { $p.Refresh(); if ($p.PeakWorkingSet64 -gt $peak) { $peak = $p.PeakWorkingSet64 } } catch {} ; Start-Sleep -Seconds 5 }
$p.WaitForExit()
$s = (Get-Date) - $t0
$txt = Get-Content $log -Raw
$ok1 = ([regex]::Matches($txt, "STEP8_PD_OK ")).Count; $ok2 = ([regex]::Matches($txt, "TE_C3_RECORD_OK ")).Count; $bad = ([regex]::Matches($txt, "STEP8_PD_FAIL")).Count
$line = "$part exit $($p.ExitCode) STEP8_PD_OK $ok1 TE_C3_RECORD_OK $ok2 FAIL $bad $([math]::Round($s.TotalSeconds)) s peak $([math]::Round($peak/1GB,2)) GB"
for ($i = 0; $i -lt 60; $i++) { try { Add-Content "$root\research\quinn\cr_scratch\step12.6.4_c3\logs\exits.txt" $line -ErrorAction Stop; break } catch { Start-Sleep -Seconds 5 } }
Write-Output $line
