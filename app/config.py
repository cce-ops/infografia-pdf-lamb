import os

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")
SESSION_HOURS = int(os.getenv("SESSION_HOURS", "8"))
ADMIN_SESSION_HOURS = int(os.getenv("ADMIN_SESSION_HOURS", "12"))
PUBLIC_BASE_URL = os.getenv("PUBLIC_BASE_URL", "http://localhost:8080").rstrip("/")
LTI_LAUNCH_URL = os.getenv("LTI_LAUNCH_URL", "") or f"{PUBLIC_BASE_URL}/lti/launch"
LTI_TIMESTAMP_WINDOW_SECONDS = int(os.getenv("LTI_TIMESTAMP_WINDOW_SECONDS", "300"))
LTI_NONCE_TTL_SECONDS = int(os.getenv("LTI_NONCE_TTL_SECONDS", "900"))

# Portal del Bloque 5 y pase SSO hacia Quiz Wooclap.
PORTAL_SSO_SECRET = os.getenv("PORTAL_SSO_SECRET", "").strip()
TOOL_QUIZ_URL = os.getenv("TOOL_QUIZ_URL", "http://127.0.0.1:8094").rstrip("/")
SSO_DEST = "/tools/infografia"
