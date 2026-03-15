# Code complet fichier par fichier

## `.env.example`

```bash
APP_NAME=Speed Delivery
SHARED_PASSWORD=speed2026!
SECRET_KEY=change-me-in-production
HOST=0.0.0.0
PORT=8000

```

## `requirements.txt`

```text
fastapi==0.115.12
uvicorn[standard]==0.34.0
sqlalchemy==2.0.39
jinja2==3.1.6
python-multipart==0.0.20
itsdangerous==2.2.0
pydantic==2.10.6

```

## `README.md`

```markdown
# Speed Delivery - Application web locale

Application web locale complète pour gérer les livraisons, clients, livreurs, statuts, statistiques et conversions d'anciens destinataires en clients actifs.

## Stack
- **Backend** : FastAPI
- **Templates** : Jinja2
- **Base de données** : SQLite persistante
- **Frontend** : HTML + Bootstrap 5 + CSS personnalisé
- **Auth** : mot de passe commun unique avec session sécurisée

## Fonctionnalités
- Tableau de bord moderne et responsive
- Gestion des clients, numéros, adresses, livreurs et livraisons
- Recherche multicritère : nom, numéro, date, statut, livreur, zone
- Statistiques jour / semaine / mois
- Calcul automatique de la commission fixe Speed Delivery : **300 FCFA**
- Calcul du chiffre d'affaires généré pour Speed Delivery
- Détection des clients convertis depuis d'anciennes livraisons
- Identification du meilleur client et du meilleur livreur
- Accès depuis plusieurs appareils du même réseau Wi‑Fi

## Mot de passe commun par défaut
Le mot de passe commun prévu dans le seed et dans l'exemple de config est :

```text
speed2026!
```

## Installation
### 1) Créer et activer l'environnement virtuel
#### Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

#### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Installer les dépendances
```bash
pip install -r requirements.txt
```

### 3) Configurer l'environnement
```bash
cp .env.example .env
```

Sur Windows, créez simplement un fichier `.env` à partir de `.env.example`.

### 4) Initialiser la base et les données de démonstration
```bash
python scripts/seed_demo.py
```

## Lancement
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Puis ouvrir :
- sur l'ordinateur hôte : `http://127.0.0.1:8000`
- sur un autre appareil du même réseau : `http://IP_DE_VOTRE_ORDINATEUR:8000`

## Trouver l'IP locale de l'ordinateur hôte
### Windows
```powershell
ipconfig
```
Rechercher l'adresse IPv4, par exemple `192.168.1.35`

### macOS / Linux
```bash
ifconfig
```
ou
```bash
ip addr
```

## Accès depuis téléphone et ordinateur
1. Connecter tous les appareils au **même Wi‑Fi**.
2. Lancer l'application sur l'ordinateur principal.
3. Repérer son IP locale, par ex. `192.168.1.35`.
4. Ouvrir sur téléphone/PC : `http://192.168.1.35:8000`
5. Saisir le mot de passe commun : `speed2026!`

## Base de données
Le fichier SQLite est créé ici :
```text
data/speed_delivery.db
```

## Structure du projet
```text
speed-delivery-app/
├── app/
│   ├── __init__.py
│   ├── auth.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── settings.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── clients.py
│   │   ├── dashboard.py
│   │   ├── deliveries.py
│   │   └── couriers.py
│   └── services/
│       ├── __init__.py
│       └── analytics.py
├── data/
├── scripts/
│   └── seed_demo.py
├── static/
│   ├── css/
│   │   └── styles.css
│   └── js/
│       └── app.js
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── clients.html
│   ├── couriers.html
│   ├── deliveries.html
│   ├── delivery_form.html
│   └── partials/
│       ├── flash.html
│       └── nav.html
├── .env.example
├── README.md
└── requirements.txt
```

## Slogans premium proposés
1. **Speed Delivery, la rapidité qui rassure.**
2. **Speed Delivery, chaque livraison compte.**
3. **Speed Delivery, plus vite, plus sûr, plus pro.**

```

## `run_local.sh`

```bash
#!/usr/bin/env bash
set -e
python scripts/seed_demo.py
uvicorn app.main:app --host 0.0.0.0 --port 8000

```

## `run_local.bat`

```bat
@echo off
python scripts\seed_demo.py
uvicorn app.main:app --host 0.0.0.0 --port 8000

```

## `app/__init__.py`

```python

```

## `app/settings.py`

```python
from pathlib import Path
import os


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
DB_PATH = DATA_DIR / "speed_delivery.db"


def load_env_file() -> None:
    env_path = BASE_DIR / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


load_env_file()

