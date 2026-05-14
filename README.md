# School Laboratory Inventory System

A full-stack web application for managing Physics, Chemistry, and Biology laboratory equipment for school use.

This project includes:
- A React frontend with dashboard, search/filter/sort, add/edit/delete, toasts, and detail view
- A Python Flask backend with MySQL database integration
- Local data fallback in frontend if backend is unavailable

## Project Modules

- Frontend: `frontend/`
- Backend: `backend/`
- Optional root virtual environment folder present: `.venv/`

## Current Features

### Frontend
- Dashboard statistics (total items, units in use, available units, low stock)
- Lab navigation (Dashboard, Physics, Chemistry, Biology)
- Equipment table with:
  - Search by name
  - Filter by category
  - Filter by stock state
  - Sorting options
- Add equipment form with validation
- Edit equipment form with quantity logic checks
- Delete confirmation dialog
- Equipment detail drawer
- Recent activity panel
- Low-stock alert banner
- Toast notifications
- Responsive layout
- Data source status indicator:
  - Python + MySQL backend
  - Local browser storage fallback

### Backend
- REST API for equipment CRUD
- Request validation for inventory rules
- MySQL error handling and JSON error responses
- CORS enabled for frontend integration

## Tech Stack

### Frontend
- React 19
- Create React App (react-scripts)
- Plain CSS (custom styling)

### Backend
- Python 3
- Flask
- flask-cors
- mysql-connector-python
- python-dotenv

### Database
- MySQL
- Single primary table: `equipment`

## Directory Structure

```text
School Laboratory Inventory System/
├─ backend/
│  ├─ .env
│  ├─ .env.example
│  ├─ .venv/
│  ├─ app.py
│  ├─ db.py
│  ├─ README.md
│  ├─ requirements.txt
│  └─ schema.sql
├─ frontend/
│  ├─ .git/
│  ├─ build/
│  ├─ node_modules/
│  ├─ package.json
│  ├─ package-lock.json
│  ├─ README.md
│  ├─ public/
│  └─ src/
│     ├─ components/
│     ├─ context/
│     ├─ hooks/
│     ├─ pages/
│     ├─ utils/
│     ├─ App.js
│     ├─ App.css
│     ├─ App.test.js
│     ├─ index.js
│     └─ index.css
├─ .venv/
└─ README.md
```

## Backend Details

### API Base
- `http://localhost:5000/api`

### Endpoints
- `GET /api/health`
- `GET /api/equipment`
- `GET /api/equipment/<id>`
- `POST /api/equipment`
- `PUT /api/equipment/<id>`
- `DELETE /api/equipment/<id>`

### Main Backend Files
- `backend/app.py`: routes, validation, error handlers, data mapping
- `backend/db.py`: database connection helper using environment variables
- `backend/schema.sql`: database and table creation

## Database Schema Summary

Database: `school_lab_inventory`

Table: `equipment`

Core columns:
- `id` (primary key, auto increment)
- `name`, `category`, `lab`
- `quantity_total`, `quantity_in_use`, `low_stock_threshold`
- `condition_status`, `is_deprecated`
- `assigned_to`, `maintenance_notes`, `description`
- `cost`
- `date_added`, `last_edited_at`, `last_edited_by`

## Frontend-Backend Integration Flow

1. Frontend tries `GET /api/equipment` on load.
2. If success:
   - Uses backend data (MySQL)
3. If failure:
   - Shows warning toast
   - Falls back to browser localStorage data
4. CRUD actions use backend when available; otherwise local data mode is used.

## Setup Instructions

## 1) Backend Setup

Open terminal in project root, then:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Or, if you already use the root virtual environment, run backend with:

```powershell
cd backend
..\.venv\Scripts\python.exe app.py
```

Create database/table:

```powershell
mysql -u root -p < schema.sql
```

Create `.env` (or copy from `.env.example`) and set:
- `DB_HOST`
- `DB_PORT`
- `DB_USER`
- `DB_PASSWORD`
- `DB_NAME`
- `FLASK_PORT`

