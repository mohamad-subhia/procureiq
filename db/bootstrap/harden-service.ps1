# Runs ELEVATED (UAC). ADR-005 hardening: listen on localhost only, max_connections 40,
# service start type Manual (DR-004), then restart. psql asks for the postgres password once.
$ErrorActionPreference = 'Stop'
$psql = 'C:\Program Files\PostgreSQL\16\bin\psql.exe'
$log = Join-Path $PSScriptRoot '..\..\evidence\phase-2\db-harden.txt'
"# DB service hardening $(Get-Date -Format o)" | Set-Content -Encoding utf8 $log
Write-Output "Type the postgres password:"
"ALTER SYSTEM SET listen_addresses = 'localhost'; ALTER SYSTEM SET max_connections = 40; SELECT 'alter system ok'; SELECT line_number, type, database, user_name, address, auth_method FROM pg_hba_file_rules ORDER BY line_number;" | & $psql -h 127.0.0.1 -U postgres -d postgres -W -X -f - 2>&1 | Tee-Object -Variable _t | Out-File -Append -Encoding utf8 $log
if ($LASTEXITCODE -ne 0) { "psql failed" | Tee-Object -Variable _t | Out-File -Append -Encoding utf8 $log; Read-Host 'Press Enter'; exit 1 }
Set-Service -Name postgresql-x64-16 -StartupType Manual
Restart-Service -Name postgresql-x64-16
Start-Sleep 3
Get-Service postgresql-x64-16 | Format-List Name,Status,StartType | Out-String | Tee-Object -Variable _t | Out-File -Append -Encoding utf8 $log
"listening sockets on 5432:" | Tee-Object -Variable _t | Out-File -Append -Encoding utf8 $log
Get-NetTCPConnection -LocalPort 5432 -State Listen | Select-Object LocalAddress,LocalPort | Format-Table | Out-String | Tee-Object -Variable _t | Out-File -Append -Encoding utf8 $log
Read-Host 'Done - press Enter to close'
