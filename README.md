# template-python-instagram-scheduler

Automated scheduled Instagram Reels poster. Drop videos in `content/videos/`, set your captions and schedule, run — posts go out automatically.

## What this template includes

- Instagram Graph API client (Reels upload → container → publish)
- Cloudinary storage (uploads local videos to a public URL before posting)
- APScheduler with cron triggers (configurable per-day posting times)
- `ContentProvider` base class — subclass to fully customize what gets posted
- Docker + docker-compose for production deployment
- GitHub Actions CI/CD pipeline
- GitLab CI/CD pipeline with Telegram notifications

## Prerequisites

- Python 3.12+
- Docker (for production)
- [Instagram Business or Creator account](https://business.instagram.com/)
- [Meta Developer App](https://developers.facebook.com/) with Instagram Graph API access
- [Cloudinary account](https://cloudinary.com/) (free tier sufficient)

## Quickstart

```bash
git clone https://github.com/boilerpl8hub/template-python-instagram-scheduler
cd template-python-instagram-scheduler

cp .env.example .env
# fill in .env (see Environment Variables below)

pip install -r requirements.txt

# drop at least one video into content/videos/
# edit content/captions.yaml with your captions

python -m src.main
```

## Setup checklist

- [ ] Create Instagram Business or Creator account
- [ ] Create Meta Developer App → add Instagram Graph API product
- [ ] Generate long-lived access token (valid 60 days — set a reminder to refresh)
- [ ] Fill `INSTAGRAM_USER_ID` and `INSTAGRAM_ACCESS_TOKEN` in `.env`
- [ ] Create Cloudinary account → copy cloud name, API key, API secret to `.env`
- [ ] Set `TIMEZONE` in `.env` to your local timezone (e.g. `Asia/Tehran`)
- [ ] Add video files to `content/videos/`
- [ ] Edit `content/captions.yaml` with your captions
- [ ] Edit `config/schedule.yaml` with your desired posting times
- [ ] (Optional) Subclass `ContentProvider` in `src/content.py` for custom logic

## Project structure

```
.
├── src/
│   ├── config.py       # env + YAML config loader
│   ├── instagram.py    # Graph API client
│   ├── storage.py      # Cloudinary upload
│   ├── content.py      # ContentProvider base class + default implementation
│   ├── scheduler.py    # APScheduler setup
│   └── main.py         # entry point
├── content/
│   ├── videos/         # put your video files here (not committed)
│   ├── music/          # optional — reserved for future use
│   └── captions.yaml   # your captions list
├── config/
│   └── schedule.yaml   # posting times
├── .env.example
├── Dockerfile
└── docker-compose.yml
```

## Environment variables

| Variable | Description | Example |
|---|---|---|
| `INSTAGRAM_USER_ID` | Numeric IG user ID | `17841400000000000` |
| `INSTAGRAM_ACCESS_TOKEN` | Long-lived Graph API token | `EAABsbCS...` |
| `CLOUDINARY_CLOUD_NAME` | Cloudinary cloud name | `my-cloud` |
| `CLOUDINARY_API_KEY` | Cloudinary API key | `123456789012345` |
| `CLOUDINARY_API_SECRET` | Cloudinary API secret | `abcDEF...` |
| `TIMEZONE` | Scheduler timezone | `Asia/Tehran` |
| `LOG_LEVEL` | Python log level | `INFO` |
| `CONTENT_DIR` | Override content folder path | `content` |
| `SCHEDULE_FILE` | Override schedule file path | `config/schedule.yaml` |

## CI/CD setup

**GitHub Actions secrets needed:**
- `REGISTRY_USERNAME`, `REGISTRY_PASSWORD` — Docker registry credentials
- `SERVER_HOST`, `SERVER_USER`, `SSH_PRIVATE_KEY` — deploy target

**GitLab CI variables needed:**
- `REGISTRY_USERNAME`, `REGISTRY_PASSWORD`
- `SERVER_HOST`, `SERVER_USER` (with SSH key configured)
- `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` — for notifications

## Development

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # fill in values
python -m src.main
```

## Build & Deploy

```bash
# build image
docker build -t instagram-scheduler .

# run with docker compose
docker compose up -d

# view logs
docker compose logs -f
```

## Customizing content

Subclass `ContentProvider` in `src/content.py`:

```python
from src.content import ContentProvider, Post

class MyContentProvider(ContentProvider):
    def next_post(self) -> Post:
        # your logic here: pick video, build caption
        return Post(video_path=..., caption=...)
```

Then use it in `src/scheduler.py` instead of `DefaultContentProvider`.
