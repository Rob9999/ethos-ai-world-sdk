# EthosAI™ World SDK

> Build World Packs for the EthosAI™ Platform — interfaces, schemas,
> and tools for creating immersive AI environments.

[![License: MPL 2.0](https://img.shields.io/badge/License-MPL_2.0-brightgreen.svg)](https://opensource.org/licenses/MPL-2.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

---

## Overview

The **EthosAI™ World SDK** provides everything you need to create
World Packs — modular 3D environments designed for the EthosAI™
platform. This public SDK intentionally contains interfaces, schemas,
models and examples only. Runtime implementations, commercial platform
services and customer delivery code are not part of this repository.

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
pip install ethosai-sdk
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

### 3. Run the included example

```bash
python examples/hello_world/hello_world.py
```

The public SDK does not currently ship a command-line runner. Host
applications should import the interfaces and validate manifests with
their own release pipeline.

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

| Area | Public surface |
|------|----------------|
| World interfaces | [ethosai_sdk/interfaces/world_base.py](ethosai_sdk/interfaces/world_base.py) |
| SimGrid interfaces | [ethosai_sdk/interfaces/simgrid_engine.py](ethosai_sdk/interfaces/simgrid_engine.py) |
| Physics interfaces | [ethosai_sdk/interfaces/physics.py](ethosai_sdk/interfaces/physics.py) |
| CAD import interfaces | [ethosai_sdk/interfaces/cad_importer.py](ethosai_sdk/interfaces/cad_importer.py) |
| FEM interfaces | [ethosai_sdk/interfaces/fem_solver.py](ethosai_sdk/interfaces/fem_solver.py) |
| Schemas | [ethosai_sdk/schemas/](ethosai_sdk/schemas/) |
| Hello World example | [examples/hello_world/](examples/hello_world/) |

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

EthosAI™ is a trademark application pending before the German Patent and Trade Mark Office.
The EthosAI™ trademark is owned by Robert Alexander Massinger.
This open-source license does not grant trademark rights.
See [Trademark Policy](TRADEMARK.md) and [Brand Status](BRAND.md).

---

© 2024-2026 Robert Alexander Massinger
