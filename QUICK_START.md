# Quick Start Guide - Mental Health AI Journal

## 1. Prerequisites Check
```bash
# Verify MySQL is installed and running
mysql --version
brew services list | grep mysql

# If MySQL isn't running:
brew services start mysql
```

## 2. First Time Setup (One Time Only)

```bash
# Navigate to project directory
cd /Users/pundra/Downloads/mental_health_ai_project

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install all dependencies
pip install -r requirements.txt

# Create MySQL database and tables
mysql -u root -p12341234 -e "CREATE DATABASE IF NOT EXISTS mental_health_ai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

## 3. Start the Application

```bash
# Make sure you're in the project directory
cd /Users/pundra/Downloads/mental_health_ai_project

# Activate virtual environment (if not already active)
source .venv/bin/activate

# Start the server
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

## 4. Access the Application

Open your browser and go to:
- **Main App**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## 5. Using the Web Interface

### Register a New User
1. Enter your email address in the "Register User" section
2. Click "Register"
3. Your User ID will appear below the button
4. This ID is automatically filled for subsequent operations

### Analyze a Journal Entry
1. Enter your User ID (or use the auto-filled one)
2. Write or paste your journal entry in the text area
3. Click "Analyze"
4. Results show:
   - **Emotion Scores**: Breakdown of 6 emotions
   - **Risk Assessment**: Overall mental health risk level
   - **Risk Score**: Numerical value (0-1)
   - **Risk Level**: low/medium/high

### View Your Entries
1. Enter your User ID
2. Click "Load Entries"
3. See all your past journal entries sorted by date (newest first)

## 6. Example Usage

### Register User
Email: alice@example.com
→ Gets User ID: 1

### Create Journal Entry
```
User ID: 1
Text: "I had an amazing day at work! My team finished the project ahead of schedule. 
I'm feeling excited and proud, though a bit tired."
```

### Results
```
Emotion Scores:
- joy: 0.92
- sadness: 0.05
- anger: 0.02
- fear: 0.08
- surprise: 0.18
- confidence: 0.88

Risk Assessment:
- risk_score: 0.12
- risk_level: "low"
```

## 7. Database Credentials

```
Host: localhost
User: root
Password: 12341234
Database: mental_health_ai
Port: 3306
```

## 8. Troubleshooting

### MySQL Connection Fails
```bash
# Check MySQL status
brew services list

# Start MySQL if needed
brew services start mysql

# Test connection
mysql -u root -p12341234 -e "SELECT 1;"
```

### Port 8000 Already in Use
```bash
# Use a different port
uvicorn app.main:app --host 0.0.0.0 --port 8001
```

### Module Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Python Virtual Environment Issues
```bash
# Delete and recreate virtual environment
rm -rf .venv
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 9. API Testing with curl

### Register User
```bash
curl -X POST http://localhost:8000/users/register \
  -H "Content-Type: application/json" \
  -d '{"email":"john@example.com"}'
```

### Analyze Entry
```bash
curl -X POST http://localhost:8000/journal/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "text": "Today was a good day"
  }'
```

### List Entries
```bash
curl http://localhost:8000/journal/entries/1
```

## 10. Stop the Server

Press `CTRL+C` in the terminal where the server is running.

```
INFO:     Shutting down
INFO:     Waiting for application shutdown.
INFO:     Application shutdown complete.
```

## 11. Next Steps

- Explore the interactive API docs at `/docs`
- Add more users and entries
- View emotion trends over time
- Monitor risk levels for early intervention
- Customize the risk scoring algorithm in `app/risk_engine.py`
- Extend with additional features (graphs, reports, etc.)

## 12. System Architecture

```
User Browser
    ↓
HTML/JS Frontend (Static Files)
    ↓
FastAPI Backend (Port 8000)
    ├── User Management Routes
    ├── Journal Entry Routes
    ├── Emotion Analysis Service
    ├── Risk Scoring Engine
    └── Database ORM Layer
    ↓
MySQL Database
    ├── users
    ├── journal_entries
    ├── emotion_analysis
    └── risk_assessment
    ↓
HuggingFace Transformers
    └── emotion-english-distilroberta-base (ML Model)
```

## Support

For detailed documentation, see:
- `README.md` - Complete project overview
- `IMPLEMENTATION_GUIDE.md` - Technical implementation details
- `docs/` - Architecture and database schema

---

**Version**: 1.0  
**Last Updated**: February 12, 2026  
**Status**: Production Ready ✅
