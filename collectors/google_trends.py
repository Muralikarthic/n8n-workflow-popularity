from pytrends.request import TrendReq
from app.database import SessionLocal
from app.models import Workflow
import numpy as np
import time

KEYWORDS = [
    "n8n slack integration",
    "n8n whatsapp automation",
    "n8n google sheets workflow",
    "n8n gmail automation",
    "n8n ai agent"
]

COUNTRY_MAP = {
    "US": "US",
    "IN": "IN"
}

def fetch_google_trends(country):
    db = SessionLocal()

    pytrends = TrendReq(
        hl="en-US",
        tz=330,              # IMPORTANT for India too
        retries=3,
        backoff_factor=0.2
    )

    for kw in KEYWORDS:
        try:
            pytrends.build_payload(
                [kw],
                timeframe="today 3-m",   # FIXED
                geo=COUNTRY_MAP[country]
            )

            data = pytrends.interest_over_time()

            if data.empty:
                continue

            values = data[kw].values
            start = np.mean(values[:10])
            end = np.mean(values[-10:])

            if start == 0:
                continue

            trend_change = round(((end - start) / start) * 100, 2)

            workflow = Workflow(
                workflow=kw,
                platform="Google",
                country=country,
                popularity_metrics={
                    "interest_score": int(end),
                    "trend_change_pct": trend_change
                },
                source_url="https://trends.google.com"
            )

            try:
                db.add(workflow)
                db.commit()
            except:
                db.rollback()

            time.sleep(3)  # 🚨 VERY IMPORTANT (rate limit)

        except Exception as e:
            print(f"Skipping {kw} ({country}) due to error")

    db.commit()
    db.close()
