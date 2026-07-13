from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from datetime import datetime
import sqlite3
import os

DB_PATH = "app.db"
UPLOADS = "/srv/cina/uploads"

app = FastAPI()

def human_size(num_bytes: float) -> str:
    for unit in ["B", "K", "M", "G"]:
        if num_bytes < 1024:
            return f"{num_bytes:.1f}{unit}" if unit != "B" else f"{int(num_bytes)}{unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f}T"

@app.get("/")
async def root():
    return FileResponse("index.html")

# @app.post("/db/create")
# async def create():
#     conn = sqlite3.connect(DB_PATH)
#     conn.execute("CREATE TABLE IF NOT EXISTS sth (id INTEGER PRIMARY KEY)")
#     conn.commit()
#     conn.close()
#     return { "status": "Table created" }

@app.get("/gallery")
def list_folders():
    folders = []
    for f in os.listdir(UPLOADS):
        path = os.path.join(UPLOADS, f)
        if os.path.isdir(path):
            stat = os.stat(path)
            folders.append({
                "name": f,
                "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%b %d %H:%M"),
            })
    return folders

@app.get("/gallery/{folder}")
def list_images(folder: str):
    path = os.path.join(UPLOADS, folder)
    files = []
    for f in os.listdir(path):
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif")):
            stat = os.stat(os.path.join(path, f))
            files.append({
                "name": f,
                "size": human_size(stat.st_size),
                "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%b %d %H:%M"),
            })
    return files

app.mount("/gallery-images", StaticFiles(directory=UPLOADS), name="gallery-images")
app.mount("/", StaticFiles(directory=".", html=True), name="static")