# Set 1: Core (milestones M0a, M0, M0b, M1–M6)

## Question
<!-- In one sentence: what does this part of the app answer? -->

## Physics
<!-- Lattice, reciprocal lattice, Brillouin zone, symmetry points: three to five sentences, in your own words. -->

## Model and method
<!-- Conventions (rows are vectors, Å and Å^-1 with 2π), algorithms (Voronoi, convex hull), API contract. -->

## Result
<!-- One figure: the FCC zone with Γ, X, L, K, W, U and the k-path. -->

## What I learned
<!-- Three bullet points. -->

## Sources
<!-- Tong §2.2.1–2.2.3; TU Delft lectures 9–10; Setyawan & Curtarolo (2010); ... -->

## Limits
<!-- What the core does not do yet (bands, non-cubic k-paths, space groups with glides and screws). -->

## Files you will write
- scripts/si_numbers.py
- backend/crystal/waves.py, lattice.py, reciprocal.py, bz.py, symmetry.py, api.py
- backend/tests/test_numbers.py, test_waves.py, test_lattice.py, test_reciprocal.py, test_bz.py, test_api.py, test_symmetry.py
- frontend/src/geometry.js, frontend/src/main.js, frontend/tests/geometry.test.js

Versions used in the books: Python 3.13, NumPy 2.5.3, SciPy 1.18.1, pytest 9.1.1, FastAPI 0.165.0,
Node 22, three 0.187.0, Vite 8.4.0, Vitest 5.1.2.
