# Examples

Small, self-contained code on what UX Hero teaches and on how its platform logs a student in. Each folder has its own README and tests. No dependencies beyond the Python standard library.

| Folder | What it does |
|---|---|
| [hex-to-tokens](hex-to-tokens/) | Finds hardcoded hex colours in CSS or any text and proposes the design token with the same or the nearest colour |
| [token-resolver](token-resolver/) | Resolves three-tier design tokens (primitives, semantic, component) for light and dark theme and writes CSS variables |
| [one-time-code](one-time-code/) | A 6-digit login code with expiry, an attempt limit and single use, the way a passwordless login works |

These are teaching examples written for this repository. They are not the code of uxhero.design or app.uxhero.design, and none of them connects to any service. Sample data is fictional.

## Run every test

```bash
./run_tests.sh
```

Needs Python 3.10 or newer.
