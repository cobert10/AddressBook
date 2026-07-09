# Address Book API

A FastAPI application for managing addresses with geospatial search capabilities.

## Features

- Create, read, update, and delete addresses
- Store addresses with coordinates (latitude/longitude)
- Search for addresses within a specified distance from a location
- SQLite database with SQLAlchemy ORM
- Input validation with Pydantic
- RESTful API with automatic documentation

## Requirements

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/cobert10/AddressBook.git
cd AddressBook
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Install the package in development mode:
```bash
pip install -e .
```

## Running the Application

Start the server:
```bash
uvicorn app.main:addressBookApp --reload
```

The API will be available at `http://127.0.0.1:8000`

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/addresses` | Create a new address |
| GET | `/addresses/{id}` | Get address by ID |
| GET | `/addresses` | List all addresses (paginated) |
| PUT | `/addresses/{id}` | Update an address |
| DELETE | `/addresses/{id}` | Delete an address |
| GET | `/addresses/nearby` | Find addresses within radius |

## Example Usage

### Create an address:
```bash
curl -X POST "http://127.0.0.1:8000/addresses" \
  -H "Content-Type: application/json" \
  -d '{
    "street": "123 Main St",
    "city": "Manila",
    "country": "Philippines",
    "latitude": 14.5995,
    "longitude": 120.9842
  }'
```

### Search nearby addresses:
```bash
curl "http://127.0.0.1:8000/addresses/nearby?latitude=14.5995&longitude=120.9842&distance_km=10"
```

## Running Tests

Run the test suite:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov=app tests/
```

## Project Structure

```
AddressBook/
├── app/
│   ├── api/              # API route handlers
│   ├── core/             # Core configuration (logging)
│   ├── db/               # Database models and configuration
│   ├── repositories/     # Database operations
│   ├── schemas/          # Pydantic models
│   ├── services/         # Business logic
│   └── main.py           # Application entry point
├── tests/                # Test suite
├── requirements.txt      # Python dependencies
└── README.md
```

## Technologies Used

- **FastAPI** - Modern web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **Pydantic** - Data validation
- **SQLite** - Database
- **Geopy** - Geospatial calculations
- **Uvicorn** - ASGI server

## License

MIT
