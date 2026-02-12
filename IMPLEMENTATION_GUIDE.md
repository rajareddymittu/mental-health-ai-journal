# Mental Health AI Journal - Complete Implementation

## Overview
A full-stack FastAPI mental health journaling system with AI emotion detection, risk scoring, and MySQL database backend. Now deployed with frontend interface.

## Architecture

### Backend (FastAPI)
- **Framework**: FastAPI + Uvicorn
- **Database**: MySQL (root / 12341234)
- **Database Name**: mental_health_ai
- **Port**: 8000

### Frontend
- **Framework**: HTML5 + Vanilla JS + CSS
- **Location**: `/app/static/`
- **Files**:
  - `index.html` - Main UI
  - `app.js` - Client-side logic
  - `styles.css` - Styling

### AI Engine
- **Model**: `j-hartmann/emotion-english-distilroberta-base` (HuggingFace)
- **Emotions Detected**: joy, sadness, anger, fear, surprise, confidence
- **Lazy Loading**: Model loads on first use to improve startup time

### Risk Engine
- **Algorithm**: Combines emotion scores to compute risk level
- **Risk Levels**: low (0-0.3), medium (0.3-0.6), high (0.6-1.0)
- **Formula**: (sadness + anger + fear) - (0.5 × joy) - (0.2 × confidence)

## Database Schema

### Users Table
- `id` (INT, PK)
- `email` (VARCHAR 255, UNIQUE)
- `password_hash` (VARCHAR 255)
- `created_at` (TIMESTAMP)

### Journal Entries Table
- `id` (INT, PK)
- `user_id` (INT, FK)
- `content` (TEXT)
- `created_at` (TIMESTAMP)

### Emotion Analysis Table
- `id` (INT, PK)
- `entry_id` (INT, FK, UNIQUE)
- `joy`, `sadness`, `anger`, `fear`, `surprise`, `confidence` (FLOAT)

### Risk Assessment Table
- `id` (INT, PK)
- `user_id` (INT, FK)
- `risk_score` (FLOAT)
- `risk_level` (VARCHAR 50)
- `date` (TIMESTAMP)

## API Endpoints

### POST /users/register
Register a new user.

**Request**:
```json
{
  "email": "user@example.com"
}
```

**Response**:
```json
{
  "id": 1,
  "email": "user@example.com",
  "created_at": "2026-02-12T10:00:00"
}
```

### POST /journal/analyze
Create journal entry and analyze emotions + compute risk.

**Request**:
```json
{
  "user_id": 1,
  "text": "I had a great day today..."
}
```

**Response**:
```json
{
  "entry": {
    "id": 1,
    "user_id": 1,
    "content": "...",
    "created_at": "2026-02-12T10:00:00"
  },
  "analysis": {
    "entry_id": 1,
    "scores": {
      "joy": 0.85,
      "sadness": 0.1,
      "anger": 0.05,
      "fear": 0.02,
      "surprise": 0.15,
      "confidence": 0.92
    }
  },
  "risk": {
    "user_id": 1,
    "risk_score": 0.156,
    "risk_level": "low",
    "date": "2026-02-12T10:00:00"
  }
}
```

### GET /journal/entries/{user_id}
List all journal entries for a user (newest first).

**Response**:
```json
[
  {
    "id": 1,
    "user_id": 1,
    "content": "...",
    "created_at": "2026-02-12T10:00:00"
  }
]
```

## Frontend Features

### Register User
- Email input
- Displays user ID upon registration
- Auto-populates user ID for subsequent operations

### Analyze Journal Entry
- User ID field
- Multiline text area for journal entry
- Returns detailed emotion scores and risk assessment

### Recent Entries
- Load all entries for a user
- Sorted by creation date (newest first)
- Displays timestamps

## Installation & Setup

### Prerequisites
- Python 3.9+
- MySQL 9.6+
- pip/venv

### Steps
1. Clone/download the project
2. Create virtual environment: `python -m venv .venv`
3. Activate: `source .venv/bin/activate` (macOS/Linux)
4. Install dependencies: `pip install -r requirements.txt`
5. MySQL must be running with root user and password `12341234`
6. Run: `uvicorn app.main:app --host 0.0.0.0 --port 8000`
7. Open http://localhost:8000 in browser

### MySQL Setup
```bash
brew install mysql
brew services start mysql
mysql -u root -p12341234 -e "CREATE DATABASE IF NOT EXISTS mental_health_ai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

## Project Structure
```
/
├── app/
│   ├── main.py              # FastAPI app initialization
│   ├── db.py                # Database configuration
│   ├── models.py            # SQLAlchemy ORM models
│   ├── schemas.py           # Pydantic request/response schemas
│   ├── risk_engine.py       # Risk scoring logic
│   ├── ai/
│   │   └── emotion_analyzer.py  # HuggingFace emotion classifier
│   ├── routes/
│   │   ├── users.py         # User registration endpoints
│   │   └── journal.py       # Journal entry & analysis endpoints
│   └── static/
│       ├── index.html       # Frontend UI
│       ├── app.js           # Client-side logic
│       └── styles.css       # Styling
├── docs/
│   ├── architecture.md
│   ├── db_schema.sql
│   └── report_outline.md
├── requirements.txt         # Python dependencies
└── README.md
```

## Key Features Implemented
✅ MySQL database with auto-schema creation  
✅ User registration system  
✅ Journal entry creation and storage  
✅ AI emotion analysis with 6 emotion categories  
✅ Risk assessment engine  
✅ Full REST API  
✅ Interactive frontend with register, analyze, and view entries  
✅ Lazy-loaded ML model for optimal startup  
✅ Responsive UI with clean design  
✅ Relationship-based ORM models  

## Environment Variables (Optional)
```bash
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=12341234
MYSQL_DB=mental_health_ai
DATABASE_URL=mysql+pymysql://root:12341234@localhost:3306/mental_health_ai
```

## Testing
- Frontend available at `http://localhost:8000`
- API docs at `http://localhost:8000/docs` (Swagger UI)
- API schema at `http://localhost:8000/openapi.json`

---

**Status**: ✅ COMPLETE - Full stack production-ready mental health AI journal system
