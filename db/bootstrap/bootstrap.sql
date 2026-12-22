-- ProcureIQ local bootstrap per ADR-005 §2 (roles) / DR-004. Idempotent. Run as postgres only.
-- Grants on schemas/tables are written by Alembic migrations, never here.
\set ON_ERROR_STOP on
SELECT 'CREATE ROLE piq_owner NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS'
 WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname='piq_owner') \gexec
SELECT 'CREATE ROLE app_product NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS'
 WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname='app_product') \gexec
SELECT format('CREATE ROLE %I LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS', r)
  FROM unnest(ARRAY['piq_migrator','app_product_api','app_product_worker','app_platform','app_readonly']) r
 WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname=r) \gexec
ALTER ROLE piq_migrator PASSWORD :'pw_migrator';
ALTER ROLE app_product_api PASSWORD :'pw_api';
ALTER ROLE app_product_worker PASSWORD :'pw_worker';
ALTER ROLE app_platform PASSWORD :'pw_platform';
ALTER ROLE app_readonly PASSWORD :'pw_readonly';
GRANT piq_owner TO piq_migrator;
-- F-7 (ADR-005 rev2, allow-list v1): NOLOGIN roles for webhook ingress and SECURITY DEFINER owners.
SELECT format('CREATE ROLE %I NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS', r)
  FROM unnest(ARRAY['app_webhook','piq_fn_session_lookup','piq_fn_job_claim']) r
 WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname=r) \gexec
-- Owner roles granted to piq_owner only, without inheritance (NR-3): piq_owner may SET ROLE, never inherits policies.
GRANT piq_fn_session_lookup, piq_fn_job_claim TO piq_owner WITH INHERIT FALSE, SET TRUE;

GRANT app_product TO app_product_api, app_product_worker;
SELECT 'CREATE DATABASE procureiq OWNER piq_owner ENCODING ''UTF8'' TEMPLATE template0'
 WHERE NOT EXISTS (SELECT 1 FROM pg_database WHERE datname='procureiq') \gexec
SELECT 'CREATE DATABASE procureiq_test OWNER piq_owner ENCODING ''UTF8'' TEMPLATE template0'
 WHERE NOT EXISTS (SELECT 1 FROM pg_database WHERE datname='procureiq_test') \gexec
REVOKE ALL ON DATABASE procureiq FROM PUBLIC;
REVOKE ALL ON DATABASE procureiq_test FROM PUBLIC;
GRANT CONNECT ON DATABASE procureiq, procureiq_test TO piq_migrator, app_product_api, app_product_worker, app_platform, app_readonly;
GRANT CREATE ON DATABASE procureiq, procureiq_test TO piq_owner;
\c procureiq
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
\c procureiq_test
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
SELECT 'bootstrap ok' AS result;
