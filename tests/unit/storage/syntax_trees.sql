-- The queries behind syntax_trees.tsv, for serialize_parser_test.lpscr. Rebuild the file with the reference CLI:
--   <reference duckdb> -batch < tests/unit/storage/syntax_trees.sql > tests/unit/storage/syntax_trees.tsv
.mode list
.headers off
.separator "\t"
SET storage_compatibility_version='latest';
CREATE TABLE s(n INTEGER, q VARCHAR);
INSERT INTO s VALUES
(1,$$SELECT 1, -2.50, 'it''s', NULL, true, 1e30, 170141183460469231731687303715884105727, '\xAA'::BLOB$$),
(2,$$SELECT DISTINCT ON (a) a AS "A b", t.* EXCLUDE (x, s.y) REPLACE (z + 1 AS z) RENAME (q AS r) FROM t WHERE a > 1 AND NOT b OR c IS NULL ORDER BY a DESC NULLS LAST, b LIMIT 5 OFFSET 2$$),
(3,$$SELECT CASE WHEN a THEN 1 ELSE 2 END, a BETWEEN 1 AND 2, CAST(a AS DECIMAL(10, 2)), TRY_CAST(b AS STRUCT(x INTEGER, y VARCHAR[])), c COLLATE nocase FROM c.s.t$$),
(4,$$SELECT sum(x) FILTER (WHERE y), string_agg(DISTINCT a, ',' ORDER BY b), lag(x, 1, 2) OVER (PARTITION BY p ORDER BY o ROWS BETWEEN 1 PRECEDING AND UNBOUNDED FOLLOWING EXCLUDE TIES) FROM t GROUP BY ROLLUP (a, b) HAVING count(*) > 1 QUALIFY true$$),
(5,$$WITH RECURSIVE r(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM r WHERE n < 5), m AS MATERIALIZED (FROM r) SELECT * FROM r, m$$),
(6,$$SELECT 1 UNION ALL BY NAME SELECT 2 EXCEPT SELECT 3 INTERSECT SELECT 4$$),
(7,$$SELECT * FROM a LEFT JOIN b USING (k) ASOF JOIN c ON a.t >= c.t POSITIONAL JOIN d$$),
(8,$$SELECT (SELECT 1), EXISTS (SELECT 2), x IN (SELECT 3), x > ALL (SELECT 4), [1, 2][1:2], {'a': 1}.a, x -> x + 1, lambda y: y, $p, $p, #1, COLUMNS('a.*') FROM (VALUES (1, DEFAULT), (2, 3)) v(x, y)$$),
(9,$$FROM range(3) WITH ORDINALITY AS r(i, o) TABLESAMPLE reservoir(20 ROWS) REPEATABLE (7)$$),
(10,$$FROM t AT (VERSION => 3) PIVOT (sum(v) FOR y IN (2000, 2010 AS z) GROUP BY g)$$),
(11,$$FROM t UNPIVOT INCLUDE NULLS (v FOR n IN (a, b, c))$$),
(12,$$SELECT * FROM (DESCRIBE t), (SUMMARIZE SELECT 42)$$),
(13,$$SELECT * EXCLUDE (one, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve, thirteen, fourteen) FROM t$$),
(14,$$SELECT 'a'::my_type(3, 'x'), 1::sch.other, INTERVAL 3 DAY, DATE '2020-01-01' LIMIT 10 PERCENT$$);
SELECT n, json_quote(q), j, json_quote(json_deserialize_sql(j)) FROM (SELECT n, q, json_serialize_sql(q, skip_null := true, skip_default := true) j FROM s) ORDER BY n;
