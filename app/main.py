"""Infografía PDF — Conversor de documentos a infografías visuales (LAMB, LTI 1.1).

Convierte documentos (PDF, Word, texto, URLs) en infografías tipo póster usando IA.
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from . import db, settings_store
from .routers import admin, api, lti_launch, tools

app = FastAPI(title="Infografía PDF (LAMB)", docs_url=None, redoc_url=None)


@app.on_event("startup")
def _startup() -> None:
    db.init_db()
    settings_store.seed_from_env()


@app.get("/healthz")
def healthz() -> JSONResponse:
    return JSONResponse({"status": "ok"})


app.include_router(admin.router)
app.include_router(lti_launch.router)
app.include_router(tools.router)
app.include_router(api.router)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")
