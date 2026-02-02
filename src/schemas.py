from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import Optional

class JobBase(BaseModel):
    title: str
    company: str
    location: str
    url: HttpUrl
    source: str  # e.g., "Relocate.me", "LinkedIn"
    posted_at: Optional[datetime] = None

class JobCreate(JobBase):
    raw_description: str

class JobScored(JobBase):
    sponsorship_score: int  # 0-100
    is_relevant: bool
    matched_keywords: list[str]

class JobResponse(JobScored):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
