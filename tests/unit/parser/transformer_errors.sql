-- The queries behind transformer_errors.tsv, for transformer_test.lpscr. Rebuild the file with the reference CLI:
--   <reference duckdb> -batch < tests/unit/parser/transformer_errors.sql > tests/unit/parser/transformer_errors.tsv
.mode list
.headers off
.separator "\t"
CREATE TABLE s(n INTEGER, q VARCHAR);
INSERT INTO s VALUES
(1,'SELECT INTERVAL ''2-3'' YEAR TO MONTH'),
(2,'VALUES (1), (2, 3)'),
(3,'SELECT ?, $a'),
(4,'SELECT sum(a) OVER w FROM t'),
(5,'SELECT 1 FROM t WINDOW w AS (), W AS ()'),
(6,'WITH a AS (SELECT 1), A AS (SELECT 2) SELECT 1'),
(7,'SELECT * EXCLUDE (a, A) FROM t'),
(8,'SELECT * REPLACE (1 AS a, 2 AS a) FROM t'),
(9,'SELECT 1 FROM t TABLESAMPLE 101%'),
(10,'SELECT a::DECIMAL(b)'),
(11,'SELECT rank() OVER (ORDER BY a ROWS BETWEEN UNBOUNDED FOLLOWING AND CURRENT ROW)'),
(12,'SELECT rank() OVER (ORDER BY a ROWS BETWEEN CURRENT ROW AND 1 PRECEDING)'),
(13,'WITH RECURSIVE r AS (SELECT 1 UNION SELECT 2 ORDER BY 1) FROM r'),
(14,'SELECT #0'),
(15,'SELECT a FROM t GROUP BY CUBE (a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q)'),
(16,'SELECT nullif(a)'),
(17,'SELECT if(a)'),
(18,'SELECT coalesce()'),
(19,'SELECT try()'),
(20,'FROM t TABLESAMPLE foo(10%)'),
(21,'SELECT cast(a AS foo.bar.baz.qux)'),
(22,'SELECT sum(1 IGNORE NULLS)'),
(23,'SELECT rank() OVER (w ORDER BY a) FROM t WINDOW w AS (ORDER BY b)'),
(24,'SELECT rank() OVER (w) FROM t WINDOW w AS (ORDER BY b ROWS CURRENT ROW)'),
(25,'SELECT rank() OVER (ORDER BY a ROWS 1 FOLLOWING)'),
(26,'SELECT rank() OVER (ORDER BY a ROWS BETWEEN 1 FOLLOWING AND CURRENT ROW)'),
(27,'SELECT rank() OVER (ORDER BY a ROWS BETWEEN 1 FOLLOWING AND UNBOUNDED PRECEDING)'),
(28,'SELECT $$a$$, a b c'),
(29,'PIVOT t ON 2 / 3 IN (1)'),
(30,'PIVOT t ON + 2 / 3 IN (1)'),
(31,'PIVOT t ON - ? IN (1)');
SELECT n, to_json(q), j->'error_message', coalesce(j->>'position', '-1') FROM (SELECT n, q, json_serialize_sql(q) j FROM s) ORDER BY n;
