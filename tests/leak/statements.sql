-- setup: CREATE TABLE big AS SELECT i, i % 10 AS g, 'text ' || i AS s, i / 7.0 AS d FROM range(5000) t(i);
-- setup: CREATE TABLE small AS SELECT i, 'name ' || i AS n FROM range(20) t(i);
-- setup: CREATE TABLE lists AS SELECT i, range(i % 5) AS l, {'a': i, 'b': 'x' || i} AS st, MAP {i: 'm'} AS m FROM range(200) t(i);
-- setup: CREATE TABLE keyed (id INTEGER PRIMARY KEY, v VARCHAR);
-- setup: INSERT INTO keyed SELECT i, 'v' || i FROM range(100) t(i);
-- setup: CREATE TABLE referring (id INTEGER PRIMARY KEY, k INTEGER REFERENCES keyed (id));
-- setup: INSERT INTO referring VALUES (1, 1), (2, 2);
-- setup: CREATE VIEW seen AS SELECT g, sum(i) AS total FROM big GROUP BY g;
-- setup: CREATE MACRO twice(a) AS a * 2;
-- setup: COPY big TO 'big.parquet';
-- setup: COPY big TO 'big.csv';
-- setup: COPY (SELECT i, s FROM big) TO 'big.json';

-- parser and binder
SELECT 42;
SELECT 1 + 2 * 3 AS a, 'x' || 'y', NOT true, CASE WHEN 1 = 2 THEN 'a' ELSE 'b' END;
WITH a AS (SELECT i FROM small), b AS (SELECT i + 1 AS j FROM a) SELECT * FROM a, b WHERE i = j;
SELECT twice(i) FROM small;
SELECT * FROM seen;
SELECT * EXCLUDE (d) REPLACE (g + 1 AS g) FROM big LIMIT 3;
SELECT COLUMNS('^n') FROM small;
PREPARE p AS SELECT $1 + i FROM small; EXECUTE p(3); DEALLOCATE p;
EXPLAIN SELECT g, count(*) FROM big WHERE i > 3 GROUP BY g;
EXPLAIN ANALYZE SELECT g, count(*) FROM big WHERE i > 3 GROUP BY g;
DESCRIBE big;
SUMMARIZE small;
SHOW TABLES;

-- expressions and functions
SELECT i::VARCHAR, s::BLOB, d::DECIMAL(9, 3), d::INTEGER FROM big;
SELECT upper(s), length(s), substring(s, 2, 3), replace(s, 'e', 'i') FROM big;
SELECT regexp_matches(s, '1.*2'), regexp_extract(s, '([0-9]+)', 1) FROM big;
SELECT date_trunc('month', DATE '2020-01-01' + i::INTEGER), strftime(DATE '2020-01-01' + i::INTEGER, '%d.%m.%Y') FROM big;
SELECT list_transform(l, lambda x: x + 1), list_sort(l), len(l) FROM lists;
SELECT st.a, st.b, m[i], unnest(l) FROM lists;
SELECT i FROM big WHERE s LIKE '%9%' AND d BETWEEN 3 AND 700 AND i NOT IN (1, 2, 3);
SELECT to_json(st), '{"a": [1, 2]}'::JSON->'a' FROM lists;
SELECT DATE '2020-01-01'::TIMESTAMPTZ + INTERVAL 1 MONTH;

-- operators
SELECT g, sum(i), avg(d), min(s), count(DISTINCT s) FROM big GROUP BY g;
SELECT count(*), sum(i), max(s) FROM big;
SELECT s, count(*) FROM big GROUP BY s;
SELECT g, i % 3, count(*) FROM big GROUP BY CUBE (g, i % 3);
SELECT string_agg(s, ','), list(i), median(d), mode(g) FROM big;
SELECT DISTINCT g FROM big;
SELECT * FROM big ORDER BY s DESC;
SELECT * FROM big ORDER BY d LIMIT 5 OFFSET 2;
SELECT * FROM big JOIN small USING (i);
SELECT * FROM small LEFT JOIN big USING (i) WHERE g > 3;
SELECT * FROM small a FULL JOIN small b ON a.i = b.i + 3;
SELECT count(*) FROM small a JOIN small b ON a.i < b.i;
SELECT count(*) FROM small a JOIN small b ON a.i < b.i AND a.n <> b.n;
SELECT * FROM small, small b;
SELECT * FROM small WHERE EXISTS (SELECT 1 FROM big WHERE big.i = small.i AND g = 3);
SELECT i, (SELECT max(s) FROM big WHERE g = small.i) FROM small;
SELECT * FROM small a ASOF JOIN small b ON a.i >= b.i;
SELECT i, row_number() OVER (PARTITION BY g ORDER BY d), sum(i) OVER (ORDER BY i ROWS 3 PRECEDING) FROM big;
SELECT i, rank() OVER (ORDER BY g), lag(s) OVER (ORDER BY i), first_value(i) OVER (PARTITION BY g ORDER BY i) FROM big;
SELECT i FROM big QUALIFY row_number() OVER (PARTITION BY g ORDER BY i) = 1;
SELECT i FROM small UNION SELECT g FROM big;
SELECT i FROM small UNION ALL SELECT g FROM big;
SELECT i FROM small EXCEPT SELECT g FROM big;
SELECT i FROM small INTERSECT ALL SELECT g FROM big;
WITH RECURSIVE r(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM r WHERE n < 20) SELECT * FROM r;
PIVOT (SELECT g, i % 3 AS k, i FROM big) ON k USING sum(i);
UNPIVOT (SELECT i, i + 1 AS j FROM small) ON i, j;
SELECT * FROM big USING SAMPLE 10 ROWS;
SELECT * FROM big TABLESAMPLE 10 PERCENT (bernoulli);

