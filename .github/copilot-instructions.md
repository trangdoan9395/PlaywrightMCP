## Quick context

This repository is a tiny FastAPI-based MCP (multi-choice provider) demo that exposes simple endpoints in `mcp_server.py` and implements action logic under the `action/` package. The main flow:

- `mcp_server.py` — FastAPI app and HTTP endpoints (entrypoint used by `uvicorn`).
- `action/` — small action classes; currently `action/browser.py` implements `BrowserAction` which uses Playwright's synchronous API to open a page and return the title.

Treat this repo as a minimal example: AI agents should add or modify action classes inside `action/` and wire endpoints in `mcp_server.py` when needed.

## Big-picture architecture & intent

- Single-process FastAPI app that delegates real work to classes in `action/`.
- Actions are simple Python classes (one-per-file/package) with plain methods that return serializable results.
- Playwright is used synchronously via `playwright.sync_api.sync_playwright()` inside actions; actions must start and close browser instances explicitly.

Why this matters to an AI code agent
- Keep endpoints thin — put logic in `action/*`.
- Preserve the synchronous Playwright usage pattern (don't silently convert to async without adjusting server and tests).

## Files to reference when coding

- `d:/PlaywrightMCP/mcp_server.py` — how endpoints are registered and how `BrowserAction` is used.
- `d:/PlaywrightMCP/action/browser.py` — canonical action example (launch -> new_page -> goto -> title -> close).
- `d:/PlaywrightMCP/action/__init__.py` — package marker (currently empty). Add exports here if you want nicer imports.

## How to run & debug locally (examples)

- Activate project's venv (if you use it):
  - Windows PowerShell: `.\venv\Scripts\Activate.ps1` (adjust path if your venv layout differs)
- Install dependencies (if not already present): `pip install fastapi uvicorn playwright` and then install browsers: `python -m playwright install`
- Run the server with uvicorn from the repository root:
  - `python -m uvicorn mcp_server:app --reload --port 8000`
- Visit `http://localhost:8000/open_browser` to exercise the `BrowserAction` endpoint.

Notes:
- This repo has a `venv/` and a `requirement.txt/` entry in the tree; dependency layout may be project-specific — check with the repository owner if you need a requirements file.

## Project-specific conventions and patterns

- Action classes
  - Reside in `action/` as one class per file.
  - Methods should return plain JSON-serializable values (strings, dicts, lists, numbers).
  - Use the synchronous Playwright API as in `browser.py` and always ensure the browser is closed.

- FastAPI endpoints
  - Keep endpoints as thin wrappers that instantiate and call action classes and return their results as JSON.

## Integration points and external dependencies

- Playwright: `playwright` package and installed browser binaries (`python -m playwright install`).
- FastAPI / Uvicorn for HTTP serving.
- No CI, tests, or DB integrations are present in the repo — add tests alongside new action code in a `tests/` folder if you introduce new behavior.

## Examples agents should follow (concrete snippets)

- To add a new action `action/my_action.py`, follow the `BrowserAction` pattern:

```py
class MyAction:
    def run(self, *args):
        # do work, return json-serializable result
        return {"ok": True}
```

- To expose it via HTTP, add a route in `mcp_server.py` that instantiates `MyAction` and returns the result.

## Safety rails for edits

- Don't convert sync Playwright usage to async unless you also update the FastAPI app to use async endpoints and validate behavior.
- Avoid introducing heavy background tasks or long-blocking calls without adding proper worker/process separation.

## What I couldn't discover automatically

- Exact dependency file(s) and test/CI commands — the tree shows a `requirement.txt/` directory and a `venv/`. Ask the repo owner whether to prefer `requirements.txt` or a pyproject/poetry workflow.

---

If any of the run commands, dependency locations, or intended workflows above are incorrect or incomplete, tell me which parts to update and I will revise this doc. Which CI or environment details should I add next?
