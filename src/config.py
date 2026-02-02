from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    PROJECT_NAME: str = "Visa Hunter"
    VERSION: str = "0.1.0"
    DEBUG: bool = Field(default=False)
    
    # Database
    DATABASE_URL: str = Field(default="sqlite:///./visa_hunter.db")
    
    # Scraping Config
    TARGET_COUNTRIES: list[str] = ["Germany", "Netherlands", "France", "Sweden", "UK", "Switzerland"]
    
    # The Gold List: High probability of sponsorship
    KEYWORDS_SPONSORSHIP: list[str] = [
        "visa support", "visa sponsorship", "relocation package", 
        "relocation support", "blue card", "eu blue card", 
        "30% ruling", "kennismigrant", "passeport talent",
        "tech visa", "work permit assistance"
    ]

    # The Block List: Instant reject
    KEYWORDS_EXCLUDE: list[str] = [
        "eu citizens only", "must have work permit", 
        "no sponsorship", "only for locals", "fluent german required"
    ]
    
    # Notification Config
    TELEGRAM_BOT_TOKEN: str = Field(default="")
    TELEGRAM_CHAT_ID: str = Field(default="")

    class Config:
        env_file = ".env"

settings = Settings()
