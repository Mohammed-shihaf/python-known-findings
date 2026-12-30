# Python known findings

A small Python code base with **705 planted items** in 42 categories. It shows whether an analysis tool finds what is known to be there.

- `known_findings/`: the code. Each planted item has an ID such as `KF-NAM-01` on its line.
- `tests/`: 243 tests. They pass, and they leave only the planted gaps open.
- `EXPECTED_FINDINGS.md` and `expected_findings.json`: what is planted, how many, and where.

Do not use this code in a product. The secrets are test values, the insecure samples are never run for real,
and the old packages in `requirements.lock` are only listed: nothing installs them.

Run the tests with `python -m pytest`.
