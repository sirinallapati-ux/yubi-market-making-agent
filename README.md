# Yubi Challenge — Market-Making Agent (Problem 3)

## What this project does
This repository contains a self-contained Python market-making prototype and a
synthetic market simulator. The agent posts bid/ask quotes, adjusts its
reservation price based on inventory, widens quotes under higher toxicity,
enforces a hard inventory limit, and reports mark-to-market P&L.

**Scope:** this is a demonstrator against the included synthetic simulator.
It is not connected to a live exchange and does not claim tournament performance.

## Requirements
- Python 3.12+
- No third-party Python packages

## One-command execution
From the repository root:

```bash
python -m src.main
```

Run automated tests:

```bash
python -m unittest discover -s tests -v
```

## Docker
Build and run:

```bash
docker build -t yubi-market-maker .
docker run --rm yubi-market-maker
```

## Architecture
- `src/agent.py`: quote generation, inventory controls, fills, accounting.
- `src/market.py`: deterministic synthetic market and order flow.
- `src/main.py`: simulation loop, invariant checks, and metrics.
- `tests/test_agent.py`: quote, toxicity, accounting, inventory, and reproducibility tests.

## Key design choices
The agent uses an inventory-aware reservation price:
`reservation_price = mid_price - inventory * inventory_skew`.
When inventory is positive, quotes shift down to encourage selling and discourage
additional buying; when inventory is negative, the reverse occurs. The spread
widens with the simulator's volatility and toxicity inputs. This is a simple,
explainable baseline rather than a trained strategy.

## Reproducibility
The simulator uses a fixed random seed by default. The same seed and number of
steps produce the same result. No external runtime dependencies are required.
