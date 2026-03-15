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
