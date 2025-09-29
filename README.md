# REMS API Server

**REMS (Resource and Environment Monitoring System) API Server** is a comprehensive monitoring and observability service built with FastAPI. It provides centralized access to operational metrics, application performance data, and service catalog information by aggregating data from Prometheus and PostgreSQL.

## Introduction

This API serves as a **centralized monitoring dashboard backend** that enables:

- **Real-time System Monitoring**: Track infrastructure health (nodes, VMs, alerts)
- **Application Performance Monitoring**: Monitor microservices using RED metrics (Rate, Errors, Duration)
- **Service Catalog Management**: Organize and track application groups and services
- **Alert Management**: Query and analyze Prometheus alerts for incident response
- **SLO Tracking**: Monitor service level objectives and compliance

## Key Features

### Infrastructure Monitoring
- **Alerts**: Query recent and historical alerts from Prometheus with filtering
- **Node Summary**: Memory, CPU, disk utilization, and uptime over the last 5 minutes
- **VM Summary**: CPU, memory, I/O, IRQ pressure and uptime by Prometheus job

### Application Monitoring (RED Metrics)
- **Rate**: Request rate per service
- **Errors**: Success/error rates with HTTP/gRPC status code analysis
- **Duration**: P90, P95, P99 latency percentiles
- **Performance**: CPU usage, throttling, top/slow routes analysis

### Service Management
- **Application Groups**: Organizational units with SLO definitions
- **Services**: Individual microservices with ownership and metadata
- **SLO Tracking**: Latency and success rate target monitoring

## Tech Stack
- **Backend**: FastAPI with Uvicorn
- **Database**: SQLAlchemy (sync) with PostgreSQL
- **Metrics**: Prometheus HTTP API integration
- **Deployment**: Docker + Kubernetes (with Helm charts)
- **CI/CD**: Jenkins pipelines

## Repository Structure
```
rems-api-server/
├── app/
│   ├── main.py              # FastAPI app factory, CORS, router registration
│   ├── config.py            # Configuration (PROM_URL, timezone, headers)
│   ├── db.py                # SQLAlchemy engine/session configuration
│   ├── models.py            # SQLAlchemy models (ApplicationGroup, Service)
│   ├── schemas.py           # Pydantic schemas for API responses
│   ├── init_db.py           # Database initialization script
│   ├── addApplicationGroup.py # Demo data seeding for application groups
│   ├── addServices.py       # Demo data seeding for services
│   ├── utils/               # Utility modules
│   │   ├── http_client.py   # Prometheus HTTP client
│   │   ├── query_builder.py # Query construction utilities
│   │   └── time_utils.py    # Time conversion utilities
│   ├── queries/             # PromQL query templates
│   │   ├── node_queries.py  # Node monitoring queries
│   │   ├── vm_queries.py    # VM monitoring queries
│   │   └── red_queries.py   # RED metrics queries
│   └── routers/             # API route modules
│       ├── alerts.py        # Alert management endpoints
│       ├── nodes.py         # Node summary endpoints
│       ├── vm.py            # VM summary endpoints
│       ├── red.py           # RED metrics endpoints
│       ├── getApplicationGroup.py # Application group endpoints
│       └── getService.py    # Service detail endpoints
├── helm/                    # Kubernetes Helm charts
├── run.py                   # Development server entrypoint
├── Dockerfile              # Container build configuration
├── requirements.txt        # Python dependencies
└── env.example            # Environment variables template
```

## Prerequisites
- **Python 3.11+**
- **PostgreSQL database** (for service catalog data)
- **Access to Prometheus HTTP API** (`/api/v1/query_range`)
- **Docker** (optional, for containerized deployment)

## Configuration

### Environment Variables
The application supports configuration via environment variables. Copy `env.example` to `.env` and customize:

```bash
cp env.example .env
```

**Required Environment Variables:**
| Variable | Default | Description |
|----------|---------|-------------|
| `PROM_URL` | `https://vm.k8s.opstree.dev/select/0/prometheus/api/v1/query_range` | Prometheus query_range endpoint |
| `BUSINESS_TZ` | `Asia/Kolkata` | Timezone for time conversions |
| `DB_USER` | `rems` | Database username |
| `DB_PASS` | (empty) | Database password |
| `DB_HOST` | `localhost` | Database host |
| `DB_PORT` | `5432` | Database port |
| `DB_NAME` | `rems-db` | Database name |

