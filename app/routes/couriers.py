from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Courier, Delivery

router = APIRouter(prefix="/couriers", tags=["couriers"])
templates = Jinja2Templates(directory="templates")


@router.get("")
def list_couriers(request: Request, db: Session = Depends(get_db)):
    couriers = db.query(Courier).order_by(Courier.created_at.desc()).all()
    rows = []
    for courier in couriers:
        total = db.query(func.count(Delivery.id)).filter(Delivery.courier_id == courier.id).scalar() or 0
        rows.append({"courier": courier, "total": total})
    return templates.TemplateResponse("couriers.html", {"request": request, "rows": rows})


@router.post("")
def create_courier(
    name: str = Form(...),
    phone: str = Form(...),
    zone: str = Form(...),
    db: Session = Depends(get_db),
):
    exists = db.query(Courier).filter((Courier.phone == phone.strip()) | (Courier.name == name.strip())).first()
    if exists:
        return RedirectResponse(url="/couriers?error=exists", status_code=303)
    courier = Courier(name=name.strip(), phone=phone.strip(), zone=zone.strip())
    db.add(courier)
    db.commit()
    return RedirectResponse(url="/couriers?success=1", status_code=303)
