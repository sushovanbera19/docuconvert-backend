# DocuConvert FastAPI backend

This backend is designed for the uploaded Expo app and the `docuconvert_db` MySQL schema.

## 1. Requirements
- Python 3.10+
- MySQL/XAMPP with database imported from `docuconvert.sql`
- LibreOffice installed on the backend computer for Office/PDF conversions

## 2. Setup (Windows)
```bat
cd docuconvert_backend
py -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
```
Edit `.env` if your MySQL username/password differs. Generate a secret key and replace `SECRET_KEY`.

## 3. Start
```bat
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs

## 4. API
- POST `/api/auth/register` JSON: `full_name`, `email`, `password`
- POST `/api/auth/login` JSON: `email`, `password`
- GET `/api/auth/me` (Bearer token)
- GET `/api/users/profile` (Bearer token)
- GET `/api/users/usage` (Bearer token)
- GET `/api/converters` (catalogue)
- POST `/api/convert` multipart fields `file` and `tool`, Bearer token required
- GET `/api/conversions/history` (Bearer token)
- GET `/api/subscriptions` (Bearer token)

For compatibility with the current Expo converter service, `POST /convert` is also provided and returns `{ "url": "/files/<id>" }`. It requires a Bearer token. The mobile app must attach its access token and use the server's base URL.

## 5. Conversion support
- Image -> PDF and Text -> PDF are implemented in Python.
- PDF -> Text is implemented with pypdf.
- Office formats and PDF -> Word/Excel use LibreOffice headless conversion. Conversion fidelity depends on the input file and LibreOffice version.
- The backend validates file extension, file size, authentication, premium-only tools, and free daily conversion count.
- Conversion files are saved temporarily in `storage/outputs`. This starter uses a simple public download route; before handling real private documents in production, replace it with owner-checked, short-lived downloads and add malware scanning, rate limits, HTTPS, and scheduled cleanup.

## 6. Premium warning
Subscription records are database-backed, but no payment provider is integrated. Do not expose a public endpoint that activates premium. A verified payment webhook/admin workflow must activate subscriptions after actual payment.

## 7. Project structure

```text
app/
  Models/
    __init__.py
    models.py       # SQLAlchemy database table models
    schemas.py      # Pydantic request/response schemas
  routers/          # API endpoints
  services/         # Conversion/business logic
  database.py       # MySQL engine and DB session
  dependencies.py   # Shared FastAPI dependencies
  security.py       # Password hashing and JWT helpers
  config.py         # Environment configuration
  main.py           # FastAPI application entry point
```