### Alternative: Direct Code Configuration
If you prefer not to use environment variables, you can edit the files directly:
- `app/config.py`: Update `PROM_URL` and `BUSINESS_TZ`
- `app/db.py`: Update database connection values

**Important:** Create the PostgreSQL database beforehand, then create tables.

## Quick Setup Guide

### Step 1: Clone and Prepare
```bash
# Clone the repository
git clone <repository-url>
cd rems-api-server

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows PowerShell
.\.venv\Scripts\Activate
# macOS/Linux
source .venv/bin/activate
```

### Step 2: Install Dependencies
```bash
# Upgrade pip and install requirements
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 3: Configure Environment
```bash
# Copy environment template
cp env.example .env

# Edit .env with your configuration
# Update PROM_URL, database credentials, etc.
```

### Step 4: Setup Database
```bash
# Create PostgreSQL database first
# Then initialize tables
python -m app.db
# or
python app\init_db.py

# Optional: Seed demo data
python app\addApplicationGroup.py
python app\addServices.py
```

### Step 5: Run Development Server
```bash
python run.py
# Server will be available at http://127.0.0.1:8000
# API documentation at http://127.0.0.1:8000/docs
```

## Docker Setup (Alternative)

### Build and Run with Docker
```bash
# Build the Docker image
docker build -t rems-api-server .

# Run with environment variables
docker run -p 8000:80 --name rems-api \
  -e DB_HOST=your_db_host \
  -e DB_PASS=your_password \
  -e PROM_URL=your_prometheus_url \
  rems-api-server

# Or run with .env file
docker run -p 8000:80 --name rems-api --env-file .env rems-api-server
```

## API Reference
Base URL: `http://localhost:8000`  
Interactive API Documentation: `http://localhost:8000/docs`

### Alerts Management
**Purpose**: Query and analyze Prometheus alerts for incident response

#### Recent Alerts
```http
GET /api/v1/alerts
```
- **Query params**: Any label filters (e.g., `severity=critical`), optional `step` (default `5s`)
- **Window**: Last 5 minutes
- **Example**:
  ```bash
  curl "http://localhost:8000/api/v1/alerts?severity=critical&step=5s"
  ```

#### Historical Alerts
```http
GET /api/v1/alerts/range
```
- **Query params**:
  - `start`: `YYYY-MM-DD HH:MM:SS`
  - `end`: `YYYY-MM-DD HH:MM:SS`
  - `step`: Resolution (default `5s`)
  - Plus any label filters
- **Example**:
  ```bash
  curl "http://localhost:8000/api/v1/alerts/range?start=2025-01-01 00:00:00&end=2025-01-01 00:05:00&step=10s&severity=warning"
  ```

### Infrastructure Monitoring

#### Node Summary
```http
GET /api/v1/node-summary
```
- **Purpose**: Monitor physical/virtual node health
- **Metrics**: Memory, CPU, disk utilization, uptime
- **Window**: Last 5 minutes
- **Params**: `step` optional (default `30s`)
- **Example**:
  ```bash
  curl "http://localhost:8000/api/v1/node-summary?step=30s"
  ```

#### VM Summary
```http
GET /api/v1/vm-summary
```
- **Purpose**: Monitor virtual machine performance and resource pressure
- **Metrics**: CPU, memory, I/O, IRQ pressure, uptime
- **Params**: `job` required (Prometheus job label), `step` optional (default `30s`)
- **Example**:
  ```bash
  curl "http://localhost:8000/api/v1/vm-summary?job=node-exporter&step=30s"
  ```

### Application Performance Monitoring (RED Metrics)
**Purpose**: Monitor microservices using industry-standard RED metrics (Rate, Errors, Duration)

