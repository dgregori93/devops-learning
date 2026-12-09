# Industrial Monitoring API

A Python-based industrial monitoring application that analyzes production data and provides machine status information through a REST API.
[![CI Pipeline](https://github.com/dgregori93/devops-learning/actions/workflows/ci.yaml/badge.svg)](https://github.com/dgregori93/devops-learning/actions/workflows/ci.yaml)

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

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas |
| Backend | FastAPI, REST API |
| Testing | Pytest, FastAPI TestClient |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry (GHCR) |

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
| `/info` | GET | Returns the current application environment |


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


## CI/CD Pipeline

The project uses GitHub Actions to automate testing, container builds, and container image publishing.

### Pipeline Architecture

```mermaid
flowchart TD
    A[Feature Branch] --> B[Pull Request]
    B --> C[Automated Tests]
    C --> D[Docker Build and Smoke Test]
    D --> E[Merge to main]
    E --> F[Automated Tests]
    F --> G[Docker Build and Smoke Test]
    G --> H[Export Docker Image]
    H --> I[Artifact Storage]
    I --> J[Dedicated Publish Job]
    J --> K[GitHub Container Registry]
    K --> L[Container Runtime]
```

### Continuous Integration (CI)

The CI pipeline runs on pull requests targeting the `main` branch and on pushes to `main`.

The pipeline includes:

- Automated API testing with pytest
- Python dependency caching
- Automated Docker image builds
- Container startup and HTTP smoke testing
- Container logs on failure
- Automated container cleanup

Branch protection rules enforce successful test and build checks before changes can be merged into `main`.

### Continuous Delivery (CD)

After a successful merge into `main`, the tested Docker image is automatically published to the GitHub Container Registry (GHCR).

The pipeline follows the principle of **build once, test the image, and publish the same artifact**.

The Docker image is exported, transferred between isolated GitHub Actions runners using artifacts, and imported into the publishing environment without rebuilding it.

### Security and Permissions

The pipeline follows the Principle of Least Privilege:

- Test and build jobs use read-only repository permissions.
- Only the dedicated publish job receives package write permissions.
- Container publishing is restricted to successful pushes to `main`.
- Temporary image artifacts are retained for one day.
- Registry authentication uses the automatically provided `GITHUB_TOKEN`.

### Image Versioning and Rollback

Published Docker images are tagged with their corresponding Git commit SHA.

This provides traceability between source code and published container images and allows previous image versions to be restored without rebuilding the application.

## Development Roadmap

### Completed

- [x] Linux and shell scripting
- [x] Git and GitHub workflows
- [x] Industrial data processing with Python
- [x] REST API development with FastAPI
- [x] Automated software testing
- [x] Docker and Docker Compose
- [x] CI/CD with GitHub Actions
- [x] Container image publishing to GHCR

### Planned

- [ ] Microsoft Azure cloud deployment
- [ ] Infrastructure as Code with Terraform
- [ ] Cloud security and identity management
- [ ] Application monitoring and observability
- [ ] Machine learning for industrial data
- [ ] MLOps integration

## Disclaimer

This project uses synthetic production data generated for educational and demonstration purposes.

No confidential company data, proprietary production parameters or sensitive operational information is included.

The project demonstrates industrial data analysis and monitoring concepts without exposing real production processes or business-critical information.
