from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from app.core import config
from app.api.endpoints import detection, metrics

app = FastAPI(title="SafetyVision AI Professional Platform")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(detection.router, prefix="/api/v1/detect", tags=["Detection"])
app.include_router(metrics.router, prefix="/api/v1/stats", tags=["Metrics"])

# Static Files
app.mount("/static", StaticFiles(directory=config.STATIC_DIR), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    return FileResponse(config.TEMPLATES_DIR / "index.html")
