from fastapi import FastAPI
from .database import engine
from .models import Base
from app.database import SessionLocal
from app.models import Workflow
from fastapi import Query

app = FastAPI(title="n8n Workflow Popularity API")

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"status": "API running"}

@app.get("/workflows")
def get_workflows(
    platform: str | None = Query(default=None),
    country: str | None = Query(default=None),
    limit: int = 50
):
    db = SessionLocal()
    q = db.query(Workflow)

    if platform:
        q = q.filter(Workflow.platform == platform)

    if country:
        q = q.filter(Workflow.country == country)

    data = q.limit(limit).all()
    db.close()
    return data
