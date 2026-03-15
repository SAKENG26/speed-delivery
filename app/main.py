from pathlib import Path

from fastapi import Depends, FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.auth import is_authenticated
from app.database import Base, engine
from app.routes import auth as auth_routes
from app.routes import clients, couriers, dashboard, deliveries
from app.settings import APP_NAME

Base.metadata.create_all(bind=engine)

app = FastAPI(title=APP_NAME)
BASE_DIR = Path(__file__).resolve().parent.parent
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory="templates")


@app.middleware("http")
async def authentication_middleware(request: Request, call_next):
    open_paths = {"/login", "/logout", "/health"}
    if request.url.path.startswith("/static"):
        return await call_next(request)
    if request.url.path not in open_paths and not is_authenticated(request):
        return RedirectResponse(url="/login", status_code=303)
    return await call_next(request)


@app.get("/health")
def health():
    return {"status": "ok", "app": APP_NAME}


app.include_router(auth_routes.router)
app.include_router(dashboard.router)
app.include_router(clients.router)
app.include_router(couriers.router)
app.include_router(deliveries.router)
