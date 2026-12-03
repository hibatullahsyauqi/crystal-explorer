# LOG

<!-- One entry per milestone (or per session). Newest at the top. -->

## YYYY-MM-DD · M? · <title>

- **What I built:**
- **What I understood:**
- **What confused me:**
- **Next:**

## 2026-12-03 · M0a · Python & NumPy from zero (Station SY)

- **What I built:** `scripts/si_numbers.py`, my first script written from a blank
  file. It builds silicon's FCC primitive vectors (a = 5.431 Å) and prints the
  primitive-cell volume (40.048 Å³), atom density (49.940 per nm³) and
  nearest-neighbour distance (2.352 Å), with two `assert` checks at the end.
  Also scratch files for the SY chain, timing, faded and alone examples.
- **What I understood:**
  - A variable is a label stuck on a value; two names can refer to the same
    value (`b = a` on a list, then `a.append(4)` also changes `b`).
  - Index = offset from the start, so positions run 0 … n−1.
  - Python lists repeat with `* 2`; NumPy arrays multiply element-wise.
    Timed it: list 0.070 s vs NumPy 0.0044 s (~16×), because NumPy's loop
    runs in compiled code.
  - `.shape` = (rows, columns); `A[p, q]` = row p, column q from 0;
    `axis=1` works along each row; `coeffs @ A` turns step counts into
    lattice points; `d[d > 0.8]` filters with a mask.
  - `raise` stops a function with a reason; `try/except` catches it.
- **What confused me / bugs:**
  - Wrote `a^3`: in Python a power is `**`.
  - My timing first said 7.6 s, then 64955 s, then 92 s: the clock counts
    everything between readings, including my typing at `>>>`, and I
    subtracted `1` instead of `t`. Fixed by running it from a file.
  - Density came out 199.8 instead of ~50: I divided the cube's 8 atoms by
    the primitive cell's volume. Rule: count and volume must come from the
    same box (2 atoms per primitive cell, or 8 per cube).
  - `axis` is still confusing; `axis=2` doesn't exist on a 2D array.
- **Next:** SY flip cards, fix the CI workflow, then Station S0 (tests).