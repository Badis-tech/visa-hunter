from fastapi import FastAPI, BackgroundTasks
from .config import settings
from .scraper import ScraperManager
from .schemas import JobResponse, JobScored
from .notifier import TelegramNotifier
from typing import List

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

# In-memory store for MVP
job_store: List[JobScored] = []

@app.get("/")
async def root():
    return {"message": "Visa Hunter is Online 🇪🇺", "docs": "/docs"}

@app.post("/scan", status_code=202)
async def trigger_scan(background_tasks: BackgroundTasks):
    """
    Trigger a background scrape of all configured job boards.
    """
    background_tasks.add_task(run_scan_task)
    return {"status": "Scan started in background"}

@app.get("/jobs", response_model=List[JobScored])
async def list_jobs():
    """
    List all high-scoring jobs found.
    """
    # Simple sort by score desc
    return sorted(job_store, key=lambda x: x.sponsorship_score, reverse=True)

async def run_scan_task():
    manager = ScraperManager()
    raw_jobs = await manager.run_all()
    
    notifier = TelegramNotifier()

    # Process and Score Jobs
    for job in raw_jobs:
        score = 0
        matches = []
        
        # Simple Scoring Logic
        desc_lower = job.raw_description.lower()
        
        # Check mandatory keywords
        for kw in settings.KEYWORDS_SPONSORSHIP:
            if kw in desc_lower:
                score += 30
                matches.append(kw)
        
        # Country check (simplified)
        for country in settings.TARGET_COUNTRIES:
            if country.lower() in job.location.lower():
                score += 20
                matches.append(country)

        # Create Scored Job
        scored_job = JobScored(
            **job.model_dump(),
            sponsorship_score=min(score, 100),
            is_relevant=score > 50,
            matched_keywords=matches
        )
        
        if scored_job.is_relevant:
            job_store.append(scored_job)
            print(f"✅ Found Job: {job.title} ({score}%)")
            
            # Notify if score is high (Gold Tier)
            if scored_job.sponsorship_score >= 80:
                await notifier.notify(scored_job)
