# Point-in-Time History Gate: Answer As Of the Date Asked

A mutable source table only knows today. Joining today's employee, customer or product row to last January's facts rewrites history with raises, transfers, hires and leavers that had not happened yet. Keep versioned history and join on the interval that contains the asked date, never on the business key alone.

Source method studied 2026-12-29: dbt Developer Hub snapshots documentation, read in full, https://docs.getdbt.com/docs/build/snapshots. Rewritten in our own words, nothing installed, no upstream text or code copied. Config names changed across dbt 1.8, 1.9 and 1.12, check the version in use.

## Method
1. One row per version, half-open validity interval: valid_from inclusive, valid_to exclusive, current row valid_to null or a far future sentinel, one convention everywhere. Uniqueness lives on key plus valid_from, and the source key gets a uniqueness test before snapshotting.
2. Change detection: prefer a trustworthy updated_at timestamp strategy, it survives schema evolution. Check-columns only when no reliable timestamp exists, columns enumerated explicitly, remembering check without updated_at stamps run time, not change time.
3. Snapshot on a schedule matched to the change rate, right after data lands. Only the state at run time is seen: two changes between runs collapse into one version, delete plus reinsert between runs is invisible, and missed history cannot be rebuilt later. Snapshot tables ignore full refresh, protect them like originals.
4. Hard deletes are a decision, never an inherited default. Ignore leaves deleted rows current forever, invalidate closes the interval, an explicit deleted marker row keeps history continuous and auditable.
5. Two clocks: valid time, when it was true, and available time, when you knew. A backdated correction makes as corrected now and as known then two different legitimate answers. Store both, name the clock in every historical figure, and use the availability clock for training data joins.
6. Query with a range condition: valid_from at or before the asked date, and valid_to null or after it, deleted markers excluded. An equality join on the business key alone is the bug.

## Integrity checks before trusting an as-of answer
Overlapping intervals for one key, unexplained gaps inside an entity lifetime, multiple current rows, inverted intervals, duplicate key plus valid_from. Plant each fault once to prove the checker fires by name.

## Measured, synthetic
Six invented employees, twelve months, one raise, one leaver, one February hire, one department transfer, one backdated correction, one hard delete. Naive current join: total payroll wrong 6 of 12 months, department split wrong 8 of 12, absolute monthly payroll error summed to 18,000. January point-in-time Sales 9,000 and Ops 15,800 versus naive Sales 14,000 and Ops 11,800. As corrected now versus as known then differed by 300 in January. Ignoring the hard delete left a phantom employee in December, headcount 5 instead of 4. Clean history: 0 integrity findings. Planted broken copy: 6 findings across all four rule classes. Synthetic data proves the method, not any live system.

## Where it applies for us
STAR headcount, payroll and department questions with an as-of date, and honest abstention when the client source has no history. Hospital BI monthly trends. Car parts price and stock history. Ten agent team accountant and researcher trend reports.

## Guardrails
Salary history stays behind the same CEO only gate as current salary. Snapshot history is never rebuilt by full refresh or dropped casually. If the source never recorded the change, say the past is unanswerable instead of projecting today backwards.

## Done when
The history table passes interval integrity checks, the as-of join uses the range condition, the clock is named, and a naive join comparison shows the error the gate removes.
