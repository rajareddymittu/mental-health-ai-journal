
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..ai.emotion_analyzer import analyze_emotion
from ..db import get_db
from ..models import User, JournalEntry, EmotionAnalysis, RiskAssessment
from ..risk_engine import compute_risk
from ..schemas import EntryCreate, EntryOut, AnalyzeResponse, AnalysisOut, RiskOut
from ..advanced_analysis import AdvancedAnalyzer

router = APIRouter(prefix="/journal", tags=["journal"])

@router.post("/analyze", response_model=AnalyzeResponse)
def analyze(entry: EntryCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == entry.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Get emotion scores from AI
    emotion_scores = analyze_emotion(entry.text)
    risk_score, risk_level = compute_risk(emotion_scores)

    # Get advanced text analysis
    advanced_analysis = AdvancedAnalyzer.analyze(entry.text)

    # Save to database
    journal_entry = JournalEntry(user_id=user.id, content=entry.text)
    db.add(journal_entry)
    db.flush()

    analysis = EmotionAnalysis(
        entry_id=journal_entry.id,
        joy=emotion_scores.get("joy"),
        sadness=emotion_scores.get("sadness"),
        anger=emotion_scores.get("anger"),
        fear=emotion_scores.get("fear"),
        surprise=emotion_scores.get("surprise"),
        confidence=emotion_scores.get("confidence"),
    )
    db.add(analysis)

    risk = RiskAssessment(
        user_id=user.id,
        risk_score=risk_score,
        risk_level=risk_level,
    )
    db.add(risk)
    db.commit()
    db.refresh(journal_entry)
    db.refresh(risk)

    return {
        "entry": journal_entry,
        "analysis": AnalysisOut(entry_id=journal_entry.id, scores=emotion_scores),
        "risk": risk,
        "advanced_analysis": advanced_analysis
    }

@router.get("/analyze/detailed/{entry_id}")
def get_detailed_analysis(entry_id: int, db: Session = Depends(get_db)):
    entry = db.query(JournalEntry).filter(JournalEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    
    analysis = db.query(EmotionAnalysis).filter(EmotionAnalysis.entry_id == entry_id).first()
    risk = db.query(RiskAssessment).filter(RiskAssessment.user_id == entry.user_id).order_by(RiskAssessment.date.desc()).first()
    
    # Re-run advanced analysis
    advanced = AdvancedAnalyzer.analyze(entry.content)
    
    return {
        "entry": entry,
        "emotions": {
            "joy": analysis.joy,
            "sadness": analysis.sadness,
            "anger": analysis.anger,
            "fear": analysis.fear,
            "surprise": analysis.surprise,
            "confidence": analysis.confidence
        },
        "risk": {"score": risk.risk_score, "level": risk.risk_level},
        "analysis": advanced
    }

@router.get("/entries/{user_id}", response_model=list[EntryOut])
def list_entries(user_id: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return db.query(JournalEntry).filter(JournalEntry.user_id == user.id).order_by(JournalEntry.created_at.desc()).all()

@router.get("/stats/{user_id}")
def get_user_stats(user_id: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    entries = db.query(JournalEntry).filter(JournalEntry.user_id == user.id).all()
    analyses = db.query(EmotionAnalysis).join(JournalEntry).filter(JournalEntry.user_id == user.id).all()
    
    if not analyses:
        return {"message": "No analyses found"}
    
    # Calculate averages
    avg_joy = sum(a.joy or 0 for a in analyses) / len(analyses)
    avg_sadness = sum(a.sadness or 0 for a in analyses) / len(analyses)
    avg_anger = sum(a.anger or 0 for a in analyses) / len(analyses)
    avg_fear = sum(a.fear or 0 for a in analyses) / len(analyses)
    avg_surprise = sum(a.surprise or 0 for a in analyses) / len(analyses)
    avg_confidence = sum(a.confidence or 0 for a in analyses) / len(analyses)
    
    return {
        "user_id": user.user_id,
        "total_entries": len(entries),
        "average_emotions": {
            "joy": round(avg_joy, 3),
            "sadness": round(avg_sadness, 3),
            "anger": round(avg_anger, 3),
            "fear": round(avg_fear, 3),
            "surprise": round(avg_surprise, 3),
            "confidence": round(avg_confidence, 3),
        },
        "dominant_emotion": max([
            ("joy", avg_joy),
            ("sadness", avg_sadness),
            ("anger", avg_anger),
            ("fear", avg_fear),
            ("surprise", avg_surprise),
            ("confidence", avg_confidence),
        ], key=lambda x: x[1])[0]
    }

