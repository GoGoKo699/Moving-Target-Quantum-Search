# Which search history matters at readout?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with John Preskill, [*Quantum Computation*, chapter 6 of the Caltech lecture notes](https://www.preskill.caltech.edu/ph229/notes/chap6.pdf), discussion of Grover search.

For a static target, two reflections increase the marked amplitude coherently. On a redraw, that large component stays at its old address. Track the mean amplitude of the remaining addresses to decide whether a new target can still grow at the static rate.

The first 10 steps establish the objects needed to ask **which search history matters at readout?** The remaining 20 develop the argument for **why can a restart ignore most redraws?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Specify an oracle for a single marked address.

**M02** · Turn the XOR query into a phase flip with a kickback qubit.

**M03** · Write the reflection about the uniform address vector.

**M04** · Check one-step certainty for a four-address static search.

**M05** · Define the redraw process including accidental repeats.

**M06** · Distinguish the current target from the first successful query.

**M07** · Express the random stop score as a uniform time average.

**M08** · Compute the finite-tick law of the current segment age.

**M09** · Find the first three geometric age moments.

**M10** · Explain why a known schedule reveals no fresh address.

## Why can a restart ignore most redraws?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M11** · Purify a search with stored intermediate outcomes.

**M12** · Telescope its output vector against the null oracle.

**M13** · Sum the squared query norms over candidate marks.

**M14** · Derive the static success bound by projecting the outputs.

**M15** · Average over age and recover the factor eight.

**M16** · Bound classical search by its all-negative path.

**M17** · Evaluate the success of scanning until a hit and then reverifying.

**M18** · Choose a restart period between the two time scales.

**M19** · Compute the block-age distribution with a uniform offset.

**M20** · Scale amplitudes so every initial value is one.

**M21** · Derive the mean update after reflection.

**M22** · Control the largest amplitude by induction.

**M23** · Sum the absolute changes in the mean over a block.

**M24** · Analyze the alternating deviation at an untouched address.

**M25** · Accumulate the current target amplitude over its age.

**M26** · Bound the chance of hitting a previous target label.

**M27** · Compute the chance that no restart cuts the current segment.

**M28** · Use the third age moment to control the restart penalty.

**M29** · Reproduce the multi-segment calculation in the verification script.

**M30** · Identify the failed estimate at a mean lifetime comparable to √N.

**Application.** Average the number of full null trials over the geometric age. Bound the contribution lost by ignoring the interrupted trial. [Check the argument](../science/filtered-search.md).

[Return to the result](../README.md)

## A filter beats independent Grover restarts

Read Andrew Childs, [*Lecture Notes on Quantum Algorithms*](https://www.cs.umd.edu/~amchilds/qa/qa.pdf), 17 April 2025, §§19.1 and 21.1–21.2. Average the number of full null trials over the geometric age. Bound the contribution lost by ignoring the interrupted trial. Then follow the [joint argument](../science/filtered-search.md).

## Search under arbitrary redraw clocks

Sample a random tick from holding intervals of lengths one and seven. How do the two probabilities change when sampling a renewal instead? Use this to choose a trial schedule.

[Starting result](../science/result.md) · [Solution](../science/renewal-clocks.md) · [Finite example](../verification/check_renewal_clocks.py)
