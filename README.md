# Searching for a mark that keeps moving

A unique marked address is redrawn uniformly with probability p between consecutive queries. At an unpredictable tick the searcher must identify the **current** mark. Stale targets may have accumulated large amplitudes.

**Telling a quantum searcher when the mark changed brings no leading-order gain** when the mean time between redraws grows but stays well below √N. With N possible addresses, optimal long-run success is asymptotic to **8/(Np²)**. A classical searcher has success of order 1/(Np).

The quantum searcher runs ordinary Grover iterations, periodically returning to the uniform state. Restarts come much farther apart than redraws. They keep the background amplitude nearly constant, so a fresh mark immediately starts gaining amplitude at nearly the static search rate.

This is a single surprise readout. Measuring and reporting the mark after every query would disturb the search.

## Explore the result

[Model, proof and references](science/result.md) · [Learning route](learning/README.md) · [Verification script](verification/check.py)

Run `python3 verification/check.py` with Python 3.10 or later. The scaled amplitude after the sample history is about 30.988.

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## A filter beats independent Grover restarts

When the mark moves but typically survives many bank trials, a weak test of the uniform direction gives coefficient at least 1.47530, above the fixed-restart value 1.44922. The optimal coefficient is open.

[Derivation](science/filtered-search.md) · [Coarse-Dephasing-Quantum-Search](https://github.com/GoGoKo699/Coarse-Dephasing-Quantum-Search)

## Search under arbitrary redraw clocks

One blind restart schedule is within a constant factor of the optimal schedule-informed search for every stationary exogenous redraw clock. Power-law holding times produce distinct classical and quantum transitions.

[Proof and scope](science/renewal-clocks.md) · [Reproduce the calculation](verification/README.md#renewal-clocks)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
