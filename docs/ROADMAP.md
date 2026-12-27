# Roadmap

Planned for one person in four to six weeks. Each milestone is done only when
its tests pass in CI.

| Milestone | Week | Status |
|---|---|---|
| M0 Repository template and plan | 0 | done |
| M1 Network and clearing in NumPy | 1 | planned |
| M2 Crude Monte Carlo and Vasicek validation | 2 | planned |
| M3 Risk measures and contagion decomposition | 2-3 | planned |
| M4 Variance reduction | 3 | planned |
| M5 C++ clearing kernel | 4 | planned |
| M6 Calibration on the EBA snapshot | 5 | planned |
| M7 Report, figures, slides | 6 | planned |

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

`shocks.py` (one factor), `montecarlo.py`.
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
matrix is reconstructed with RAS.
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

Only after M7: parallel runs (MPI or OpenMP); bankruptcy costs after Rogers and
Veraart (2013).
