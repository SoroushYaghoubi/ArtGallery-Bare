from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import sqlite3


app = FastAPI()
DB_PATH = "app.db"

@app.get("/")
async def root():
    return FileResponse("index.html")

@app.get("/hi")
async def hi():
    return {"response": "hillo, seaman!"}

@app.post("/db/create")
async def create():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS sth (id INTEGER PRIMARY KEY)")
    conn.commit()
    conn.close()
    return { "status": "Table created" }

app.mount("/", StaticFiles(directory=".", html=True), name="static")