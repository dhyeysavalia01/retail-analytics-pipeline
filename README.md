# 🛒 Retail Analytics Pipeline

An end-to-end retail data engineering ETL pipeline that transforms raw sales data into analytics-ready datasets using Python, Parquet, MySQL, and SQL.

## 🏗️ Architecture

![architecture flow](arc-flow.png)


## ⚙️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | ETL pipeline |
| Pandas | Data processing |
| PyArrow | Parquet storage |
| MySQL | Relational data storage |
| SQLAlchemy | Database connectivity |
| PyMySQL | MySQL driver |
| python-dotenv | Credential management |

## ✨ Key Features

- Automated CSV data extraction.
- Missing value and duplicate handling.
- Data type validation and transformation.
- Revenue calculation and date-based partitioning.
- Parquet-based columnar storage.
- MySQL data ingestion.
- SQL-based retail analytics.
- Logging and exception handling.
- Environment-based database credential management.

## 📂 Project Structure

```text
retail-analytics-pipeline/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── parquet/
│
├── src/
│   ├── extract.py
│   ├── clean.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
│
├── sql/
│   └── analysis.sql
│
├── logs/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/retail-analytics-pipeline.git
cd retail-analytics-pipeline
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root
```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=retail_analytics
```

### 5. Configure MySQL

Create the database:

```sql
CREATE DATABASE retail_analytics;
```

Ensure the `retail_sales` table is created using the schema in your project.

### 6. Add the dataset

Place your raw retail CSV file inside:

```text
data/raw/
```

Configure its filename in the extraction module if necessary.

### 7. Execute the pipeline

From the project root:

```bash
python3 -m src.pipeline
```

## 📊 SQL Analytics

The pipeline supports analytical queries such as:

- Total revenue.
- Monthly revenue trends.
- Top-selling products.
- Country-wise revenue.
- Average order value.
- Daily sales performance.

See [`sql/analytics.sql`](sql/analysis.sql).


## 🎯 Project Objective

Demonstrate a modular ETL workflow covering data extraction, validation, transformation, columnar storage, relational database ingestion, and SQL-based analytics.

---

**Built with Python, Parquet and MySQL.**