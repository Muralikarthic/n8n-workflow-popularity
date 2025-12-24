from collectors.google_trends import fetch_google_trends

def run():
    fetch_google_trends("US")
    fetch_google_trends("IN")

if __name__ == "__main__":
    run()
