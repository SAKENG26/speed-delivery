from datetime import datetime, date

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Client(Base):
    __tablename__ = "clients"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(120), index=True)
    phone: Mapped[str] = mapped_column(String(30), unique=True, index=True)
    address: Mapped[str] = mapped_column(String(255))
    zone: Mapped[str] = mapped_column(String(100), index=True)
    is_converted_from_recipient: Mapped[bool] = mapped_column(Boolean, default=False)
    original_recipient_delivery_id: Mapped[int | None] = mapped_column(ForeignKey("deliveries.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    deliveries_as_sender = relationship(
        "Delivery",
        back_populates="sender_client",
        foreign_keys="Delivery.sender_client_id",
    )
    original_delivery = relationship(
        "Delivery",
        foreign_keys=[original_recipient_delivery_id],
        post_update=True,
    )


class Courier(Base):
    __tablename__ = "couriers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    phone: Mapped[str] = mapped_column(String(30), unique=True)
    zone: Mapped[str] = mapped_column(String(100), index=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    deliveries = relationship("Delivery", back_populates="courier")


class Delivery(Base):
    __tablename__ = "deliveries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    reference: Mapped[str] = mapped_column(String(30), unique=True, index=True)
    sender_client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), index=True)
    recipient_name: Mapped[str] = mapped_column(String(120), index=True)
    recipient_phone: Mapped[str] = mapped_column(String(30), index=True)
    recipient_address: Mapped[str] = mapped_column(String(255))
    zone: Mapped[str] = mapped_column(String(100), index=True)
    courier_id: Mapped[int] = mapped_column(ForeignKey("couriers.id"), index=True)
    status: Mapped[str] = mapped_column(String(40), index=True)
    normal_price: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    speed_commission: Mapped[float] = mapped_column(Numeric(10, 2), default=300)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    delivery_date: Mapped[date] = mapped_column(Date, default=date.today, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    sender_client = relationship(
        "Client",
        back_populates="deliveries_as_sender",
        foreign_keys=[sender_client_id],
    )
    courier = relationship("Courier", back_populates="deliveries")
