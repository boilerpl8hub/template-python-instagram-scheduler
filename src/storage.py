import logging
from pathlib import Path

import cloudinary
import cloudinary.uploader

from .config import Config

logger = logging.getLogger(__name__)


class CloudinaryStorage:
    def __init__(self):
        cloudinary.config(
            cloud_name=Config.CLOUDINARY_CLOUD_NAME,
            api_key=Config.CLOUDINARY_API_KEY,
            api_secret=Config.CLOUDINARY_API_SECRET,
        )

    def upload_video(self, path: Path) -> str:
        logger.info("Uploading %s to Cloudinary", path.name)
        result = cloudinary.uploader.upload(
            str(path),
            resource_type="video",
            folder="instagram-scheduler",
            use_filename=True,
            unique_filename=True,
        )
        url = result["secure_url"]
        logger.info("Uploaded: %s", url)
        return url

    def delete_video(self, public_id: str) -> None:
        cloudinary.uploader.destroy(public_id, resource_type="video")
        logger.info("Deleted %s from Cloudinary", public_id)
