# Multi-Source Product Data Pipeline

## Overview

This project implements a lightweight ETL pipeline that extracts product data from multiple sources, processes it, and stores it in structured formats for analysis.

The pipeline combines web scraping and API ingestion to simulate real-world data engineering workflows.

---

## Features

* Web scraping using Selenium
* API data ingestion using Requests
* Data cleaning and preprocessing with Pandas
* Data merging from multiple sources
* Duplicate removal and data normalization
* Storage in CSV and SQLite database

---

## Data Sources

* E-commerce website (books.toscrape.com)
* Public API (dummyjson.com)

---

## Tech Stack

* Python
* Pandas
* Selenium
* Requests
* SQLite
* SQLAlchemy

---

## How It Works

1. Extract data from website using Selenium
2. Fetch additional data from API
3. Clean and standardize datasets
4. Merge both datasets
5. Remove duplicates and handle missing values
6. Store results in:

   * CSV file (`products_clean.csv`)
   * SQLite database (`products.db`)

---

## Installation

```bash
pip install pandas requests selenium sqlalchemy webdriver-manager
```

---

## Run the Pipeline

```bash
python pipeline.py
```

---

## Output

* Clean dataset saved as CSV
* Structured data stored in SQLite database
* Console output showing number of records and sample data

---

## Project Structure

```
.
├── pipeline.py
├── products_clean.csv
├── products.db
└── README.md
```

---

## Future Improvements

* Add scheduling (Airflow / Cron)
* Handle larger datasets
* Add logging and error handling
* Deploy pipeline to cloud environment

---

## Author

Esraa Abdelazeem
