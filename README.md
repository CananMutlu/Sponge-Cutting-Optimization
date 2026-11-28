# 🧽 Sponge Cutting Stock Optimization

A full-stack web application that generates **minimum-waste cutting plans** for sponge manufacturing.
Customer orders are packed into large sponge blocks (and leftover pieces from previous cuts) using a
**3D cutting stock** approach powered by **Google OR-Tools CP-SAT**, with a greedy layer-by-layer fallback.

## ✨ Features
- **Cutting optimization:** CP-SAT constraint programming + greedy 2D/3D packing to minimize waste
- **Stock management:** Tracks raw blocks and reusable remainder pieces after each cut
- **Order tolerance:** Flexible order quantities with configurable tolerance (e.g. 5–10%)
- **Excel import:** Upload product catalogues, orders and stock from Excel, with upload history
- **Dashboard & reports:** Waste statistics, cutting plan details and optimization reports
- **Google login:** OAuth 2.0 sign-in with JWT-based sessions
- **Logging & error handling:** Automatic logs for cutting plan changes and errors at the database level

## 🛠️ Tech Stack
| Layer | Technologies |
|-------|--------------|
| Frontend | React 18, Vite, Tailwind CSS, React Router, Recharts, Axios |
| Backend | Python, FastAPI, Uvicorn, Pydantic, OR-Tools, Pandas |
| Database | PostgreSQL (triggers, views, migrations) |
| Auth | Google OAuth 2.0, JWT |

## 📁 Project Structure
```
├── backend/            # FastAPI REST API
│   ├── routers/        # API endpoints (orders, products, stock, optimization, ...)
│   ├── services/       # Business logic and optimization algorithms (2D / 3D)
│   └── .env.example    # Backend environment variables template
├── frontend/           # React + Vite web interface
│   └── .env.example    # Frontend environment variables template
├── database/           # SQL schema, migrations and DB setup / Excel import scripts
├── scripts/            # Helper scripts (connection test, table checks, log viewer)
├── data/               # Place your Excel data files here (not included)
├── docs/               # IEEE report, database & optimization documentation
│   └── dev-notes/      # Development notes written during the project
└── start_*.bat / .sh   # Start backend, frontend or both
```

## 🚀 Getting Started

### Requirements
Python 3.10+, Node.js 18+, PostgreSQL 14+

### 1. Database
```bash
createdb -U postgres sponge_optimization
cd database
psql -U postgres -d sponge_optimization -f database_schema.sql
psql -U postgres -d sponge_optimization -f database_migration_add_users.sql
psql -U postgres -d sponge_optimization -f database_migration_add_stock_safe.sql
psql -U postgres -d sponge_optimization -f database_migration_upload_history.sql
psql -U postgres -d sponge_optimization -f database_migration_left_format.sql
psql -U postgres -d sponge_optimization -f database_migration_3d_cutting.sql
psql -U postgres -d sponge_optimization -f database_error_handling_migration.sql
```
Alternatively, `python database/setup_database.py` creates the database and loads the main schema interactively.

### 2. Environment variables
```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```
Fill in your PostgreSQL password, Google OAuth client ID/secret and a JWT secret key.
See [`docs/GOOGLE_LOGIN_KURULUM.md`](docs/GOOGLE_LOGIN_KURULUM.md) for setting up Google login.

### 3. Run
```bash
# Windows
start_all.bat

# Linux / macOS
./start_all.sh
```
Or manually:
```bash
cd backend && pip install -r requirements.txt && python main.py
cd frontend && npm install && npm run dev
```
- Frontend: http://localhost:3000
- API docs (Swagger): http://localhost:8000/docs

### 4. Data
Upload products, orders and stock from the web interface, or see [`data/README.md`](data/README.md)
to load Excel files from the command line with `python database/load_excel_data.py`.

## 📄 Documentation
- [IEEE Report (EN)](docs/IEEE_REPORT.md) · [IEEE Rapor (TR)](docs/IEEE_RAPOR_TURKCE.md)
- [Database design](docs/VERITABANI_TASARIMI.md) · [Database details](docs/README_VERITABANI.md)
- [Optimization algorithm](docs/OPTIMIZASYON_ACIKLAMA.md) · [3D algorithm summary](docs/3D_ALGORITMA_OZET.md)
- [Stock system](docs/STOK_SISTEMI_DOKUMANTASYONU.md)