-- statements that change data
CREATE OR REPLACE TABLE made AS SELECT * FROM big;
CREATE OR REPLACE TABLE made (a INTEGER, b VARCHAR DEFAULT 'x', CHECK (a > 0)); INSERT INTO made (a) VALUES (1), (2);
INSERT INTO keyed VALUES (5, 'other') ON CONFLICT DO UPDATE SET v = excluded.v;
UPDATE keyed SET v = v || '!' WHERE id = 3; UPDATE keyed SET v = 'v3' WHERE id = 3;
DELETE FROM keyed WHERE id = 7; INSERT INTO keyed VALUES (7, 'v7');
MERGE INTO keyed USING small ON id = i WHEN MATCHED THEN UPDATE SET v = n;
BEGIN; INSERT INTO small VALUES (100, 'z'); ROLLBACK;
BEGIN; CREATE TABLE gone AS FROM small; ALTER TABLE gone ADD COLUMN c INTEGER DEFAULT 3; DROP TABLE gone; COMMIT;
CREATE TABLE indexed AS SELECT i, s FROM big; CREATE INDEX x ON indexed (s); SELECT * FROM indexed WHERE s = 'text 9'; DROP TABLE indexed;
CREATE SCHEMA other; CREATE VIEW other.v AS SELECT 1; CREATE SEQUENCE other.q; SELECT nextval('other.q'); DROP SCHEMA other CASCADE;
CREATE TYPE mood AS ENUM ('a', 'b'); SELECT 'a'::mood; DROP TYPE mood;
ATTACH 'other.db' AS o; CREATE OR REPLACE TABLE o.t AS FROM big; CHECKPOINT o; SELECT sum(i) FROM o.t; DETACH o;
ATTACH ':memory:' AS o; CREATE TABLE o.t AS FROM small; DETACH o;

-- foreign keys, and statements that fail
INSERT INTO referring VALUES (3, 3); DELETE FROM referring WHERE id = 3;
-- fails: INSERT INTO referring VALUES (3, 1000);
-- fails: DELETE FROM keyed WHERE id = 2;
UPDATE keyed SET id = id + 1000 WHERE id > 90; UPDATE keyed SET id = id - 1000 WHERE id > 1000;
-- fails: INSERT INTO keyed VALUES (5, 'again');
-- fails: SELECT nothing FROM small;
-- fails: SELECT 'x'::INTEGER FROM small;
SELECT max(k) FROM (SELECT i + 1 AS k, g FROM big) GROUP BY g ORDER BY g LIMIT 2;
ALTER TABLE lists ADD COLUMN extra INTEGER; ALTER TABLE lists DROP COLUMN extra;
ALTER TABLE lists ALTER i TYPE INTEGER; ALTER TABLE lists ALTER i TYPE BIGINT;

-- files
SELECT count(*), sum(i) FROM 'big.csv';
SELECT * FROM read_csv('{upstream}/data/csv/customer.csv');
FROM sniff_csv('big.csv');
SELECT * FROM 'big.parquet' WHERE i > 4990;
SELECT * FROM parquet_metadata('big.parquet');
SELECT * FROM 'big.json';
COPY big TO 'made.csv';
COPY big TO 'made.parquet';
COPY big TO 'made.json';
COPY (SELECT * FROM big) TO 'parts' (FORMAT csv, PARTITION_BY (g), OVERWRITE_OR_IGNORE);
FROM glob('*.csv');

-- settings and system views
SET threads = 1; SET memory_limit = '1GB'; RESET memory_limit;
SELECT * FROM duckdb_functions();
SELECT * FROM duckdb_settings();
SELECT * FROM duckdb_tables(), duckdb_columns();
SELECT * FROM information_schema.tables;
PRAGMA table_info('big');
PRAGMA database_size;

-- extensions
CALL dbgen(sf = 0.001, schema = 'main', suffix = '_x', overwrite = true);
SELECT * FROM test_all_types();
