# ecommerce-data-pipeline
End-to-end data pipeline using Python, Pandas, and SQL with planned Airflow and BigQuery integration
# Ecommerce Data Pipeline

## Overview
This project demonstrates a simple end-to-end data pipeline:
- Data ingestion from CSV
- Data transformation using Python (Pandas)
- Aggregation for analytics

## Tech Stack
- Python
- Pandas
- SQL (planned)
- Airflow (planned)
- BigQuery (planned)

## Pipeline Flow
1. Ingest raw order data
2. Transform data (cleaning + enrichment)
3. Aggregate customer-level metrics
4. Store processed data for analytics

## How to Run
```bash
pip install -r requirements.txt
python scripts/transform.py
