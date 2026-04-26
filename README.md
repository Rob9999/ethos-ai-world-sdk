# EthosAI® World SDK

> Build World Packs for the EthosAI® Platform — interfaces, schemas,
> and tools for creating immersive AI environments.

[![License: MPL 2.0](https://img.shields.io/badge/License-MPL_2.0-brightgreen.svg)](https://opensource.org/licenses/MPL-2.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

---

## Overview

The **EthosAI® World SDK** provides everything you need to create
World Packs — modular 3D environments that run on the EthosAI®
platform. World Packs can simulate physics, import CAD models,
run FEM analyses, and more.

### What's included

| Package | Description |
|---------|-------------|
| `ethosai_sdk.interfaces` | Abstract Base Classes (ABCs) for World Pack development |
| `ethosai_sdk.schemas` | JSON Schemas for manifest and metadata validation |
| `ethosai_sdk.models` | Pydantic models for API requests/responses |
| `examples/hello_world` | Minimal World Pack — rotating cube |

---

## Installation

```bash
pip install ethosai-world-sdk
```

Or install from source:

```bash
git clone https://github.com/Rob9999/ethos-ai-world-sdk.git
cd ethos-ai-world-sdk
pip install -e .
```

---

## Quick Start

### 1. Create a World Pack

```python
from ethosai_sdk.interfaces.world_base import WorldPackInfo, WorldManager

class MyWorld(WorldManager):
    def list_worlds(self):
        return [WorldPackInfo(
            pack_id="my-world",
            name="My First World",
            version="0.1.0",
        )]

    def load_world(self, pack_id: str):
        # Load your world here
        ...
```

### 2. Add a metadata.json

```json
{
    "name": "my-world",
    "version": "0.1.0",
    "description": "My first EthosAI World Pack",
    "author": "Your Name",
    "entry_point": "my_world:MyWorld",
    "min_platform_version": "1.90.0"
}
```

### 3. Run it

```bash
ethosai-world validate my-world/
ethosai-world run my-world/
```

---

## Interfaces

### WorldManager & WorldPackInfo
Create and manage world definitions.

### SimGrid3DEngine
Implement 3D grid-based simulations with `Vector3`, `Transform3D`,
`SceneObject`, and `SimState`.

### PhysicsSimulator
Add physics simulation with rigid body dynamics (`RigidBody`).

### CADImporter
Import CAD models in various formats (`CADFormat`, `CADImportResult`).

### FEMSolver
Run finite element analyses with boundary conditions and mesh types.

### Material
Define material properties for simulation objects.

---

## Examples

### Hello World

See [examples/hello_world/](examples/hello_world/) for a minimal
World Pack that creates a rotating cube with basic physics.

---

## API Documentation

- [BlockWorld API](docs/api/BlockWorld-API.md)
- [SpaceWorld API](docs/api/SpaceWorld-API.md)
- [Profession Package Developer Guide](docs/guides/developer-guide.md)

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md)
before submitting a PR. All contributions are subject to our
[Contributor License Agreement](.github/CLA.md).

---

## Related Projects

| Project | Description |
|---------|-------------|
| [ethos-ai-core](https://github.com/Rob9999/ethos-ai-core) | Core Concepts & Ethics Framework |
| [ethos-ai-eu-compliance](https://github.com/Rob9999/ethos-ai-eu-compliance) | EU Compliance Documentation |

---

## License

This project is licensed under the
[Mozilla Public License 2.0](LICENSE).

EthosAI® is a trademark of Robert Alexander Massinger.
See [Trademark Policy](TRADEMARK.md).

---

© 2024-2026 Robert Alexander Massinger
