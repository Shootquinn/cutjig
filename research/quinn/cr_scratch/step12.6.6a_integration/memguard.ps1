param([string]$Out, [double]$MaxGB = 40, [double]$Hours = 4)
# Kills any freecadcmd.exe whose private memory passes $MaxGB GB; logs the kill. Runs $Hours h.
$t0 = Get-Date
while (((Get-Date) - $t0).TotalHours -lt $Hours) {
  Get-Process freecadcmd -ErrorAction SilentlyContinue | ForEach-Object {
    if ($_.PrivateMemorySize64 / 1GB -gt $MaxGB) {
      $c = (Get-CimInstance Win32_Process -Filter "ProcessId=$($_.Id)").CommandLine
      Stop-Process -Id $_.Id -Force
      Add-Content $Out ("{0:HH:mm:ss} KILLED {1} {2:N1} GB {3}" -f (Get-Date), $_.Id, ($_.PrivateMemorySize64 / 1GB), $c)
    }
  }
  Start-Sleep 5
}
