# Fondinfo Playground

Browser-based Python 3 playground for *Fondamenti di Informatica* (Università di Parma), running **Pyodide** inside an ES module **Web Worker** with `g2d` 2D canvas support.

- **Live (GitHub Pages):** <https://fondinfo.github.io/play/>
- **Starter project:** [`fondinfo/fondpy`](https://github.com/fondinfo/fondpy)

## Architecture

- `index.html`: GitHub Pages entry point (CDN assets + `window.PLAYGROUND_CONFIG`).
- `index-local.html`: self-hosted entry point (local `pyodide.mjs`, `codemirror/`, `jquery/`, `fondinfo.zip` — e.g. for exam labs).
- `app.js` / `app.css`: main-thread UI (CodeMirror editor, jQuery Terminal REPL, `g2d` canvas/audio renderer, delayed parameter calltips, error-line highlighting).
- `worker.js`: Pyodide Web Worker (`IDBFS` persistence, `SharedArrayBuffer` interrupt & synchronous `input()`/`g2d` dialogs, autocomplete and `inspect.signature` calltips).
- `g2d_worker.py`: `g2d` backend installed as `/g2d.py` in the worker, streaming batched drawing commands to the main thread.
- `coi-serviceworker.js`: Cross-Origin Isolation Service Worker enabling `SharedArrayBuffer` on static hosts (`credentialless` on Chrome/Firefox/Edge, `require-corp` on Safari).
- `.htaccess`: optional Apache COOP/COEP headers for self-hosted deployments.

## Keyboard Shortcuts

- **Editor:** `Ctrl+Enter` / `Cmd+Enter` run · `Tab` autocomplete (after identifier/dot) or indent · `Shift+Tab` unindent · `Ctrl+Space` autocomplete
- **Terminal:** `Tab` autocomplete · `Ctrl+C` stop (`KeyboardInterrupt`) · `↑`/`↓` history · `Ctrl+L` clear
- **Canvas:** `Pause` stop and close canvas

## Self-Hosted Deployment

Copy `app.js`, `app.css`, `worker.js`, `g2d_worker.py`, `coi-serviceworker.js`, `.htaccess` and rename `index-local.html` to `index.html` alongside local `pyodide.mjs`, `codemirror/`, `jquery/`, `python-logo-only.svg`, and `fondinfo.zip`.
