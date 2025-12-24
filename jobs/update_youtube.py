from collectors.youtube import fetch_youtube_workflows

def run():
    fetch_youtube_workflows("US")
    fetch_youtube_workflows("IN")

if __name__ == "__main__":
    run()