```http
GET /api/v1/red-metrics
```
- **Required params**:
  - `application_group`: Application group name
  - `service_name`: Service name
  - `metrics`: One or more of:
    - `cpu_max`, `cpu_avg`, `cpu_throttling` - CPU metrics
    - `req_rate` - Request rate
    - `p99`, `p95`, `p90` - Latency percentiles
    - `success_rate`, `error_rate` - Success/error rates
    - `top_routes`, `slow_route` - Route analysis

- **Example**:
  ```bash
  curl "http://localhost:8000/api/v1/red-metrics?application_group=astronomyecom&service_name=backend-api&metrics=p99&metrics=success_rate&metrics=req_rate"
  ```

### Service Catalog Management

#### Get All Application Groups
```http
GET /api/v1/getApplicationGroup
```
- **Returns**: All application groups with SLO definitions
- **Example**:
  ```bash
  curl "http://localhost:8000/api/v1/getApplicationGroup"
  ```

#### Get Services by Application Group
```http
GET /api/v1/{application_group}
```
- **Returns**: All services under the specified application group
- **Example**:
  ```bash
  curl "http://localhost:8000/api/v1/astronomyecom"
  ```

#### Get Service Details
```http
GET /api/v1/{application_group}/{service_name}
```
- **Returns**: Detailed information for a specific service
- **Example**:
  ```bash
  curl "http://localhost:8000/api/v1/astronomyecom/backend-api"
  ```

## Troubleshooting

### Common Issues

#### Database Connection Errors
- **Problem**: Cannot connect to PostgreSQL
- **Solution**: Verify credentials and host in environment variables or `app/db.py`
- **Check**: Ensure PostgreSQL is running and database exists

#### Empty Prometheus Results
- **Problem**: No data returned from Prometheus queries
- **Solution**: Ensure `PROM_URL` is correct and PromQL metrics exist
- **Check**: Verify Prometheus is accessible and has the required metrics

#### Port Conflicts
- **Problem**: Port 8000 already in use
- **Solution**: Change `port` in `run.py` for dev or container port mapping
- **Alternative**: Use different port in Docker run command

#### Environment Variables Not Loading
- **Problem**: Configuration not being read
- **Solution**: Ensure `.env` file is in the project root and properly formatted
- **Check**: Verify no spaces around `=` in `.env` file

### RED Metrics Requirements
- **Dependencies**: RED metrics rely on `traces_span_metrics_*` and Kubernetes label joins
- **Prerequisites**: Ensure your Prometheus environment exposes these time series
- **Verification**: Check if traces are being collected and labeled correctly

## Important Notes
- **CORS**: Open to all origins for development
- **Time Windows**: Most Prometheus calls query the last 5 minutes with configurable `step`
- **Data Model**: `ApplicationGroup.emmail` field name is intentionally spelled as in the data model
- **API Documentation**: Available at `http://localhost:8000/docs` when running

## Production Deployment

### Kubernetes with Helm
```bash
# Install using Helm chart
helm install rems-api ./helm

# Or with custom values
helm install rems-api ./helm -f custom-values.yaml
```

### Environment Variables for Production
| Variable | Description | Required |
|----------|-------------|----------|
| `PROM_URL` | Prometheus query_range endpoint | Yes |
| `BUSINESS_TZ` | Timezone for time conversions | Yes |
| `DB_USER` | Database username | Yes |
| `DB_PASS` | Database password | Yes |
| `DB_HOST` | Database host | Yes |
| `DB_PORT` | Database port | Yes |
| `DB_NAME` | Database name | Yes |



## Conclusion

REMS API Server provides a unified, production-ready backend for infrastructure and application observability using FastAPI, Prometheus, and PostgreSQL. With clear APIs, simple setup, and Docker/Helm deployment options, you can quickly stand up a monitoring backend that scales with your needs. Contributions and feedback are welcome—use the API docs at `http://localhost:8000/docs` to explore endpoints and start integrating today.

## References

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Prometheus HTTP API](https://prometheus.io/docs/prometheus/latest/querying/api/)
- [SQLAlchemy Docs](https://docs.sqlalchemy.org)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Kubernetes Helm Docs](https://helm.sh/docs/)
- [OpenAPI UI (local)](http://localhost:8000/docs)
