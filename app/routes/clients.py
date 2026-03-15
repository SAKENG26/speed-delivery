from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Client, Delivery
from app.services.analytics import known_recipient_match
from app.settings import COMMISSION_FCFA

router = APIRouter(prefix="/clients", tags=["clients"])
templates = Jinja2Templates(directory="templates")


@router.get("")
def list_clients(request: Request, db: Session = Depends(get_db)):
    clients = db.query(Client).order_by(Client.created_at.desc()).all()
    rows = []
    for client in clients:
        order_count = db.query(func.count(Delivery.id)).filter(Delivery.sender_client_id == client.id).scalar() or 0
        rows.append({"client": client, "orders": order_count})
    return templates.TemplateResponse(
        "clients.html",
        {
            "request": request,
            "rows": rows,
            "commission": COMMISSION_FCFA,
            "known_match": None,
        },
    )


@router.post("")
def create_client(
    request: Request,
    name: str = Form(...),
    phone: str = Form(...),
    address: str = Form(...),
    zone: str = Form(...),
    db: Session = Depends(get_db),
):
    phone = phone.strip()
    existing = db.query(Client).filter(Client.phone == phone).first()
    if existing:
        return RedirectResponse(url="/clients?error=exists", status_code=303)

    known = known_recipient_match(db, phone=phone, name=name.strip())
    new_client = Client(
        name=name.strip(),
        phone=phone,
        address=address.strip(),
        zone=zone.strip(),
        is_converted_from_recipient=bool(known and known.get("previous_recipient_delivery")),
        original_recipient_delivery_id=(known.get("previous_recipient_delivery").id if known and known.get("previous_recipient_delivery") else None),
    )
    db.add(new_client)
    db.commit()
    return RedirectResponse(url="/clients?success=1", status_code=303)