Run backend:

```powershell
.\.venv\Scripts\python.exe app.py
```

Verify backend before starting frontend:

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5000/api/health | Select-Object StatusCode, Content
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5000/api/equipment | Select-Object StatusCode
```

## 2) Frontend Setup

In a new terminal:

```powershell
cd frontend
npm install
npm start
```

Open:
- `http://localhost:3000`

Optional frontend API env variable in `frontend/.env`:

```env
REACT_APP_API_BASE_URL=http://localhost:5000/api
```

## Validation Rules Implemented

- Name is required
- Total quantity cannot be negative
- In-use quantity cannot be negative
- In-use quantity cannot exceed total quantity
- Low-stock threshold cannot be negative

## Build and Test

Frontend:

```powershell
cd frontend
npm test -- --watchAll=false
npm run build
```

## Common Issues

### 1) npm start from root fails
Cause: no root package.json scripts for frontend
Solution:

```powershell
cd frontend
npm start
```

### 2) Backend health works but equipment API fails
Possible causes:
- Wrong MySQL credentials in `backend/.env`
- Database not created yet

Check:
- `http://127.0.0.1:5000/api/health`
- `http://127.0.0.1:5000/api/equipment`

### 2.1) Frontend shows "Backend error" banner
Cause:
- Backend is not running on port `5000`, or
- Frontend already switched to local fallback after a previous failed request.

Fix:
1. Start backend:

```powershell
cd backend
..\.venv\Scripts\python.exe app.py
```

2. Confirm backend responds:

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5000/api/health | Select-Object StatusCode
```

3. Refresh the frontend page (`Ctrl+F5`) or restart frontend dev server.

### 3) MySQL access denied
Update `DB_USER` and `DB_PASSWORD` in `backend/.env`, then restart backend.

### 4) Unknown database error
Run `backend/schema.sql` to create `school_lab_inventory`.

## Security and Scope Notes

# School Laboratory Inventory System

School Laboratory Inventory System is a full-stack web application for tracking equipment in Physics, Chemistry, and Biology laboratories. It is designed for school-level usage where staff need a simple way to add, update, search, and monitor stock across labs.

## What This Project Includes

- React frontend dashboard for inventory management
- Flask REST API backend
- MySQL database persistence
- Frontend fallback mode using browser local storage when backend is unavailable

## Core Features

### Frontend
- Dashboard summary cards (total equipment, total units, in use, available, low stock)
- Lab tabs (Dashboard, Physics, Chemistry, Biology)
- Equipment table with search, filters, and sorting
- Add and edit equipment forms with validation
- Delete equipment confirmation modal
- Equipment detail drawer
- Low-stock alert banner
- Recent activity panel
- Toast notifications
- Responsive UI for desktop and mobile
- Data source indicator (backend mode or local fallback mode)

### Backend
- REST endpoints for CRUD operations
- Validation for quantity and stock rules
- MySQL integration via environment variables
- CORS enabled for frontend requests
- Health check endpoint for quick diagnostics

## Tech Stack

- Frontend: React 19, Create React App, custom CSS
- Backend: Python 3, Flask, flask-cors, mysql-connector-python, python-dotenv
- Database: MySQL

## Project Structure

```text
School Laboratory Inventory System/
├─ backend/
│  ├─ app.py
│  ├─ db.py
│  ├─ schema.sql
│  ├─ requirements.txt
│  ├─ README.md
│  └─ .env (create this file)
├─ frontend/
│  ├─ package.json
│  ├─ README.md
│  ├─ public/
│  └─ src/
└─ README.md
```

## How the App Works

1. Frontend starts and requests `GET /api/equipment`.
2. If backend responds successfully, data comes from MySQL.
3. If backend fails, frontend shows a backend warning and switches to local fallback data.
4. CRUD actions are sent to backend in online mode, or stored locally in fallback mode.

## Backend Setup (Detailed)

### Prerequisites

- Python 3 installed
- MySQL server running
- PowerShell terminal on Windows

### Step 1: Create and activate virtual environment (optional if root `.venv` exists)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If you already use the root environment at project level, you can use it directly when starting backend:

```powershell
cd backend
..\.venv\Scripts\python.exe app.py
```

### Step 2: Create database and table

```powershell
cd backend
mysql -u root -p < schema.sql
```

This creates:
- Database: `school_lab_inventory`
- Table: `equipment`

### Step 3: Configure backend environment variables

Create `backend/.env` (or copy from `backend/.env.example`) and set:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=school_lab_inventory
FLASK_PORT=5000
```

