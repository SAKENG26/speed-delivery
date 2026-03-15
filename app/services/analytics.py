from __future__ import annotations

from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal

from sqlalchemy import func, desc
from sqlalchemy.orm import Session

from app.models import Client, Courier, Delivery


DELIVERED_STATUS = "Livrée"
PENDING_STATUS = "En attente"
CANCELLED_STATUS = "Annulée"


def _decimal_to_float(value) -> float:
    if value is None:
        return 0.0
    if isinstance(value, Decimal):
        return float(value)
    return float(value)


def dashboard_stats(db: Session) -> dict:
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    month_start = today.replace(day=1)

    total_deliveries = db.query(func.count(Delivery.id)).scalar() or 0
    delivered = db.query(func.count(Delivery.id)).filter(Delivery.status == DELIVERED_STATUS).scalar() or 0
    pending = db.query(func.count(Delivery.id)).filter(Delivery.status == PENDING_STATUS).scalar() or 0
    cancelled = db.query(func.count(Delivery.id)).filter(Delivery.status == CANCELLED_STATUS).scalar() or 0
    total_revenue = _decimal_to_float(db.query(func.sum(Delivery.speed_commission)).scalar())

    best_client_row = (
        db.query(Client.name, func.count(Delivery.id).label("orders"))
        .join(Delivery, Delivery.sender_client_id == Client.id)
        .group_by(Client.id)
        .order_by(desc("orders"), Client.name)
        .first()
    )
    best_courier_row = (
        db.query(Courier.name, func.count(Delivery.id).label("deliveries"))
        .join(Delivery, Delivery.courier_id == Courier.id)
        .group_by(Courier.id)
        .order_by(desc("deliveries"), Courier.name)
        .first()
    )

    converted_clients = db.query(func.count(Client.id)).filter(Client.is_converted_from_recipient.is_(True)).scalar() or 0

    last_deliveries = db.query(Delivery).order_by(Delivery.delivery_date.desc(), Delivery.id.desc()).limit(8).all()

    day_revenue = _decimal_to_float(
        db.query(func.sum(Delivery.speed_commission)).filter(Delivery.delivery_date == today).scalar()
    )
    week_revenue = _decimal_to_float(
        db.query(func.sum(Delivery.speed_commission)).filter(Delivery.delivery_date >= week_start).scalar()
    )
    month_revenue = _decimal_to_float(
        db.query(func.sum(Delivery.speed_commission)).filter(Delivery.delivery_date >= month_start).scalar()
    )

    return {
        "total_deliveries": total_deliveries,
        "delivered": delivered,
        "pending": pending,
        "cancelled": cancelled,
        "total_revenue": total_revenue,
        "best_client": best_client_row[0] if best_client_row else "—",
        "best_client_orders": best_client_row[1] if best_client_row else 0,
        "best_courier": best_courier_row[0] if best_courier_row else "—",
        "best_courier_deliveries": best_courier_row[1] if best_courier_row else 0,
        "converted_clients": converted_clients,
        "last_deliveries": last_deliveries,
        "day_revenue": day_revenue,
        "week_revenue": week_revenue,
        "month_revenue": month_revenue,
    }


def period_stats(db: Session) -> dict:
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    month_start = today.replace(day=1)

    def period_count(start_date: date):
        return db.query(func.count(Delivery.id)).filter(Delivery.delivery_date >= start_date).scalar() or 0

    def period_revenue(start_date: date):
        value = db.query(func.sum(Delivery.speed_commission)).filter(Delivery.delivery_date >= start_date).scalar()
        return _decimal_to_float(value)

    return {
        "day": {"count": period_count(today), "revenue": period_revenue(today)},
        "week": {"count": period_count(week_start), "revenue": period_revenue(week_start)},
        "month": {"count": period_count(month_start), "revenue": period_revenue(month_start)},
    }


def converted_clients_details(db: Session) -> list[dict]:
    rows = (
        db.query(Client)
        .filter(Client.is_converted_from_recipient.is_(True))
        .order_by(Client.name.asc())
        .all()
    )
    details = []
    for client in rows:
        orders_after = db.query(func.count(Delivery.id)).filter(Delivery.sender_client_id == client.id).scalar() or 0
        details.append(
            {
                "client": client,
                "orders_after": orders_after,
                "source_delivery": client.original_delivery,
            }
        )
    return details


def search_deliveries(
    db: Session,
    name: str | None = None,
    phone: str | None = None,
    delivery_date: str | None = None,
    status: str | None = None,
    courier_id: int | None = None,
    zone: str | None = None,
):
    query = db.query(Delivery).join(Client, Delivery.sender_client_id == Client.id).join(Courier, Delivery.courier_id == Courier.id)

    if name:
        pattern = f"%{name.strip()}%"
        query = query.filter(
            (Client.name.ilike(pattern))
            | (Delivery.recipient_name.ilike(pattern))
        )
    if phone:
        pattern = f"%{phone.strip()}%"
        query = query.filter(
            (Client.phone.ilike(pattern))
            | (Delivery.recipient_phone.ilike(pattern))
        )
    if delivery_date:
        query = query.filter(Delivery.delivery_date == delivery_date)
    if status:
        query = query.filter(Delivery.status == status)
    if courier_id:
        query = query.filter(Delivery.courier_id == courier_id)
    if zone:
        pattern = f"%{zone.strip()}%"
        query = query.filter(Delivery.zone.ilike(pattern))

    return query.order_by(Delivery.delivery_date.desc(), Delivery.id.desc()).all()


def known_recipient_match(db: Session, phone: str, name: str | None = None) -> dict | None:
    delivery = (
        db.query(Delivery)
        .filter(Delivery.recipient_phone == phone)
        .order_by(Delivery.delivery_date.desc(), Delivery.id.desc())
        .first()
    )
    client = db.query(Client).filter(Client.phone == phone).first()
    if not delivery and not client:
        return None
    return {
        "previous_recipient_delivery": delivery,
        "existing_client": client,
        "same_name": bool(name and delivery and delivery.recipient_name.lower() == name.lower()),
    }
