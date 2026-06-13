# CSV to PostgreSQL ETL Pipeline

This project demonstrates a production-style ETL (Extract, Transform, Load) pipeline designed to mirror the foundational responsibilities of a Junior Data Engineer.

## 🎯 Core Competencies
* **ETL Architecture:** Decoupling pipeline logic into dedicated operational phases.
* **Data Sanitization:** Cleaning, standardizing schemas, and enforcing strict data types.
* **Database Ingestion:** Connecting Python to PostgreSQL via SQLAlchemy.
* **Automation:** Orchestrating components sequentially through a single entry point.

## 🏗️ Pipeline Flow

    [ CSV File ] ──> [ Python / Pandas ] ──> [ Data Cleaning ] ──> [ PostgreSQL ] ──> [ SQL Analytics ] 


### 📁 Repository Structure

```Plaintext

csv-postgres-pipeline/
│
├── data/
│   └── sales.csv           # Raw source dataset
│
├── scripts/
│   ├── extract.py          # Ingests and reads raw data
│   ├── transform.py        # Cleans and sanitizes data frames
│   └── load.py             # Loads structured data into PostgreSQL
│
├── requirements.txt        # Project dependencies (pandas, sqlalchemy, psycopg2)
├── main.py                 # Core pipeline orchestrator
└── README.md               # Project documentation
```

## 🚀 Getting Started

Install Dependencies:

    pip install -r requirements.txt

Run the Pipeline:

    python app.py