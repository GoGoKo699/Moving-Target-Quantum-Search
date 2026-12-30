# A weak bank test beats the restart constant

Let N addresses form known banks of size b. Each XOR call is immediately followed by a measurement of the address bank, which is reported. A uniform mark redraws independently with probability p between calls. Score one surprise guess of its current location at a late tick. Take the long-time limit first, then $`b\to\infty`$, $`p\sqrt b\to0`$ and $`p\sqrt N\to\infty`$.

**Blind search already beats the proposed constant.** For the optimal blind and schedule-informed probabilities,

```math
(1.47530+o(1))\frac{\sqrt b}{Np}
\le P_{\rm blind}\le P_{\rm informed}
=O\left(\frac{\sqrt b}{Np}\right).
```

Fixed-duration independent Grover trials give at best $`C=\max_{u>0}\sin^2(2u)/u=1.44922\ldots`$. The stationary equation on the first rising lobe is $`\tan(2u)=4u`$. Its unique positive root there lies between 0.58278059 and 0.58278060 by convexity and substitution. For $`u\ge\pi/4`$ the ratio is at most $`4/\pi`$. The optimal coefficient and any further benefit of knowing redraw times remain open.

## Spend the second stage selectively

Sample a fresh uniform bank with replacement, prepare its uniform vector s, and run $`\lfloor u\sqrt b\rfloor`$ Grover iterations. With $`P=|s\rangle\langle s|`$ measure the two Kraus operators

```math
K=I-P+aP,\qquad J=\sqrt{1-a^2}\,P .
```

On J end the trial immediately. On K run another $`\lfloor v\sqrt b\rfloor`$ iterations, measure the address and **pay one XOR call** to verify it. Keep the latest positive verification as the guess. Always start a new trial after either ending, even after success. Only a single bank is addressed within a trial, so all bank measurements are harmless.

In an empty bank the state stays s. The mean empty cost is
$`m_b=\lfloor u\sqrt b\rfloor+a^2(\lfloor v\sqrt b\rfloor+1)`$.
For a static mark in the chosen bank, write its basis vector as $`\sin\theta\,s+\cos\theta\,w`$, with $`w\perp s`$ and $`\sin\theta=b^{-1/2}`$. Grover rotates this plane by $`2\theta`$ per call. The filter preserves the w component and attenuates only s. The unconditional probability of a verified hit in this trial given the correct bank tends to

```math
q=\big(\sin(2u)\cos(2v)+a\cos(2u)\sin(2v)\big)^2.
```

The unnormalized branch includes the probability of continuing. Take $`u=1/2`$, $`v=1/10`$, $`a=5/8`$. Then $`q=0.7952823\ldots`$ and $`q/(u+a^2 v)=1.4753063\ldots`$. Charging every trial for both stages would miss the gain. Setting $`v=0,a=1`$ recovers ordinary restarts.

## From null cost to success at a surprise time

Condition on the redraw schedule and let A be the current segment age including the present call. Ignore an initial trial overlapping the preceding segment. This costs at most $`D_b=O(\sqrt b)`$ calls, the maximum trial length. Imagine all fresh banks are empty and generate independent null durations. Let M count fresh starts leaving at least $`D_b`$ calls in this segment. Conditional on age and initial delay, Wald's identity at the first overshoot gives

```math
\mathbb E M=A/m_b+O(1),\qquad M=O(A/\sqrt b).
```

Indeed the total duration of the M null trials differs from A by at most twice the maximum length, also for short ages. The fictitious lengths are independent of the fresh bank names. For each counted trial require that it is the **first** fresh selection of the correct bank and that its real outcome verifies the mark. The event of reaching such a start depends only on earlier null coins and bank choices. Until that trial the real process agrees with the empty-bank experiment. Even if the initial delay depends on the current mark, all estimates hold uniformly conditional on that mark. Writing $`h=b/N`$ and $`q_b`$ for the exact static hit probability within a correct bank, these disjoint events give a lower bound

```math
h q_b\left(A/m_b-O(1)-O(h A^2/b)\right)
```

after averaging over the null coins, by $`(1-h)^j\ge1-jh`$. Once verified in this segment the answer stays correct until readout.

At late ticks the geometric age has mean $`1/p`$ and second moment at most $`2/p^2`$ as in the [moving-target argument](result.md). The relative losses are $`O(p\sqrt b+\sqrt b/(Np))=o(1)`$. This proves the gain without seeing the clock.

## Why the order cannot improve

Even given the full schedule, condition on age A and the earlier history. The current uniform mark is independent of the starting memory. A static A-call success probability z can be made the same for every mark by a random permutation of banks and of addresses within banks, undoing the permutation on the answer and translating the reported bank labels. Repeat independently with one basis verification after each attempt. For positive z, after $`\lceil 2/z\rceil`$ trials the failure probability is at most $`e^{-2}`$ on each mark, with no false positives on an empty input. The initial mark-independent memory can be freshly prepared in the unrestricted query model.

The [fixed-partition adaptive converse](https://github.com/GoGoKo699/Coarse-Dephasing-Quantum-Search/blob/8ad5d0cde27dcf075549d3610844e2540db81e70/science/lower-bound.md) at measurement probability one requires order at least $`N/\sqrt b`$ queries. Thus $`z=O((A+1)\sqrt b/N)`$. Averaging over age proves the upper bound. This reduction uses a static decision theorem only after converting rare success to fixed error.

[Overview](../README.md)

[Companion analysis in Coarse-Dephasing-Quantum-Search](https://github.com/GoGoKo699/Coarse-Dephasing-Quantum-Search/blob/main/science/filtered-search.md). Write the attenuated Grover vector before normalization. Compute the expected empty-bank cost including the last verification query.

[Reproduce the finite checks](../verification/check_filtered_search.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
