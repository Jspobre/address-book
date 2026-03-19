# Address Book API

A REST API for managing addresses with proximity-based search, built with FastAPI and SQLite.

## Features

- Create, read, update, and delete addresses
- Search for addresses within a given distance from a location
- Input validation on all endpoints
- SQLite database with SQLAlchemy ORM
- Structured logging throughout the application

## Tech Stack

- **Python 3.10+**
- **FastAPI** — web framework
- **SQLAlchemy** — ORM and database management
- **SQLite** — database
- **Pydantic** — data validation
- **geopy** — geodesic distance calculation
- **Uvicorn** — ASGI server

## Project Structure
```
address-book/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── addresses.py   # Route handlers
│   │       └── router.py      # Router setup
│   ├── core/
│   │   ├── config.py          # App configuration
│   │   └── logging.py         # Logging setup
│   ├── db/
│   │   └── session.py         # Database connection
│   ├── models/
│   │   └── address.py         # Database model
│   ├── schemas/
│   │   └── address.py         # Request/response schemas
│   ├── services/
│   │   └── address_service.py # Business logic
│   └── main.py                # App entry point
└── tests/
```

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Jspobre/address-book.git
cd address-book
```

### 2. Create and activate a virtual environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file
```bash
copy .env.example .env
```

### 5. Run the app
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

## API Documentation

Once the app is running, open your browser and go to:
```
http://127.0.0.1:8000/docs
```

This opens the Swagger UI where you can explore and test all endpoints interactively.

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/addresses/` | Create a new address |
| GET | `/api/v1/addresses/` | List all addresses |
| GET | `/api/v1/addresses/{id}` | Get a single address |
| PATCH | `/api/v1/addresses/{id}` | Update an address |
| DELETE | `/api/v1/addresses/{id}` | Delete an address |
| GET | `/api/v1/addresses/nearby` | Find addresses within a distance |
| GET | `/health` | Health check |

## Example Request

Create an address:
```json
{
  "label": "Home",
  "street": "123 Main Street",
  "city": "Makati",
  "country": "Philippines",
  "latitude": 14.5995,
  "longitude": 120.9842
}
```

Nearby search:
```
GET /api/v1/addresses/nearby?latitude=14.5995&longitude=120.9842&distance_km=10
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| DATABASE_URL | `sqlite:///./address_book.db` | Database connection string |
| LOG_LEVEL | `INFO` | Logging level |
```

## Running with Docker

### 1. Make sure Docker Desktop is installed and running
Download from **docker.com/products/docker-desktop**

### 2. Build the image
```bash
docker build -t address-book .
```

### 3. Run the container
```bash
docker run -p 8000:8000 address-book
```

### 4. Open the API docs
```
http://127.0.0.1:8000/docs
```

### Stopping the container
Press `Ctrl + C` in the terminal to stop it.