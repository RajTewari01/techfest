from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

app = FastAPI(title="CYBER-CORE API")

# Mount static directories for CSS, JS, and Images
app.mount("/css", StaticFiles(directory="css"), name="css")
app.mount("/js", StaticFiles(directory="js"), name="js")
app.mount("/assets", StaticFiles(directory="assets"), name="assets")

@app.get("/")
def read_root():
    """Serve the landing page."""
    return FileResponse("index.html")

@app.post("/api/start")
def start_system():
    """An endpoint to start/initialize the system."""
    return {
        "status": "success", 
        "message": "CYBER-CORE system initialization started. Neural link established."
    }

if __name__ == "__main__":
    print("Starting CYBER-CORE server on http://127.0.0.1:8000")
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
