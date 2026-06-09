import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

load_dotenv()


class Config:
    INSTAGRAM_USER_ID: str = os.environ["INSTAGRAM_USER_ID"]
    INSTAGRAM_ACCESS_TOKEN: str = os.environ["INSTAGRAM_ACCESS_TOKEN"]

    CLOUDINARY_CLOUD_NAME: str = os.environ["CLOUDINARY_CLOUD_NAME"]
    CLOUDINARY_API_KEY: str = os.environ["CLOUDINARY_API_KEY"]
    CLOUDINARY_API_SECRET: str = os.environ["CLOUDINARY_API_SECRET"]

    CONTENT_DIR: Path = Path(os.getenv("CONTENT_DIR", "content"))
    VIDEOS_DIR: Path = CONTENT_DIR / "videos"
    MUSIC_DIR: Path = CONTENT_DIR / "music"
    CAPTIONS_FILE: Path = CONTENT_DIR / "captions.yaml"
    SCHEDULE_FILE: Path = Path(os.getenv("SCHEDULE_FILE", "config/schedule.yaml"))

    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    TIMEZONE: str = os.getenv("TIMEZONE", "UTC")

    @classmethod
    def load_captions(cls) -> list[str]:
        with open(cls.CAPTIONS_FILE) as f:
            data = yaml.safe_load(f)
        return data["captions"]

    @classmethod
    def load_schedule(cls) -> list[dict]:
        with open(cls.SCHEDULE_FILE) as f:
            data = yaml.safe_load(f)
        return data["schedule"]