APP_NAME = os.getenv("APP_NAME", "Speed Delivery")
SHARED_PASSWORD = os.getenv("SHARED_PASSWORD", "speed2026!")
SECRET_KEY = os.getenv("SECRET_KEY", "speed-delivery-secret-key")
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))
COMMISSION_FCFA = 300

```

## `app/database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.settings import DB_PATH

DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    future=True,
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

```

## `app/models.py`

```python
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

```

## `app/schemas.py`

```python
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

```

## `app/auth.py`

```python
from itsdangerous import URLSafeSerializer
from fastapi import Request

from app.settings import SECRET_KEY, SHARED_PASSWORD

serializer = URLSafeSerializer(SECRET_KEY, salt="speed-delivery-auth")
COOKIE_NAME = "speed_delivery_session"


def verify_password(password: str) -> bool:
    return password == SHARED_PASSWORD


def sign_session() -> str:
    return serializer.dumps({"authenticated": True})


def is_authenticated(request: Request) -> bool:
    raw = request.cookies.get(COOKIE_NAME)
    if not raw:
        return False
    try:
        payload = serializer.loads(raw)
        return bool(payload.get("authenticated"))
    except Exception:
        return False

```

## `app/main.py`

```python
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

```

## `app/routes/__init__.py`

```python

```

## `app/routes/auth.py`

```python
from fastapi import APIRouter, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.auth import COOKIE_NAME, sign_session, verify_password

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "error": None})


@router.post("/login")
def login(request: Request, password: str = Form(...)):
    if not verify_password(password):
        return templates.TemplateResponse(
            "login.html",
            {"request": request, "error": "Mot de passe incorrect."},
            status_code=400,
        )
    response = RedirectResponse(url="/", status_code=303)
    response.set_cookie(COOKIE_NAME, sign_session(), httponly=True, samesite="lax")
    return response


@router.get("/logout")
def logout():
    response = RedirectResponse(url="/login", status_code=303)
    response.delete_cookie(COOKIE_NAME)
    return response

```

## `app/routes/dashboard.py`

```python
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

```

## `app/routes/clients.py`

```python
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

```

## `app/routes/couriers.py`

```python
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

```

## `app/routes/deliveries.py`

```python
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

```

## `app/services/__init__.py`

```python

```

## `app/services/analytics.py`

```python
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

```

## `templates/base.html`

```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ request.app.title }}{% block title %}{% endblock %}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="{{ url_for('static', path='css/styles.css') }}">
</head>
<body>
    {% if request.url.path != '/login' %}
        {% include 'partials/nav.html' %}
    {% endif %}
    <main class="container-fluid px-3 px-lg-4 py-4">
        {% include 'partials/flash.html' %}
        {% block content %}{% endblock %}
    </main>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
    <script src="{{ url_for('static', path='js/app.js') }}"></script>
</body>
</html>

```

## `templates/login.html`

```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Connexion - Speed Delivery</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="{{ url_for('static', path='css/styles.css') }}">
</head>
<body class="login-body">
<div class="container">
    <div class="row justify-content-center align-items-center min-vh-100 py-4">
        <div class="col-12 col-md-8 col-lg-5">
            <div class="card glass-card border-0 shadow-lg">
                <div class="card-body p-4 p-lg-5">
                    <div class="text-center mb-4">
                        <div class="brand-circle mx-auto mb-3">SD</div>
                        <h1 class="h3 fw-bold mb-2">Speed Delivery</h1>
                        <p class="text-secondary mb-0">Connectez-vous avec le mot de passe commun</p>
                    </div>
                    {% if error %}
                        <div class="alert alert-danger">{{ error }}</div>
                    {% endif %}
                    <form method="post" action="/login" class="d-grid gap-3">
                        <div>
                            <label class="form-label fw-semibold">Mot de passe commun</label>
                            <input type="password" name="password" class="form-control form-control-lg" placeholder="Entrez le mot de passe" required>
                        </div>
                        <button class="btn btn-speed btn-lg" type="submit">Se connecter</button>
                    </form>
                    <div class="mt-4 small text-secondary text-center">
                        Accès partagé pour vous, Edward et le service client.
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
</body>
</html>

```

## `templates/dashboard.html`

```html
{% extends 'base.html' %}
{% block title %} - Dashboard{% endblock %}
{% block content %}
<div class="d-flex flex-column flex-lg-row justify-content-between align-items-lg-center gap-3 mb-4">
    <div>
        <h1 class="h2 fw-bold mb-1">Dashboard</h1>
        <p class="text-secondary mb-0">Vue d'ensemble de l'activité Speed Delivery.</p>
    </div>
    <a href="/deliveries/new" class="btn btn-speed">+ Nouvelle livraison</a>
</div>

