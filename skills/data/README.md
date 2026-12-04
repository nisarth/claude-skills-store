# Data

Skills for data analysis, visualization, querying, and pipeline management to extract insights from structured and unstructured data sources.

## Skills

| Skill | Description | Tier |
|-------|-------------|------|
| [analyze](analyze/) | Answer data questions from quick lookups to full analyses with narrative insights | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [build-dashboard](build-dashboard/) | Build interactive HTML dashboards with charts, filters, and KPI cards | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [create-viz](create-viz/) | Create publication-quality visualizations with Python using matplotlib, seaborn, or plotly | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [data-context-extractor](data-context-extractor/) | Extract tribal knowledge from analysts to generate company-specific data analysis skills | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [explore-data](explore-data/) | Profile and explore datasets to understand shape, quality, distributions, and patterns | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [sql-queries](sql-queries/) | Write correct, performant SQL across major warehouse dialects like Snowflake and BigQuery | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [statistical-analysis](statistical-analysis/) | Apply statistical methods including hypothesis testing, trend analysis, and outlier detection | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [write-query](write-query/) | Translate natural-language data needs into optimized SQL with CTEs and aggregations | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [validate-data](validate-data/) | QA an analysis before sharing with methodology, accuracy, and bias checks | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [data-pipeline](data-pipeline/) | Design and monitor data pipelines for reliable ingestion and transformation | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [etl-design](etl-design/) | Architect ETL and ELT workflows with scheduling, error handling, and data quality gates | ![Verified](https://img.shields.io/badge/tier-verified-green) |
| [data-modeling](data-modeling/) | Design dimensional models, star schemas, and entity-relationship diagrams for analytics | ![Verified](https://img.shields.io/badge/tier-verified-green) |

## Installation

Install all data skills:
```bash
./scripts/install.sh --category data
```

Or install individual skills:
```bash
cp skills/data/analyze/SKILL.md ~/.claude/commands/analyze.md
```

<!-- skills-index:start -->
## Full Skill Index (12)

| Skill | What it does | Source |
|---|---|---|
| [analyze](analyze/SKILL.md) | Answer data questions -- from quick lookups to full analyses. Use when looking up a single metric, investigating what's driving a trend or drop, comparing se... | store original |
| [build-dashboard](build-dashboard/SKILL.md) | Build an interactive HTML dashboard with charts, filters, and tables. Use when creating an executive overview with KPI cards, turning query results into a sh... | store original |
| [create-viz](create-viz/SKILL.md) | Create publication-quality visualizations with Python. Use when turning query results or a DataFrame into a chart, selecting the right chart type for a trend... | store original |
| [data-context-extractor](data-context-extractor/SKILL.md) | Generate or improve a company-specific data analysis skill by extracting tribal knowledge from analysts. Use when bootstrapping a context skill for your ware... | store original |
| [data-modeling](data-modeling/SKILL.md) | Design data models: dimensional modeling, star/snowflake schemas, normalization, entity relationships, and slowly changing dimensions. Use when designing a w... | store original |
| [data-pipeline](data-pipeline/SKILL.md) | Design and troubleshoot data pipelines. Covers ingestion, transformation, loading, orchestration, error handling, idempotency, and monitoring. Use when build... | store original |
| [etl-design](etl-design/SKILL.md) | Design ETL/ELT workflows: source extraction, transformation logic, incremental loading, schema evolution, and orchestration. Use when planning how data moves... | store original |
| [explore-data](explore-data/SKILL.md) | Profile and explore a dataset to understand its shape, quality, and patterns. Use when encountering a new table or file, checking null rates and column distr... | store original |
| [sql-queries](sql-queries/SKILL.md) | Write correct, performant SQL across all major data warehouse dialects (Snowflake, BigQuery, Databricks, PostgreSQL, etc.). Use when writing queries, optimiz... | store original |
| [statistical-analysis](statistical-analysis/SKILL.md) | Apply statistical methods including descriptive stats, trend analysis, outlier detection, and hypothesis testing. Use when analyzing distributions, testing f... | store original |
| [validate-data](validate-data/SKILL.md) | QA an analysis before sharing -- methodology, accuracy, and bias checks. Use when reviewing an analysis before a stakeholder presentation, spot-checking calc... | store original |
| [write-query](write-query/SKILL.md) | Write optimized SQL for your dialect with best practices. Use when translating a natural-language data need into SQL, building a multi-CTE query with joins a... | store original |
