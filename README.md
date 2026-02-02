# Visa Hunter 🇪🇺 🎯

**Automated Job Aggregator & Sponsorship Probability Scorer**

## 🚀 Mission
Finding a Visa Sponsorship job in Europe is a numbers game, but most aggregators are noisy. **Visa Hunter** is a high-performance Python system designed to:
1.  **Scrape** niche job boards (Relocate.me, LinkedIn, Landing.jobs).
2.  **Analyze** job descriptions using NLP keyword scoring to calculate "Sponsorship Probability".
3.  **Alert** via Telegram/Email only when probability > 80%.

## 🛠️ Tech Stack
-   **Core:** Python 3.12+
-   **Web Framework:** FastAPI (Async/Await)
-   **Task Queue:** Celery + Redis (for scheduled scraping)
-   **Database:** PostgreSQL (Production) / SQLite (Dev)
-   **Scraping:** HTTPX (Async HTTP) + Beautiful Soup 4
-   **Deployment:** Docker + Docker Compose

## 🏗️ Architecture
1.  **Ingest Service:** Periodic async workers fetch raw HTML/JSON.
2.  **Parser Engine:** Normalizes data into a unified `Job` schema.
3.  **Filter Pipeline:**
    -   *Hard Filter:* Must be in target countries (DE, NL, UK, FR).
    -   *Soft Filter:* Regex/NLP scoring for terms like "Visa Support", "Relocation Package".
4.  **Notification Service:** Pushes high-score jobs to user.

## 📦 Setup
```bash
# Clone repository
git clone https://github.com/BadisMh/visa-hunter.git
cd visa-hunter

# Install dependencies
pip install -r requirements.txt

# Run Dev Server
fastapi dev src/main.py
```

## ⚡️ Status
*Work in Progress. MVP Phase.*
