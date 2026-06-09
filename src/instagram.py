import logging
import time

import requests

from .config import Config

logger = logging.getLogger(__name__)

GRAPH_URL = "https://graph.instagram.com/v21.0"


class InstagramClient:
    def __init__(self):
        self.user_id = Config.INSTAGRAM_USER_ID
        self.token = Config.INSTAGRAM_ACCESS_TOKEN

    def _params(self, **kwargs) -> dict:
        return {"access_token": self.token, **kwargs}

    def create_reel_container(self, video_url: str, caption: str) -> str:
        resp = requests.post(
            f"{GRAPH_URL}/{self.user_id}/media",
            params=self._params(
                media_type="REELS",
                video_url=video_url,
                caption=caption,
                share_to_feed=True,
            ),
        )
        resp.raise_for_status()
        container_id = resp.json()["id"]
        logger.info("Created container %s", container_id)
        return container_id

    def wait_for_container(self, container_id: str, timeout: int = 300) -> None:
        deadline = time.time() + timeout
        while time.time() < deadline:
            resp = requests.get(
                f"{GRAPH_URL}/{container_id}",
                params=self._params(fields="status_code,status"),
            )
            resp.raise_for_status()
            data = resp.json()
            status = data.get("status_code")
            logger.debug("Container %s status: %s", container_id, status)
            if status == "FINISHED":
                return
            if status == "ERROR":
                raise RuntimeError(f"Container {container_id} failed: {data.get('status')}")
            time.sleep(10)
        raise TimeoutError(f"Container {container_id} not ready after {timeout}s")

    def publish(self, container_id: str) -> str:
        resp = requests.post(
            f"{GRAPH_URL}/{self.user_id}/media_publish",
            params=self._params(creation_id=container_id),
        )
        resp.raise_for_status()
        media_id = resp.json()["id"]
        logger.info("Published media %s", media_id)
        return media_id

    def post_reel(self, video_url: str, caption: str) -> str:
        container_id = self.create_reel_container(video_url, caption)
        self.wait_for_container(container_id)
        return self.publish(container_id)
