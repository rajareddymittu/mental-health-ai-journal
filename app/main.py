
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from .db import Base, engine, ensure_database
from .routes import journal, users

app = FastAPI(title="Mental Health AI Journal")

@app.on_event("startup")
def on_startup():
	ensure_database()
	Base.metadata.create_all(bind=engine)

app.include_router(journal.router)
app.include_router(users.router)

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

@app.get("/")
def index():
	return FileResponse(str(STATIC_DIR / "index.html"))
