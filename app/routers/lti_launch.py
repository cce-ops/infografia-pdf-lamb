from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from . import sessions

router = APIRouter()


@router.get("/lti/launch", response_class=HTMLResponse)
def lti_launch(request: Request):
    token = sessions.create_admin_session()
    response = RedirectResponse(url="/tools/infografia", status_code=303)
    response.set_cookie("admin_session", token, httponly=True, samesite="lax",
                        max_age=8 * 3600)
    return response
