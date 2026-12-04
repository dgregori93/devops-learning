# Industrial Monitoring API

A Python-based industrial monitoring application that analyzes production data and provides machine status information through a REST API.

## Project Overview

This project demonstrates how production data can be processed and monitored using Python, Pandas and FastAPI.

The application evaluates machine measurements, identifies warnings and handles missing sensor values.

## Key Features

- Production data analysis using Pandas

- REST API built with FastAPI

- Machine status monitoring

- Temperature and pressure warning detection

- Handling of missing sensor values

- Automated API tests using Pytest

## Technology Stack

- Python

- Pandas

- FastAPI

- Pytest

- Git and GitHub

## Project Structure

The project is currently organized as follows:

```
devops-learning/
│
├── main.py                  # FastAPI application and REST endpoints
├── analyze.py               # Production data analysis
├── functions.py             # Reusable analysis functions
├── hello.py                 # Python learning exercises
├── production_data.csv      # Synthetic production data
├── warning_report.csv       # Generated warning report
│
├── scripts/                 # Shell scripting exercises
│   ├── hello.sh
│   ├── loop.sh
│   └── while.sh
│
├── tests/                   # Automated API tests
│   ├── test_api.py
│   └── test_production_data.csv
│
├── .gitignore
└── README.md
```
## API Endpoints

The FastAPI application provides the following REST endpoints:

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Returns a welcome message |
| `/machines` | GET | Returns machine IDs, temperature measurements and status information |
| `/warnings` | GET | Returns machines with temperature readings above the warning threshold |
| `/summary` | GET | Provides an overview of production data |
| `/pressure` | GET | Evaluates machine pressure measurements and returns their status |


### Example Response – /pressure

```json
{
  "machines": [
    {
      "machine": "T001",
      "pressure": 10.0,
      "status": "OK"
    },
    {
      "machine": "T002",
      "pressure": 12.0,
      "status": "OK"
    }
  ]
}
```
## Testing

The application includes automated tests written with Pytest and FastAPI's TestClient.

The tests verify API responses and expected application behavior using synthetic test data.

To run the test suite:

```bash
pytest
```

Test result: 9 tests passed.


## Running with Docker Compose

### Prerequisites

- Docker
- Docker Compose

### Build and start the application

```bash
docker compose up -d --build
```

### API documentation

http://localhost:8000/docs

### View application logs

```bash
docker compose logs -f api
```

### Stop the application

```bash
docker compose down
```

### Environment configuration

The application environment can be configured using the `APP_ENV` environment variable in `compose.yaml`.

The current environment can be retrieved through the `/info` endpoint.

No local Python installation is required when running the application with Docker.



## Disclaimer

This project uses synthetic production data generated for educational and demonstration purposes.

No confidential company data, proprietary production parameters or sensitive operational information is included.

The project demonstrates industrial data analysis and monitoring concepts without exposing real production processes or business-critical information.