<div class="row g-3 mb-4">
    <div class="col-6 col-xl-3"><div class="metric-card"><span>Total livraisons</span><strong>{{ stats.total_deliveries }}</strong></div></div>
    <div class="col-6 col-xl-3"><div class="metric-card success"><span>Livrées</span><strong>{{ stats.delivered }}</strong></div></div>
    <div class="col-6 col-xl-3"><div class="metric-card warning"><span>En attente</span><strong>{{ stats.pending }}</strong></div></div>
    <div class="col-6 col-xl-3"><div class="metric-card danger"><span>Annulées</span><strong>{{ stats.cancelled }}</strong></div></div>
    <div class="col-6 col-xl-3"><div class="metric-card"><span>CA total Speed</span><strong>{{ '%.0f'|format(stats.total_revenue) }} FCFA</strong></div></div>
    <div class="col-6 col-xl-3"><div class="metric-card"><span>Meilleur client</span><strong>{{ stats.best_client }}</strong><small>{{ stats.best_client_orders }} commande(s)</small></div></div>
    <div class="col-6 col-xl-3"><div class="metric-card"><span>Meilleur livreur</span><strong>{{ stats.best_courier }}</strong><small>{{ stats.best_courier_deliveries }} livraison(s)</small></div></div>
    <div class="col-6 col-xl-3"><div class="metric-card"><span>Clients convertis</span><strong>{{ stats.converted_clients }}</strong></div></div>
</div>

