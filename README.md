# CodeLens AI

Read source, inspect findings and export a review with tests.

[Open the live app](https://ahmadmuntaja975-ops.github.io/CodeLens-AI/)

## Run

Open index.html in a modern Chromium browser or run `python -m http.server 8080` from this folder. No installation, API key or paid backend is needed. Run `node test.cjs` with Node 20+ for the core checks.

## Method and limits

Paste Python, choose a local .py file or enter a public github.com repository URL. The GitHub API has anonymous request limits. Browser rules are heuristic and may miss issues or flag harmless patterns. For syntax-aware checks run python review.py path/to/file.py with Python 3.10+. Review generated smoke-test inputs before running them on trusted code. No source is executed by this app.

Data stays in your tab except for explicit online lookups. Downloads are generated locally.

Built by Ahmad Muntaja Zubair.
