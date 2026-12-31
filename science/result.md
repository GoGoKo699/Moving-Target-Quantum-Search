# The current mark at a surprise readout

## Task and result

At tick one, choose an address uniformly from N labels. At each boundary, independently with probability p, replace it with a fresh uniform address. Redrawing the same address counts as a reset. At tick s the only access is one call

```math
|i,b\rangle\longmapsto |i,b\oplus [i=X_s]\rangle .
```

The algorithm may keep memory and apply arbitrary operations between calls. A stop signal **after** the query asks for a single classical address. Score equality to the current mark. A simple timing convention is a stop uniform in the first H ticks, independent of everything else, with H taken to infinity first. Only one readout is required in a run. The bounds below also hold for any sufficiently late fixed tick when using the randomized restart schedule.

Suppose N tends to infinity, p tends to zero and $`p\sqrt N\to\infty`$. Both the optimal blind probability and the optimal probability with the entire redraw schedule revealed are

```math
P_*=\frac{8+o(1)}{Np^2}.
```

The schedule alone reveals no address. The bounds hold for either limiting envelope in H. In contrast, optimal classical success is $`(1+o(1))/(Np)`$.

## Giving away the clock

Let A count calls since the most recent redraw, including the first call on the new segment and counting initialization as a redraw. At a late tick its law approaches

```math
\Pr(A=a)=p(1-p)^{a-1},\qquad a=1,2,\ldots .
```

At finite tick s it is this variable clipped to s. Conditional on the schedule the new address is uniform and independent of every register from before that segment. Coincidences with old targets do not change this independence. The ensuing A calls constitute a static search.

Here is an elementary version of the static upper bound. Purify the algorithm, including the final measurement, and compare with the null oracle. For target i the final vector differs from its null counterpart in norm by at most twice the sum over calls of the null query norm at i. This follows by telescoping the product, using the null oracle on earlier calls and the marked oracle on later calls. Taking the Euclidean norm across i gives at most 2A by the triangle inequality, since at each call the squared query norms sum to one. Project each final vector onto the output corresponding to i. For the null experiment the projected norms form a vector of norm at most one. For the marked experiments its squared norm is N times success. Consequently

```math
P\le \frac{\mathbb E(2A+1)^2}{N},
\qquad \mathbb E A=\frac1p,\qquad
\mathbb E A^2=\frac{2-p}{p^2}.
```

The moments refer to the unclipped geometric law. They give the stated leading upper bound. The classical analogue tests at most A addresses along the all-negative path and can guess one more.

## A blind schedule

Fix an integer T with $`pT\to\infty`$ and $`T/\sqrt N\to0`$, for example the rounded geometric mean of the two scales. Randomize the origin of a period-T schedule uniformly. Begin in the uniform state, reset to it just before each scheduled restart call and otherwise keep the address register. Each call uses phase kickback and reflection about the uniform vector. Read in the address basis on demand.

There is no stored table. For N a power of two the working registers are the address, a kickback qubit and a classical timer. With O(log N) clean scratch qubits each diffusion uses O(log N) elementary gates via a chain of controlled conjunctions. Exact uniform preparation for other N is allowed in the query model, for instance with a known sequence of conditional rotations chosen from the binary expansion of N. No assumption about the physical cost of constructing the oracle is used.

### What stale targets do to the amplitudes

Scale the amplitudes by $`\sqrt N`$ and let m denote their mean. Initially all scaled amplitudes are one. With x marked, the exact update is

```math
m'=m-2u_x/N,\qquad
u'_x=2m'+u_x,\qquad
u'_i=2m'-u_i\quad(i\ne x).
```

The vector stays real, and normalization implies $`|m|\le1`$. After t calls from restart every scaled amplitude has absolute value at most $`2t+1`$ by induction. Summing changes of m gives

```math
\sum_{t=0}^{T-1}|m_{t+1}-m_t|\le 2T^2/N=o(1).
```

For an untouched address, its deviation from the mean flips sign each step plus the increment of the mean. Its initial deviation was zero. Thus it has amplitude $`1+O(T^2/N)`$ uniformly. If then marked for a consecutive calls, each step adds twice a mean still close to one. The resulting amplitude is

```math
(2a+1)\big(1+O(T^2/N)\big)
```

with a uniform relative error. This controls a whole history of stale marks, including old returns elsewhere.

### Averaging at the stop

At a tick past T and conditional on age a at most T, the latest restart did not interrupt that segment with probability $`1-(a-1)/T`$. Given the schedule and prior targets, a fresh mark appeared among pre-segment queries since restart with probability at most T/N. This last statement concerns **which labels were marked**, irrespective of superposition queries. Restricting to the good events gives

```math
P\ge \frac{1-o(1)}{N}
\mathbb E\left[(2A+1)^2
\left(1-\frac{A-1}T\right)_+\right].
```

Here $`x_+=\max(x,0)`$. For very early times one can use zero as the lower bound and lose a fraction at most T/H. Replacing the positive part by one costs at most $`O(\mathbb E A^3/T)=O(1/(p^3T))=o(p^{-2})`$ inside the expectation. This proves the blind result and explains the constant eight. Using the square of the mean age would lose a factor of two.

For the classical lower bound, retain the most recent successful probe as the guess. Probe that address again on the next tick after a hit and otherwise probe a fresh independent uniform address. On the first tick of a new segment any chosen probe succeeds with probability 1/N. Until the first hit the succeeding probes are independent, and thereafter the address stays verified through the segment. The probability of a hit by age a is $`1-(1-1/N)^a`$. Its average is asymptotic to $`1/(Np)`$ by the first two geometric moments.

## Scope and related work

[Grover's static algorithm](https://arxiv.org/abs/quant-ph/9605043) supplies the iteration. [Zalka](https://arxiv.org/abs/quant-ph/9711070) gives the tight static comparison. The shorter hybrid proof above suffices in this scaling. A [changing-oracle search in reinforcement learning](https://arxiv.org/abs/2008.01481) studies two successive winning sets, and [dynamic selection](https://arxiv.org/abs/1505.00895) concerns randomized selection rules. Here hidden changes may happen many times during one coherent block. Independent replacement and the timing of the single readout are essential to the argument.

[Quantum Search Noise Clocks](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks) treats disturbance of the query register while the target stays fixed. A physical address measurement can erase the amplitude history used here. The present result makes no prediction for correlated moves, an adversarial stopping rule or the crossover at $`p\sqrt N=O(1)`$.

The [finite check](../verification/check.py) evolves symmetric populations directly and tests the exact geometric averaging factor. A short block at small N need not attain the asymptotic formula.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Check the examples](../verification/check.py)

## Search under arbitrary redraw clocks

One blind restart schedule is within a constant factor of the optimal schedule-informed search for every stationary exogenous redraw clock. Power-law holding times produce distinct classical and quantum transitions. See the [derivation and assumptions](renewal-clocks.md).
