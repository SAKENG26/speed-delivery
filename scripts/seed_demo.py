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
