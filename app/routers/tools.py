from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from . import sessions
from .. import db

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


def _ctx(request: Request, demo: bool) -> dict:
    if demo:
        token = "demo"
    else:
        token = sessions.resolve_session(request)["token"]
    return {"session_token": token}


@router.get("/demo/infografia", response_class=HTMLResponse)
def demo_page(request: Request):
    if not db.is_tool_visible_for_students("infografia", "", "", ""):
        from fastapi.responses import HTMLResponse
        return HTMLResponse("<h1>Oculto para el alumnado</h1><p>Esta herramienta está oculta por el profesorado.</p>", status_code=403)
    return templates.TemplateResponse(request, "infografia.html", _ctx(request, True))


@router.get("/tools/infografia", response_class=HTMLResponse)
def tools_page(request: Request):
    try:
        session = sessions.resolve_session(request)
    except HTTPException:
        from fastapi.responses import HTMLResponse
        return HTMLResponse(
            "<h1>Sesión no válida</h1><p>Esta herramienta debe abrirse desde el portal del bloque. "
            "Para probarla sin LMS usa <a href='/demo/infografia'>/demo/infografia</a>.</p>",
            status_code=401,
        )
    is_instructor = bool(session["is_instructor"])
    if not is_instructor and not db.is_tool_visible_for_students(
        "infografia", "", session["consumer_guid"], session["resource_link_id"]
    ):
        from fastapi.responses import HTMLResponse
        return HTMLResponse("<h1>Oculto para el alumnado</h1><p>Esta herramienta está oculta por el profesorado.</p>", status_code=403)
    return templates.TemplateResponse(request, "infografia.html", {
        "session_token": session["token"],
        "is_instructor": session["is_instructor"],
    })
