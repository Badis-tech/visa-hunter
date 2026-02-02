import httpx
from loguru import logger
from .config import settings
from .schemas import JobScored

class TelegramNotifier:
    def __init__(self):
        self.token = settings.TELEGRAM_BOT_TOKEN
        self.chat_id = settings.TELEGRAM_CHAT_ID
        self.base_url = f"https://api.telegram.org/bot{self.token}/sendMessage"

    async def notify(self, job: JobScored):
        if not self.token or not self.chat_id:
            logger.warning("Telegram not configured. Skipping notification.")
            return

        message = (
            f"🚀 **Visa Opportunity Found!** ({job.sponsorship_score}%)\n\n"
            f"💼 **{job.title}**\n"
            f"🏢 {job.company}\n"
            f"📍 {job.location}\n"
            f"🔗 [Apply Here]({job.url})\n\n"
            f"✅ Matches: {', '.join(job.matched_keywords)}"
        )

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    self.base_url,
                    json={
                        "chat_id": self.chat_id,
                        "text": message,
                        "parse_mode": "Markdown",
                        "disable_web_page_preview": True
                    }
                )
                if response.status_code == 200:
                    logger.info(f"Notification sent for {job.title}")
                else:
                    logger.error(f"Telegram Error: {response.text}")
            except Exception as e:
                logger.error(f"Failed to send notification: {e}")
