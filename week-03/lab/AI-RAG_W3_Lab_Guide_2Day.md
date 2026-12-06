# Week 3 — Lab Guide (2-Day)

**FastAPI + Minimal UI + Testing Intro**
Phase 1 · Foundations, Eval Literacy & System Design

**Companion files:** deck `AI-RAG_W3_Deck_2Day.pptx` (49 slides) · notebooks `wk03_day1_fastapi_and_streaming.ipynb` and `wk03_day2_tests_and_contract.ipynb`

---

## What you'll be able to do by the end of this lab

1. Put a Python pipeline behind a FastAPI service, with Pydantic checking every request at the door.
2. Stream an answer to the caller with `StreamingResponse` and an async generator.
3. Give the service a small Streamlit UI that shows the answer as it arrives.
4. Test your own code without calling the model, by replacing the model call with an `AsyncMock`.
5. Stress the service on purpose and write down what you measured.
6. Tell an additive change to an API from a breaking one, and record the rule in an ADR.

## How this week is organised

Every demo runs in a **Jupyter notebook — one per day**. Each notebook defines its own small demo app with a **stand-in model** (it waits a fixed time and returns a fixed sentence), so the demos are free and their output is exact. Your capstone never uses the stand-in: the service you build calls Week 2's pipeline, which calls the real model.

| When | In class | Your lab work | Time |
|---|---|---|---|
| **Day 1** (Sat) | Day 1 notebook §1–§4 on screen; a 25-minute sandbox to start Step 1 | — | — |
| **Saturday evening** | — | **Step 1** the API and the UI (checked by Day 1 §5) | ~60 min |
| **Day 2** (Sun) | Day 2 notebook §1–§3; a 30-minute sandbox to start Step 2 | — | — |
| **Sunday evening** | — | **Step 2** the tests · **Step 3** the stress test (Day 2 §4) | ~35 + ~35 min |
| **By Wednesday** | — | **Step 4** ADR 0002 · practice assignment (Day 2 §5) | ~20 + ~45 min |

About **2 h 30 min** of lab in total, plus the practice assignment.

**API spend:** well under one cent. The tests and the practice assignment make no model calls at all; Steps 1 and 3 make about 25 real calls through your service. Every call uses `gpt-4o-mini`, as in Week 2.

**If you must cut something,** this is the priority order: Step 1 → Step 2 → Step 4 → Step 3 → the practice assignment. Week 4 starts from your `src/api/main.py` and seven green tests.

---

## Prerequisites checklist

- [ ] Week 2 done: `src/pipeline/` with `models.py`, `settings.py`, `logging_config.py`, `pipeline.py` and `store.py`, and at least one run in `data/answers.db`.
- [ ] Your `.venv` from Week 2 (Lab Step 1a) exists. Every terminal command this week runs from the repo root with it active: `source .venv/bin/activate`.
- [ ] `docs/adr/0001-capstone-framing.md` from Week 1 is in your repo.

## Finding things in Vocareum

1. Open **Vocareum** from the course menu → open the lab in a new window → **Week 3**.
2. The **Files** tab holds the two notebooks: the only files this week.
3. Open a terminal with **File → New → Terminal**. You'll want **two** this week: one runs the API, the other runs commands (and later the UI).
4. A service running on port 8000 or 8501 is opened through Vocareum's port links, not `localhost`, in your browser. In a terminal or a notebook on the same machine, `http://localhost:8000` works as written.

## Files for this week

| File | Put it in your repo at | Used in |
|---|---|---|
| `wk03_day1_fastapi_and_streaming.ipynb` | `notebooks/` | Day 1 demo · Step 1 check (§5) |
| `wk03_day2_tests_and_contract.ipynb` | `notebooks/` | Day 2 demo · Steps 2–4 (§4) · practice (§5) |

There is no helper module this week. Every file you write is printed in full in this guide.

---

## How to read this guide

Every sub-step follows the same seven-beat shape:

1. **What we're doing & why** — the goal, before any code.
2. **Where we are now** — what your repo looks like at the start.
3. **What we're about to change** — the plan, in words.
4. **Make the change** — the exact code and commands, with line-by-line notes where useful.
5. **Run it** — the literal command or cell.
6. **What you should see** — blocks marked *(example)* show typical output: model wording, times and costs will differ. Unmarked blocks are exact.
7. **What just happened** — what the output means and why it matters.

Where useful, a **Watch for** box lists the common ways the sub-step fails.

---

# Day 1 hands-on — the Day 1 notebook

Open `wk03_day1_fastapi_and_streaming.ipynb` and run it top to bottom. Each section matches a block of slides:

| § | Topic | Slides | You should finish the section knowing… |
|---|---|---|---|
| 0 | Setup | 2 | FastAPI and httpx import in your kernel |
| 1 | A minimum app, called from the notebook | 6, 7 | how a typed `async def` becomes an endpoint, and how to call it without a server |
| 2 | Pydantic at the door: 422 | 8 | that bad requests are refused before your code runs, and how to read the 422 body |
| 3 | The contract is the documentation | 10 | where `/docs` gets its content |
| 4 | Streaming | 14–16 | what `yield` and `StreamingResponse` do, with the times measured |
| 5 | **Your capstone: check Lab Step 1** | 23 | — this checks **Lab Step 1**, tonight |

