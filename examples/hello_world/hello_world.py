# SPDX-License-Identifier: MPL-2.0

"""Hello World — minimal EthosAI World Pack example.

Demonstrates:
- Lifecycle hooks (on_init → on_start → on_tick → on_stop)
- Adding a scene object (cube)
- Tick-based rotation
- Metadata structure
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any


def on_init(context: dict[str, Any]) -> dict[str, Any]:
    """Called once when the world is loaded.

    Args:
        context: Runtime context with ``engine``, ``pack_path``, etc.

    Returns:
        Updated context.
    """
    print("[HelloWorld] on_init — loading scene ...")
    scene_path = Path(context.get("pack_path", ".")) / "static" / "scene.json"
    if scene_path.exists():
        context["scene"] = json.loads(scene_path.read_text(encoding="utf-8"))
    else:
        context["scene"] = _default_scene()
    context["tick_count"] = 0
    return context


def on_start(context: dict[str, Any]) -> None:
    """Called when the world starts running."""
    print("[HelloWorld] on_start — world is live!")


def on_tick(context: dict[str, Any], dt: float = 1 / 60) -> None:
    """Called every frame / simulation step.

    Args:
        context: Runtime context.
        dt: Delta time in seconds.
    """
    context["tick_count"] = context.get("tick_count", 0) + 1

    # Rotate the cube
    scene = context.get("scene", {})
    root = scene.get("root", {})
    for child in root.get("children", []):
        if child.get("name") == "HelloCube":
            rot = (
                child.setdefault("components", {})
                .setdefault("transform", {})
                .setdefault("rotation", [0, 0, 0])
            )
            rot[1] = (rot[1] + 45.0 * dt) % 360.0


def on_stop(context: dict[str, Any]) -> None:
    """Called when the world is stopped."""
    ticks = context.get("tick_count", 0)
    print(f"[HelloWorld] on_stop — ran {ticks} ticks.")


def on_event(context: dict[str, Any], event: dict[str, Any]) -> None:
    """Handle an incoming event.

    Args:
        context: Runtime context.
        event: Event dict with ``type``, ``data``, etc.
    """
    print(f"[HelloWorld] event: {event.get('type', 'unknown')}")


# ── Helpers ──────────────────────────────────────────────────────────


def _default_scene() -> dict[str, Any]:
    """Minimal fallback scene with one cube."""
    return {
        "format_version": "2.0.0",
        "root": {
            "id": "root",
            "name": "World Root",
            "components": {
                "transform": {
                    "position": [0, 0, 0],
                    "rotation": [0, 0, 0],
                    "scale": [1, 1, 1],
                }
            },
            "children": [
                {
                    "id": "hello-cube-001",
                    "name": "HelloCube",
                    "components": {
                        "transform": {
                            "position": [0, 1, 0],
                            "rotation": [0, 0, 0],
                            "scale": [1, 1, 1],
                        },
                        "geometry": {"type": "box", "dimensions": [1, 1, 1]},
                        "material": {"color": [0.2, 0.6, 1.0], "metallic": 0.3},
                    },
                }
            ],
        },
    }


if __name__ == "__main__":
    demo_context: dict[str, Any] = {"pack_path": str(Path(__file__).parent)}
    demo_context = on_init(demo_context)
    on_start(demo_context)
    for _ in range(100):
        on_tick(demo_context, dt=1 / 60)
    on_stop(demo_context)
