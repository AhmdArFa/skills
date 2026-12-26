# Dataframe Schema Gate: Validate at the Boundary, Fail With All the Evidence

Use this skill whenever Ahmed work loads a dataframe from a source that can drift: a customer ERP extract behind STAR, a hospital BI file, a Sheet feeding the car parts catalog, OCR validation output, or a dataset handed to the ten agent team. It is based on Pandera, the Union.ai open source dataframe validation library, rewritten in our own words. The core rule: declare the schema the code assumes, validate at the moment data crosses into our code, and collect every failure in one report instead of dying on the first bad cell or, worse, answering on broken data.

This skill is the runtime partner of data_contract_first. The contract is the agreement between producer and consumer, versioned and owned. The schema gate is the executable check inside the pipeline that enforces the part of that agreement a dataframe can prove: columns, types, nullability, allowed values, ranges, uniqueness, and cross column rules.

## Where the gate sits

1. At ingestion: right after reading a file, query result or Sheet, before any cleaning. Cleaning code written against assumed types is where silent corruption starts.
2. Between pipeline stages: the output of extraction is the input contract of transformation, and the output of transformation is the input contract of the dashboard or agent answer layer. Validate both sides of any stage someone else may edit.
3. At function boundaries that matter: a function that computes money, stock or a reported figure validates its input frame and its output frame. Cheap functions skip this, reported numbers never do.

## Writing a schema that earns its keep

- Columns: name every required column, and decide explicitly whether extra columns are allowed. Extra columns allowed is fine for extracts that grow, but then log the new column names so growth is seen, not absorbed silently.
- Types: declare the type the business means, not the type the file happens to carry. An amount stored as text with thousands separators is a failed gate or an explicit, logged coercion, never a quiet cast buried in a notebook.
- Coercion discipline: coercion is allowed only when it is named in the schema, counted, and reported. If coercion changes a value meaning, for example a date parsed day first versus month first, it is forbidden until a human decides. Count coerced cells per column and fail above a stated rate.
- Nullability: required means no nulls and no empty strings and no placeholder values like N/A or a dash. List the placeholder spellings the source actually uses, Arabic and English, and treat them as nulls before checking.
- Allowed values: every status, category and currency column gets a closed list. A new value is a schema change with a human decision, not a surprise the dashboard groups into other.
- Ranges and patterns: amounts not negative where the business forbids it, percentages between 0 and 100, dates not in the future, part numbers and national ids matching their pattern after normalization rules are stated.
- Uniqueness and grain: declare the key and the grain in one sentence, one row per branch per day, one row per part number, and check duplicates on exactly that key. Most double counting bugs are grain bugs wearing a schema costume.
- Cross column rules: header total equals sum of lines within tolerance, end date not before start date, discount never above gross. Shape checks catch typos, cross column checks catch meaning.
- Statistical checks last: row count in an expected band, mean or share within a band learned from history. These catch a truncated extract that is perfectly shaped. Bands come from observed history plus margin, dated, never copied from an example.

## Lazy validation: one report, all failures

Validate in lazy mode so one run returns every failure, grouped by rule, with the offending row keys, not only counts. The report is the fix list for the data owner. Fail fast mode is only for interactive debugging. A gate that reports one error per run trains everyone to bypass the gate.

Each failure line carries: rule id, column, expected, observed count, percent of rows, and up to a few example keys. Never dump full customer rows into logs, reports or agent context. Keys and counts fix data, row dumps leak it.

## Schema inference is a draft, never the truth

Inferring a schema from a sample file is a fast way to start, and a fast way to bless today bugs as tomorrow rules. Inferred schemas get human review line by line: tighten nullability, close the allowed value lists, set ranges from business meaning, and delete checks that only describe accidents of the sample. The reviewed schema is versioned with the code that consumes it.

## Synthetic data from the schema

A declared schema can generate synthetic frames for tests, including edge rows: boundary amounts, empty strings, duplicate keys, unknown status. Tests built from the schema stay honest when the schema changes, because the fixtures regenerate. Synthetic only, never copies of customer rows with names swapped.

## Apply it to Ahmed work

- STAR: every domain extract, sales, purchasing, inventory, finance, passes a schema gate before the answer layer may use it. A failing gate means abstention with a named reason, data failed validation, rule ids attached, instead of a confident number. Salary related columns stay classified and role bound per the contract skill, the gate checks shape, never permission.
- Hospital BI and OCR validation: gate the extract and the OCR output frame, required fields, allowed document types, confidence between 0 and 1, national id pattern. Low confidence rows route to review by rule, not by eyeballing.
- Car parts catalog and Sheets: gate every import, part number key unique, fitment fields required, price numeric and positive where present, and derive catalog counts from the validated frame itself. Prices stay private, failure reports carry keys and counts only.
- Ten agent team: the accountant and researcher roles refuse figures from a frame that has not passed its gate, and quote the failing rule ids. Other roles may draft, but never quote numbers from an ungated frame.

## Minimal shape, in plain words

One schema per dataset, kept next to the consuming code:

```text
dataset: sales_daily
grain: one row per branch per day
columns:
  branch_id: text, required, part of key
  sales_date: date, required, not in future, part of key
  currency: text, required, allowed [SAR]
  net_sales: number, required, not negative, coercion counted
rules:
  key_unique: [branch_id, sales_date]
  row_count_band: from history, dated
  placeholders_as_null: ["", "N/A", "-"]
on_failure: lazy report, rule ids plus example keys, stop the answer layer
```

When Pandera itself is adopted in a project, the same declarations map to its DataFrameSchema or DataFrameModel forms, with lazy validation on. Pin the version: the library is still 0.x and its imports moved to backend modules such as pandera.pandas, so upgrades are reviewed, never floated.

## Safety rules

- Do not install Pandera or any validation dependency into a customer system or Ahmed laptop without his approval. The gate logic works with plain pandas checks first, the library is an accelerator, not a prerequisite.
- Failure reports carry rule ids, counts and example keys only. No customer rows, no salary values, no personal data in logs or agent context.
- A passing gate proves shape, not truth. Freshness, permission and measure definitions stay with the data contract and access control.
- Never weaken a rule to make a run pass. A rule change is a schema version change with a reason and an owner.

## Sources

- Pandera, Union.ai open source project, MIT, checked 2026-12-26, 4576 stars, last pushed 2026-12-25: https://github.com/unionai-oss/pandera
