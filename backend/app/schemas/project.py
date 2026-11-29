"""Pydantic schemas for project CRUD and canonical architecture document baseline."""

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field, field_validator


def _normalize_project_name(value: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError("Project name cannot be blank.")
    return cleaned


class ArchitectureDocument(BaseModel):
    """Canonical schema-versioned architecture document baseline."""

    schema_version: Literal[1] = 1
    nodes: list[dict[str, Any]] = Field(default_factory=list)
    edges: list[dict[str, Any]] = Field(default_factory=list)
    canvas_settings: dict[str, Any] = Field(default_factory=dict)


class ProjectCreateRequest(BaseModel):
    """Payload to create a new architecture project."""

    name: str = Field(min_length=1, max_length=120)
    description: str = Field(default="", max_length=500)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        return _normalize_project_name(value)

    @field_validator("description")
    @classmethod
    def normalize_description(cls, value: str) -> str:
        return value.strip()


class ProjectUpdateRequest(BaseModel):
    """Payload to update project metadata or its canonical architecture document."""

    name: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=500)
    architecture_json: ArchitectureDocument | None = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str | None) -> str | None:
        if value is None:
            return None
        return _normalize_project_name(value)

    @field_validator("description")
    @classmethod
    def normalize_description(cls, value: str | None) -> str | None:
        if value is None:
            return None
        return value.strip()


class ProjectSummaryResponse(BaseModel):
    """Compact project metadata for dashboard listing."""

    id: str
    name: str
    description: str
    node_count: int
    edge_count: int
    created_at: datetime
    updated_at: datetime


class ProjectDetailResponse(BaseModel):
    """Full project record including canonical architecture document."""

    id: str
    name: str
    description: str
    architecture_json: ArchitectureDocument
    created_at: datetime
    updated_at: datetime


class ProjectListResponse(BaseModel):
    """Response envelope for `GET /api/projects`."""

    projects: list[ProjectSummaryResponse]
