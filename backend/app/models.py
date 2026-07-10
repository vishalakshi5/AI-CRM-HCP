from sqlalchemy import Column, Integer, String, Boolean, Text
from app.database import Base


class Interaction(Base):
    __tablename__ = "hcp_interactions"

    id = Column(Integer, primary_key=True, index=True)
    doctor_name = Column(String, nullable=True)
    interaction_date = Column(String, nullable=True)
    products = Column(String, nullable=True)
    sentiment = Column(String, nullable=True)
    brochure_shared = Column(Boolean, default=False)
    notes = Column(Text, nullable=True)