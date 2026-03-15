from datetime import date
from decimal import Decimal

from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Client, Courier, Delivery
from app.services.analytics import known_recipient_match, search_deliveries
from app.settings import COMMISSION_FCFA

router = APIRouter(prefix="/deliveries", tags=["deliveries"])
templates = Jinja2Templates(directory="templates")
STATUSES = ["En attente", "Livrée", "Annulée"]


def build_context(request: Request, db: Session, deliveries=None, known_match=None):
    clients = db.query(Client).order_by(Client.name.asc()).all()
    couriers = db.query(Courier).filter(Courier.is_active.is_(True)).order_by(Courier.name.asc()).all()
    return {
        "request": request,
        "deliveries": deliveries if deliveries is not None else db.query(Delivery).order_by(Delivery.delivery_date.desc(), Delivery.id.desc()).all(),
        "clients": clients,
        "couriers": couriers,
        "statuses": STATUSES,
        "commission": COMMISSION_FCFA,
        "today": date.today().isoformat(),
        "known_match": known_match,
    }


@router.get("")
def list_deliveries(
    request: Request,
    name: str | None = None,
    phone: str | None = None,
    delivery_date: str | None = None,
    status: str | None = None,
    courier_id: int | None = None,
    zone: str | None = None,
    db: Session = Depends(get_db),
):
    filters_used = any([name, phone, delivery_date, status, courier_id, zone])
    deliveries = search_deliveries(db, name, phone, delivery_date, status, courier_id, zone) if filters_used else None
    context = build_context(request, db, deliveries=deliveries)
    return templates.TemplateResponse("deliveries.html", context)


@router.get("/new")
def new_delivery_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("delivery_form.html", build_context(request, db))


@router.post("")
def create_delivery(
    sender_client_id: int = Form(...),
    recipient_name: str = Form(...),
    recipient_phone: str = Form(...),
    recipient_address: str = Form(...),
    zone: str = Form(...),
    courier_id: int = Form(...),
    status: str = Form(...),
    normal_price: float = Form(...),
    notes: str = Form(""),
    delivery_date: str = Form(...),
    db: Session = Depends(get_db),
):
    total_count = (db.query(Delivery).count() or 0) + 1
    reference = f"SPD-{total_count:05d}"
    delivery = Delivery(
        reference=reference,
        sender_client_id=sender_client_id,
        recipient_name=recipient_name.strip(),
        recipient_phone=recipient_phone.strip(),
        recipient_address=recipient_address.strip(),
        zone=zone.strip(),
        courier_id=courier_id,
        status=status,
        normal_price=Decimal(str(normal_price)),
        speed_commission=Decimal(str(COMMISSION_FCFA)),
        notes=notes.strip() or None,
        delivery_date=date.fromisoformat(delivery_date),
    )
    db.add(delivery)
    db.commit()
    return RedirectResponse(url="/deliveries?success=1", status_code=303)


@router.post("/lookup-recipient")
def lookup_recipient(
    request: Request,
    recipient_name: str = Form(""),
    recipient_phone: str = Form(...),
    db: Session = Depends(get_db),
):
    known = known_recipient_match(db, phone=recipient_phone.strip(), name=recipient_name.strip())
    context = build_context(request, db, known_match=known if known is not None else False)
    return templates.TemplateResponse("delivery_form.html", context)
