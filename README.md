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

```mermaid
flowchart LR
    A[Airflow manual trigger] --> B[dbt build]
    B --> C[CSV seeds]
    C --> D[Staging views]
    D --> E[Dimension and fact tables]
    E --> F[Data integrity tests]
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

This project includes an [Apache Airflow](https://airflow.apache.org/) DAG that orchestrates the full dbt workflow locally. The DAG executes `dbt build`, which seeds, transforms and tests resources in dependency order. It is manually triggered and permits one active run to avoid overlapping writes to the local DuckDB database. Other processes must also avoid concurrent writes.

DAG file: `dags/dbt_duckdb_dag.py`. Set `DBT_PROJECT_DIR` to override the default repository-relative location.

### Successful local Airflow execution

![Successful DAG run](https://github.com/user-attachments/assets/4721530d-f288-4a30-b620-4d037f41bfd2)

![dbt build task logs](https://github.com/user-attachments/assets/0f9ef33d-59b3-42a9-aac1-2075e5c0b3ce)

Validated manually in a Python 3.11 Docker container using Airflow standalone.

---

## How to Run

Use Python 3.11 in a clean environment:

```bash
git clone https://github.com/melissa-nicholas/airflow-data-pipeline.git
cd airflow-data-pipeline
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the transformation independently of Airflow:

```bash
cd dbt_duckdb_project
dbt build --profiles-dir .
cd ..
```

Or start a local Airflow instance:

```bash
export AIRFLOW_HOME="$PWD/airflow_home"
export AIRFLOW__CORE__DAGS_FOLDER="$PWD/dags"
export AIRFLOW__CORE__LOAD_EXAMPLES=False
airflow standalone
```

Open http://localhost:8080 and trigger `dbt_duckdb_pipeline`. Use the credentials printed by Airflow or stored in `$AIRFLOW_HOME/simple_auth_manager_passwords.json.generated`. Unpause the DAG before triggering it.

## Model grain and limitations

`fct_orders` represents one row per order ID in the supplied single-product order dataset. Customer and product dimensions use their source IDs. The fact total is quantity multiplied by the seeded product price, not a historical transaction price; it should not be treated as audited revenue. The singular integrity test checks fact uniqueness, dimension references, positive quantities and consistent totals. CI imports the DAG and executes a clean dbt build; it does not execute a scheduled Airflow run.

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
[Connect on LinkedIn](https://www.linkedin.com/in/melissa-c-nicholas/)
