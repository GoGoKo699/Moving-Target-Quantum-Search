# Reproduction

## [The current mark at a surprise readout](../science/result.md)

Run `python3 verification/check.py` from the repository root with Python 3.11 and the standard library. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.

## renewal-clocks

[Proof](../science/renewal-clocks.md) · [Script](check_renewal_clocks.py)

An equilibrium holding law uniform on lengths 1 and 7 at renewal times. A separate Grover experiment uses N=1600 and restart length 4. Enumerate every tick within both interval types using rational age moments. Evolve the entire address vector for all stale-prefix histories on three other marks. Exact age arithmetic avoids size-bias approximation. The minimum scaled quantum success exceeds 1.

Run with Python 3.11 or later and NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_renewal_clocks.py
```

Expected output follows.

```text
equilibrium second moment 141/8 minimum scaled success 4.97866467
```

Finite histories exclude stale collisions for the current label. The probabilistic charge for that event remains necessary. The renewal tail assumption enters only the heavy-tail evaluation.
