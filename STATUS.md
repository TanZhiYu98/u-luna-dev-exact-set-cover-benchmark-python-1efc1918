# STATUS

## 2026-12-26 — Stage 2 correction

Promoted the two-row provider-mask search and fixed the environment contract.
The coordinator's 15 alternating paired rounds showed about 20% lower
median time for the challenger. These are the coordinator's benchmark
results before promotion. All times are in seconds.

| Input | Challenger | Incumbent | Confirmation challenger | Confirmation incumbent |
| --- | ---: | ---: | ---: | ---: |
| p1-practice | 0.425 | 0.527 | 0.430 | 0.528 |
| p2-large | 0.351 | 0.445 | 0.352 | 0.445 |

Verified the edited `main.py` locally on Python 3.12.3.

- Ran `python3 -P -s main.py` with no script arguments and both `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` set. All four outputs matched the kit references byte for byte (ex1-brief, ex2-edges, p1-practice, p2-large).
- Mocked checks confirmed that unset or empty variables fall back to `/input` and `/output`.
- Differential testing against exhaustive enumeration found zero mismatches in 25,000 cases (seed 20261226).
- Local `grade-local` remains blocked because neither `python3.13` nor Docker is installed.
- Gemini was not called. The known gap is 151.6 ms for the leader versus about 0.78 s combined locally. Practice is `not_timed`.

## Earlier incumbent tests (local, Python 3.13, `python3.13 -P -s main.py <in dir> <out dir>`)

- ex1-brief, ex2-edges, p1-practice, p2-large: output byte-identical to the kit references (cmp).
- Rerun of p2-large: byte-identical to the first run (deterministic).
- p2-large wall time: about 0.43 s user (single run, unpaired).

## Outstanding checks

- Paired CPU comparison against a null control.
- Stress mixes across the seven families.
- Nothing committed, pushed or submitted.
