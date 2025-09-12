# FastAPI Learning Project

A simple FastAPI application for learning purposes.

## Features

- Basic FastAPI application with REST endpoints
- GET endpoint for root path
- GET and PUT endpoints for items with path parameters
- Query parameter support

## Installation

1. Clone this repository
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - macOS/Linux: `source .venv/bin/activate`
   - Windows: `.venv\Scripts\activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Start the development server:

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

FastAPI automatically generates interactive API documentation:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Project Structure

```
fastapi/
├── .venv/          # Virtual environment (excluded from git)
├── .gitignore      # Git ignore file
├── main.py         # Main FastAPI application
├── requirements.txt # Python dependencies
└── README.md       # This file
```

## Development

This is a learning project for exploring FastAPI features and capabilities.
