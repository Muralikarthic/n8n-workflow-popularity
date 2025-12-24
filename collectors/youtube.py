from googleapiclient.discovery import build
import os
from app.database import SessionLocal
from app.models import Workflow

API_KEY = os.getenv("YOUTUBE_API_KEY")

def fetch_youtube_workflows(country):
    youtube = build("youtube", "v3", developerKey=API_KEY)
    db = SessionLocal()

    search = youtube.search().list(
        q="n8n workflow automation",
        part="snippet",
        maxResults=25,
        regionCode=country,
        type="video"
    ).execute()

    for item in search["items"]:
        video_id = item["id"]["videoId"]
        title = item["snippet"]["title"]

        stats = youtube.videos().list(
            part="statistics",
            id=video_id
        ).execute()["items"][0]["statistics"]

        views = int(stats.get("viewCount", 0))
        likes = int(stats.get("likeCount", 0))
        comments = int(stats.get("commentCount", 0))

        if views == 0:
            continue

        data = Workflow(
            workflow=title,
            platform="YouTube",
            country=country,
            popularity_metrics={
                "views": views,
                "likes": likes,
                "comments": comments,
                "like_to_view_ratio": round(likes / views, 4),
                "comment_to_view_ratio": round(comments / views, 4)
            },
            source_url=f"https://youtube.com/watch?v={video_id}"
        )

        try:
            db.add(workflow)
            db.commit()
        except:
            db.rollback()

    db.commit()
    db.close()
