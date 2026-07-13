from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

@app.get("/")
async def root():
    return FileResponse("index.html")

@app.get("/hi")
async def hi():
    return {"response": "hillo, seaman!"}


app.mount("/", StaticFiles(directory=".", html=True), name="static")