from collectors.forum import fetch_forum_workflows

def run():
    fetch_forum_workflows("US")
    fetch_forum_workflows("IN")

if __name__ == "__main__":
    run()
