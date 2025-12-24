from sqlalchemy import Column, String, Integer, Float, JSON, DateTime, UniqueConstraint
from datetime import datetime
from .database import Base
import uuid

class Workflow(Base):
    __tablename__ = "workflows"

    __table_args__ = (
        UniqueConstraint("workflow", "platform", "country"),
    )
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    workflow = Column(String, index=True)
    platform = Column(String, index=True)
    country = Column(String, index=True)
    popularity_metrics = Column(JSON)
    source_url = Column(String)
    last_updated = Column(DateTime, default=datetime.utcnow)
