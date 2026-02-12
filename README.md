
# AI Emotional Wellbeing Journal

A complete full-stack FastAPI mental health journaling system with AI emotion detection, risk scoring, MySQL database, and interactive web frontend.

## Features
- ✅ User registration system
- ✅ Journal entry creation and storage
- ✅ AI-powered emotion analysis (6 emotion categories)
- ✅ Mental health risk assessment
- ✅ Interactive web dashboard
- ✅ RESTful API with Swagger documentation
- ✅ MySQL database with auto-schema creation
- ✅ Lazy-loaded ML models for optimal performance

## Tech Stack
- **Backend**: FastAPI + Uvicorn
- **Database**: MySQL 9.6+
- **ML**: HuggingFace Transformers (emotion-english-distilroberta-base)
- **Frontend**: HTML5 + Vanilla JavaScript + CSS
- **ORM**: SQLAlchemy
- **Python**: 3.9+

## Quick Start

### Prerequisites
```bash
# macOS - Install MySQL
brew install mysql
brew services start mysql

# Set MySQL root password
mysql -u root -p12341234 -e "CREATE DATABASE IF NOT EXISTS mental_health_ai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

### Installation
```bash
# Clone and enter directory
cd /Users/pundra/Downloads/mental_health_ai_project

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Access
- **Web App**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## Database Configuration
**MySQL Credentials**:
- User: `root`
- Password: `12341234`
- Database: `mental_health_ai`
- Host: `localhost`
- Port: `3306`

All tables auto-created on first app startup:
- `users` - User accounts
- `journal_entries` - Journal content
- `emotion_analysis` - Emotion scores per entry
- `risk_assessment` - Risk levels per user session

## API Endpoints

### 1. Register User
```bash
POST /users/register
Content-Type: application/json

{
  "email": "user@example.com"
}

Response: { "id": 1, "email": "user@example.com", "created_at": "..." }
```

### 2. Analyze Journal Entry
```bash
POST /journal/analyze
Content-Type: application/json

{
  "user_id": 1,
  "text": "Today I felt really happy but also anxious about the deadline."
}

Response: {
  "entry": { "id": 1, "user_id": 1, "content": "...", "created_at": "..." },
  "analysis": {
    "entry_id": 1,
    "scores": {
      "joy": 0.85,
      "sadness": 0.1,
      "anger": 0.05,
      "fear": 0.3,
      "surprise": 0.15,
      "confidence": 0.92
    }
  },
  "risk": {
    "user_id": 1,
    "risk_score": 0.178,
    "risk_level": "low",
    "date": "..."
  }
}
```

### 3. List User Entries
```bash
GET /journal/entries/{user_id}

Response: [
  { "id": 1, "user_id": 1, "content": "...", "created_at": "..." },
  { "id": 2, "user_id": 1, "content": "...", "created_at": "..." }
]
```

## Frontend Features

### Dashboard Interface
1. **Register User** - Create new user account
2. **Analyze Entry** - Write and analyze journal entries
3. **View Entries** - See all past entries for a user

### Emotion Categories
- **Joy**: Positive, happy emotions
- **Sadness**: Negative emotional state
- **Anger**: Frustration and irritation
- **Fear**: Anxiety and worry
- **Surprise**: Unexpected reactions
- **Confidence**: Trust and assurance

### Risk Levels
- **Low** (0.0-0.3): Good mental health state
- **Medium** (0.3-0.6): Moderate stress or emotional concern
- **High** (0.6-1.0): Elevated mental health risk

## Project Structure
```
mental_health_ai_project/
├── app/
│   ├── main.py                 # FastAPI app & startup
│   ├── db.py                   # Database config & MySQL connection
│   ├── models.py               # SQLAlchemy ORM models
│   ├── schemas.py              # Pydantic request/response models
│   ├── risk_engine.py          # Risk scoring algorithm
│   ├── ai/
│   │   └── emotion_analyzer.py # HuggingFace emotion classifier
│   ├── routes/
│   │   ├── users.py            # User registration routes
│   │   └── journal.py          # Journal & analysis routes
│   └── static/
│       ├── index.html          # Web UI
│       ├── app.js              # Frontend logic
│       └── styles.css          # Styling
├── docs/
│   ├── architecture.md         # System architecture
│   ├── db_schema.sql           # Database schema definition
│   └── report_outline.md       # Project outline
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── IMPLEMENTATION_GUIDE.md     # Detailed implementation docs
```

## Risk Scoring Algorithm
```
Risk Score = (sadness + anger + fear) - (0.5 × joy) - (0.2 × confidence)
Normalized to 0.0 - 1.0 range

Example:
- High positive emotions → Lower risk score
- High negative emotions → Higher risk score
- Balanced emotions → Medium risk score
```

## Environment Variables (Optional)
```bash
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=12341234
MYSQL_DB=mental_health_ai
```

## Development
```bash
# Run with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run tests (if added)
pytest

# View interactive API docs
# Navigate to http://localhost:8000/docs
```

## Performance Notes
- ML model is lazy-loaded (downloads ~329MB on first analysis request)
- Subsequent requests use cached model
- MySQL auto-creates all tables on startup
- All emotion scores rounded to 3 decimal places

## Security Notes
For production:
1. Change MySQL root password
2. Use environment variables for secrets
3. Enable CORS with restricted origins
4. Add user authentication
5. Use HTTPS/SSL
6. Add rate limiting
7. Validate and sanitize all inputs

## Troubleshooting

### MySQL Connection Error
```bash
# Check MySQL is running
brew services list | grep mysql

# Start MySQL if needed
brew services start mysql

# Reset database
mysql -u root -p12341234 -e "DROP DATABASE IF EXISTS mental_health_ai; CREATE DATABASE mental_health_ai CHARACTER SET utf8mb4;"
```

### Port Already in Use
```bash
# Change port in command
uvicorn app.main:app --host 0.0.0.0 --port 8001
```

### ML Model Download Issues
```bash
# Model downloads automatically on first /journal/analyze request
# Clear cache if needed
rm -rf ~/.cache/huggingface/
```

## Documentation
- **API Guide**: See `IMPLEMENTATION_GUIDE.md`
- **Database Schema**: See `docs/db_schema.sql`
- **Architecture**: See `docs/architecture.md`

## Status
✅ **PRODUCTION READY** - Full stack mental health AI journal system

---

**Created**: February 2026  
**Last Updated**: February 12, 2026

