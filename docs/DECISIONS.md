# Decisions

Short records of choices and their reasons. New ones are added at the end.

## 1. Python first, C++ only for the hot loop

NumPy is fast to write and test. Only the clearing loop, which runs once per
scenario, is a candidate for C++ (M5), and only if a benchmark justifies it. The
extension is built from the start so that packaging problems show early.

## 2. uv, scikit-build-core and pybind11

One lock file for the environment; a standard way to build a C++ extension with
CMake from `pyproject.toml`.

## 3. External debts rank equally with interbank debts

This is the Eisenberg-Noe setting with one priority class. It makes the clearing
vector unique when every bank has external debt. Seniority is not modelled.

## 4. System loss means the loss of external creditors

Adding up all shortfalls counts an unpaid interbank debt and the losses it
causes twice. The total shortfall is still reported.

## 5. Lognormal external assets on top of a copula

Assets stay positive, their mean is unchanged by the shock, and default without
contagion is a threshold on one normal variable, which gives an exact check
against Vasicek. Student-t dependence keeps the same marginals.

## 6. No default costs in the main model

Without bankruptcy costs contagion is known to be limited (Glasserman and Young,
2015). Measuring how limited is a research question, so the base model stays
Eisenberg-Noe and costs are an optional extension.

## 7. A fixed data snapshot

The EBA has discontinued the transparency exercise. The 2025 edition is used as
it is, data files are not committed, and synthetic networks cover everything
that must run without them.
