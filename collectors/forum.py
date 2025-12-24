import requests
from app.database import SessionLocal
from app.models import Workflow

BASE_URL = "https://community.n8n.io"

def fetch_forum_workflows(country):
    db = SessionLocal()

    url = f"{BASE_URL}/latest.json"
    response = requests.get(url)
    data = response.json()

    for topic in data["topic_list"]["topics"]:
        title = topic["title"]

        workflow = Workflow(
            workflow=title,
            platform="Forum",
            country=country,
            popularity_metrics={
                "replies": topic.get("reply_count", 0),
                "likes": topic.get("like_count", 0),
                "views": topic.get("views", 0),
                "contributors": topic.get("participant_count", 0)
            },
            source_url=f"{BASE_URL}/t/{topic['slug']}/{topic['id']}"
        )

        try:
            db.add(workflow)
            db.commit()
        except:
            db.rollback()

    db.commit()
    db.close()
