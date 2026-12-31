# Join Fanout Gate: Prove the Join Did Not Multiply or Drop the Money

Use this skill whenever Ahmed work joins tables before counting or summing: STAR answers over a client ERP (headcount, payroll, expenses by department), hospital BI, Power BI models, car parts catalog and stock, any SQL or pandas merge whose result feeds a number someone will act on. It distills the generic test discipline of dbt and dbt-utils, studied at source on 2026-12-31, rewritten in our own words, nothing installed, no code copied.

## The failure this gate exists for

A join can be wrong in two silent directions at once. Duplication: the lookup side has two rows for one key, so every matching fact row multiplies and its measures are summed twice. Dropping: orphan keys and null keys vanish in an inner join, so real rows leave the total without an error. The dangerous case is when both happen together and the row count comes back unchanged, looking healthy while the money moved.

Measured on synthetic data, 2026-12-31: 6 invented employees, salary total 57,000. Joining to a departments lookup where Sales had leaked a second history row gave 6 rows back, fanout exactly 1.00, and salary 64,000. Two Sales employees doubled, one null department and one orphan department dropped, net rows identical, total wrong by 7,000. Joining employees to their allowances (many rows per employee) and then summing salary gave 59,000 against a true 57,000, and COUNT(*) said 6 while only 3 distinct employees were actually in the result and true headcount was 6. Row count alone proved nothing in both cases.

## The gate, before trusting any joined number

1. Declare the grain and the cardinality in writing, before writing the join. One row per what, on each side, and the expected relationship: many to one, one to one, one to many. A many to many join is not a join, it is a modeling decision: it needs a bridge table with weights or an allocation rule agreed with the business, never a bare join on a shared attribute like department name.
2. Prove the lookup side is unique on the join key, at the grain you declared. This is the dbt unique test on a primary key and dbt-utils unique_combination_of_columns when the key is composite, for example employee plus month. Neither column alone needs to be unique, the combination must be. History tables are the usual leak: filter to the current row, or join point in time, before the lookup touches facts. Pair unique with not null, because unique tests ignore nulls and a thousand null keys pass uniqueness while matching nothing.
3. Count orphans and null keys on the fact side, and decide their fate explicitly. This is the dbt relationships test, referential integrity that warehouses rarely enforce for you, with dbt-utils relationships_where when some rows are legitimately excluded, for example test entities or very recent rows still loading. Orphans are reported with their measure total, never silently dropped: in the synthetic test the orphan allowance of 999 and the orphan department employee are findings, not rounding.
4. Reconcile control totals across the join, not just row counts. For every measure that comes from the preserved side, sum before and sum after must match, or the difference must be fully explained by named orphan and null rows. dbt-utils equal_rowcount and cardinality_equality are useful members of this family, but the synthetic test shows equal row count with a wrong total, so totals and distinct key counts are mandatory partners. Check three numbers: rows, distinct grain keys, and measure sum, before and after.
5. Aggregate the many side to the fact grain before joining, whenever the question is at fact grain. Total allowances per employee first, then join one to one. Summing a fact measure after a one to many join counts it once per child row. If the question truly needs child grain, say so, and then parent measures must not be summed at all, only child measures, with parent attributes carried as labels.
6. Treat DISTINCT and COUNT DISTINCT as masks, not fixes. They can make a headcount look right over a duplicated join while every sum stays wrong, and they hide the duplicate that will bite the next query. Fix the grain, then the plain count is correct and cheaper.
7. Use a semi join for existence questions. "Employees who have any allowance" is a filter, not a join: EXISTS or IN keeps one row per employee by construction and cannot fan out.
8. Mind key hygiene. Null never equals null in SQL, so null keys drop out of inner joins and pile into one bucket in group by. Names are not keys: department name in Arabic and English, trailing spaces, and renamed departments create orphans that look like real categories. Join on stable ids, report unmatched names as a data finding.
9. In STAR specifically, this gate sits beside abstention. If cardinality cannot be proven on the client system, or orphans carry material measure, the answer states the limitation or abstains on that breakdown instead of presenting a multiplied total with confidence. Salary breakdowns get the strictest version: unique lookup proven, totals reconciled, or no number.

## Measured application, 2026-12-31

Synthetic fixture, invented data only, saved at hidden_files/2026-12-31-join-fanout/test_join_fanout.py in the goal workspace. Broken lookup: lookup_not_unique Sales x2 flagged, orphan Ghost and one null key flagged, rows 6 to 6 with salary 57,000 to 64,000. Clean lookup: uniqueness passes, orphans still reported, inner join drops to 4 rows and 42,000, which is why the drop must be a stated decision. Naive allowance join: salary overstated 57,000 to 59,000, COUNT(*) 6 against 3 distinct employees. Correct pattern, pre-aggregate then join: 6 rows, salary 57,000 exact, allowances 4,400, orphan 999 excluded and named. All assertions passed.

## Apply it to Ahmed work

- STAR: every generated query that joins employees to departments, branches, or allowance and deduction tables passes this gate in review and in live tests. Headcount 481 and largest department checks stay honest only if the department lookup is unique and orphans are counted. Expenses by department: pre-aggregate or prove many to one.
- Hospital BI and Power BI: relationship cardinality in the model is this same declaration. A many to many relationship in Power BI is a red flag to resolve with a bridge, not a setting to accept.
- Car parts: catalog 16,884 parts joined to stock and prices by part number. Duplicate part numbers in any sheet multiply stock value. Unique combination of part number plus warehouse, orphan stock rows reported.
- Ten agent team: accountant and researcher agents declare grain and cardinality in every data brief, reviewer checks the three reconciliation numbers before a client number ships.

## Limits, stated plainly

The gate proves a join preserved rows and totals. It does not prove the join is semantically right: joining on the wrong id, or to the wrong period, reconciles perfectly and answers the wrong question. Point in time correctness is its own gate. dbt and dbt-utils were studied as method, not installed, and STAR does not need dbt to apply this: the checks are plain SQL or pandas assertions wherever the query runs.

## Sources

- dbt-labs/dbt-utils, Apache-2.0, 1851 stars checked 2026-12-31, last pushed 2026-12-17: https://github.com/dbt-labs/dbt-utils. Generic tests studied from its README: unique_combination_of_columns, equal_rowcount, cardinality_equality, relationships_where.
- dbt-labs/dbt-core, Apache-2.0, 14390 stars checked 2026-12-31: the four built in generic tests unique, not_null, accepted_values, relationships, and the failing rows test model. Method rewritten in our own words, no text or code copied.
