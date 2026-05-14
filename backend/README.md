# Backend (Python + MySQL)

Simple Flask backend for the School Laboratory Inventory System.

## 1. Create and activate virtual environment

### Windows PowerShell

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## 2. Install packages

```powershell
pip install -r requirements.txt
```

## 3. Create MySQL database and table

Run the SQL in `schema.sql` using MySQL Workbench or command line.

Example command line:

```powershell
mysql -u root -p < schema.sql
```

## 4. Configure environment variables

Copy `.env.example` to `.env` and update values.

Required values:
- `DB_HOST`
- `DB_PORT`
- `DB_USER`
- `DB_PASSWORD`
- `DB_NAME`
- `FLASK_PORT`

## 5. Run backend

```powershell
python app.py
```

Backend URL:
- `http://localhost:5000`
- Health check: `http://localhost:5000/api/health`

## API Endpoints

- `GET /api/health`
- `GET /api/equipment`
- `GET /api/equipment/<id>`
- `POST /api/equipment`
- `PUT /api/equipment/<id>`
- `DELETE /api/equipment/<id>`
