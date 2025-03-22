# BillSplitter

A tiny solo project to split bills among friends from the command line. Track items, people, shares, and generate a fair summary. No runtime requirements beyond Python 3.10+.

Goals:
- Minimal, practical CLI for ad‑hoc use
- Clear data model that’s easy to extend
- No external deps; plain Python

Quick peek:

```
bill-split add-person Alice
bill-split add-person Bob
bill-split add-item "Pizza" 32.40 --paid-by Alice --split 1,1
bill-split add-item "Drinks" 12.00 --paid-by Bob --split 1,1
bill-split summary
```

Install locally for dev:

```
python -m pip install -e .
```

See `docs/USAGE.md` for more.
