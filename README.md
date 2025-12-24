# n8n Workflow Popularity System

## Overview
This project implements an automated system to identify and track the popularity of **n8n workflows** across multiple platforms using **verifiable, real-world evidence**.

The system aggregates popularity signals from:
- **YouTube** (video engagement metrics)
- **n8n Community Forum** (Discourse-based discussions)
- **Google Search Trends** (search interest and trend changes)

All results are exposed through a **REST API**, are **country-segmented**, and are **cron-ready** for automated updates.

---

## Key Features
- Multi-source popularity aggregation
- Evidence-based metrics (views, likes, comments, replies, contributors, trends)
- Country segmentation (US, IN)
- REST API returning structured JSON
- Cron-ready automation for daily/weekly updates
- Graceful failure handling for rate-limited sources
- Production-ready project structure

---

## Tech Stack
- Python 3.11
- FastAPI
- SQLAlchemy
- SQLite (easily replaceable with PostgreSQL)
- YouTube Data API v3
- Discourse API (n8n Community Forum)
- Google Trends (pytrends)

---

## Project Structure
```
n8n-workflow-popularity/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│
├── collectors/
│   ├── youtube.py
│   ├── forum.py
│   ├── google_trends.py
│
├── jobs/
│   ├── update_youtube.py
│   ├── update_forum.py
│   ├── update_google.py
│   ├── update_all.py
│
├── requirements.txt
├── README.md
└── .env
```

---

## Setup Instructions

### 1. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment variables
Create a `.env` file in the project root:

```
DATABASE_URL=sqlite:///./workflows.db
YOUTUBE_API_KEY=your_youtube_api_key_here
```

---

## Running the API
Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open Swagger UI:
```
http://127.0.0.1:8000/docs
```

---

## Updating Popularity Data

### Run all collectors manually
```bash
python -m jobs.update_all
```

This command:
- Fetches YouTube engagement data
- Fetches forum popularity metrics
- Fetches Google search trend signals
- Updates the database safely

---

## API Endpoints

### Get all workflows
```
GET /workflows
```

### Filter by platform
```
GET /workflows?platform=YouTube
GET /workflows?platform=Forum
GET /workflows?platform=Google
```

### Filter by country
```
GET /workflows?country=US
GET /workflows?country=IN
```

### Combined filters
```
GET /workflows?platform=YouTube&country=US
```

---

## Automation (Cron Ready)

The system is designed to run automatically without manual intervention.

### Example cron job (Linux / Server)
```
0 3 * * * python -m jobs.update_all
```

### Windows Task Scheduler
- Trigger: Daily or Weekly
- Action:
```
python -m jobs.update_all
```

---

## Data Trustworthiness
- YouTube data is fetched using the official **YouTube Data API v3**
- Forum data is fetched from the **Discourse JSON API**
- Google Trends data is fetched using **pytrends**
- No scraping or synthetic data is used

---

## Notes on Google Trends
Google Trends does not provide an official public API and is rate-limited.
The system handles this gracefully by:
- Retrying requests
- Skipping blocked keywords
- Continuing ingestion without crashing

This ensures production-safe automation.

---

## Scalability
The architecture supports scaling to **20,000+ workflows** by:
- Increasing keyword coverage
- Paginating API requests
- Switching to PostgreSQL
- Adding indexes and batch inserts
- Parallelizing ingestion jobs

---

## Author
Murali Karthic B S