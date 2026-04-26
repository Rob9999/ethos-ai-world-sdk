# Contributing to EthosAI® World SDK

Thank you for your interest in contributing!

## Requirements

1. **CLA** — All contributions require signing our
   [Contributor License Agreement](.github/CLA.md).

2. **MPL-2.0** — Code contributions are licensed under MPL-2.0.

3. **SPDX Headers** — All Python files must include:
   ```python
   # SPDX-License-Identifier: MPL-2.0
   # Copyright (c) 2024-2026 Robert Alexander Massinger
   ```

4. **Interfaces only** — This SDK contains ABCs and schemas.
   Do not include implementation logic.

## Development Setup

```bash
git clone https://github.com/Rob9999/ethos-ai-world-sdk.git
cd ethos-ai-world-sdk
python -m venv .venv
.venv/Scripts/activate  # or source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Pull Request Guidelines

1. Fork and create a feature branch
2. Write tests for new interfaces or schemas
3. Ensure `pytest` passes
4. Submit PR with clear description

## Reporting Issues

Use GitHub Issues for bug reports and feature requests.
