# Agro Field Monitoring System

A Django REST API for monitoring agricultural fields. The system stores sensor readings
(soil moisture and temperature) and evaluates them against configurable alert rules.
Whenever a rule is violated, an alert event is recorded for audit and history.

## Key Features
- Fields management (CRUD)
- Sensor readings ingestion (CRUD + filtering)
- Alert rules with thresholds (CRUD)
- Alert evaluation endpoint (business logic)
- Alert event history (read-only)
- Admin panel for management
- Swagger/OpenAPI documentation
- Dockerized setup with PostgreSQL

## Architecture Overview
Client applications interact with the Django REST API.
Sensor readings are stored in PostgreSQL.
Alert rules are evaluated against the latest reading per field.
If a threshold is violated, an alert event is persisted and exposed via an API endpoint.

Flow:
Client → REST API → PostgreSQL  
Evaluate → Latest SensorReading → AlertRule → AlertEvent

## Tech Stack
- Python, Django, Django REST Framework
- drf-spectacular (OpenAPI / Swagger)
- PostgreSQL
- Docker & Docker Compose

## Run with Docker
```bash
docker compose up --build
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser