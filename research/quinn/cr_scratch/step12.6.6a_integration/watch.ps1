param([int]$ProcId, [string]$Log, [string]$Pattern, [string]$Out, [int]$StallMin = 30, [double]$MaxGB = 40, [double]$MaxH = 4)
# Stops ProcId (and its children) on: no new $Pattern line in $Log for $StallMin min, private memory of the tree over $MaxGB GB, or $MaxH h.
$t0 = Get-Date; $last = Get-Date; $n = 0; $peak = 0
while ($true) {
  $p = Get-Process -Id $ProcId -ErrorAction SilentlyContinue
  if (-not $p) { Add-Content $Out ("{0:HH:mm:ss} exited, peak {1:N1} GB" -f (Get-Date), $peak); break }
  $kids = Get-CimInstance Win32_Process | Where-Object { $_.ParentProcessId -eq $ProcId }
  $gb = ($p.PrivateMemorySize64 + ($kids | ForEach-Object { (Get-Process -Id $_.ProcessId -ErrorAction SilentlyContinue).PrivateMemorySize64 } | Measure-Object -Sum).Sum) / 1GB
  if ($gb -gt $peak) { $peak = $gb }
  $c = (Select-String -Path $Log -Pattern $Pattern -AllMatches -ErrorAction SilentlyContinue | ForEach-Object { $_.Matches.Count } | Measure-Object -Sum).Sum
  if ($c -gt $n) { $n = $c; $last = Get-Date }
  $why = $null
  if (((Get-Date) - $last).TotalMinutes -gt $StallMin) { $why = "stall $StallMin min" }
  if ($gb -gt $MaxGB) { $why = "memory {0:N1} GB" -f $gb }
  if (((Get-Date) - $t0).TotalHours -gt $MaxH) { $why = "time $MaxH h" }
  Add-Content $Out ("{0:HH:mm:ss} {1:N2} GB, {2} progress lines" -f (Get-Date), $gb, $n)
  if ($why) { $kids | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }; Stop-Process -Id $ProcId -Force; Add-Content $Out "KILLED $why"; break }
  Start-Sleep 60
}
