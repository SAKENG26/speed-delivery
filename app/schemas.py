from pydantic import BaseModel, Field


class ClientCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    phone: str = Field(min_length=6, max_length=30)
    address: str = Field(min_length=3, max_length=255)
    zone: str = Field(min_length=2, max_length=100)


class CourierCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    phone: str = Field(min_length=6, max_length=30)
    zone: str = Field(min_length=2, max_length=100)


class DeliveryCreate(BaseModel):
    sender_client_id: int
    recipient_name: str = Field(min_length=2, max_length=120)
    recipient_phone: str = Field(min_length=6, max_length=30)
    recipient_address: str = Field(min_length=3, max_length=255)
    zone: str = Field(min_length=2, max_length=100)
    courier_id: int
    status: str = Field(min_length=2, max_length=40)
    normal_price: float = Field(ge=0)
    notes: str | None = None
    delivery_date: str
