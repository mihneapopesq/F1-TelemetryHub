# F1-TelemetryHub

Distributed backend for managing Formula 1 race sessions and telemetry data, orchestrated with Docker Swarm.

## Stack
- **API Core:** FastAPI + SQLAlchemy (`pool_pre_ping=True`)
- **Database:** PostgreSQL 16
- **IAM / SSO:** Keycloak 24 (JWT + RBAC)

## Getting Started
```bash
docker build -t f1-api-core:latest ./api_core
docker stack deploy -c docker-compose.yml f1-stack
# If api-core stays at 0/2 while Postgres initializes:
docker service update --force f1-stack_api-core