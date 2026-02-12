from sqlalchemy import Column, Integer, String, Text, Float, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from .db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(50), unique=True, index=True, nullable=False)  # User-defined ID like "USR-john123"
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    entries = relationship("JournalEntry", back_populates="user")
    risks = relationship("RiskAssessment", back_populates="user")

class JournalEntry(Base):
    __tablename__ = "journal_entries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="entries")
    analysis = relationship("EmotionAnalysis", back_populates="entry", uselist=False)

class EmotionAnalysis(Base):
    __tablename__ = "emotion_analysis"

    id = Column(Integer, primary_key=True, index=True)
    entry_id = Column(Integer, ForeignKey("journal_entries.id"), nullable=False, unique=True)
    joy = Column(Float)
    sadness = Column(Float)
    anger = Column(Float)
    fear = Column(Float)
    surprise = Column(Float)
    confidence = Column(Float)

    entry = relationship("JournalEntry", back_populates="analysis")

class RiskAssessment(Base):
    __tablename__ = "risk_assessment"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    risk_score = Column(Float, nullable=False)
    risk_level = Column(String(50), nullable=False)
    date = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="risks")