<div class="row g-4 mb-4">
    <div class="col-lg-4">
        <div class="card section-card h-100">
            <div class="card-body">
                <h2 class="h5 fw-bold mb-3">Statistiques période</h2>
                <div class="period-box">
                    <div><span>Aujourd'hui</span><strong>{{ periods.day.count }} livraisons</strong><small>{{ '%.0f'|format(periods.day.revenue) }} FCFA</small></div>
                    <div><span>Cette semaine</span><strong>{{ periods.week.count }} livraisons</strong><small>{{ '%.0f'|format(periods.week.revenue) }} FCFA</small></div>
                    <div><span>Ce mois</span><strong>{{ periods.month.count }} livraisons</strong><small>{{ '%.0f'|format(periods.month.revenue) }} FCFA</small></div>
                </div>
            </div>
        </div>
    </div>
    <div class="col-lg-8">
        <div class="card section-card h-100">
            <div class="card-body">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h2 class="h5 fw-bold mb-0">Dernières livraisons</h2>
                    <a href="/deliveries" class="small text-decoration-none">Voir tout</a>
                </div>
                <div class="table-responsive">
                    <table class="table align-middle">
                        <thead>
                            <tr>
                                <th>Réf</th>
                                <th>Client</th>
                                <th>Destinataire</th>
                                <th>Statut</th>
                                <th>Date</th>
                            </tr>
                        </thead>
                        <tbody>
                        {% for delivery in stats.last_deliveries %}
                            <tr>
                                <td>{{ delivery.reference }}</td>
                                <td>{{ delivery.sender_client.name }}</td>
                                <td>{{ delivery.recipient_name }}</td>
                                <td><span class="status-pill {% if delivery.status == 'Livrée' %}delivered{% elif delivery.status == 'En attente' %}pending{% else %}cancelled{% endif %}">{{ delivery.status }}</span></td>
                                <td>{{ delivery.delivery_date }}</td>
                            </tr>
                        {% else %}
                            <tr><td colspan="5" class="text-center text-secondary">Aucune livraison.</td></tr>
                        {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</div>

<div class="card section-card">
    <div class="card-body">
        <div class="d-flex flex-column flex-lg-row justify-content-between gap-3 mb-3">
            <div>
                <h2 class="h5 fw-bold mb-1">Clients convertis depuis d'anciennes livraisons</h2>
                <p class="text-secondary mb-0">Personnes d'abord livrées comme destinataires, puis revenues commander elles-mêmes.</p>
            </div>
            <div class="badge rounded-pill text-bg-success align-self-start align-self-lg-center px-3 py-2">
                {{ converted|length }} converti(s)
            </div>
        </div>
        <div class="table-responsive">
            <table class="table align-middle">
                <thead>
                    <tr>
                        <th>Nom</th>
                        <th>Numéro</th>
                        <th>Zone</th>
                        <th>Commande(s) ensuite</th>
                        <th>Livraison d'origine</th>
                    </tr>
                </thead>
                <tbody>
                {% for item in converted %}
                    <tr>
                        <td>{{ item.client.name }}</td>
                        <td>{{ item.client.phone }}</td>
                        <td>{{ item.client.zone }}</td>
                        <td>{{ item.orders_after }}</td>
                        <td>
                            {% if item.source_delivery %}
                                {{ item.source_delivery.reference }} / {{ item.source_delivery.delivery_date }}
                            {% else %}
                                —
                            {% endif %}
                        </td>
                    </tr>
                {% else %}
                    <tr><td colspan="5" class="text-center text-secondary">Aucun client converti pour le moment.</td></tr>
                {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}

```

## `templates/clients.html`

```html
{% extends 'base.html' %}
{% block title %} - Clients{% endblock %}
{% block content %}
<div class="row g-4">
    <div class="col-lg-4">
        <div class="card section-card">
            <div class="card-body">
                <h1 class="h4 fw-bold mb-3">Nouveau client</h1>
                <form method="post" action="/clients" class="d-grid gap-3">
                    <div>
                        <label class="form-label">Nom</label>
                        <input name="name" class="form-control" required>
                    </div>
                    <div>
                        <label class="form-label">Numéro</label>
                        <input name="phone" class="form-control" required>
                    </div>
                    <div>
                        <label class="form-label">Adresse</label>
                        <textarea name="address" class="form-control" rows="2" required></textarea>
                    </div>
                    <div>
                        <label class="form-label">Zone</label>
                        <input name="zone" class="form-control" required>
                    </div>
                    <button class="btn btn-speed" type="submit">Enregistrer le client</button>
                </form>
                <div class="mt-3 small text-secondary">
                    Si le numéro existe déjà comme ancien destinataire, le client sera marqué automatiquement comme converti.
                </div>
            </div>
        </div>
    </div>
    <div class="col-lg-8">
        <div class="card section-card">
            <div class="card-body">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h1 class="h4 fw-bold mb-0">Liste des clients</h1>
                    <span class="text-secondary small">Commission fixe : {{ commission }} FCFA</span>
                </div>
                <div class="table-responsive">
                    <table class="table align-middle">
                        <thead>
                            <tr>
                                <th>Nom</th>
                                <th>Numéro</th>
                                <th>Zone</th>
                                <th>Converti</th>
                                <th>Commandes</th>
                            </tr>
                        </thead>
                        <tbody>
                        {% for row in rows %}
                            <tr>
                                <td>{{ row.client.name }}</td>
                                <td>{{ row.client.phone }}</td>
                                <td>{{ row.client.zone }}</td>
                                <td>
                                    {% if row.client.is_converted_from_recipient %}
                                        <span class="badge text-bg-success">Oui</span>
                                    {% else %}
                                        <span class="badge text-bg-secondary">Non</span>
                                    {% endif %}
                                </td>
                                <td>{{ row.orders }}</td>
                            </tr>
                        {% else %}
                            <tr><td colspan="5" class="text-center text-secondary">Aucun client enregistré.</td></tr>
                        {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}

```

## `templates/couriers.html`

```html
{% extends 'base.html' %}
{% block title %} - Livreurs{% endblock %}
{% block content %}
<div class="row g-4">
    <div class="col-lg-4">
        <div class="card section-card">
            <div class="card-body">
                <h1 class="h4 fw-bold mb-3">Nouveau livreur</h1>
                <form method="post" action="/couriers" class="d-grid gap-3">
                    <div>
                        <label class="form-label">Nom</label>
                        <input name="name" class="form-control" required>
                    </div>
                    <div>
                        <label class="form-label">Numéro</label>
                        <input name="phone" class="form-control" required>
                    </div>
                    <div>
                        <label class="form-label">Zone</label>
                        <input name="zone" class="form-control" required>
                    </div>
                    <button class="btn btn-speed" type="submit">Enregistrer le livreur</button>
                </form>
            </div>
        </div>
    </div>
    <div class="col-lg-8">
        <div class="card section-card">
            <div class="card-body">
                <h1 class="h4 fw-bold mb-3">Liste des livreurs</h1>
                <div class="table-responsive">
                    <table class="table align-middle">
                        <thead>
                            <tr>
                                <th>Nom</th>
                                <th>Numéro</th>
                                <th>Zone</th>
                                <th>Livraisons</th>
                            </tr>
                        </thead>
                        <tbody>
                        {% for row in rows %}
                            <tr>
                                <td>{{ row.courier.name }}</td>
                                <td>{{ row.courier.phone }}</td>
                                <td>{{ row.courier.zone }}</td>
                                <td>{{ row.total }}</td>
                            </tr>
                        {% else %}
                            <tr><td colspan="4" class="text-center text-secondary">Aucun livreur enregistré.</td></tr>
                        {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}

```

## `templates/deliveries.html`

```html
{% extends 'base.html' %}
{% block title %} - Livraisons{% endblock %}
{% block content %}
<div class="d-flex flex-column flex-lg-row justify-content-between align-items-lg-center gap-3 mb-4">
    <div>
        <h1 class="h3 fw-bold mb-1">Livraisons</h1>
        <p class="text-secondary mb-0">Recherche par nom, numéro, date, statut, livreur ou zone.</p>
    </div>
    <a href="/deliveries/new" class="btn btn-speed">+ Ajouter une livraison</a>
</div>

<div class="card section-card mb-4">
    <div class="card-body">
        <form method="get" action="/deliveries" class="row g-3">
            <div class="col-md-6 col-xl-2"><input type="text" name="name" value="{{ request.query_params.get('name', '') }}" class="form-control" placeholder="Nom"></div>
            <div class="col-md-6 col-xl-2"><input type="text" name="phone" value="{{ request.query_params.get('phone', '') }}" class="form-control" placeholder="Numéro"></div>
            <div class="col-md-6 col-xl-2"><input type="date" name="delivery_date" value="{{ request.query_params.get('delivery_date', '') }}" class="form-control"></div>
            <div class="col-md-6 col-xl-2">
                <select name="status" class="form-select">
                    <option value="">Tous statuts</option>
                    {% for s in statuses %}
                    <option value="{{ s }}" {% if request.query_params.get('status') == s %}selected{% endif %}>{{ s }}</option>
                    {% endfor %}
                </select>
            </div>
            <div class="col-md-6 col-xl-2">
                <select name="courier_id" class="form-select">
                    <option value="">Tous livreurs</option>
                    {% for courier in couriers %}
                    <option value="{{ courier.id }}" {% if request.query_params.get('courier_id') == courier.id|string %}selected{% endif %}>{{ courier.name }}</option>
                    {% endfor %}
                </select>
            </div>
            <div class="col-md-6 col-xl-2"><input type="text" name="zone" value="{{ request.query_params.get('zone', '') }}" class="form-control" placeholder="Zone"></div>
            <div class="col-12 d-flex gap-2">
                <button class="btn btn-speed" type="submit">Rechercher</button>
                <a href="/deliveries" class="btn btn-outline-secondary">Réinitialiser</a>
            </div>
        </form>
    </div>
</div>

<div class="card section-card">
    <div class="card-body">
        <div class="table-responsive">
            <table class="table align-middle">
                <thead>
                    <tr>
                        <th>Référence</th>
                        <th>Client</th>
                        <th>Destinataire</th>
                        <th>Livreur</th>
                        <th>Zone</th>
                        <th>Statut</th>
                        <th>Prix</th>
                        <th>Commission</th>
                        <th>Date</th>
                    </tr>
                </thead>
                <tbody>
                {% for delivery in deliveries %}
                    <tr>
                        <td>{{ delivery.reference }}</td>
                        <td>
                            <div class="fw-semibold">{{ delivery.sender_client.name }}</div>
                            <div class="small text-secondary">{{ delivery.sender_client.phone }}</div>
                        </td>
                        <td>
                            <div class="fw-semibold">{{ delivery.recipient_name }}</div>
                            <div class="small text-secondary">{{ delivery.recipient_phone }}</div>
                        </td>
                        <td>{{ delivery.courier.name }}</td>
                        <td>{{ delivery.zone }}</td>
                        <td><span class="status-pill {% if delivery.status == 'Livrée' %}delivered{% elif delivery.status == 'En attente' %}pending{% else %}cancelled{% endif %}">{{ delivery.status }}</span></td>
                        <td>{{ '%.0f'|format(delivery.normal_price) }} FCFA</td>
                        <td>{{ '%.0f'|format(delivery.speed_commission) }} FCFA</td>
                        <td>{{ delivery.delivery_date }}</td>
                    </tr>
                {% else %}
                    <tr><td colspan="9" class="text-center text-secondary">Aucune livraison trouvée.</td></tr>
                {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}

```

## `templates/delivery_form.html`

```html
{% extends 'base.html' %}
{% block title %} - Nouvelle livraison{% endblock %}
{% block content %}
<div class="row g-4">
    <div class="col-xl-8">
        <div class="card section-card">
            <div class="card-body">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <div>
                        <h1 class="h3 fw-bold mb-1">Nouvelle livraison</h1>
                        <p class="text-secondary mb-0">Commission Speed Delivery calculée automatiquement : {{ commission }} FCFA</p>
                    </div>
                </div>
                <form method="post" action="/deliveries" class="row g-3">
                    <div class="col-md-6">
                        <label class="form-label">Client expéditeur</label>
                        <select name="sender_client_id" class="form-select" required>
                            <option value="">Choisir un client</option>
                            {% for client in clients %}
                            <option value="{{ client.id }}">{{ client.name }} - {{ client.phone }}</option>
                            {% endfor %}
                        </select>
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Date</label>
                        <input type="date" name="delivery_date" value="{{ today }}" class="form-control" required>
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Nom du destinataire</label>
                        <input type="text" name="recipient_name" class="form-control" required>
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Numéro du destinataire</label>
                        <input type="text" name="recipient_phone" class="form-control" required>
                    </div>
                    <div class="col-md-8">
                        <label class="form-label">Adresse du destinataire</label>
                        <input type="text" name="recipient_address" class="form-control" required>
                    </div>
                    <div class="col-md-4">
                        <label class="form-label">Zone</label>
                        <input type="text" name="zone" class="form-control" required>
                    </div>
                    <div class="col-md-4">
                        <label class="form-label">Livreur</label>
                        <select name="courier_id" class="form-select" required>
                            <option value="">Choisir un livreur</option>
                            {% for courier in couriers %}
                            <option value="{{ courier.id }}">{{ courier.name }}</option>
                            {% endfor %}
                        </select>
                    </div>
                    <div class="col-md-4">
                        <label class="form-label">Statut</label>
                        <select name="status" class="form-select" required>
                            {% for status in statuses %}
                            <option value="{{ status }}" {% if status == 'En attente' %}selected{% endif %}>{{ status }}</option>
                            {% endfor %}
                        </select>
                    </div>
                    <div class="col-md-4">
                        <label class="form-label">Prix normal</label>
                        <input type="number" min="0" step="1" name="normal_price" class="form-control" required>
                    </div>
                    <div class="col-12">
                        <label class="form-label">Notes</label>
                        <textarea name="notes" rows="3" class="form-control" placeholder="Informations complémentaires..."></textarea>
                    </div>
                    <div class="col-12 d-flex flex-wrap gap-2">
                        <button class="btn btn-speed" type="submit">Enregistrer la livraison</button>
                        <a href="/deliveries" class="btn btn-outline-secondary">Voir la liste</a>
                    </div>
                </form>
            </div>
        </div>
    </div>
    <div class="col-xl-4">
        <div class="card section-card mb-4">
            <div class="card-body">
                <h2 class="h5 fw-bold mb-3">Vérifier un destinataire connu</h2>
                <form method="post" action="/deliveries/lookup-recipient" class="d-grid gap-3">
                    <div>
                        <label class="form-label">Nom</label>
                        <input type="text" name="recipient_name" class="form-control">
                    </div>
                    <div>
                        <label class="form-label">Numéro</label>
                        <input type="text" name="recipient_phone" class="form-control" required>
                    </div>
                    <button class="btn btn-outline-success" type="submit">Vérifier</button>
                </form>
                {% if known_match %}
                <div class="alert alert-success mt-3 mb-0">
                    <div class="fw-bold mb-2">Destinataire déjà connu</div>
                    {% if known_match.previous_recipient_delivery %}
                    <div class="small">Dernière livraison reçue : {{ known_match.previous_recipient_delivery.reference }} le {{ known_match.previous_recipient_delivery.delivery_date }}</div>
                    <div class="small">Nom enregistré : {{ known_match.previous_recipient_delivery.recipient_name }}</div>
                    {% endif %}
                    {% if known_match.existing_client %}
                    <div class="small mt-2">Cette personne est déjà cliente : {{ known_match.existing_client.name }}</div>
                    {% endif %}
                </div>
                {% elif known_match is not none %}
                <div class="alert alert-secondary mt-3 mb-0">Aucun historique trouvé pour ce destinataire.</div>
                {% endif %}
            </div>
        </div>
        <div class="card section-card">
            <div class="card-body">
                <h2 class="h5 fw-bold mb-3">Rappel métier</h2>
                <ul class="small text-secondary mb-0 ps-3">
                    <li>La commission Speed Delivery reste fixe à 300 FCFA.</li>
                    <li>Le nom et le numéro du destinataire sont toujours sauvegardés.</li>
                    <li>Quand un ancien destinataire devient client, il est automatiquement reconnu.</li>
                </ul>
            </div>
        </div>
    </div>
</div>
{% endblock %}

```

## `templates/partials/nav.html`

```html
<nav class="navbar navbar-expand-lg navbar-dark speed-nav sticky-top">
  <div class="container-fluid px-3 px-lg-4">
    <a class="navbar-brand d-flex align-items-center gap-2" href="/">
      <span class="brand-badge">SD</span>
      <div>
        <div class="fw-bold">Speed Delivery</div>
        <small class="text-white-50">Vos livraisons, notre priorité</small>
      </div>
    </a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#mainNav">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="mainNav">
      <ul class="navbar-nav ms-auto align-items-lg-center gap-lg-2 mt-3 mt-lg-0">
        <li class="nav-item"><a class="nav-link" href="/">Dashboard</a></li>
        <li class="nav-item"><a class="nav-link" href="/deliveries">Livraisons</a></li>
        <li class="nav-item"><a class="nav-link" href="/deliveries/new">Nouvelle livraison</a></li>
        <li class="nav-item"><a class="nav-link" href="/clients">Clients</a></li>
        <li class="nav-item"><a class="nav-link" href="/couriers">Livreurs</a></li>
        <li class="nav-item"><a class="btn btn-light btn-sm ms-lg-2" href="/logout">Déconnexion</a></li>
      </ul>
    </div>
  </div>
</nav>

```

## `templates/partials/flash.html`

```html
{% if request.query_params.get('success') %}
<div class="alert alert-success alert-dismissible fade show shadow-sm" role="alert">
  Opération effectuée avec succès.
  <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
</div>
{% endif %}
{% if request.query_params.get('error') == 'exists' %}
<div class="alert alert-warning alert-dismissible fade show shadow-sm" role="alert">
  Cet élément existe déjà dans la base de données.
  <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
</div>
{% endif %}

```

## `static/css/styles.css`

```css
:root {
  --speed-green: #138a4a;
  --speed-green-dark: #0d6d3a;
  --speed-green-soft: #e8f7ef;
  --speed-bg: #f4f8f5;
  --speed-text: #173024;
}

body {
  background: var(--speed-bg);
  color: var(--speed-text);
}

.login-body {
  background: linear-gradient(135deg, #0f7b42, #26a05d 55%, #d8f3e3);
}

.speed-nav {
  background: linear-gradient(90deg, var(--speed-green-dark), var(--speed-green));
  box-shadow: 0 10px 30px rgba(0,0,0,0.08);
}

.brand-badge,
.brand-circle {
  width: 46px;
  height: 46px;
  border-radius: 16px;
  display: grid;
  place-items: center;
  font-weight: 800;
  background: rgba(255,255,255,0.18);
  color: white;
}

.brand-circle {
  width: 72px;
  height: 72px;
  border-radius: 22px;
  background: linear-gradient(135deg, var(--speed-green-dark), var(--speed-green));
}

.glass-card,
.section-card {
  border: none;
  border-radius: 24px;
  box-shadow: 0 14px 40px rgba(18, 61, 37, 0.08);
}

.glass-card {
  backdrop-filter: blur(10px);
  background: rgba(255,255,255,0.92);
}

.btn-speed {
  background: linear-gradient(135deg, var(--speed-green-dark), var(--speed-green));
  border: none;
  color: #fff;
  border-radius: 14px;
  font-weight: 700;
}

.btn-speed:hover {
  color: #fff;
  opacity: .95;
}

.metric-card {
  background: white;
  border-radius: 22px;
  padding: 1rem 1.1rem;
  min-height: 128px;
  box-shadow: 0 12px 30px rgba(18, 61, 37, 0.07);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.metric-card span,
.metric-card small {
  color: #678071;
}

.metric-card strong {
  font-size: 1.55rem;
  line-height: 1.15;
}

.metric-card.success { background: #ecfdf3; }
.metric-card.warning { background: #fff8e7; }
.metric-card.danger { background: #fff1f1; }

.period-box {
  display: grid;
  gap: 1rem;
}

.period-box > div {
  padding: 1rem;
  background: var(--speed-green-soft);
  border-radius: 18px;
  display: flex;
  flex-direction: column;
}

.period-box span,
.text-secondary {
  color: #6b7e72 !important;
}

.period-box strong {
  font-size: 1.1rem;
}

.form-control,
.form-select {
  border-radius: 14px;
  padding: .75rem .9rem;
}

.table thead th {
  color: #6b7e72;
  font-weight: 700;
  font-size: .9rem;
}

.status-pill {
  display: inline-flex;
  align-items: center;
  padding: .4rem .8rem;
  border-radius: 999px;
  font-size: .82rem;
  font-weight: 700;
}

.status-pill.delivered { background: #dff8e7; color: #166534; }
.status-pill.pending { background: #fff1bf; color: #8a5a00; }
.status-pill.cancelled { background: #ffe2e2; color: #a61b1b; }

.card {
  overflow: hidden;
}

@media (max-width: 576px) {
  .metric-card strong {
    font-size: 1.2rem;
  }
}

```

## `static/js/app.js`

```javascript
document.querySelectorAll('form').forEach((form) => {
  form.addEventListener('submit', () => {
    const btn = form.querySelector('button[type="submit"]');
    if (btn) {
      btn.disabled = true;
      const current = btn.innerText;
      btn.dataset.originalText = current;
      btn.innerText = 'Traitement...';
      setTimeout(() => {
        btn.disabled = false;
        btn.innerText = btn.dataset.originalText || current;
      }, 1500);
    }
  });
});

```

## `scripts/seed_demo.py`

```python
from datetime import date, timedelta
from decimal import Decimal
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.database import Base, SessionLocal, engine
from app.models import Client, Courier, Delivery
from app.settings import COMMISSION_FCFA

random.seed(42)

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

db = SessionLocal()

couriers = [
    Courier(name="Ibrahim Koné", phone="0701001001", zone="Cocody"),
    Courier(name="Mariam Traoré", phone="0701001002", zone="Yopougon"),
    Courier(name="Yao N'Dri", phone="0701001003", zone="Marcory"),
    Courier(name="Abdou Diallo", phone="0701001004", zone="Plateau"),
]
db.add_all(couriers)
db.flush()

clients = [
    Client(name="Restaurant Sahel", phone="0100000001", address="Rue des Jardins, Cocody", zone="Cocody"),
    Client(name="Boutique Amina", phone="0100000002", address="Marché Zone 4, Marcory", zone="Marcory"),
    Client(name="Pharma Plus", phone="0100000003", address="Avenue Centrale, Plateau", zone="Plateau"),
    Client(name="Maison Kouassi", phone="0100000004", address="Siporex, Yopougon", zone="Yopougon"),
    Client(name="Tech Mobile Shop", phone="0100000005", address="Rue 12, Treichville", zone="Treichville"),
]
db.add_all(clients)
db.flush()

recipient_pool = [
    ("Fatou Bamba", "0500010001", "Riviera Palmeraie, Cocody", "Cocody"),
    ("Jean Michel", "0500010002", "Angré 8e tranche", "Cocody"),
    ("Clarisse Nguessan", "0500010003", "Sicogi, Yopougon", "Yopougon"),
    ("Kader Ouattara", "0500010004", "Biétry, Marcory", "Marcory"),
    ("Sophie Adjoua", "0500010005", "Deux Plateaux Vallons", "Cocody"),
    ("Boris Tano", "0500010006", "Zone 3, Treichville", "Treichville"),
    ("Ines Touré", "0500010007", "Plateau Dokui", "Abobo"),
]

statuses = ["Livrée", "En attente", "Annulée"]
weights = [0.6, 0.25, 0.15]
start_date = date.today() - timedelta(days=26)
all_deliveries = []

for i in range(24):
    sender = random.choice(clients)
    recipient_name, recipient_phone, recipient_address, zone = random.choice(recipient_pool)
    courier = random.choice(couriers)
    status = random.choices(statuses, weights=weights, k=1)[0]
    normal_price = random.choice([1500, 2000, 2500, 3000, 3500, 4000])
    delivery = Delivery(
        reference=f"SPD-{i+1:05d}",
        sender_client_id=sender.id,
        recipient_name=recipient_name,
        recipient_phone=recipient_phone,
        recipient_address=recipient_address,
        zone=zone,
        courier_id=courier.id,
        status=status,
        normal_price=Decimal(str(normal_price)),
        speed_commission=Decimal(str(COMMISSION_FCFA)),
        notes="Livraison de démonstration",
        delivery_date=start_date + timedelta(days=i),
    )
    all_deliveries.append(delivery)

db.add_all(all_deliveries)
db.flush()

# Create converted clients from previous recipients
converted_specs = [
    ("Fatou Bamba", "0500010001", "Riviera Palmeraie, Cocody", "Cocody"),
    ("Kader Ouattara", "0500010004", "Biétry, Marcory", "Marcory"),
]

converted_clients = []
for name, phone, address, zone in converted_specs:
    source_delivery = next(d for d in all_deliveries if d.recipient_phone == phone)
    c = Client(
        name=name,
        phone=phone,
        address=address,
        zone=zone,
        is_converted_from_recipient=True,
        original_recipient_delivery_id=source_delivery.id,
    )
    converted_clients.append(c)

db.add_all(converted_clients)
db.flush()

extra_orders = [
    (converted_clients[0], 3, "Ibrahim Koné"),
    (converted_clients[1], 2, "Mariam Traoré"),
]

ref_counter = len(all_deliveries) + 1
for client, count, courier_name in extra_orders:
    courier = next(c for c in couriers if c.name == courier_name)
    for n in range(count):
        delivery = Delivery(
            reference=f"SPD-{ref_counter:05d}",
            sender_client_id=client.id,
            recipient_name=f"Destinataire {client.name.split()[0]} {n+1}",
            recipient_phone=f"05666{ref_counter:04d}",
            recipient_address=f"Adresse test {n+1}, {client.zone}",
            zone=client.zone,
            courier_id=courier.id,
            status="Livrée",
            normal_price=Decimal("2500"),
            speed_commission=Decimal(str(COMMISSION_FCFA)),
            notes="Commande après conversion",
            delivery_date=date.today() - timedelta(days=n),
        )
        ref_counter += 1
        db.add(delivery)

db.commit()
db.close()

print("Base initialisée avec données de démonstration.")
print("Mot de passe commun : speed2026!")

```