### Step 4: Start backend server

```powershell
cd backend
.\.venv\Scripts\python.exe app.py
```

### Step 5: Verify backend is healthy

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5000/api/health | Select-Object StatusCode, Content
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5000/api/equipment | Select-Object StatusCode
```

Expected result:
- Health endpoint: `200`
- Equipment endpoint: `200`

## Frontend Setup (Detailed)

### Step 1: Install dependencies and start dev server

```powershell
cd frontend
npm install
npm start
```

Open in browser:
- `http://localhost:3000`

### Step 2: Optional frontend API base URL override

By default, frontend uses `http://localhost:5000/api`.

If needed, create `frontend/.env`:

```env
REACT_APP_API_BASE_URL=http://localhost:5000/api
```

Restart frontend after changing `.env`.

## API Reference

Base URL:
- `http://localhost:5000/api`

Endpoints:
- `GET /health`
- `GET /equipment`
- `GET /equipment/<id>`
- `POST /equipment`
- `PUT /equipment/<id>`
- `DELETE /equipment/<id>`

Example create request payload:

```json
{
  "name": "Beaker Set",
  "category": "Glassware",
  "description": "50ml to 500ml beaker set",
  "quantityTotal": 20,
  "quantityInUse": 5,
  "unit": "sets",
  "cost": 1200,
  "lab": "Chemistry",
  "condition": "Good",
  "assignedTo": "Lab Assistant",
  "lowStockThreshold": 3,
  "maintenanceNotes": "Inspect for cracks",
  "isDeprecated": false,
  "editor": "Teacher"
}
```

## Validation Rules

- `name` is required
- `quantityTotal >= 0`
- `quantityInUse >= 0`
- `quantityInUse <= quantityTotal`
- `lowStockThreshold >= 0`

## Database Notes

- Main table: `equipment`
- Primary key: `id INT AUTO_INCREMENT`
- Typical practical limits depend on server resources and MySQL configuration
- Theoretical row limit by signed INT id is up to `2,147,483,647` rows

## Build and Test

Frontend test and build:

```powershell
cd frontend
npm test -- --watchAll=false
npm run build
```

## Troubleshooting

### Frontend shows backend error banner

Cause:
- Backend is not running, or
- Backend is unreachable at configured API URL, or
- Frontend previously switched to fallback mode after a failed request.

Fix:

1. Start backend:

```powershell
cd backend
..\.venv\Scripts\python.exe app.py
```

2. Verify backend:

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5000/api/health | Select-Object StatusCode
```

3. Hard refresh frontend (`Ctrl+F5`) or restart frontend dev server.

### `npm start` from root does not work

Run from frontend folder:

```powershell
cd frontend
npm start
```

### MySQL access denied

- Check `DB_USER` and `DB_PASSWORD` in `backend/.env`
- Confirm MySQL service is running
- Restart backend after changes

### Unknown database `school_lab_inventory`

Run:

```powershell
cd backend
mysql -u root -p < schema.sql
```

## Security and Scope

- This is a school project/development setup
- Authentication and authorization are not implemented
- Flask debug mode is enabled for local development
- CORS is open for local integration testing
- Not production hardened

## Additional Docs

- `backend/README.md`
- `frontend/README.md`
