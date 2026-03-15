from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.analytics import converted_clients_details, dashboard_stats, period_stats

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    stats = dashboard_stats(db)
    periods = period_stats(db)
    converted = converted_clients_details(db)
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "stats": stats,
            "periods": periods,
            "converted": converted,
        },
    )
