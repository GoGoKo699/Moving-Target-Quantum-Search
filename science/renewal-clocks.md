# Search under arbitrary redraw clocks

[Overview](../README.md) · [Starting result](result.md) · [Finite check](../verification/check_renewal_clocks.py)

Use the same [one-call ticks and surprise readout](result.md). At every renewal draw a fresh independent uniform label, including the possibility of a repeat. The stationary clock may have correlated intervals but is independent of the labels, algorithm and readout. Let A be the age including the current query. Assume finite age almost surely. A finite-mean renewal process sampled in equilibrium is an example.

With or without revealing the entire clock the optimal success has order

    quantum      E min(1,A²/N)
    classical    E min(1,A/N).

The constants are uniform even for clock laws depending on N. A late deterministic tick works for the randomized schedules. A uniform stop with the long-time limit first also works from ordinary initialization for an IID renewal law with finite mean, by the renewal reward theorem.

## A schedule needing no clock parameters

The [static hybrid bound](result.md) conditional on the age gives the upper estimates, capped at one. The classical keep-and-recheck procedure there succeeds with probability 1−(1−1/N)^A, giving the matching order.

For the quantum algorithm choose T = floor(√N/10) and a uniform restart offset. Use one ordinary Grover iteration at each tick. The number U of queries since restart, including the current one, is uniform on 1 through T and independent of A. The final run of calls on the current segment has length a = min(A,U). If it starts after the last restart, the new label appeared as a mark earlier in this restart period with probability at most T/N. Otherwise there is no stale prefix. On the complementary event the [amplitude recursion](result.md) bounds the total variation of the scaled mean by 2T²/N. The current label begins its run within 4T²/N of one in scaled amplitude, and each iteration adds at least 2(1−2T²/N). Thus its success is at least a²/N. Half the time U ≥ T/2. This proves the result for large N, and random guessing handles the bounded remaining sizes.

## A heavy tail changes the exponents

Let L be an IID positive integer holding time with Pr(L ≥ a) asymptotic to c a^(−α), c > 0 and α > 1. Write μ = E L. At equilibrium Pr(A = a) = Pr(L ≥ a)/μ by counting the one tick at each possible age. Summing the two capped moments gives

| Range | Quantum order | Classical order |
| --- | --- | --- |
| 1 < α < 2 | N^((1−α)/2) | N^(1−α) |
| α = 2 | N^(−1/2) | log(N)/N |
| 2 < α < 3 | N^((1−α)/2) | 1/N |
| α = 3 | log(N)/N | 1/N |
| α > 3 | 1/N | 1/N |

At α = 3 the sharp quantum equivalent is 2c log(N)/(μN). For the upper bound sum (2a+1)²/N to √N, with the remaining tail costing O(1/N). For the lower bound restart at T = floor(√N/log N) and keep only ages through floor(T/log N). Their logarithmic sum still has leading term (log N)/2. The chance of interruption in that range is o(1), and the scaled amplitude is (2a+1)(1+o(1)) uniformly by the same recursion. Thus revealing the clock cannot improve this leading constant. The calculation uses ordinary calls without an address-bank measurement.
