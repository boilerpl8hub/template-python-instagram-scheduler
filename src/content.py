import random
from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path

from .config import Config
from .storage import CloudinaryStorage

VIDEO_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv"}


@dataclass
class Post:
    video_path: Path
    caption: str


class ContentProvider(ABC):
    """Subclass this to customize what content gets posted."""

    @abstractmethod
    def next_post(self) -> Post:
        ...


class DefaultContentProvider(ContentProvider):
    """
    Picks a random video from content/videos/ and a random caption
    from content/captions.yaml. Swap this out for custom logic.
    """

    def __init__(self):
        self.storage = CloudinaryStorage()
        self._captions = Config.load_captions()
        self._videos: list[Path] = []

    def _get_videos(self) -> list[Path]:
        if not self._videos:
            self._videos = [
                p for p in Config.VIDEOS_DIR.iterdir()
                if p.suffix.lower() in VIDEO_EXTENSIONS
            ]
        return self._videos

    def next_post(self) -> Post:
        videos = self._get_videos()
        if not videos:
            raise FileNotFoundError(f"No videos found in {Config.VIDEOS_DIR}")
        video = random.choice(videos)
        caption = random.choice(self._captions)
        return Post(video_path=video, caption=caption)


def build_post_and_upload(provider: ContentProvider) -> tuple[str, str]:
    """Returns (public_video_url, caption) ready for Instagram API."""
    storage = CloudinaryStorage()
    post = provider.next_post()
    url = storage.upload_video(post.video_path)
    return url, post.caption
