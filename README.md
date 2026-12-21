# The Funniest One-Line Excuse Your Cat Gave for Knocking It Over

> Your mug was parked at 8:57 on the counter exactly where my paw lands, so technically it knocked over my morning route, not the other way round.

## What this program does

`main.py` stores the one-line excuse above, in the cat's own
unapologetic voice, as a single constant. When run, it checks
that the line is one line and no longer than 280 characters,
writes it to `/output/entry.txt` (falling back to `./entry.txt`
in the current directory if that path is unavailable), and
prints the path it used followed by the line itself.

The joke is built from one scene and one reversal: a mug left
at a precise minute in the exact spot where the cat's paw
lands, so that — technically — the mug knocked over the cat's
morning route, not the other way round.

## How to run

```bash
python3 main.py
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see the `LICENSE` file.
