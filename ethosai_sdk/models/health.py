# SPDX-License-Identifier: MPL-2.0

"""Public API models — auto-extracted by extract_sdk.py."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = "ok"
    version: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)



