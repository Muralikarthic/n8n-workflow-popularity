from collectors.youtube import fetch_youtube_workflows
from collectors.forum import fetch_forum_workflows
from collectors.google_trends import fetch_google_trends

def run():
    for c in ["US", "IN"]:
        fetch_youtube_workflows(c)
        fetch_forum_workflows(c)
        fetch_google_trends(c)

if __name__ == "__main__":
    run()
