# Hello World — Example World Pack

A minimal World Pack that places a single rotating cube in the scene.

## Files

| File | Purpose |
|------|---------|
| `metadata.json` | Pack metadata (name, version, entry_point) |
| `hello_world.py` | Lifecycle hooks: on_init / on_start / on_tick / on_stop |
| `static/scene.json` | Initial 3D scene with one cube |

## Usage

```python
from pathlib import Path
from examples.hello_world.hello_world import on_init, on_start, on_tick, on_stop

ctx = {"pack_path": str(Path(__file__).parent)}
ctx = on_init(ctx)
on_start(ctx)

# Simulate 100 ticks
for _ in range(100):
    on_tick(ctx, dt=1/60)

on_stop(ctx)
```

## Lifecycle

```
on_init → on_start → on_tick (×N) → on_stop
```
