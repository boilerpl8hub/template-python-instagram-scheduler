import logging

from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

from .config import Config
from .content import DefaultContentProvider, build_post_and_upload
from .instagram import InstagramClient

logger = logging.getLogger(__name__)


def post_job() -> None:
    provider = DefaultContentProvider()
    client = InstagramClient()
    try:
        video_url, caption = build_post_and_upload(provider)
        media_id = client.post_reel(video_url, caption)
        logger.info("Post successful: %s", media_id)
    except Exception:
        logger.exception("Post failed")


def build_scheduler() -> BlockingScheduler:
    schedule_entries = Config.load_schedule()
    scheduler = BlockingScheduler(timezone=Config.TIMEZONE)

    for entry in schedule_entries:
        trigger = CronTrigger(
            hour=entry["hour"],
            minute=entry.get("minute", 0),
            timezone=Config.TIMEZONE,
        )
        scheduler.add_job(post_job, trigger, name=entry.get("name", "post"))
        logger.info("Scheduled post at %s:%s", entry["hour"], entry.get("minute", 0))

    return scheduler
