from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from routers import users, accounts
import models
from database import engine

app = FastAPI()

# Creates tables if they don't exist; does nothing if they do
models.Base.metadata.create_all(bind=engine)

app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

@app.get("/")
def home():
    return FileResponse("frontend/index.html")

app.include_router(users.router)
app.include_router(accounts.router)
