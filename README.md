# Crystal Explorer

<!-- One sentence: what the app does and for whom. -->

<!-- Screenshot of the Brillouin zone (add after M5). -->

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd backend && python -m pytest -q          # physics tests
uvicorn crystal.api:app --reload           # API on http://localhost:8000/docs
cd ../frontend && npm install && npm run dev   # 3D page (after M5)
```

## Sets

| Set | What it adds | Result figure |
| --- | --- | --- |
| [Set 1: Core](set1-core/README.md) | lattices, reciprocal lattice, Brillouin zone, symmetry points, API, 3D scene | <!-- figure --> |

## Physics and validation

<!-- For each method: what it computes, its source, the test that checks it, its known limits. -->

| Method | Source | Test | Limits |
| --- | --- | --- | --- |
|  |  |  |  |

## References

See `references.bib`.
