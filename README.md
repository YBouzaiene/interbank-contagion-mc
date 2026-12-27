# Interbank contagion Monte Carlo

A Monte Carlo study of how losses and defaults spread through a network of banks that lend to each other.

[![CI](https://github.com/YBouzaiene/interbank-contagion-mc/actions/workflows/ci.yml/badge.svg)](https://github.com/YBouzaiene/interbank-contagion-mc/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)

**[Project plan (PDF)](docs/plan/project-plan.pdf)** · **[Model](docs/MODEL.md)** · **[Roadmap](docs/ROADMAP.md)** · **[Decisions](docs/DECISIONS.md)**

> **Work in progress.** The repository holds the plan and a working project template. The model is not implemented yet and there are no results.

## What and why

Banks owe each other money. When a common shock lowers the value of their assets, one bank's failure to pay can push its creditors into default too. Looking at each bank alone misses this.

This project simulates correlated shocks to bank assets, computes who can still pay whom with the Eisenberg-Noe clearing algorithm, and uses Monte Carlo to estimate system losses, the number of defaults and how much each bank contributes. A second aim is numerical: tail risk is expensive to simulate, so variance reduction methods are compared.

## Architecture

The planned pipeline:

```mermaid
flowchart LR
    D[EBA snapshot or<br>synthetic network] --> N[Balance sheets and<br>liability matrix]
    N --> C
    S[Correlated shocks<br>factor copula] --> C[Eisenberg-Noe<br>clearing]
    C --> M[Monte Carlo<br>plus variance reduction]
    M --> R[VaR, ES, contagion share,<br>contribution per bank]
```

Python does everything; the clearing loop may later move to C++ through pybind11.

## Research questions

1. How much of the expected loss and of the Expected Shortfall comes from contagion, and how much directly from the shock?
2. How does that share change with asset correlation and with tail dependence (Gaussian against Student-t)?
3. Which banks contribute most to tail losses, and is it their size or their position in the network?
4. How much do antithetic variates, importance sampling and Sobol points reduce the variance of tail measures?
5. How much do the answers depend on the reconstructed network (maximum entropy against sparse synthetic networks)?

## Roadmap

| Milestone | Content | Status |
|---|---|---|
| M0 | Repository template and plan | done |
| M1 | Network and clearing in NumPy | planned |
| M2 | Crude Monte Carlo, Vasicek validation | planned |
| M3 | Risk measures, contagion decomposition | planned |
| M4 | Variance reduction with measured factors | planned |
| M5 | C++ clearing kernel, speed benchmark | planned |
| M6 | Calibration on EBA data, network reconstruction | planned |
| M7 | Report, figures, slides | planned |

[ROADMAP.md](docs/ROADMAP.md) gives a definition of done and the tests for each.

## Install and test

Needs [uv](https://docs.astral.sh/uv/) and a C++17 compiler. uv fetches Python and CMake if they are missing.

```sh
git clone https://github.com/YBouzaiene/interbank-contagion-mc
cd interbank-contagion-mc
uv sync          # creates the environment and builds the C++ extension
uv run pytest
```

| Command | Does |
|---|---|
| `make setup` | `uv sync` and install the git hooks |
| `make build` | rebuild the C++ extension |
| `make test` | tests with coverage |
| `make lint`, `make typecheck` | ruff, mypy |
| `make bench`, `make report` | placeholders until M5 and M7 |

## Repository layout

```text
src/contagion/     the package; modules are empty until their milestone
cpp/               C++ extension (contagion._core)
tests/             smoke tests
benchmarks/        speed comparisons (M5)
notebooks/         exploration
data/              data sources; raw and processed files are not committed
scripts/           fetch_data.py, so far only lists what it will download
docs/              plan, model, roadmap, decisions, slides
results/           generated output, not committed
```

## Planned limitations

- One period: all debts are cleared at once, with no timing or liquidity effects.
- One class of creditors and no bankruptcy costs in the main model.
- The interbank network is reconstructed from totals, not observed.
- Only direct lending links; no fire sales or common asset holdings.
- A teaching and research model, not a supervisory stress test.

## Background

This project builds on my mathematical training in the preparatory classes for engineering schools (Classes Préparatoires, Maths & Physics), where I studied probability theory in depth, including Markov chains and Monte Carlo methods, with a focus on the mathematics that makes them work: convergence, the law of large numbers, the central limit theorem and error estimation.

A personal project on computational finance, Monte Carlo methods and financial networks. The clearing model is that of Eisenberg and Noe (2001); all references are in [MODEL.md](docs/MODEL.md#references).

## License

[MIT](LICENSE).
