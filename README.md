# Orchestrated ELT and Dimensional Modeling

A local reference implementation of an ELT pipeline that separates orchestration, transformation, and analytical storage. Airflow coordinates dbt models and tests against DuckDB, transforming raw order data into a dimensional model for downstream analytics. 

## Tech Stack

| Layer            | Tool              |
|------------------|-------------------|
| Orchestration     | Apache Airflow     |
| Transformation    | dbt (DuckDB adapter) |
| Analytical Engine | DuckDB              |
| Data Source       | CSV (Seeded Data)   |
| Language          | Python + SQL        |

## Data Model

The pipeline builds a star schema with:

### Fact Table
- `fct_orders`: Order-level data, joined with products and calculated total sales

### Dimension Tables
- `dim_customers`: Full name, email, signup region/year
- `dim_products`: Product metadata with category and price

### Staging Models
- Raw seed cleanup and typing

## Pipeline Flow

```
    ┌──────────────┐
    │   Airflow    │
    └──────┬───────┘
           │
           ▼
   ┌──────────────────┐
   │dbt run + dbt test│
   └──────┬───────────┘
          │
          ▼
     ┌───────────┐
     │   DuckDB  │
     └───────────┘
```

## Potential downstream metrics
- Total sales by category
- Customers by region
- Repeat customer rate
- Lifetime value (LTV)

## dbt Features Used

- `seeds`, `ref`, `sources`
- `tests`: unique + not null
- `Jinja` + `strptime()` for DuckDB compatibility
- `schema.yml` documentation
- Materializations: `view`, `table`

## Project Structure

```
.
├── dags/
│   ├──dbt_duckdb_dag.py           
├── dbt_duckdb_project/
│   ├── models/
│   │   ├── staging/
│   │   │   ├── stg_customers.sql
│   │   │   ├── stg_products.sql
│   │   │   └── stg_orders.sql
│   │   ├── marts/
│   │   │   ├── dim_customers.sql
│   │   │   ├── dim_products.sql
│   │   │   └── fct_orders.sql
│   ├── seeds/
│   │   ├── customers.csv
│   │   ├── products.csv
│   │   └── orders.csv
```

### Airflow DAG

This project includes an [Apache Airflow](https://airflow.apache.org/) DAG that orchestrates the full dbt workflow locally. The DAG includes the following steps:

1. **Install dependencies** with `dbt deps`
2. **Seed data** from local CSVs with `dbt seed`
3. **Build models** using `dbt run`
4. **Run tests** to validate models with `dbt test`

The DAG is manually triggerable (no schedule by default) and is designed to run against a local DuckDB target. This DAG orchestrates the full dbt workflow using BashOperators.

DAG file path:
```
dags/dbt_duckdb_pipeline.py
```

### Airflow Grid View

![Airflow Grid View](assets/airflow_grid_view.png)

---

## How to Run

1. Clone the repo
2. Set-up the virtual environment
3. Install dependencies (`pip install -r requirements.txt`)
4. Initialize Airflow
5. Start Airflow
6. Trigger the DAG

---

## Real-World Use Case

This project simulates a modern ELT workflow in production. The DAG orchestrates a dbt transformation pipeline that turns raw order data into clean, analytics-ready models.

The implementation demonstrates:
- Using Airflow to automate data workflows
- Structuring dbt models with staging, marts, and tests
- Working with DuckDB for fast, local analytics
- Following best practices like modular SQL, testing, and scheduling

This setup could easily be adapted to power dashboards, cohort analysis, LTV tracking, or daily reporting in a real e-commerce company.

---

## Author

**Melissa Nicholas**  
Senior Analytics Engineer | Applied Statistician | Data Nerd & Systems Thinker  
[Connect on LinkedIn](https://www.linkedin.com/in/melissa-nicholas-7a143593/)
