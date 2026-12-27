# Roadmap

Planned for one person from 1 to 30 January 2027, with a checkpoint every
Sunday. Each milestone is done only when its tests pass in CI. The
[project plan (PDF)](plan/project-plan.pdf) adds the schedule chart and the risks.

| Milestone | Dates | Status |
|---|---|---|
| M0 Repository template and plan | 27 December 2026 | done |
| M1 Network and clearing in NumPy | 1-5 January 2027 | planned |
| M2 Crude Monte Carlo and Vasicek validation | 6-9 January 2027 | planned |
| M3 Risk measures and contagion decomposition | 10-13 January 2027 | planned |
| M4 Variance reduction | 14-18 January 2027 | planned |
| M5 C++ clearing kernel and benchmark | 19-22 January 2027 | planned |
| M6 Calibration on the EBA 2025 snapshot | 23-26 January 2027 | planned |
| M7 Report, figures, slides | 27-30 January 2027 | planned |

## M0 Template

**Done when:** the package installs with `uv sync` including the C++ extension;
lint, type check and tests pass in CI; model and roadmap are written.
**Tests:** every module imports; the extension reports the package version.

## M1 Network and clearing

`network.py`, `clearing.py`.
**Done when:** a network can be built from balance sheets, is validated, and is
cleared by the fictitious default algorithm.
**Tests:** hand-solved networks (two banks, chain, ring, no interbank debt);
agreement with plain fixed-point iteration; hypothesis properties: limited
liability ($0 \le p \le \bar p$), $p$ solves the fixed point, payments do not fall
when any external asset rises, at most $n$ rounds.

## M2 Crude Monte Carlo

`shocks.py` (one factor), `montecarlo.py`, a synthetic network generator (dense
and sparse).
**Done when:** a seeded simulation returns losses and default counts with
standard errors.
**Tests:** same seed, same result; sample correlation matches $\rho$; with
$L = 0$ the default fraction matches the Vasicek distribution within stated
error bounds.

## M3 Risk measures

`risk_measures.py`.
**Done when:** VaR, ES, the direct and contagion split and contributions per
bank are reported with standard errors.
**Tests:** known quantiles and ES for normal samples; contributions add up to
the total; contagion loss is non-negative and zero without interbank debt.

## M4 Variance reduction

`variance_reduction.py`.
**Done when:** antithetic variates, importance sampling and scrambled Sobol are
available and a table of measured variance reduction factors is generated.
**Tests:** each estimator agrees with crude Monte Carlo within its error;
importance weights average to one; factors are computed at equal cost.

## M5 C++ kernel

`cpp/`, pybind11.
**Done when:** the clearing loop runs in C++ and can be selected instead of NumPy.
**Tests:** identical default sets and payments (within floating point tolerance)
on random networks; a benchmark in `benchmarks/` records the speed of both.
The C++ version is kept only if the benchmark shows that it is faster.

## M6 Calibration

`calibration.py`, `scripts/fetch_data.py`, multi-factor and Student-t shocks.
**Done when:** balance sheets are built from the EBA files and the interbank
matrix is reconstructed with RAS, with one "rest of the world" node.
**Tests:** row and column totals are matched, diagonal is zero; the item codes
used are checked against one published bank report.
**Risk:** mapping the EBA items may take longer than planned. The fallback is
synthetic networks, so that M7 does not depend on it.

## M7 Report

`plotting.py`, `docs/slides/`.
**Done when:** `make report` regenerates every figure and table from fixed
seeds, and report and slides answer the research questions, including negative
answers.
**Tests:** the report pipeline runs on a small configuration in CI.

## Optional

After 30 January 2027, only if time allows: parallel runs (MPI or OpenMP); bankruptcy costs after Rogers and
Veraart (2013).
