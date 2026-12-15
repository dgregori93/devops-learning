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
| Data Processing | Pandas, NumPy |
| Backend | FastAPI, REST API |
| Testing | Pytest, FastAPI TestClient |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry (GHCR) |
| Cloud Platform | Microsoft Azure |
| Cloud Hosting | Azure Container Apps |
| Identity Management | Microsoft Entra ID |
| Cloud Authentication | OpenID Connect (OIDC) |
| Cloud Authorization | Role-Based Access Control (RBAC) |

## Project Structure

The project is organized as follows:

```
devops-learning/
│
├── .github/
│   └── workflows/
│       └── ci.yaml                # Automated CI/CD pipeline
│
├── main.py                        # FastAPI application and REST endpoints
├── analyze.py                     # Production data analysis
├── functions.py                   # Reusable analysis functions
├── hello.py                       # Python learning exercises
├── production_data.csv            # Synthetic production data
├── warning_report.csv             # Generated warning report
│
├── scripts/                       # Shell scripting exercises
│   ├── hello.sh
│   ├── loop.sh
│   └── while.sh
│
├── tests/                         # Automated API tests
│   ├── test_api.py
│   └── test_production_data.csv
│
├── Dockerfile                     # Docker image definition
├── compose.yaml                   # Container and environment configuration
├── .dockerignore                  # Docker build exclusions
├── requirements.txt               # Python dependencies
├── pytest.ini                     # Pytest configuration
├── .gitignore                     # Git exclusions
└── README.md                      # Project documentation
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

The project uses GitHub Actions to automate testing, container builds, container image publishing and cloud deployment to Azure Container Apps.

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
    K --> L[Dedicated Deploy Job]
    L --> M[Azure Login via OIDC]
    M --> N[Verify Azure Access]
    N --> O[Update Azure Container App]
    O --> P[Cloud Smoke Test]

    M -.-> Q[Microsoft Entra ID]
    Q -.-> R[Azure RBAC]
    R -.-> O
    K -.-> O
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

### Continuous Deployment

After successful container image publishing, a dedicated
deployment job automatically deploys the application to
Azure Container Apps.

The deployment process includes:

- Authentication to Azure using OpenID Connect (OIDC)
- Verification of Azure resource access
- Deployment of the Docker image tagged with the current Git commit SHA
- Automatic creation of a new Azure Container App revision when the image reference changes
- Cloud smoke testing through the public HTTPS `/summary` endpoint

The deployment job runs only after successful testing,
building, and publishing on the `main` branch.

No manual deployment approval or long-lived Azure client
secret is required.

The same Docker image that was built and tested in the
pipeline is deployed without rebuilding it.

### Security and Permissions

The pipeline follows the Principle of Least Privilege
by separating testing, publishing, and deployment
into dedicated jobs with job-specific permissions.

#### GitHub Actions Security

- Test and build jobs use read-only repository permissions.
- Only the dedicated publish job receives package write permissions.
- Only the dedicated deploy job receives OIDC token request permissions (`id-token: write`).
- Container publishing and cloud deployment are restricted to successful pushes to `main`.
- Temporary image artifacts are retained for one day.
- Registry authentication uses the automatically provided `GITHUB_TOKEN`.

#### Azure Authentication

GitHub Actions authenticates to Microsoft Azure using
OpenID Connect (OIDC) and a Microsoft Entra ID
application registration.

- Authentication uses short-lived tokens.
- No long-lived Azure client secret is stored in GitHub.
- Federated identity credentials restrict authentication to the designated repository and its `main` branch.
- The Azure client ID, tenant ID, and subscription ID are configured as GitHub Actions repository variables.

#### Azure Authorization

Azure resource access is controlled through
Role-Based Access Control (RBAC).

- The deployment identity uses the Container Apps Contributor role.
- Permissions are scoped to the individual Azure Container App.
- No subscription-wide or resource-group-wide contributor permissions are assigned to the deployment identity.

The built-in Container Apps Contributor role provides
more permissions than strictly required for deployment.
A more restrictive custom RBAC role is a potential
future security improvement.

### Image Versioning and Rollback

Published Docker images are tagged with their corresponding Git commit SHA.

This provides traceability between source code and published container images and allows previous image versions to be restored without rebuilding the application.

## Azure Cloud Deployment

The Industrial Monitoring API is deployed to Microsoft Azure using Azure Container Apps.

The application is automatically deployed through the
GitHub Actions CI/CD pipeline after successful testing,
building, and container image publishing to the GitHub
Container Registry (GHCR).

Azure authentication is performed using OpenID Connect
(OIDC), without requiring long-lived Azure client secrets.

The cloud infrastructure was initially provisioned manually,
while application deployments are now automated.

### Cloud Architecture

- Cloud provider: Microsoft Azure
- Region: Germany West Central
- Resource group: `rg-industrial-api`
- Container Apps Environment: `cae-industrial-api`
- Container App: `ca-industrial-api`
- Workload profile: Consumption
- Container registry: GitHub Container Registry (GHCR)

### Container Configuration

- CPU: 0.25 vCPU per replica
- Memory: 0.5 GiB per replica
- Target port: 8000
- Ingress: External HTTPS access
- Environment variable: `APP_ENV=development`
- Image versioning: Git commit SHA

The same tested Docker image can be deployed to different environments without rebuilding the application.

### Autoscaling

The application uses HTTP-based autoscaling:

- Minimum replicas: 0
- Maximum replicas: 3
- Cooldown period: 300 seconds
- Polling interval: 30 seconds

Scale-to-zero reduces resource consumption during periods of inactivity.

### Revision Management

The application uses Single Revision Mode.

Revision-scoped configuration changes create new revisions, allowing previous revisions to be restored if necessary.

### Cost Management

The cloud infrastructure is designed to minimize resource consumption through:

- Consumption-based hosting
- Scale-to-zero
- Limited maximum replica count
- Monthly subscription budget
- Budget alerts at 50%, 80%, and 100%

Budget alerts and scaling limits do not provide a guaranteed spending cap.

### Deployment Validation

The initial manual cloud deployment was successfully
validated through:

- Public HTTPS accessibility
- Swagger UI accessibility
- Successful API responses
- Industrial data summary validation
- Environment configuration verification

The first automated Azure deployment was successfully
completed on December 15, 2026.

Validation results:

- GitHub Actions workflow run: #36
- Successful test, build, publish, and deploy jobs
- Successful OIDC authentication to Azure
- Successful Azure resource access verification
- Successful container image update
- Successful cloud smoke test
- Active revision at the time of validation: `ca-industrial-api--0000002`
- Deployed Git commit SHA (short): `9611613`
- 100% of application traffic assigned to the new revision
- Successful manual verification of the `/summary` endpoint
  after the new revision became active

The application also demonstrated scale-to-zero behavior
during periods of inactivity.

### Current Limitations and Next Steps

Although automated cloud deployment has been successfully
implemented, the following improvements are planned:

#### Infrastructure and Security

- Infrastructure as Code using Terraform
- More restrictive custom Azure RBAC permissions
- Infrastructure configuration and drift management

#### Deployment Reliability

- Automated verification of revision readiness
- Verification that the deployed application matches the expected image version
- Automated rollback in case of deployment failure
- Deployment concurrency control
- Immutable container image references using image digests

#### Monitoring and Observability

- Persistent application and infrastructure logging
- Custom health probes
- Application performance monitoring
- Automated monitoring alerts

#### Application and Cost Management

- The API currently uses synthetic industrial data and does not implement authentication.
- Actual cloud costs have not yet been verified due to unavailable billing data.

## Development Roadmap

### Completed

- [x] Linux and shell scripting
- [x] Git and GitHub workflows
- [x] Industrial data processing with Python
- [x] REST API development with FastAPI
- [x] Automated software testing
- [x] Docker and Docker Compose
- [x] Continuous Integration with GitHub Actions
- [x] Continuous Delivery and container image publishing to GHCR
- [x] Manual Microsoft Azure cloud deployment
- [x] Azure Container Apps configuration
- [x] Cloud autoscaling and revision management
- [x] Cloud budget and cost alert configuration
- [x] Microsoft Entra ID application registration
- [x] OIDC-based cloud authentication
- [x] Resource-scoped Azure RBAC authorization
- [x] Automated Azure deployment with GitHub Actions
- [x] Automated cloud smoke testing

### Planned

- [ ] Infrastructure as Code with Terraform
- [ ] Infrastructure configuration and drift management
- [ ] Advanced cloud security and identity management
- [ ] Deployment reliability improvements
- [ ] Application monitoring and observability
- [ ] Machine learning for industrial data
- [ ] MLOps integration

## Disclaimer

This project uses synthetic production data generated for educational and demonstration purposes.

No confidential company data, proprietary production parameters or sensitive operational information is included.

The project demonstrates industrial data analysis and monitoring concepts without exposing real production processes or business-critical information.
