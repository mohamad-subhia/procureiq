# Verifies the bootstrap as app_readonly (no superuser). Writes evidence/phase-2/db-bootstrap-check.txt. Never prints passwords.
$ErrorActionPreference = 'Stop'
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$kv = @{}; Get-Content (Join-Path $root '.env') | Where-Object { $_ -match '^\s*([A-Z_]+)=(.*)$' } | ForEach-Object { $kv[$Matches[1]] = $Matches[2] }
$psql = 'C:\Program Files\PostgreSQL\16\bin\psql.exe'
$env:PGPASSWORD = $kv['PIQ_DB_READONLY_PASSWORD']
$q = @"
SELECT version();
SELECT rolname, rolcanlogin, rolsuper, rolbypassrls, rolcreatedb FROM pg_roles WHERE rolname LIKE 'piq_%' OR rolname LIKE 'app_%' ORDER BY 1;
SELECT r.rolname AS member, g.rolname AS of_role, m.inherit_option, m.set_option FROM pg_auth_members m JOIN pg_roles r ON r.oid=m.member JOIN pg_roles g ON g.oid=m.roleid WHERE g.rolname IN ('piq_owner','app_product') OR g.rolname LIKE 'piq_fn_%' ORDER BY 2,1;
SELECT datname, pg_get_userbyid(datdba) AS owner, pg_encoding_to_char(encoding) AS enc FROM pg_database WHERE datname LIKE 'procureiq%' ORDER BY 1;
SELECT has_schema_privilege('app_readonly','public','CREATE') AS readonly_can_create_in_public;
SHOW listen_addresses; SHOW max_connections; SHOW password_encryption;
"@
$out = Join-Path $root 'evidence\phase-2\db-bootstrap-check.txt'
$res = $q | & $psql -h 127.0.0.1 -p 5432 -U $kv['PIQ_DB_READONLY_USER'] -d $kv['PIQ_DB_NAME'] -X -f - 2>&1
Remove-Item Env:PGPASSWORD
@("# DB bootstrap check $(Get-Date -Format o) as $($kv['PIQ_DB_READONLY_USER'])") + $res | Set-Content -Encoding utf8 $out
$res
