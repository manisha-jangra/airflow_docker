# 🚀 Airflow + dbt Ecommerce Pipeline

This project demonstrates how to build a **data pipeline using Apache Airflow and dbt (Data Build Tool)** with Docker.

It includes:

* Airflow orchestration
* dbt transformations
* PostgreSQL database
* Docker-based setup

---

## 📌 Architecture

```
Airflow (Scheduler + Worker)
        │
        ▼
   dbt (Transformations)
        │
        ▼
PostgreSQL (Database)
```

---

## 🛠️ Tech Stack

* Apache Airflow
* dbt
* Docker
* PostgreSQL

---

## 📂 Project Structure

```
airflow_docker/
│
├── dags/                     # Airflow DAGs
│   └── dbt_pipeline.py
│
├── logs/                     # Airflow logs (ignored)
├── plugins/                  # Custom plugins (optional)
├── config/                   # Airflow configs
│
├── docker-compose.yaml       # Airflow setup
│
└── dbt_projects/
    └── ecommercev2_dbt/
        ├── ecommerce_project/
        ├── profiles.yml
        ├── .env
```

---

## ⚙️ Prerequisites

Make sure you have:

* Docker installed
* Docker Compose installed
* Git installed

---

## 🚀 Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd airflow_docker
```

---

### 2️⃣ Configure Environment Variables

Create a `.env` file:

```bash
DBT_HOST=host.docker.internal
DBT_PORT=5433
DBT_USER=postgres
DBT_PASSWORD=your_password
DBT_DBNAME=ecommerce
DBT_SCHEMA=public
```

---

### 3️⃣ Start Airflow

```bash
docker compose up -d
```

---

### 4️⃣ Access Airflow UI

Open:

```
http://localhost:8080
```

Default credentials:

```
username: airflow
password: airflow
```

---

### 5️⃣ Enable DAG

* Search for: `dbt_ecommerce_pipeline`
* Turn it ON
* Click **Trigger DAG**

---

## 🔄 DAG Workflow

The pipeline consists of two tasks:

1. `dbt_run` → runs transformations
2. `dbt_test` → runs data tests

```
dbt_run  →  dbt_test
```

---

## 🧪 Running dbt manually (optional)

Inside container:

```bash
docker exec -it airflow_docker-airflow-worker-1 bash

cd /opt/dbt_projects/ecommercev2_dbt/ecommerce_project

dbt run
dbt test
```

---

## ⚠️ Important Notes

### 🔹 Database Connectivity

* Use `host.docker.internal` as DB host
* Use port `5433` (mapped from host)

---

### 🔹 Disable Example DAGs

In `docker-compose.yaml`:

```yaml
AIRFLOW__CORE__LOAD_EXAMPLES: 'false'
```

---

### 🔹 Fix Windows Line Ending Issue

If you face errors like:

```
could not translate host name "mydb\n"
```

Run:

```bash
dos2unix /opt/dbt_projects/ecommercev2_dbt/.env
```

---

## 🧹 Cleanup

To stop containers:

```bash
docker compose down
```

To remove volumes:

```bash
docker compose down -v
```

---

## 📈 Future Improvements

* Add CI/CD pipeline
* Add dbt docs hosting
* Add alerting (Slack / Email)
* Use Airflow Variables / Secrets Manager

---

## 👩‍💻 Author

Manisha Jangra

---

## ⭐ Contribution

Feel free to fork and improve this project.
