# Week 3 — Practice Assignment

**A `/metrics` endpoint: your service reports on itself**
**Time:** about 45 minutes · take-home, by Wednesday
**Builds on:** Lab Step 1 (`src/api/main.py`) and Step 2 (the seven tests)
**Checked by:** Day 2 notebook §5, in-process: no server, no model calls, no cost

---

## Goal

Add a `/metrics` endpoint that says how many requests each path has served since the service started, and how long they took. You'll add it **without changing any existing endpoint**: one function that every request passes through (a *middleware*) does the counting.

The point isn't the feature. It's to see what a service can tell you about itself, and where a counter kept in memory stops being enough.

## Before you start

- [ ] `pytest` says `7 passed` (Lab Step 2).
- [ ] The Day 2 notebook is in `notebooks/`, and §0 runs.

---

## Part A — Count requests per path (~20 min)

1. In `src/api/main.py`, **at the end of the file**, add `from fastapi import Request` and a module-level dict, `request_counts: dict[str, int] = {}`, mapping a path to its count.
2. Add an async middleware, decorated with `@app.middleware("http")`, taking `(request: Request, call_next)`. It reads `request.url.path`, adds 1 to that path's count (`.get(path, 0) + 1` handles the first request), and returns `await call_next(request)`, which runs the endpoint.
3. Add `GET /metrics`, returning a dict with two keys: `"endpoints"` (the counts) and `"total"` (their sum).
4. Run the tests: `pytest`. Nothing you added should change what the seven tests see.
5. In the Day 2 notebook, set `RUN_PRACTICE = True` in §5 and run it. It sends three `GET /health`, one `POST /ask` with an empty body, then `GET /metrics`.

**What you should see** (exact, in a fresh kernel)

```
200 {
  "endpoints": {
    "/health": 3,
    "/ask": 1,
    "/metrics": 1
  },
  "total": 5
}
```

Two things to notice. The `/ask` request was a 422: Pydantic refused it, yet the middleware still counted it, because every request passes through the middleware first. And `/metrics` counted itself.

## Part B — Mean latency per path (~15 min)

1. Add a second dict, `request_seconds: dict[str, float] = {}`.
2. In the middleware, time `await call_next(request)` with `time.perf_counter()` and add the elapsed seconds to the path's total. Keep the counting where it was, before the call.
3. Add a third key to `/metrics`: `"latency_ms"`, each path's total time divided by its count, in milliseconds, rounded to one decimal. Use `request_seconds.get(p, 0.0)`: the next step shows why.
4. Run `pytest` and §5 again (**Kernel → Restart** first, so the counts start from zero).

**What you should see** *(example — the counts and keys are exact, the milliseconds vary)*

```
200 {
  "endpoints": {
    "/health": 3,
    "/ask": 1,
    "/metrics": 1
  },
  "total": 5,
  "latency_ms": {
    "/health": 0.9,
    "/ask": 0.9,
    "/metrics": 0.0
  }
}
```

`/metrics` shows `0.0`: it was counted before its response was built, but its time is only added after. Then restart your service so it loads the new code (Ctrl+C in its terminal, then `uvicorn src.api.main:app --port 8000` again; it was started without `--reload`), send one real `/ask` with `curl -N` (Lab Step 1e) and `curl http://localhost:8000/metrics`. Compare the `/ask` latency with how long the whole answer took to arrive. Which one did the middleware measure?

## Part C — Stretch (~10 min)

1. Don't count `/metrics` itself: at the top of the middleware, if the path is `/metrics`, return `await call_next(request)` straight away.
2. Run `pytest` and §5 once more (restart the kernel first). `/metrics` is gone from both dicts and `total` is `4`.
3. Answer three questions in `docs/runs/week3-practice.md`, one or two sentences each:
   - What do the counts lose when the service restarts, and what would keep them?
   - With one uvicorn process, can two requests arriving at the same moment both read the same count and lose an increment? Look at the lines between reading and writing the count: is there an `await`?
   - With `uvicorn src.api.main:app --workers 4`, what would `/metrics` report?

---

## Submit

```bash
git add src/api/main.py docs/runs/week3-practice.md
git commit -m "W3 practice: /metrics with request counts and latency"
```

`/metrics` is an internal endpoint for you, not part of contract v1: don't add it to ADR 0002. Adding an endpoint is an additive change anyway, so the contract stays v1 either way.