---

# Step 1 — The API and the UI (~60 min · Saturday evening)

You put Week 2's pipeline behind a web API with three endpoints, then give it a small UI. Nothing in `src/pipeline/` changes: the API is built around it.

## 1a — Dependencies and `src/api/` · 8 min

**1. What we're doing & why.** The service needs FastAPI (the web framework), uvicorn (the server that runs it) and Streamlit (the UI); the tests in Step 2 need pytest. They go into the same `requirements.txt` and `.venv` as Week 2's packages.

**2. Where we are now.** Week 2's repo: `requirements.txt` lists five packages; `src/` holds `__init__.py`, `hello_llm.py` and `pipeline/`.

**3. What we're about to change.** Add five lines to `requirements.txt`, install, and create the `src/api/` package.

**4. Make the change.** Replace `requirements.txt` with exactly this (the first five lines are Week 2's):

```text
openai>=1.40
pydantic>=2.0
python-dotenv>=1.0
httpx>=0.27
numpy>=1.24
fastapi>=0.110
uvicorn[standard]>=0.27
streamlit>=1.32
pytest>=8.0
pytest-asyncio>=0.24
```

Then, with `.venv` active:

```bash
pip install -r requirements.txt
mkdir -p src/api
```

Create `src/api/__init__.py` with one line:

```python
"""The capstone's HTTP service."""
```

**Reading it:** `fastapi` builds the API from typed functions; `uvicorn[standard]` is the server that runs it; `streamlit` draws the UI; `pytest` and `pytest-asyncio` run the tests, including `async def` ones. The UI uses `httpx`, which you already have, to call the API. The `__init__.py` makes `src/api/` a package, so `src.api.main` can be imported.

**5. Run it.**

```bash
python -c "import fastapi, uvicorn, streamlit, pytest; print('OK · fastapi', fastapi.__version__)"
```

**6. What you should see** *(example — your version may differ)*

```
OK · fastapi 0.162.0
```

**7. What just happened.** Everything Week 3 needs is installed in your project's `.venv`. Nothing runs yet.

**Watch for.**
- `ModuleNotFoundError` → `.venv` isn't active. Run `source .venv/bin/activate` and install again.

## 1b — `main.py`: the public models and `/health` · 10 min

**1. What we're doing & why.** Decide what callers send and what they get back: the **public** `Question` and `Answer`. They are deliberately not Week 2's models. The handlers translate between the two, so the pipeline can change its own models later without changing what callers see.

**2. Where we are now.** An empty `src/api/` package.

**3. What we're about to change.** Create `src/api/main.py` with the imports for the whole file, the two public models, the app and `/health`.

**4. Make the change.** Create `src/api/main.py`:

```python
"""The capstone's API (Week 3): Week 2's pipeline behind a stable HTTP contract (ADR 0002).

Run it from the repo root:   uvicorn src.api.main:app --port 8000
Try it in a browser:         http://localhost:8000/docs
"""
import asyncio

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from src.pipeline import pipeline
from src.pipeline.models import Question as PipelineQuestion


class Question(BaseModel):
    """What a caller sends. Public contract: ADR 0002."""
    question: str = Field(min_length=1)


class Answer(BaseModel):
    """What a caller gets back from /ask_batched. Public contract: ADR 0002."""
    content: str
    cost_usd: float
    retries: int


app = FastAPI(title="Capstone API", version="1.0.0")


@app.get("/health")
async def health():
    return {"status": "ok"}
```

**Reading it line by line:**
- `from src.pipeline.models import Question as PipelineQuestion` — Week 2's `Question` (field `text`) gets another name here, because this file has its own `Question` (field `question`).
- `class Question` — one field with one rule: `min_length=1`. An empty question is refused with a 422 before any handler runs.
- `class Answer` — the three fields `/ask_batched` returns: the answer's text as `content`, its cost and its retries. This shape is what you write down as **contract v1** in Step 4.
- `app = FastAPI(...)` — the application object; `uvicorn` serves it, the tests call it.
- `@app.get("/health")` — a route: `GET /health` runs `health()`, and the dict it returns becomes JSON.

**5–7.** It runs in 1e, with the rest of the file.

## 1c — `/ask_batched`: the pipeline, behind HTTP · 10 min

**1. What we're doing & why.** The first endpoint that answers questions: the whole answer as one JSON object. It goes through Week 2's `ask_llm_with_retry`, so a passing failure is retried and `retries` is real.

**2. Where we are now.** `main.py` has the models, the app and `/health`.

**3. What we're about to change.** Append a helper that both answering endpoints share, and the endpoint.

**4. Make the change.** Append to `src/api/main.py`:

```python
async def answer(q: Question):
    """Translate the public question for the pipeline, with retries. A lasting failure becomes a 502."""
    try:
        return await pipeline.ask_llm_with_retry(PipelineQuestion(text=q.question))
    except Exception as exc:
        raise HTTPException(status_code=502,
                            detail=f"model call failed: {type(exc).__name__}") from exc


@app.post("/ask_batched", response_model=Answer)
async def ask_batched(q: Question) -> Answer:
    """The whole answer as one JSON object."""
    a = await answer(q)
    return Answer(content=a.text, cost_usd=a.cost_usd, retries=a.retries)
```

**Reading it line by line:**
- `answer(q)` — translates the public question into Week 2's (`PipelineQuestion(text=q.question)`) and awaits the pipeline's call, with its retries.
- `except Exception ... raise HTTPException(status_code=502, ...)` — if the model call fails for good (every try, or an error Week 2's retry doesn't repeat), the caller gets **502 Bad Gateway** (the service depends on another one, and that one failed) with a short message naming the error's type. Never a stack trace.
- `response_model=Answer` — FastAPI checks what the handler returns against the public `Answer`, and `/docs` shows that shape.
- `Answer(content=a.text, ...)` — Week 2's `Answer` translated back into the public one. `latency_s` and `question` stay inside: callers don't need them.

**5–7.** It runs in 1e.

## 1d — `/ask`: the answer as a stream · 8 min

**1. What we're doing & why.** The same answer, sent a word at a time, so a reader sees something before the end. This week the whole answer comes first and is then streamed; Week 4 streams from the model itself.

**2. Where we are now.** `/health` and `/ask_batched`.

**3. What we're about to change.** Append an async generator and the streaming endpoint.

**4. Make the change.** Append to `src/api/main.py`:

```python
async def words(text: str):
    """Yield the answer a word at a time. Week 4 streams from the model itself."""
    for i, word in enumerate(text.split(" ")):
        yield word if i == 0 else " " + word
        await asyncio.sleep(0.05)


@app.post("/ask")
async def ask(q: Question):
    """The answer as a text stream. Errors are raised before the stream starts."""
    a = await answer(q)
    return StreamingResponse(words(a.text), media_type="text/plain")
```

**Reading it line by line:**
- `async def words(...)` with `yield` — an **async generator**: each `yield` hands out one piece, then the loop waits 50 ms. The first word has no leading space; the rest do, so the pieces join back into the exact answer.
- `a = await answer(q)` — the whole answer first. If the model fails, this raises the 502 **before** any byte is sent, so a caller never gets half a stream and then an error.
- `StreamingResponse(words(a.text), media_type="text/plain")` — sends each piece as it's yielded, as plain text.

The file is now complete: it's exactly the three blocks above, top to bottom.

## 1e — Run it and call it · 10 min

**1. What we're doing & why.** Start the service and call every endpoint the way any client would.

**2. Where we are now.** `src/api/main.py` is complete.

**3. What we're about to change.** Nothing in code.

**4. Make the change.** In terminal 1, at the repo root with `.venv` active:

```bash
uvicorn src.api.main:app --port 8000
```

Leave it running. In terminal 2 (also at the repo root, `.venv` active):

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/ask_batched -H "Content-Type: application/json" \
     -d '{"question": "What is RAG in one sentence?"}'
curl -N -X POST http://localhost:8000/ask -H "Content-Type: application/json" \
     -d '{"question": "Explain async in two sentences."}'
curl -X POST http://localhost:8000/ask_batched -H "Content-Type: application/json" -d '{"question": ""}'
```

**5. Run it.** As above. Then open `/docs` in a browser (on Vocareum, the port-8000 link plus `/docs`) and try `POST /ask_batched` from the page.

**6. What you should see.** Terminal 1 first:

```
INFO:     Started server process [1008]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

(the process number differs). Terminal 2, the first and last commands exactly:

```
{"status":"ok"}
```

```
{"detail":[{"type":"string_too_short","loc":["body","question"],"msg":"String should have at least 1 character","input":"","ctx":{"min_length":1}}]}
```

and the two answers *(example — your model's words and cost)*:

```
{"content":"RAG (retrieval-augmented generation) answers a question by first retrieving relevant passages and then generating the answer from them.","cost_usd":1.9e-5,"retries":0}
Async lets a program start a task and keep working while it waits for it to finish. ...
```

With `curl -N` the second answer appears a word at a time. Terminal 1 logs one line per request, ending `200 OK`, or `422 Unprocessable Entity` for the empty question.

**7. What just happened.** Your pipeline answered over HTTP, priced as in Week 2; the streamed answer arrived in pieces; and the empty question was refused at the door, without a model call. `cost_usd` is printed in JSON's short form: `1.9e-5` is $0.000019.

**Watch for.**
- `ModuleNotFoundError: No module named 'src'` → uvicorn wasn't started from the repo root.
- `Error loading ASGI app. Could not import module "src.api.main"` → `src/api/__init__.py` is missing, or the path is mistyped.
- `[Errno 98] ... address already in use` → another uvicorn is still running. Stop it with **Ctrl+C** in its terminal.
- A `502` → the model call failed. `logs/pipeline.log` says how: `gave up after 3 tries` (the network or a rate limit) or `not retried` (usually the key: check it with `echo ${OPENAI_API_KEY:0:7}`).

## 1f — `ui/app.py`: a minimal UI · 8 min

**1. What we're doing & why.** Somebody who doesn't use curl should be able to try your capstone. The UI is a **client** of the API, like curl: it sends HTTP requests and shows what comes back. That's why it lives in `ui/`, outside the `src/` package.

**2. Where we are now.** The API runs; there's no `ui/`.

**3. What we're about to change.** Create `ui/app.py`.

**4. Make the change.** Create `ui/app.py`:

```python
"""A minimal UI for the capstone. Run it with:  streamlit run ui/app.py --server.port 8501
It needs the API running:                       uvicorn src.api.main:app --port 8000"""
import httpx
import streamlit as st

API_URL = "http://localhost:8000/ask"

st.title("Capstone Q&A")
question = st.text_input("Your question")

if st.button("Ask") and question:
    placeholder = st.empty()
    answer = ""
    try:
        with httpx.stream("POST", API_URL, json={"question": question}, timeout=60) as r:
            if r.is_error:
                r.read()                    # read the error's body, so .text works
            r.raise_for_status()
            for chunk in r.iter_text():
                answer += chunk
                placeholder.markdown(answer)
    except httpx.ConnectError:
        st.error("Can't reach the API. Is uvicorn running on port 8000?")
    except httpx.HTTPStatusError as exc:
        st.error(f"The API returned {exc.response.status_code}: {exc.response.text}")
    except httpx.HTTPError as exc:          # a timeout, or a dropped connection
        st.error(f"The request failed: {exc!r}")
```

**Reading it line by line:**
- `st.title`, `st.text_input`, `st.button` — Streamlit draws a widget for each call. The whole script runs again every time someone interacts with the page.
- `httpx.stream("POST", ...)` — opens the request without waiting for the whole body; `iter_text()` yields the pieces as they arrive.
- `placeholder = st.empty()` and `placeholder.markdown(answer)` — one spot on the page, redrawn with the answer so far after each piece, so it appears to type itself.
- `if r.is_error: r.read()` — in a stream the body isn't read until you ask, and an error's message is in its body. Reading it first lets the `except` block show it; without this line `exc.response.text` raises `ResponseNotRead`.
- `r.raise_for_status()` — a 422 or 502 becomes an `HTTPStatusError`, shown with its status code and message.
- The three `except` blocks — plain-language errors for what goes wrong: the API isn't running; it returned an error; or anything else on the way, such as a timeout or a connection dropped mid-answer (`httpx.HTTPError` is the parent of all of `httpx`'s errors, so it goes last).

## 1g — Run the UI, and check it all from the notebook · 10 min

**1. What we're doing & why.** See the UI work end to end, then let Day 1 notebook §5 check every endpoint against your running service.

**2. Where we are now.** The API runs in terminal 1; `ui/app.py` exists.

**3. What we're about to change.** Nothing in code.

**4. Make the change.** In terminal 2:

```bash
streamlit run ui/app.py --server.port 8501
```

Open the port-8501 link, type a question about your corpus, and press **Ask**. Then copy both Week 3 notebooks into `notebooks/` (from the Files tab), open the Day 1 notebook, run §0, set `RUN_CAPSTONE = True` in §5 and run §5.

**5. Run it.** The UI, then Day 1 notebook §5.

**6. What you should see.** Terminal 2:

```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
```

(Streamlit also prints a Network URL and, the first time, a note about usage statistics.) In the browser, the answer fills in a word at a time. In §5, the first cell exactly:

```
{'status': 'ok'}
422 missing
422 string_too_short
```

then `/ask_batched`'s three fields and the streamed answer's timings *(example)*.

**7. What just happened.** One question went UI → API → pipeline → model, and the answer came back in pieces. §5 confirmed the contract from outside: `/health` answers, and a missing or empty question is a 422.

**Watch for.**
- The UI says *Can't reach the API* → uvicorn isn't running in terminal 1, or it's on another port.
- §5 raises `ConnectError` → the same: the API must be running while §5 runs.

## 1h — Commit · 2 min

```bash
git add requirements.txt src/api/ ui/
git commit -m "W3 Step 1: FastAPI service (/ask, /ask_batched, /health) and Streamlit UI"
```

### ✅ Checkpoint 1

- [ ] `uvicorn src.api.main:app --port 8000` starts with `Application startup complete.`
- [ ] Day 1 notebook §5's first cell prints exactly the block in 1g.
- [ ] The UI shows an answer filling in.

---

# Day 2 in class — the Day 2 notebook

Open `wk03_day2_tests_and_contract.ipynb` and run §0–§3 with us:

| § | Topic | Slides | You should finish the section knowing… |
|---|---|---|---|
| 0 | Setup | 27 | — |
| 1 | Testing is not evaluation; the shape of a test | 30–31 | arrange, act, assert; why a model's wording can't be checked with `==` |
| 2 | Replace the boundary you don't control | 32–33 | what `AsyncMock` and `side_effect` do, and where to patch |
| 3 | The contract check: additive or breaking? | 38, 39 | how to classify a change before you make it |
| 4 | **Your capstone: tests, stress, ADR 0002** | 44 | — this is **Lab Steps 2–4**, tonight |
| 5 | Practice assignment | — | — take-home |

---

# Step 2 — Tests that never call the model (~35 min · Sunday evening)

Seven tests: two for the pipeline's retry, five for the API's contract. Every one replaces `ask_llm` with an `AsyncMock`, so they run in under a second, cost nothing and need no key.

## 2a — `pytest.ini` and `tests/` · 5 min

**1. What we're doing & why.** Tell pytest where the tests are, that the repo root is importable, and to run `async def` tests.

**2. Where we are now.** No `tests/`, no `pytest.ini`.

**3. What we're about to change.** Create `pytest.ini` at the repo root and an empty `tests/__init__.py`.

**4. Make the change.** Create `pytest.ini`:

```ini
[pytest]
asyncio_mode = auto
asyncio_default_fixture_loop_scope = function
pythonpath = .
testpaths = tests
```

Then:

```bash
mkdir -p tests
touch tests/__init__.py
```

**Reading it:** `asyncio_mode = auto` lets pytest-asyncio run every `async def test_...` without a decorator. `asyncio_default_fixture_loop_scope = function` gives each test its own event loop (and silences a warning). `pythonpath = .` puts the repo root on the import path, so `import src...` works from any test. `testpaths = tests` is where pytest looks.

## 2b — `tests/test_pipeline.py`: the retry · 10 min

**1. What we're doing & why.** Week 2's retry is your code, and it's the code that matters when the model misbehaves. Check both of its promises: it recovers from passing failures, and it gives up after three tries.

**2. Where we are now.** An empty `tests/`.

**3. What we're about to change.** Create `tests/test_pipeline.py` with two tests.

**4. Make the change.** Create `tests/test_pipeline.py`:

```python
"""The pipeline's retry behaviour, with the model call replaced: no network, no key, no waiting."""
from unittest.mock import AsyncMock, MagicMock, patch

import httpx
import pytest
from openai import APIConnectionError

from src.pipeline import pipeline
from src.pipeline.models import Answer, Question

ANSWER = Answer(question="What is RAG?", text="A stand-in answer.", cost_usd=0.00002, latency_s=0.5)


def connection_error(msg: str) -> APIConnectionError:
    """The error the OpenAI library raises when the network fails: one the pipeline retries."""
    request = httpx.Request("POST", "https://api.openai.com/v1/chat/completions")
    return APIConnectionError(message=msg, request=request)


async def test_retry_succeeds_after_two_failures():
    # arrange: two failures, then an answer; the backoff waits are skipped
    flaky = AsyncMock(side_effect=[connection_error("1"), connection_error("2"), ANSWER])
    with patch.object(pipeline, "ask_llm", flaky), patch.object(pipeline.asyncio, "sleep", AsyncMock()), \
            patch.object(pipeline, "log", MagicMock()):              # keep logs/pipeline.log for real runs
        # act
        ans = await pipeline.ask_llm_with_retry(Question(text="What is RAG?"))
    # assert
    assert ans.retries == 2
    assert flaky.call_count == 3


async def test_retry_gives_up_after_three_tries():
    broken = AsyncMock(side_effect=connection_error("down"))
    with patch.object(pipeline, "ask_llm", broken), patch.object(pipeline.asyncio, "sleep", AsyncMock()), \
            patch.object(pipeline, "log", MagicMock()):
        with pytest.raises(APIConnectionError):
            await pipeline.ask_llm_with_retry(Question(text="What is RAG?"))
    assert broken.call_count == 3
```

**Reading it line by line:**
- `connection_error(msg)` — builds the error the OpenAI library raises when the network fails, an `APIConnectionError`. Week 2's retry only retries errors like this one, so the tests must raise a real one; a plain `ConnectionError` would not be retried.
- `AsyncMock(side_effect=[connection_error("1"), connection_error("2"), ANSWER])` — a stand-in for `ask_llm` that raises on the first two calls and returns `ANSWER` on the third. A list in `side_effect` is played in order.
- `patch.object(pipeline, "ask_llm", flaky)` — swaps `ask_llm` **in the module where `ask_llm_with_retry` looks it up**, `src.pipeline.pipeline`, for the length of the `with` block. Patching it anywhere else leaves the real call in use.
- `patch.object(pipeline.asyncio, "sleep", AsyncMock())` — removes the 1 s and 2 s backoff waits, so the test takes milliseconds.
- `patch.object(pipeline, "log", MagicMock())` — the retries the test causes would otherwise be written to your real `logs/pipeline.log`, where Step 3 reads real ones.
- `ans.retries == 2` and `flaky.call_count == 3` — what the retry promises: two failures recorded, three calls made.
- `pytest.raises(APIConnectionError)` — the second test passes only if the error is raised after three calls, not swallowed.

## 2c — `tests/test_api.py`: the contract · 10 min

**1. What we're doing & why.** Check, from outside, what callers rely on: the exact JSON of `/ask_batched`, the streamed text of `/ask`, the 422s and `/health`. These are the tests ADR 0002 names in Step 4.

**2. Where we are now.** `tests/test_pipeline.py`.

**3. What we're about to change.** Create `tests/test_api.py` with five tests.

**4. Make the change.** Create `tests/test_api.py`:

```python
"""The public contract (ADR 0002), with the model call replaced: no network, no key."""
from unittest.mock import AsyncMock, MagicMock, patch

from fastapi.testclient import TestClient

from src.api import main
from src.api.main import app
from src.pipeline import pipeline
from src.pipeline.models import Answer

client = TestClient(app)
ANSWER = Answer(question="What is RAG?", text="RAG grounds answers in documents.", cost_usd=0.00002, latency_s=0.5)


def test_ask_batched_returns_the_contract():
    with patch.object(pipeline, "ask_llm", AsyncMock(return_value=ANSWER)):
        r = client.post("/ask_batched", json={"question": "What is RAG?"})
    assert r.status_code == 200
    assert r.json() == {"content": "RAG grounds answers in documents.", "cost_usd": 0.00002, "retries": 0}


def test_ask_streams_the_answer_text():
    # words is wrapped, not replaced: it still streams, and the test can see that /ask used it
    with patch.object(pipeline, "ask_llm", AsyncMock(return_value=ANSWER)), \
            patch.object(main, "words", MagicMock(side_effect=main.words)) as words:
        r = client.post("/ask", json={"question": "What is RAG?"})
    assert r.status_code == 200
    assert r.headers["content-type"].startswith("text/plain")
    assert r.text == "RAG grounds answers in documents."
    words.assert_called_once_with("RAG grounds answers in documents.")   # sent as a stream, not one body


def test_missing_question_is_422():
    r = client.post("/ask", json={})
    assert r.status_code == 422
    assert r.json()["detail"][0]["loc"] == ["body", "question"]


def test_empty_question_is_422():
    r = client.post("/ask_batched", json={"question": ""})
    assert r.status_code == 422
    assert r.json()["detail"][0]["type"] == "string_too_short"


def test_health_returns_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}
```

**Reading it line by line:**
- `TestClient(app)` — calls the app in-process, like Day 1 notebook §1's client: real HTTP requests and responses, no server.
- `ANSWER` — a Week 2 `Answer`, the shape `ask_llm` returns, so the API's translation is tested too.
- `r.json() == {"content": ..., "cost_usd": 0.00002, "retries": 0}` — the whole body, compared exactly: a renamed, missing or extra field fails this test.
- `r.text == "RAG grounds answers in documents."` — the streamed pieces join back into the exact answer.
- `patch.object(main, "words", MagicMock(side_effect=main.words))` — wraps `words` without replacing it: `side_effect` passes each call through to the real function, so `/ask` still streams, and the mock records the call. `TestClient` hands back the whole body at once, so the text alone can't show it was streamed; `words.assert_called_once_with(...)` can. If `/ask` stopped streaming, this test would fail.
- The two 422 tests need no patch: Pydantic refuses the request before any handler runs, so the model is never reached.

## 2d — Run the tests · 5 min

**1. What we're doing & why.** See all seven pass, then see one fail on purpose, so you know what a failure looks like.

**2. Where we are now.** Two test files.

**3. What we're about to change.** Nothing, then one line, then back.

**4. Make the change.** Run:

```bash
pytest
```

Then, in `src/api/main.py`, change `content: str` in the public `Answer` to `text: str` and change `content=a.text` to `text=a.text` in `ask_batched`, run `pytest` again, read the failure, and put both lines back.

**5. Run it.** Then in the Day 2 notebook run §0, set `RUN_CAPSTONE = True` in §4 and run **§4a**.

**6. What you should see.** From `pytest` *(the versions and the time may differ)*:

```
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
...
collected 7 items

tests/test_api.py .....                                                  [ 71%]
tests/test_pipeline.py ..                                                [100%]

============================== 7 passed in 0.75s ===============================
```

After the rename, the summary line reads `1 failed, 6 passed`, and the failure explains itself:

```
E         Left contains 1 more item:
E         {'text': 'RAG grounds answers in documents.'}
E         Right contains 1 more item:
E         {'content': 'RAG grounds answers in documents.'}
```

From §4a, with both lines put back, exactly apart from the time:

```
7 passed in …s
```

**7. What just happened.** Seven tests, no key, no network, under a second. The rename broke exactly the test that guards the contract: that's the test doing its job, and it's what a v2 would mean for every caller.

**Watch for.**
- `ModuleNotFoundError: No module named 'src'` → `pytest.ini` is missing or not at the repo root.
- `async def functions are not natively supported` / tests skipped → `asyncio_mode = auto` is missing, or pytest-asyncio isn't installed.
- A test hangs for seconds → `asyncio.sleep` isn't patched, or `ask_llm` was patched in the wrong module and the real call is being retried.

### ✅ Checkpoint 2

```bash
git add pytest.ini tests/
git commit -m "W3 Step 2: seven tests, no model calls"
```

---

# Step 3 — Stress the service (~35 min · Sunday evening)

Four scenarios against your **running** service (uvicorn in terminal 1), from Day 2 notebook §4b. The point is to measure, not to guess, and to write down what you found.

## 3a — Four bad requests · 5 min

**1. What we're doing & why.** Check that every malformed request is refused with a clear 422 and never costs a model call.

**2. Where we are now.** The service runs; the tests pass.

**3. What we're about to change.** Nothing in code.

**4. Make the change.** Run §4b's first cell.

**6. What you should see.**

```
empty body   422 missing
wrong field  422 missing
wrong type   422 string_type
broken JSON  422 json_invalid
```

**7. What just happened.** Empty body, wrong field name, wrong type and broken JSON are each refused, and the type names the reason. In terminal 1 each shows as `422 Unprocessable Entity`; none reached the pipeline, so `logs/pipeline.log` has no new lines.

## 3b — A 5,000-character question · 5 min

**1. What we're doing & why.** Find out what a very long input costs and how long it takes, before a user finds out for you.

**4. Make the change.** Run §4b's second cell, then ask a one-line question with `curl` (1e) to compare.

**6. What you should see** *(example)*

```
5,200 characters · status 200 · 3.4 s · cost $0.000210
```

**7. What just happened.** It works. Compare its cost with the one-line question's: the difference is almost all input tokens, which you pay for whether or not the answer is useful. There's no limit on question length yet: that's a decision for your notes.

## 3c — A disconnect mid-stream · 5 min

**1. What we're doing & why.** A user closes the browser tab halfway through an answer. The service must carry on serving everyone else.

**4. Make the change.** In terminal 2, stop a stream after three seconds, then check the service:

```bash
curl -sS -N --max-time 3 -X POST http://localhost:8000/ask -H "Content-Type: application/json" \
     -d '{"question": "Explain async in five sentences."}'
curl http://localhost:8000/health
```

**6. What you should see.** The first words of the answer, then curl's own message as it gives up, then the health check *(example — the words and the byte count differ)*:

```
Async lets a program start a task and keep working while it waits.curl: (28) Operation timed out after 3000 milliseconds with 66 bytes received
{"status":"ok"}
```

The stream starts only once the model has answered, so timing varies. If curl prints `(28)` with nothing before it, the model hadn't answered yet: run it again with `--max-time 5`. If the whole answer arrives with no `(28)`, it streamed within the time: ask for more sentences. Terminal 1 logs the `/ask` request as `200 OK` (the status is sent before the words) and no error.

**7. What just happened.** The client went away; the server stopped sending to it and kept running. Note what happened to the model call: it had already finished (and been paid for) before streaming started.

## 3d — Twenty requests, five at a time · 10 min

**1. What we're doing & why.** A little load: how long does each request take when five run together, and does anything fail?

**4. Make the change.** Run §4b's last cell.

**6. What you should see** *(example)*

```
20/20 succeeded in 9.8 s
latency p50 2.31 s · p95 3.62 s
other results: none
```

**7. What just happened.** Each request's latency includes the streaming (50 ms a word), so it's longer than Week 2's per-call latency. p50 and p95 are computed exactly as in Week 1. A `502` here means a model call failed: three times for a rate limit or the network, each retry a line in `logs/pipeline.log`; at once, with `not retried`, for anything that can't pass, such as a missing key.

## 3e — `docs/wk3-stress-notes.md` · 10 min

Create `docs/wk3-stress-notes.md` with this outline and fill every line with what you saw, numbers included:

```markdown
# Week 3 stress notes

## 1. Bad requests
- What I sent:
- What happened:
- What I'd change:

## 2. A 5,000-character question
- What I sent:
- What happened (status, seconds, cost, compared with a one-line question):
- What I'd change:

## 3. A disconnect mid-stream
- What I sent:
- What happened (curl, terminal 1, /health afterwards):
- What I'd change:

## 4. 20 requests, 5 at a time
- What I sent:
- What happened (succeeded, p50, p95, anything else):
- What I'd change:
```

### ✅ Checkpoint 3

```bash
grep "^## " docs/wk3-stress-notes.md
git add docs/wk3-stress-notes.md
git commit -m "W3 Step 3: stress notes"
```

The `grep` prints the four headings exactly:

```
## 1. Bad requests
## 2. A 5,000-character question
## 3. A disconnect mid-stream
## 4. 20 requests, 5 at a time
```

---

# Step 4 — ADR 0002: the API contract (~20 min · by Wednesday)

## 4a — The template · 2 min

**1. What we're doing & why.** Write down what callers may rely on and how it may change, as Week 1's ADR 0001 did for the capstone's framing.

**4. Make the change.** Run Day 2 notebook §4c. It writes `docs/adr/0002-api-contract.md` **only if the file doesn't exist**, so running it again never overwrites your edits.

**6. What you should see** (the first time)

```
wrote ../docs/adr/0002-api-contract.md
8 placeholders left to fill (Lab Step 4)
```

The template, in full:

```markdown
# ADR-0002: API Contract v1 — <Your Capstone Name>

- **Status:** Accepted
- **Date:** <YYYY-MM-DD>
- **Author:** <your name>

## Context

<2–3 sentences: who calls this API (the Streamlit UI today, other tools later) and why its shape must stay stable while the pipeline behind it changes.>

## Decision — contract v1

### `POST /ask` — the answer as a stream

| Request field | Type | Required | Rule |
|---|---|---|---|
| `question` | string | yes | at least 1 character |

Response: `text/plain`, streamed. All the chunks joined together are the full answer.

### `POST /ask_batched` — the answer as one JSON object

Request: the same as `/ask`.

| Response field | Type | Meaning |
|---|---|---|
| `content` | string | the answer |
| `cost_usd` | number | the cost of the model calls for this answer, from token usage |
| `retries` | integer | how many retries the answer needed (0 = first try) |

### `GET /health`

`200` with `{"status": "ok"}` while the service is up.

### Errors

| Status | When | Body |
|---|---|---|
| `422` | the request fails validation (missing, empty or non-string `question`, invalid JSON) | FastAPI's `{"detail": [...]}` |
| `502` | the model call failed on every try | `{"detail": "model call failed: …"}` (the error's type, e.g. `ConnectionError`) |

## Versioning rule

- **No new version** for additive changes: a new response field, a new endpoint, a different model or prompt, retry or logging changes.
- **A new version (v2)** for breaking changes: removing or renaming a field, changing a field's type, making an optional request field required, changing the error shape.
- **Semantic changes count as breaking:** a field that keeps its name but changes its meaning (for example `cost_usd` in cents) is a new version.
- <one sentence: how callers will be told, and how long v1 keeps working alongside v2.>

## Consequences

- **Positive:** <what a stable contract makes possible for your callers>
- **Negative / risks:** <what it costs you to keep it stable>

## Tests that secure this contract

- `tests/test_api.py::test_ask_batched_returns_the_contract`
- `tests/test_api.py::test_ask_streams_the_answer_text`
- `tests/test_api.py::test_missing_question_is_422`
- `tests/test_api.py::test_empty_question_is_422`
- `tests/test_api.py::test_health_returns_ok`

## Next week

<1–2 sentences: Week 4 adds new fields to `Answer` and streams from the model itself. Say why neither breaks contract v1.>
```

## 4b — Fill the eight gaps · 15 min

Every `<...>` is a placeholder. Replace each one:

1. **Your capstone's name**, in the title.
2. **Date.**
3. **Author.**
4. **Context** — who calls this API today (the UI, you with curl) and later (other tools), and why its shape must stay put while the pipeline changes.
5. **Versioning, how callers are told** — for example: v2 would be announced in the README and `/docs`, and v1 would keep working alongside it for at least two weeks.
6. **Consequences, positive.**
7. **Consequences, negative / risks** — for example: a field you regret can't simply be removed.
8. **Next week** — Week 4 adds new fields to `Answer` and streams from the model; say why neither breaks contract v1, using the versioning rule above it.

Check none are left:

```bash
grep -c "<" docs/adr/0002-api-contract.md
```

**What you should see:** `0`.

## 4c — Commit · 3 min

```bash
git add docs/adr/0002-api-contract.md
git commit -m "W3 Step 4: ADR 0002, API contract v1"
```

### ✅ Checkpoint 4

`ls docs/adr` lists `0001-capstone-framing.md` and `0002-api-contract.md`.

---

## Submit

Paste your **repository URL** into the cohort tracker, or the output of `git log --oneline` if your repo is local-only.

## Definition of done

- [ ] `src/api/__init__.py` and `src/api/main.py` with `/ask`, `/ask_batched` and `/health`; `ui/app.py`.
- [ ] `requirements.txt` as in 1a.
- [ ] Day 1 notebook §5's first cell matches 1g exactly.
- [ ] `pytest.ini`, `tests/__init__.py`, `tests/test_pipeline.py`, `tests/test_api.py`; `pytest` says `7 passed`.
- [ ] `docs/wk3-stress-notes.md` with all four sections filled, numbers included.
- [ ] `docs/adr/0002-api-contract.md` with no placeholders left.
- [ ] Repo URL (or `git log --oneline`) in the tracker.

---

# Troubleshooting

| Symptom | Likely cause → fix |
|---|---|
| `ModuleNotFoundError: No module named 'src'` (uvicorn) | Start uvicorn from the repo root |
| `ModuleNotFoundError: No module named 'src'` (pytest) | `pytest.ini` missing, or not at the repo root |
| `ModuleNotFoundError: No module named 'fastapi'` | `.venv` not active → `source .venv/bin/activate`; or Step 1a's install not run |
| `Error loading ASGI app` | `src/api/__init__.py` missing, or `src.api.main:app` mistyped |
| `[Errno 98] address already in use` | An old uvicorn is still running: Ctrl+C in its terminal |
| `422` on a request you think is fine | Read the body: `loc` names the field, `type` the rule. A missing `Content-Type: application/json` header is a common cause with curl |
| `502 {"detail":"model call failed: AuthenticationError"}` | The key isn't in this environment. Vocareum: open a new terminal. Own machine: `OPENAI_API_KEY=sk-...` in `.env` |
| `502 ... RateLimitError` | Too many requests at once: send fewer at a time, or wait a minute. (`batch_size` only affects the batch pipeline, not the API) |
| The UI says *Can't reach the API* | uvicorn isn't running on port 8000 |
| Tests skipped or `async def functions are not natively supported` | `asyncio_mode = auto` missing in `pytest.ini`, or pytest-asyncio not installed |
| A test takes seconds or calls the model | `ask_llm` patched in the wrong place: patch `pipeline.ask_llm` on `src.pipeline.pipeline` |
| The notebook runs your old code | Restart the kernel and run §0 again: Python imports a module once per kernel |

## Optional stretch goals

- Add a `max_length` to the public `Question` (say 2,000 characters) and a test for it. Is that an additive change or a breaking one? Check with Day 2 notebook §3's reasoning, then decide.
- Add a test that `/ask_batched` returns 502 when `ask_llm` always fails (patch `asyncio.sleep` too).
- Show the cost of each answer under it in the UI, using `/ask_batched`.

---

# Next — Week 4

**Week 4 — LLM App Foundations + Model Landscape.** Everything inside `/ask` changes: structured answers with confidence and sources, a `schema_version`, streaming from the model itself, and each answer saved. Contract v1 holds, and the seven tests you wrote tonight are how you'll know.
