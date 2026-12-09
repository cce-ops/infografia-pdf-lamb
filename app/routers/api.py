from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from .. import settings_store

router = APIRouter()


@router.post("/api/analizar")
async def api_analizar(request: Request):
    ia_base = settings_store.get("ia_base_url")
    ia_key = settings_store.get("ia_api_key")
    ia_model = settings_store.get("ia_model")

    if not all([ia_base, ia_key, ia_model]):
        return JSONResponse(
            {"error": "Servicio de IA no configurado."},
            status_code=500,
        )

    try:
        body = await request.json()
    except Exception:
        return JSONResponse({"error": "Cuerpo inválido."}, status_code=400)

    texto = body.get("texto", "")
    idioma = body.get("idioma", "español")
    formato = body.get("formato", "vertical")
    tema = body.get("tema", "verde")
    detalle = body.get("detalle", "medio")

    import httpx
    url = f"{ia_base.rstrip('/')}/models/{ia_model}:generateContent?key={ia_key}"

    prompt = (
        f"Crea una infografía visual basada en el siguiente contenido. "
        f"Idioma: {idioma}. Formato: {formato}. Tema visual: {tema}. Nivel de detalle: {detalle}. "
        f"Devuelve JSON con: titulo, secciones (array de {titulo, contenido}), "
        f"y recomendaciones visuales. Contenido: {texto}"
    )

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.3, "maxOutputTokens": 2000},
    }

    try:
        async with httpx.AsyncClient(timeout=90.0) as client:
            resp = await client.post(url, json=payload)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=502)

    if resp.status_code >= 400:
        return JSONResponse({"error": f"IA respondió {resp.status_code}"}, status_code=502)

    try:
        data = resp.json()
    except Exception:
        return JSONResponse({"error": "Respuesta inválida de IA."}, status_code=502)

    texto_respuesta = ""
    try:
        texto_respuesta = data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        texto_respuesta = str(data)

    return JSONResponse({"texto": texto_respuesta, "idioma": idioma, "formato": formato})
