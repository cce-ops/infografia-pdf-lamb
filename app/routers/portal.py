"""Portal del Bloque 5 — Generación de material docente.

Página de entrada única del bloque. El LTI launch aterriza aquí; desde aquí
se abre la infografía (esta misma app) y Quiz Wooclap (solo profesorado,
mediante un pase SSO firmado).
"""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from .. import config, db, sessions
from ..sso import make_pass

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

TOOLS = [
    {
        "id": "infografia",
        "icon": "🖼️",
        "label": "Infografía PDF",
        "desc": "Convierte documentos en infografías visuales listas para clase.",
        "url_key": "self",
        "instructor_only": False,
    },
    {
        "id": "quiz",
        "icon": "❓",
        "label": "Quiz Wooclap",
        "desc": "Genera cuestionarios tipo test a partir de apuntes y expórtalos a Wooclap.",
        "url_key": "TOOL_QUIZ_URL",
        "instructor_only": True,
    },
]


@router.get("/demo", response_class=HTMLResponse)
def portal_demo(request: Request):
    items = []
    for t in TOOLS:
        if t["url_key"] == "self":
            href = "/demo/infografia"
            configured = True
        else:
            base = (getattr(config, t["url_key"], "") or "").rstrip("/")
            configured = bool(base)
            href = f"{base}/demo/quiz" if configured else ""
        items.append({**t, "href": href, "configured": configured})
    return templates.TemplateResponse(request, "portal.html", {
        "session_token": "demo",
        "is_instructor": False,
        "demo": True,
        "tools": items,
    })


@router.get("/portal", response_class=HTMLResponse)
def portal(request: Request):
    session = sessions.resolve_session(request)
    user = db.get_user(session["user_id"])
    pase = make_pass(user, session) if user else ""
    items = []
    for t in TOOLS:
        if t["instructor_only"] and not session["is_instructor"]:
            continue
        if t["url_key"] == "self":
            href = f"/tools/infografia?session={session['token']}"
            configured = True
        else:
            base = (getattr(config, t["url_key"], "") or "").rstrip("/")
            configured = bool(base and pase)
            href = f"{base}/sso?t={pase}" if configured else ""
        items.append({**t, "href": href, "configured": configured})
    return templates.TemplateResponse(request, "portal.html", {
        "session_token": session["token"],
        "is_instructor": session["is_instructor"],
        "tools": items,
    })
