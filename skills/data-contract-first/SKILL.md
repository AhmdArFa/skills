# Data Contract First: Agree the Data Before Building on It

Use this skill whenever Ahmed work depends on a dataset someone else produces or can change: a customer ERP table behind VoGist, a hospital BI extract, a Sheet that feeds a page, a catalog file, or a dataset handed to the ten agent team. It is based on the Open Data Contract Standard (ODCS) v3.2.0 from the Bitol project, rewritten in our own words. The core rule: before writing queries, dashboards or agent answers on top of data, write down the agreement about that data in one versioned file, and make a check fail loudly when reality breaks the agreement.

## Why this exists

Most data bugs are not code bugs. A column gets renamed, a status value appears that nobody listed, amounts arrive in a different currency, rows stop arriving, and the dashboard or the agent keeps answering with confidence on broken ground. A data contract turns those silent breaks into named, testable promises between the producer of the data and everyone who consumes it.

## The contract, section by section

Write one YAML file per dataset, kept in version control next to the code that consumes it. Keep it small enough that a human reviews every change.

1. Fundamentals: contract name, version, status (draft, active, deprecated), owner team and a support channel. A dataset with no named owner has no contract, only hope.
2. Schema: the objects (tables, files, topics) and their properties (columns, fields). For each property that matters, record the business name in the words users actually say, the logical type, the physical type, whether it is required, whether it is a primary key, its grain, and its classification (public, internal, restricted, confidential). Add synonyms for the business words so an Arabic question maps to the right column without guessing.
3. Quality rules: attach checks to the object or property they protect. Start with the cheap library style metrics: null count, missing values (empty string, N/A and friends), invalid values against an allowed list or pattern, duplicate values on keys, and row count in an expected band. Each rule gets an id, a threshold, a unit (rows or percent), a severity, and the business impact if it fails. When a rule needs real logic, write it as one SQL query that returns a single number or boolean to compare.
4. Roles: who may read or write, and who approves access. Classification from the schema plus roles here is what decides what an answer may show, never the model mood.
5. Service level: freshness or latency (how old the newest row may be), update frequency, retention, and time to detect and repair. A correct number from stale data is still a wrong answer.
6. Definitions: link the authoritative definition of each measure. Revenue, margin and cost each need one definition, one grain and one currency, written once.

## How to write rules that earn their keep

- Cover the keys first: primary key required, unique, and no duplicates. Then foreign keys point at rows that exist. Then allowed values for every status and category column.
- Reconcile totals across objects: order header total equals the sum of its lines, within a stated tolerance. Shape checks catch typos, reconciliation catches meaning.
- Bound the numbers: amounts not negative where the business forbids it, dates not in the future, percentages between 0 and 100.
- Watch freshness separately from correctness. A table can pass every shape rule and still be three days stale.
- Severity is a decision, not decoration: error stops the pipeline or the answer, warn reports and continues. A warn nobody reads is the same as no rule, so every warn needs a named reader.
- Thresholds come from observed reality plus a margin, recorded with the date they were set. Never copy a threshold from an example.
- Every rule failure must return the offending rows or their keys, not only a count, so the fix starts from evidence.

## Change discipline

- A breaking change (column removed or renamed, type narrowed, allowed values changed, grain changed, definition changed) bumps the contract major version and needs consumer sign off before it lands.
- An additive change (new optional column, new table) bumps the minor version.
- Deprecated elements stay in the contract marked deprecated until every consumer confirms migration. Deleting the line first is how consumers break silently.
- The contract is reviewed like code: diff, owner approval, and the quality checks run in the same pipeline that ships the change.

## Apply it to Ahmed work

- VoGist: one contract per customer domain the agent may answer from, sales, purchasing, inventory, finance. The contract lists the tables, the measure definitions and grain, the currency, the freshness promise, and the classification of every property. Salary related properties are classified restricted and bound to the roles Ahmed already set, so the refusal rule is data in the contract, not only prompt text. When a question needs a property or measure that no active contract covers, the correct behavior is the abstention VoGist already promises, now with a named reason: outside contract.
- Hospital BI and validation work: contract the extract before the dashboard, keys, required fields, allowed values and freshness, so a broken extract fails at the door instead of inside a chart.
- Car parts catalog and Sheets that feed pages: contract the columns, the part number key, required fitment fields and row count band, and derive every count from the file itself. This pairs with the dataset change diagnosis skill: the contract says what should be true, diagnosis explains what changed when it stops being true.
- Ten agent team: the accountant and researcher roles refuse to report figures from a dataset with no contract, or with a failing error severity rule, and say which rule failed. Creative and strategy roles may still work, but never quote numbers from uncontracted data.

## Minimal starting template

Start with this shape and grow it. Field names follow the ODCS idea, values are ours to fill per dataset.

```yaml
name: sales_daily_contract
version: 1.0.0
status: draft
owner: data_team
schema:
  - name: sales_daily
    logicalType: object
    physicalType: table
    dataGranularityDescription: one row per branch per day
    quality:
      - id: row_count_band
        metric: rowCount
        mustBeBetween: [1, 100000]
    properties:
      - name: branch_id
        businessName: branch
        logicalType: string
        required: true
        classification: internal
      - name: sales_date
        businessName: sales date
        logicalType: date
        required: true
      - name: net_sales
        businessName: net sales
        logicalType: number
        required: true
        classification: internal
        quality:
          - id: net_sales_not_negative
            type: sql
            query: SELECT COUNT(*) FROM sales_daily WHERE net_sales < 0
            mustBe: 0
            severity: error
roles:
  - role: executive_reader
    access: read
slaProperties:
  - property: latency
    value: 1
    unit: d
    element: sales_daily.sales_date
```

## Safety rules

- A contract describes data, it never contains secrets, connection strings, passwords or real customer rows. Examples use synthetic values only.
- Classification and roles in a contract support access control, they do not replace it. Enforcement stays in the database and the application.
- Do not install a contract tool or connect a checker to a customer system without Ahmed approval. The file and plain SQL checks deliver most of the value with no new dependency.
- When the standard and our file disagree, say so plainly instead of claiming compliance we did not verify.

## Sources

- Open Data Contract Standard (ODCS) v3.2.0, Bitol project, Apache 2.0: https://github.com/bitol-io/open-data-contract-standard
- ODCS documentation, schema, data quality, roles and SLA sections: https://bitol-io.github.io/open-data-contract-standard/latest/
