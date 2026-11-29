"""Static catalog of architecture component templates.

This registry is intentionally hardcoded for Module 5 (MVP).
Module 8+ will introduce a database-backed registry with custom templates.
"""

from __future__ import annotations

from app.schemas.catalog import CatalogTemplateResponse

# ---------------------------------------------------------------------------
# Template registry — ordered by category then name
# ---------------------------------------------------------------------------
_TEMPLATES: list[dict] = [
    # ── Compute ──────────────────────────────────────────────────────────────
    {
        "id": "backend-service",
        "type": "service",
        "category": "Compute",
        "name": "Backend Service",
        "technology": "FastAPI",
        "description": "A backend REST or gRPC service handling business logic.",
        "icon": "⚙️",
    },
    {
        "id": "frontend-app",
        "type": "application",
        "category": "Compute",
        "name": "Frontend App",
        "technology": "React",
        "description": "A client-side web application served to end users.",
        "icon": "🖥️",
    },
    {
        "id": "worker",
        "type": "worker",
        "category": "Compute",
        "name": "Background Worker",
        "technology": "Celery",
        "description": "An async worker that processes jobs from a queue.",
        "icon": "🔧",
    },
    {
        "id": "serverless-function",
        "type": "function",
        "category": "Compute",
        "name": "Serverless Function",
        "technology": "AWS Lambda",
        "description": "An event-driven function that scales to zero.",
        "icon": "⚡",
    },
    # ── Data ─────────────────────────────────────────────────────────────────
    {
        "id": "relational-database",
        "type": "database",
        "category": "Data",
        "name": "Relational Database",
        "technology": "PostgreSQL",
        "description": "A SQL database for structured, relational data.",
        "icon": "🗄️",
    },
    {
        "id": "nosql-database",
        "type": "database",
        "category": "Data",
        "name": "NoSQL Database",
        "technology": "MongoDB",
        "description": "A document or key-value store for flexible schemas.",
        "icon": "📦",
    },
    {
        "id": "cache",
        "type": "cache",
        "category": "Data",
        "name": "Cache",
        "technology": "Redis",
        "description": "In-memory cache for session storage and hot data.",
        "icon": "⚡",
    },
    {
        "id": "object-storage",
        "type": "storage",
        "category": "Data",
        "name": "Object Storage",
        "technology": "AWS S3",
        "description": "Durable blob/object storage for files and assets.",
        "icon": "🗂️",
    },
    # ── Messaging ────────────────────────────────────────────────────────────
    {
        "id": "message-queue",
        "type": "queue",
        "category": "Messaging",
        "name": "Message Queue",
        "technology": "RabbitMQ",
        "description": "A durable queue for async task dispatching.",
        "icon": "📬",
    },
    {
        "id": "event-streaming",
        "type": "streaming",
        "category": "Messaging",
        "name": "Event Streaming",
        "technology": "Apache Kafka",
        "description": "High-throughput event streaming and log aggregation.",
        "icon": "🌊",
    },
    # ── Networking ───────────────────────────────────────────────────────────
    {
        "id": "api-gateway",
        "type": "gateway",
        "category": "Networking",
        "name": "API Gateway",
        "technology": "AWS API Gateway",
        "description": "Entry point that routes, rate-limits, and authenticates API calls.",
        "icon": "🚪",
    },
    {
        "id": "load-balancer",
        "type": "load-balancer",
        "category": "Networking",
        "name": "Load Balancer",
        "technology": "NGINX",
        "description": "Distributes traffic across service replicas.",
        "icon": "⚖️",
    },
    {
        "id": "cdn",
        "type": "cdn",
        "category": "Networking",
        "name": "CDN",
        "technology": "CloudFront",
        "description": "Content delivery network for static assets and edge caching.",
        "icon": "🌍",
    },
    # ── Security ─────────────────────────────────────────────────────────────
    {
        "id": "auth-service",
        "type": "auth",
        "category": "Security",
        "name": "Auth Service",
        "technology": "OAuth 2.0 / OIDC",
        "description": "Handles authentication and token issuance.",
        "icon": "🔐",
    },
    {
        "id": "secrets-manager",
        "type": "secrets",
        "category": "Security",
        "name": "Secrets Manager",
        "technology": "AWS Secrets Manager",
        "description": "Secure storage and rotation of credentials.",
        "icon": "🔑",
    },
    # ── Observability ────────────────────────────────────────────────────────
    {
        "id": "monitoring",
        "type": "monitoring",
        "category": "Observability",
        "name": "Monitoring",
        "technology": "Prometheus / Grafana",
        "description": "Metrics collection, alerting, and dashboards.",
        "icon": "📊",
    },
    {
        "id": "log-aggregator",
        "type": "logging",
        "category": "Observability",
        "name": "Log Aggregator",
        "technology": "ELK Stack",
        "description": "Centralised log ingestion, search, and analysis.",
        "icon": "📋",
    },
    {
        "id": "tracing",
        "type": "tracing",
        "category": "Observability",
        "name": "Distributed Tracing",
        "technology": "Jaeger / OpenTelemetry",
        "description": "End-to-end request tracing across services.",
        "icon": "🔍",
    },
    # ── External ─────────────────────────────────────────────────────────────
    {
        "id": "external-api",
        "type": "external",
        "category": "External",
        "name": "External API",
        "technology": "REST / GraphQL",
        "description": "A third-party API or partner service dependency.",
        "icon": "🌐",
    },
    {
        "id": "user",
        "type": "actor",
        "category": "External",
        "name": "User / Actor",
        "technology": "—",
        "description": "A human user or external actor interacting with the system.",
        "icon": "👤",
    },
]

# Pre-build validated model instances once at import time.
CATALOG: list[CatalogTemplateResponse] = [
    CatalogTemplateResponse(**t) for t in _TEMPLATES
]
