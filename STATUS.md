# STATUS

## Tests (local, Python 3.13, `python3.13 -P -s main.py <in dir> <out dir>`)

- ex1-brief, ex2-edges, p1-practice, p2-large: output byte-identical to the kit references (cmp).
- Rerun of p2-large: byte-identical to the first run (deterministic).
- p2-large wall time: about 0.43 s user (single run, unpaired).

## Not yet done

- Differential test against an independent exhaustive solver.
- Paired CPU comparison against a null control.
- Stress mixes across the seven families.
- Nothing committed, pushed or submitted.
