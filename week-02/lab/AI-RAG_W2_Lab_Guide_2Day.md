# Week 2 — Lab Guide (2-Day)

**Python for AI Engineering: Pydantic, Async, and a Batch Pipeline**
Phase 1 · Foundations, Eval Literacy & System Design

**Companion files:** deck `AI-RAG_W2_Deck_2Day.pptx` (49 slides) · notebooks `wk02_day1_pydantic_and_async.ipynb` and `wk02_day2_pipeline.ipynb` · helper `wk02_helpers.py`

---

## What you'll be able to do by the end of this lab

1. Write Pydantic models with typed fields and `Field(...)` rules, and read a `ValidationError`.
2. Explain why async makes many network calls take the time of the slowest one, not the sum.
3. Run model calls in batches, retried with exponential backoff, with a failure counted instead of fatal.
4. Log every call as one JSON line.
5. Store every run and every answer in SQLite, with cost/query and latency p50/p95 on each run.
6. Use a coding assistant with a verification habit you can describe.

## How this week is organised

Every demo runs in a **Jupyter notebook — one per day**. They import `wk02_helpers.py`, which holds a **fake model**: free, no key, and it takes exactly the time you give it or fails exactly when you ask, so timing and failure are visible. Your capstone never uses the fake. The code you write this week lives in your repo's `src/pipeline/` and always calls the real model.

| When | In class | Your lab work | Time |
|---|---|---|---|
| **Day 1** (Sat) | Day 1 notebook §1–§6 on screen; a 20-minute sandbox | — | — |
| **Saturday evening** | — | **Step 1** your first models (checked by Day 1 §7) | ~40 min |
| **Day 2** (Sun) | Day 2 notebook §1–§5: three patterns, the live build ✍️, SQLite | — | — |
| **Sunday evening** | — | **Step 2** `pipeline.py` · **Step 3** the store and the real run (Day 2 §6) | ~100 min |
| **By Wednesday** | — | **Step 4** coding-assistant note · practice assignment (Day 2 §7) | ~20 + ~45 min |

**API spend:** under one cent for the lab, about a third of a cent more for the practice assignment's Part C. Every call uses `gpt-4o-mini`.

**If you must cut something,** this is the priority order: Step 1 → Step 2 → Step 3 → Step 4 → the practice assignment. Steps 1–3 are what Week 3 builds on.

---

## Prerequisites checklist

- [ ] Week 1 done: your repo has `src/hello_llm.py`, `notebooks/`, `docs/adr/0001-capstone-framing.md` and three runs in `docs/runs/`.
- [ ] `.env` is in `.gitignore` (Week 1, Lab Step 1b).
- [ ] The pre-read (async Python) skimmed: it helps if you've never written `async`.

## Finding things in Vocareum

1. Open **Vocareum** from the course menu → open the lab in a new window → **Week 2**.
2. The **Files** tab holds the two notebooks and `wk02_helpers.py` — the only three files this week.
3. Open a notebook by double-clicking it. Open a terminal with **File → New → Terminal**.
4. `OPENAI_API_KEY` is preset in Vocareum. Check it in a terminal with `echo ${OPENAI_API_KEY:0:7}` — you should see `sk-...`.

## Files for this week

| File | Put it in your repo at | Used in |
|---|---|---|
| `wk02_day1_pydantic_and_async.ipynb` | `notebooks/` | Day 1 demo · Step 1 check (§7) |
| `wk02_day2_pipeline.ipynb` | `notebooks/` | Day 2 demo · Steps 2–3 (§6) · practice (§7) |
| `wk02_helpers.py` | `notebooks/` (next to the notebooks) | imported by both notebooks |

That's all. Every file you write this week is printed in full in this guide.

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

**Terminal or notebook?** Terminal commands run from your repo root with the `.venv` active (Step 1a). In a notebook you `await` a coroutine directly; in a terminal command or script you wrap it in `asyncio.run(...)`. The code is the same either way (Day 1 notebook §5).

---

# Day 1 hands-on — the Day 1 notebook

Open `wk02_day1_pydantic_and_async.ipynb` and run it top to bottom. Each section matches a block of slides:

| § | Topic | Slides | You should finish the section knowing… |
|---|---|---|---|
| 0 | Setup | 3 | your key works and the helper imports |
| 1 | A basic model | 9 | what `model_dump()` returns, and why `"30"` became `30` |
| 2 | When bad data goes in | 10 | how to read a `ValidationError`: field, rule, input |
| 3 | Parsing a model's JSON | 11 | why a model's reply is checked before your code uses it |
| 4 | Sync vs async, timed | 14 | the sum vs the longest wait |
| 5 | Three keywords, `await` in a notebook | 15–17 | what a coroutine is, and `await` vs `asyncio.run` |
| 6 | Real calls in parallel | 19 | the same speed-up on the real model, and its cost |
| 7 | **Your capstone: check Lab Step 1** | 21 | — this checks **Lab Step 1**, tonight |

---

# Step 1 — Your first models (~40 min · Saturday evening)

You add the capstone's pipeline package and write its data shapes and settings as Pydantic models: the first models you write yourself.

## 1a — A virtual environment and `requirements.txt` · 10 min

**1. What we're doing & why.** From this week your capstone depends on several packages. `requirements.txt` lists them, and a virtual environment (`.venv`) keeps them for this project only, so every terminal command runs against the same versions. Week 3 adds to the same list, and every later week's terminal commands run in this `.venv`.

**2. Where we are now.** Your Week 1 repo, using Vocareum's Python directly.

**3. What we're about to change.** Create `requirements.txt`, create `.venv`, activate it, install.

**4. Make the change.** In a terminal at your repo root, create `requirements.txt` with exactly this:

```text
openai>=1.40
pydantic>=2.0
python-dotenv>=1.0
httpx>=0.27
numpy>=1.24
```

Then:

```bash
python3 -m venv .venv                 # creates the environment in .venv/ (Week 1's .gitignore already excludes it)
source .venv/bin/activate             # your prompt now starts with (.venv)
pip install -r requirements.txt
```

**Reading it:** `openai` is the SDK (with `AsyncOpenAI`); `pydantic` the models; `python-dotenv` loads `.env`; `httpx` is the async HTTP client underneath the SDK, used directly from Week 3; `numpy` computes the latency percentiles, as in Week 1 Day 2. Each `>=` sets the oldest version that works.

**5. Run it.**

```bash
python -c "import openai, pydantic, dotenv, httpx, numpy; print('OK · pydantic', pydantic.VERSION)"
```

**6. What you should see** *(example — your version numbers may differ; Pydantic must start with 2)*

```
OK · pydantic 2.14.1
```

**7. What just happened.** All five packages import inside `.venv`. Every new terminal needs `source .venv/bin/activate` once; when the prompt shows `(.venv)`, you're in. The notebooks keep Vocareum's kernel, which already has these packages.

**Watch for.**
- `ModuleNotFoundError` after a fresh terminal → you didn't activate. Run `source .venv/bin/activate`.
- `pydantic 1.x` → `pip install -U "pydantic>=2.0"`.

## 1b — The package skeleton, `.env` loading, and `.gitignore` · 5 min

**1. What we're doing & why.** Turn `src/` into a package that loads `.env` once, for every module, script and test; create `src/pipeline/`; and keep the files the pipeline writes (a database and logs) out of git.

**2. Where we are now.** `src/` holds `hello_llm.py`. No `src/__init__.py`, no `src/pipeline/`.

**3. What we're about to change.** Two `__init__.py` files and two `.gitignore` lines.

**4. Make the change.** Create `src/__init__.py`:

```python
"""The capstone package. Importing anything from src loads .env first, so every module (the API, the CLIs, the tests)
sees the same settings. A variable already set in the environment always wins over .env."""
try:
    from dotenv import load_dotenv
    load_dotenv()                       # finds .env in the repo root (or the nearest parent folder that has one)
except ImportError:                     # pip install python-dotenv, or set the variables in the environment
    pass
```

Create `src/pipeline/__init__.py`:

```python
"""The capstone's batch pipeline: typed models, settings, JSON logs, async calls, a SQLite store."""
```

Add two lines to the end of `.gitignore`:

```
# The pipeline's output: generated, not source
data/*.db
logs/
```

**Reading it:** an `__init__.py` makes a folder a package, and Python runs it the first time anything inside is imported. So `load_dotenv()` runs once, before any client is created, whichever module you import first. `src/hello_llm.py` keeps its own `load_dotenv()`; running it twice is harmless.

**5. Run it.**

```bash
python -c "import src, src.pipeline; print('packages ok')"
git check-ignore -v data/answers.db logs/pipeline.log
```

**6. What you should see** (the line numbers depend on your `.gitignore`)

```
packages ok
.gitignore:16:data/*.db	data/answers.db
.gitignore:17:logs/	logs/pipeline.log
```

**7. What just happened.** Both packages import, and git will ignore the database and the log before either exists. From now on `data/answers.db` stays on your machine and out of git.

## 1c — `models.py`: the shapes that flow through the pipeline · 10 min

**1. What we're doing & why.** Declare once what a question, an answer and a run summary look like. Every one is checked when it's created, so a negative cost or an empty question fails at the door.

**2. Where we are now.** `src/pipeline/` holds only `__init__.py`.

**3. What we're about to change.** Create `src/pipeline/models.py` with three models.

**4. Make the change.** Create `src/pipeline/models.py`:

```python
"""The shapes that flow through the pipeline. Every one is validated when it is created."""
from pydantic import BaseModel, Field


class Question(BaseModel):
    text: str = Field(min_length=1)


class Answer(BaseModel):
    question: str
    text: str
    cost_usd: float = Field(ge=0.0)
    latency_s: float = Field(ge=0.0)
    retries: int = Field(default=0, ge=0)


class RunSummary(BaseModel):
    started_at: float                       # Unix time when the run began
    elapsed_s: float = Field(ge=0.0)
    model: str
    n_questions: int = Field(ge=0)
    n_failed: int = Field(ge=0)
    n_retries_total: int = Field(ge=0)
    total_cost_usd: float = Field(ge=0.0)
    cost_per_query: float = Field(ge=0.0)   # KPI: mean cost of the answered questions
    latency_p50_s: float = Field(ge=0.0)    # KPI: median seconds per answer
    latency_p95_s: float = Field(ge=0.0)    # KPI: the time 95% of answers beat
```

**Reading it line by line:**
- `text: str = Field(min_length=1)` — a question can't be empty.
- `Answer` carries what the scoreboard needs: `cost_usd` (from token usage), `latency_s` (seconds the call took) and `retries`. `ge=0.0` means greater than or equal to 0: a negative cost or time is a bug, so it's refused.
- `retries: int = Field(default=0, ge=0)` — 0 unless the retry loop says otherwise.
- `RunSummary` is one row per run: how many questions, how many failed, retries, total cost, and the two Week 1 KPIs, **cost/query** (the mean) and **latency p50/p95**.

**5. Run it.** It's checked together with the settings in 1d.

## 1d — `settings.py`: typed settings with rules · 8 min

**1. What we're doing & why.** Every setting the pipeline uses in one validated object: the model, Week 1's system prompt and prices, batch size, number of tries, and where the files go. A bad value like `batch_size=0` fails here with a clear message, not later inside a loop.

**2. Where we are now.** `models.py` exists.

**3. What we're about to change.** Create `src/pipeline/settings.py`.

**4. Make the change.** Create `src/pipeline/settings.py`:

```python
"""Runtime settings, validated when they are created. Paths are relative to the repo root,
so the pipeline finds its files from a notebook in notebooks/ or a terminal at the root."""
from pathlib import Path

from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[2]          # src/pipeline/settings.py -> the repo root


class Settings(BaseModel):
    model: str = "gpt-4o-mini"
    system_prompt: str = "You are concise."
    temperature: float = Field(default=0.0, ge=0.0, le=2.0)
    price_in_per_1m: float = Field(default=0.15, ge=0.0)    # USD, gpt-4o-mini list price when written
    price_out_per_1m: float = Field(default=0.60, ge=0.0)   # check the OpenAI pricing page
    batch_size: int = Field(default=5, gt=0, le=20)
    max_tries: int = Field(default=3, ge=1, le=5)
    questions_csv: Path = ROOT / "data" / "questions.csv"
    db_path: Path = ROOT / "data" / "answers.db"
    log_path: Path = ROOT / "logs" / "pipeline.log"
```

**Reading it line by line:**
- `ROOT = Path(__file__).resolve().parents[2]` — the repo root, worked out from where this file is (`src/pipeline/settings.py` → up two folders). The paths below hang off it, so the pipeline finds `data/` from a notebook in `notebooks/` or a terminal at the root alike.
- `model`, `system_prompt`, `temperature` — Week 1's call, unchanged: `gpt-4o-mini`, `"You are concise."`, temperature 0.
- `price_in_per_1m`, `price_out_per_1m` — Week 1's prices, in one place. Prices change; when they do, change these two numbers.
- `batch_size: int = Field(default=5, gt=0, le=20)` — greater than 0, at most 20 (Day 1 §2).
- `max_tries: int = Field(default=3, ge=1, le=5)` — attempts per question, including the first.

**5. Run it.** Open `notebooks/wk02_day1_pydantic_and_async.ipynb` (copy the Week 2 notebooks and `wk02_helpers.py` into `notebooks/` first, from the Files tab). Run §0, set `RUN_CAPSTONE = True` in §7, and run §7.

**6. What you should see.**

```
model      : gpt-4o-mini · temperature 0.0 · batch_size 5 · max_tries 3
db_path    : data/answers.db
refused    : batch_size=0 · greater_than
refused    : temperature=3 · less_than_equal
Answer ok  : {'question': 'q', 'text': 'a', 'cost_usd': 4e-05, 'latency_s': 0.9, 'retries': 0}
refused    : cost_usd=-1 · greater_than_equal
```

**7. What just happened.** Your models import from your repo, the defaults are Week 1's, and three bad values are refused at the door: a batch size of 0, a temperature of 3, a negative cost. That's what the rules are for.

**Watch for.**
- `ModuleNotFoundError: No module named 'src'` → the notebook isn't in your repo's `notebooks/` folder.
- No `refused` line for `batch_size` → the `gt=0` rule is missing in `settings.py`.

## 1e — `logging_config.py`: one JSON line per event · 5 min

**1. What we're doing & why.** Every call the pipeline makes, every retry and every failure becomes one JSON line in `logs/pipeline.log`, so you can search and count them later.

**2. Where we are now.** Models and settings exist; nothing logs.

**3. What we're about to change.** Create `src/pipeline/logging_config.py`.

**4. Make the change.** Create `src/pipeline/logging_config.py`:

```python
"""One JSON record per log line, written to a file."""
import json
import logging
from pathlib import Path


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        return json.dumps({
            "ts": round(record.created, 3),     # Unix time the record was made
            "level": record.levelname,
            "msg": record.getMessage(),
            "logger": record.name,
        })


def get_logger(name: str = "pipeline", log_path: Path = Path("logs/pipeline.log")) -> logging.Logger:
    """The same logger every time it is called; the file handler is attached only once."""
    log = logging.getLogger(name)
    if log.handlers:
        return log
    log.setLevel(logging.INFO)
    Path(log_path).parent.mkdir(parents=True, exist_ok=True)
    handler = logging.FileHandler(log_path, encoding="utf-8")
    handler.setFormatter(JsonFormatter())
    log.addHandler(handler)
    return log
```

**Reading it:** `JsonFormatter.format` turns each log record into a JSON string: when (`record.created`, seconds since 1970), the level, the message and the logger's name. `get_logger` returns the same logger every time and attaches the file handler only once, so a line is never written twice. It creates `logs/` if it's missing.

**5. Run it.**

```bash
python -c "
from pathlib import Path
from src.pipeline.logging_config import get_logger
log = get_logger(log_path=Path('logs/pipeline.log'))
log.info('logger ready')
"
tail -n 1 logs/pipeline.log
```

**6. What you should see** *(example — the `ts` is the time you ran it)*

```
{"ts": 1793183961.277, "level": "INFO", "msg": "logger ready", "logger": "pipeline"}
```

**7. What just happened.** One JSON record in a file that git ignores. Day 2's live build shows the same formatter printing below a notebook cell.

### ✅ Checkpoint 1

```bash
git add requirements.txt .gitignore src/__init__.py src/pipeline/ notebooks/
git commit -m "W2 Step 1: pipeline package, models, settings, JSON logger"
git status --short          # nothing listed: logs/ is ignored, so is .venv/
```

- `src/pipeline/` with `__init__.py`, `models.py`, `settings.py`, `logging_config.py`.
- Day 1 notebook §7 prints the block in 1d.
- `.venv/`, `logs/` and `data/*.db` are ignored by git.

---

# Day 2 in class — the Day 2 notebook

| § | Topic | Slides | You should finish the section knowing… |
|---|---|---|---|
| 0 | Setup | 22 | the helper imports |
| 1 | Pattern 1 · `gather` | 26 | results come back in input order; time = the slowest call |
| 2 | Pattern 2 · batching | 27 | batch size trades speed against load |
| 3 | Pattern 3 · retry with backoff | 28 | three tries = two waits, 1 s then 2 s; a lasting failure is raised |
| 4 | The live build ✍️ | 32–38 | the four functions you write tonight, on the fake |
| 5 | SQLite in five lines | 42 | `?` placeholders, and asking the table a question |
| 6 | **Your capstone: the real run** | 43 | — **Lab Steps 2–3**, tonight |
| 7 | Practice assignment | — | — take-home |

---

# Step 2 — `pipeline.py` (~60 min · Sunday evening)

The four functions from the live build, in your repo, calling the real model: one call, retry, batches, and reading your questions.

## 2a — Your questions in `data/questions.csv` · 10 min

**1. What we're doing & why.** The pipeline answers whatever is in `data/questions.csv`. Questions about **your** corpus make every later number about your capstone.

**2. Where we are now.** No `data/` folder.

**3. What we're about to change.** Let the Day 2 notebook write 20 starter questions, then replace at least 10 of them with your own.

**4. Make the change.** Copy the Day 2 notebook into `notebooks/` if you haven't. Run §0, set `RUN_CAPSTONE = True` in §6, and run **only §6a** for now. Then open `data/questions.csv` and replace at least 10 rows (keep the `text` header) with questions a user would really ask about your corpus.

**5. Run it.** (§6a)

**6. What you should see.**

```
wrote ../data/questions.csv
20 questions
```

**7. What just happened.** A CSV with one column, `text`. The cell never overwrites the file once it exists, so your edits are safe if you run it again.

**Watch for.**
- A question containing a comma breaks the row → put it in double quotes, as any CSV editor does.
- Saved from Excel? Choose "CSV UTF-8". The pipeline reads the invisible mark Excel adds at the start of the file (Step 2d).

## 2b — One call: `ask_llm` · 20 min

**1. What we're doing & why.** Week 1's call, made async, timed and priced: the heart of the pipeline.

**2. Where we are now.** Models, settings and logger exist; no `pipeline.py`.

**3. What we're about to change.** Create `src/pipeline/pipeline.py` with the settings, the logger, the client and `ask_llm`.

**4. Make the change.** Create `src/pipeline/pipeline.py`:

```python
"""The capstone's batch pipeline (Week 2): Week 1's call, made async, retried, batched, logged and stored.

From a notebook in notebooks/:     run_id, summary = await run()
From a terminal at the repo root:  python -m src.pipeline.pipeline
"""
import asyncio
import csv
import time
from functools import lru_cache
from pathlib import Path

import numpy as np
from openai import APIConnectionError, AsyncOpenAI, InternalServerError, RateLimitError

from .logging_config import get_logger
from .models import Answer, Question, RunSummary
from .settings import ROOT, Settings

SETTINGS = Settings()
log = get_logger(log_path=SETTINGS.log_path)

# Failures that may not happen on the next try: the network (timeouts included), a rate limit, a server error.
# Anything else, such as a missing key or a bad request, fails the same way every time, so it isn't retried.
RETRYABLE = (APIConnectionError, RateLimitError, InternalServerError)


@lru_cache(maxsize=1)
def get_client() -> AsyncOpenAI:
    """One client for the whole run, created on first use (it reads OPENAI_API_KEY then).
    max_retries=0: the SDK would otherwise retry on its own, unlogged. Here every retry is ours, and logged."""
    return AsyncOpenAI(max_retries=0)


def cost_usd(tokens_in: int, tokens_out: int) -> float:
    """Week 1's formula: tokens in x input price + tokens out x output price."""
    return (tokens_in * SETTINGS.price_in_per_1m + tokens_out * SETTINGS.price_out_per_1m) / 1_000_000


async def ask_llm(q: Question) -> Answer:
    """One call: Week 1's model, system prompt and temperature, now async and timed."""
    t0 = time.perf_counter()
    resp = await get_client().chat.completions.create(
        model=SETTINGS.model,
        temperature=SETTINGS.temperature,
        messages=[
            {"role": "system", "content": SETTINGS.system_prompt},
            {"role": "user", "content": q.text},
        ],
    )
    ans = Answer(
        question=q.text,
        text=resp.choices[0].message.content or "",
        cost_usd=cost_usd(resp.usage.prompt_tokens, resp.usage.completion_tokens),
        latency_s=time.perf_counter() - t0,
    )
    log.info(f"asked: {q.text[:40]} ({ans.latency_s:.2f}s, ${ans.cost_usd:.6f})")
    return ans
```

**Reading it line by line:**
- `SETTINGS = Settings()` — one validated settings object for the module; `log` writes to `logs/pipeline.log`.
- `RETRYABLE` — the three kinds of failure that can pass if you wait: the network (timeouts included), a rate limit, a server error. Step 2c retries only these; Day 2 §3 shows why.
- `@lru_cache(maxsize=1)` on `get_client` — the client is created on the first call and reused after. Importing the module doesn't need a key, which Week 3's tests rely on.
- `AsyncOpenAI(max_retries=0)` — left to itself, the OpenAI library quietly retries a failed call twice before your code sees anything. Switching that off makes your retry the only one, so every retry is counted and logged.
- `cost_usd` — Week 1's formula, with the prices from the settings.
- `await get_client().chat.completions.create(...)` — the async version of Week 1's call: same model, same system prompt, temperature 0. `await` is what makes it happen.
- `time.perf_counter()` before and after gives the latency of this one call.
- The `Answer` is checked on creation; `resp.choices[0].message.content or ""` guards against an empty reply.

**5. Run it.** In the terminal (`.venv` active):

```bash
python -c "
import asyncio
from src.pipeline.pipeline import ask_llm
from src.pipeline.models import Question
a = asyncio.run(ask_llm(Question(text='What is RAG in one sentence?')))
print(a.text)
print(f'\${a.cost_usd:.6f} · {a.latency_s:.2f} s · retries {a.retries}')
"
tail -n 1 logs/pipeline.log
```

**6. What you should see** *(example)*

```
Retrieval-augmented generation (RAG) combines a search over documents with a language model, so answers draw on retrieved text.
$0.000022 · 0.84 s · retries 0
{"ts": 1793183966.047, "level": "INFO", "msg": "asked: What is RAG in one sentence? (0.84s, $0.000022)", "logger": "pipeline"}
```

**7. What just happened.** One real call through your own async code, priced from its token usage and logged as one JSON line. `asyncio.run` appears because this is a terminal command; in a notebook you'd write `await ask_llm(...)`.

**Watch for.**
- `RuntimeWarning: coroutine 'ask_llm' was never awaited` → `asyncio.run(...)` or `await` is missing.
- `openai.AuthenticationError` → the key isn't set in this terminal; see Troubleshooting.

## 2c — Retry and batches · 15 min

**1. What we're doing & why.** Day 2's patterns 2 and 3 around your call: survive a passing failure, report a lasting one, and never let one bad question sink the run.

**2. Where we are now.** `ask_llm` works.

**3. What we're about to change.** Append two functions to `pipeline.py`.

**4. Make the change.** Append to `src/pipeline/pipeline.py`:

```python
async def ask_llm_with_retry(q: Question, tries: int | None = None) -> Answer:
    """Up to `tries` attempts (default: the settings' max_tries), waiting 1 s, then 2 s, ... between them.
    Only RETRYABLE errors are retried; every error is logged and re-raised, so a failure is never silent.
    The answer's latency_s is what the user waited: every attempt and every pause."""
    tries = tries or SETTINGS.max_tries
    t0 = time.perf_counter()
    for attempt in range(tries):
        try:
            ans = await ask_llm(q)
        except RETRYABLE as exc:
            if attempt == tries - 1:
                log.error(f"gave up after {tries} tries: {q.text[:40]} ({exc!r})")
                raise
            log.warning(f"retry {attempt + 1} for: {q.text[:40]} ({exc!r})")
            await asyncio.sleep(2 ** attempt)
        except Exception as exc:
            log.error(f"not retried: {q.text[:40]} ({exc!r})")
            raise
        else:
            ans.retries = attempt
            ans.latency_s = time.perf_counter() - t0
            return ans
    raise RuntimeError("unreachable")


async def run_in_batches(questions: list[Question], batch_size: int | None = None
                         ) -> tuple[list[Answer], list[Question]]:
    """Each batch runs in parallel; a question that fails every try is kept aside, not fatal."""
    batch_size = batch_size or SETTINGS.batch_size
    answers: list[Answer] = []
    failed: list[Question] = []
    for i in range(0, len(questions), batch_size):
        chunk = questions[i : i + batch_size]
        log.info(f"batch {i // batch_size + 1}: {len(chunk)} questions")
        results = await asyncio.gather(*(ask_llm_with_retry(q) for q in chunk), return_exceptions=True)
        for q, r in zip(chunk, results):
            if isinstance(r, BaseException):
                failed.append(q)
            else:
                answers.append(r)
        await asyncio.sleep(0.1)                        # a short pause between batches
    return answers, failed
```

**Reading it line by line:**
- `tries = tries or SETTINGS.max_tries` — the settings decide unless a caller says otherwise.
- `except RETRYABLE as exc:` — only a failure that can pass gets another try. `if attempt == tries - 1: ... raise` — out of tries: log an `ERROR` and re-raise. A failure is never swallowed.
- `await asyncio.sleep(2 ** attempt)` — 1 s, then 2 s.
- `except Exception as exc:` — anything else (a missing key, a bad request) would fail the same way every time, so it's logged as `not retried` and raised at once, with its real message. Python checks the `except` clauses in order, so `RETRYABLE` errors never reach this one.
- `else:` — runs only when the `try` succeeded. `ans.retries = attempt` is 0 on the first try, 1 after one retry, and so on. `ans.latency_s` becomes the time since the first attempt began: what the user waited, failed attempts and pauses included.
- `{exc!r}` — the error with its type, such as `APIConnectionError('Connection error.')`, so the log says what kind of failure it was.
- `return_exceptions=True` — a question that fails every try comes back as its exception instead of stopping the batch; the loop files it under `failed`.
- `await asyncio.sleep(0.1)` — a short pause between batches.

**5. Run it.**

```bash
python -c "
import asyncio
from src.pipeline.pipeline import run_in_batches
from src.pipeline.models import Question
qs = [Question(text=t) for t in ['What is RAG?', 'What is an embedding?', 'What is a vector database?']]
answers, failed = asyncio.run(run_in_batches(qs))
print(len(answers), 'answered,', len(failed), 'failed')
for a in answers:
    print(f'{a.latency_s:.2f} s  retries={a.retries}  {a.question}')
"
```

**6. What you should see** *(example — the times vary)*

```
3 answered, 0 failed
1.12 s  retries=0  What is RAG?
0.87 s  retries=0  What is an embedding?
1.40 s  retries=0  What is a vector database?
```

**7. What just happened.** Three real calls in one batch, together. The whole command took about as long as the slowest call. Retries are 0 because nothing failed; Step 3 checks the retry path on purpose, without spending a call.

## 2d — Reading questions and summarising a run · 15 min

**1. What we're doing & why.** Read `data/questions.csv` into `Question`s, and roll a run's answers up into one `RunSummary` with the two KPIs.

**2. Where we are now.** The pipeline can answer a list of questions; nothing reads the CSV or summarises.

**3. What we're about to change.** Append two functions.

**4. Make the change.** Append to `src/pipeline/pipeline.py`:

```python
def load_questions(path: Path | None = None) -> list[Question]:
    """Read a CSV with a `text` column (default: data/questions.csv); blank rows are skipped.
    utf-8-sig also reads the invisible mark Excel puts at the start of a "CSV UTF-8" file."""
    path = path or SETTINGS.questions_csv
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if "text" not in (reader.fieldnames or []):
            raise ValueError(f"{path} needs a 'text' column; its header is {reader.fieldnames}")
        return [Question(text=row["text"].strip()) for row in reader if (row.get("text") or "").strip()]


def summarise_run(answers: list[Answer], n_questions: int, started_at: float, elapsed_s: float) -> RunSummary:
    """Roll the answers up into one row, with the two KPIs measured the way Week 1 did."""
    latencies = [a.latency_s for a in answers]
    return RunSummary(
        started_at=started_at,
        elapsed_s=elapsed_s,
        model=SETTINGS.model,
        n_questions=n_questions,
        n_failed=n_questions - len(answers),
        n_retries_total=sum(a.retries for a in answers),
        total_cost_usd=sum(a.cost_usd for a in answers),
        cost_per_query=float(np.mean([a.cost_usd for a in answers])) if answers else 0.0,
        latency_p50_s=float(np.percentile(latencies, 50)) if answers else 0.0,
        latency_p95_s=float(np.percentile(latencies, 95)) if answers else 0.0,
    )
```

**Reading it:** `csv.DictReader` reads each row as a dict keyed by the header, so `row["text"]` is the question; blank rows are skipped. `encoding="utf-8-sig"` also reads the invisible mark that Excel's "CSV UTF-8" format puts at the start of a file; without it the header would read as `\ufefftext` and every row would be skipped. A file with no `text` column is a clear `ValueError`, not zero questions. `summarise_run` computes cost/query as the mean cost of the answered questions and latency p50/p95 with `np.percentile`, exactly as Week 1 Day 2 did. `n_failed` is the questions that didn't come back.

**5. Run it.**

```bash
python -c "from src.pipeline.pipeline import load_questions; qs = load_questions(); print(len(qs), 'questions'); print(qs[0].text)"
```

**6. What you should see** (your count and first question)

```
20 questions
<your first question>
```

### ✅ Checkpoint 2

```bash
git add src/pipeline/pipeline.py data/questions.csv
git commit -m "W2 Step 2: async pipeline — ask_llm, retry, batches, summary"
```

---

# Step 3 — Store every run (~40 min · Sunday evening)

## 3a — `store.py`: runs and answers in `data/answers.db` · 15 min

**1. What we're doing & why.** Keep every run and every answer, so you can compare runs and ask questions of them later. SQLite is a whole database in one file, built into Python.

**2. Where we are now.** The pipeline answers and summarises; nothing is saved.

**3. What we're about to change.** Create `src/pipeline/store.py`.

**4. Make the change.** Create `src/pipeline/store.py`:

```python
"""The pipeline's store: one row per run, one row per answer, in data/answers.db."""
import sqlite3
import time
from pathlib import Path

from .models import Answer, RunSummary

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    started_at       REAL    NOT NULL,
    elapsed_s        REAL    NOT NULL,
    model            TEXT    NOT NULL,
    n_questions      INTEGER NOT NULL,
    n_failed         INTEGER NOT NULL,
    n_retries_total  INTEGER NOT NULL,
    total_cost_usd   REAL    NOT NULL,
    cost_per_query   REAL    NOT NULL,
    latency_p50_s    REAL    NOT NULL,
    latency_p95_s    REAL    NOT NULL
);
CREATE TABLE IF NOT EXISTS answers (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id      INTEGER NOT NULL REFERENCES runs(id),
    question    TEXT    NOT NULL,
    answer      TEXT    NOT NULL,
    cost_usd    REAL    NOT NULL,
    latency_s   REAL    NOT NULL,
    retries     INTEGER NOT NULL,
    created_at  REAL    NOT NULL
);
"""


def connect(path: Path) -> sqlite3.Connection:
    """Open the database (creating the file and both tables if needed)."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")              # an answer must belong to a run that exists
    con.executescript(SCHEMA)
    return con


def save_run(con: sqlite3.Connection, summary: RunSummary, answers: list[Answer]) -> int:
    """Insert the run and its answers in one transaction. Returns the new run's id."""
    with con:                                           # commits at the end, or rolls back on an error
        cur = con.execute(
            "INSERT INTO runs (started_at, elapsed_s, model, n_questions, n_failed, n_retries_total,"
            " total_cost_usd, cost_per_query, latency_p50_s, latency_p95_s)"
            " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (summary.started_at, summary.elapsed_s, summary.model, summary.n_questions, summary.n_failed,
             summary.n_retries_total, summary.total_cost_usd, summary.cost_per_query,
             summary.latency_p50_s, summary.latency_p95_s))
        run_id = cur.lastrowid
        now = time.time()
        con.executemany(
            "INSERT INTO answers (run_id, question, answer, cost_usd, latency_s, retries, created_at)"
            " VALUES (?, ?, ?, ?, ?, ?, ?)",
            [(run_id, a.question, a.text, a.cost_usd, a.latency_s, a.retries, now) for a in answers])
    return run_id
```

**Reading it line by line:**
- Two tables: `runs`, one row per run with the `RunSummary` fields, and `answers`, one row per answer with the `run_id` it belongs to.
- `PRAGMA foreign_keys = ON` — SQLite only enforces `REFERENCES runs(id)` when this is on, for each connection: an answer can then never point at a run that doesn't exist.
- `CREATE TABLE IF NOT EXISTS` — safe to run every time `connect` opens the file.
- `with con:` — the run and its answers are written in one transaction: all of it, or nothing if something fails halfway.
- `?` placeholders — the values travel separately from the SQL text, so a question containing a quote mark can never change the query (Day 2 §5).
- `executemany` — all the answers in one statement.

## 3b — `run()` and a terminal entry point · 10 min

**1. What we're doing & why.** One function that does the whole job: load, answer, summarise, store. And a `main()` so a terminal can run it too.

**2. Where we are now.** All the parts exist; nothing joins them.

**3. What we're about to change.** One import line and two functions in `pipeline.py`.

**4. Make the change.** In `src/pipeline/pipeline.py`, add this line under `from .settings import ROOT, Settings`:

```python
from .store import connect, save_run
```

Then append:

```python
async def run(questions: list[Question] | None = None) -> tuple[int, RunSummary]:
    """Load, answer, summarise, store. Returns the run's id in data/answers.db and its summary."""
    questions = load_questions() if questions is None else questions
    log.info(f"run start: {len(questions)} questions, settings {SETTINGS.model_dump(mode='json')}")
    started_at, t0 = time.time(), time.perf_counter()
    answers, failed = await run_in_batches(questions)
    if questions and not answers:                        # nothing to measure: save no misleading row
        raise RuntimeError(f"all {len(questions)} questions failed, so no run was saved; "
                           f"the reason is in {SETTINGS.log_path.relative_to(ROOT)}")
    summary = summarise_run(answers, len(questions), started_at, time.perf_counter() - t0)
    con = connect(SETTINGS.db_path)
    try:
        run_id = save_run(con, summary, answers)
    finally:
        con.close()
    log.info(f"run {run_id} saved: {summary.model_dump_json()}")
    return run_id, summary


def main() -> None:
    run_id, s = asyncio.run(run())
    print(f"run {run_id}: {s.n_questions - s.n_failed}/{s.n_questions} answered, {s.n_failed} failed, "
          f"{s.n_retries_total} retries, {s.elapsed_s:.2f}s")
    print(f"cost/query ${s.cost_per_query:.6f} · latency p50 {s.latency_p50_s:.2f}s · p95 {s.latency_p95_s:.2f}s")
    print(f"saved to {SETTINGS.db_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
```

**Reading it:** `run()` logs the settings it ran with, times the whole run, summarises, opens the database, saves, and always closes the connection (`finally`). If every question failed there is nothing to measure, so it saves no row and raises an error that points to the log: a run of 0/20 with a cost of $0.000000 would look like a perfect run. `main()` is what `python -m src.pipeline.pipeline` calls: `asyncio.run` once, at the top. The file now matches the one printed piece by piece above, top to bottom.

## 3c — The real run, from the Day 2 notebook · 10 min

**1. What we're doing & why.** Check the retry without spending anything, then run your questions for real and look at what was stored.

**2. Where we are now.** The package is complete.

**3. What we're about to change.** Nothing in code: run Day 2 notebook §6b–§6d.

**4. Make the change.** Restart the kernel (so it imports your finished files), run §0, then §6a–§6d with `RUN_CAPSTONE = True`.

**5. Run it.** (§6b, then §6c and §6d)

**6. What you should see.** §6b, exactly (it takes about 6 s: two retry waits, then three tries that never succeed):

```
fails twice, then answers : retries = 2
never answers             : 0 answered, 1 failed, run carried on
real ask_llm restored     : True
```

§6c and §6d *(example)*:

```
run 1: 20/20 answered · 0 failed · 0 retries · 6.8 s
cost/query $0.000031 · latency p50 1.21 s · p95 2.40 s
runs (newest first):
  id, questions, failed, retries, cost/query, p95 = (1, 20, 0, 0, 3.1e-05, 2.4)
answers in run 1:
  How many days of annual leave do new employee
    → It depends on your employer's policy; many companies offer 15–25 days, often prorated in the
```

**7. What just happened.** §6b put a stand-in where `ask_llm` is, so your real retry loop ran against failures you controlled, and put the real one back. That's the trick Week 3's tests use. §6c is the first real run of your capstone pipeline: every answer, and the run's cost/query and latency, are now rows in `data/answers.db`. Compare the latency p50 with Week 1's: the same call, so about the same. The answers to questions about your corpus are general, because the model hasn't read your documents yet. That's the honest baseline.

**Watch for.**
- `AttributeError: module 'src.pipeline.pipeline' has no attribute 'run'` → the kernel imported the file before Step 3b. Restart the kernel and run §0 again.
- `n_failed` above 0 on a real run → read the `ERROR` lines in `logs/pipeline.log`: `gave up after 3 tries` is a rate limit or the network; `not retried` names the real error.
- `RuntimeError: all 20 questions failed, so no run was saved` → the `not retried` lines in the log say why, usually `Missing credentials` (the key isn't set) or `AuthenticationError`.

## 3d — From the terminal, and the commit · 5 min

**1. What we're doing & why.** The same run as a program, the way a scheduled job would run it. A second run also gives the database two rows to compare.

**2. Where we are now.** One run in `data/answers.db`.

**3. What we're about to change.** Nothing in code.

**4. Make the change.** Nothing to edit.

**5. Run it.**

```bash
python -m src.pipeline.pipeline
git status --short
```

**6. What you should see** *(example — the run number is one more than your last)*

```
run 2: 20/20 answered, 0 failed, 0 retries, 7.10s
cost/query $0.000031 · latency p50 1.18s · p95 2.62s
saved to data/answers.db
```

`git status --short` lists only what you'll commit next: `M src/pipeline/pipeline.py` and `?? src/pipeline/store.py`, plus any notebook you ran since Checkpoint 1 (`M notebooks/...`). It never lists `data/answers.db` or `logs/`.

**7. What just happened.** The same code ran without a notebook. The database and the log are ignored by git: they're generated output, not source.

### ✅ Checkpoint 3

```bash
git add src/pipeline/store.py src/pipeline/pipeline.py notebooks/
git commit -m "W2 Step 3: store runs and answers in data/answers.db"
git status --short          # now nothing listed
```

- `src/pipeline/` has six files: `__init__.py`, `models.py`, `settings.py`, `logging_config.py`, `pipeline.py`, `store.py`.
- At least two runs in `data/answers.db`; §6b's three lines match exactly.

---

# Step 4 — One change with a coding assistant (~20 min · by Wednesday)

The deliverable is the **verification workflow you used**, not the feature.

## 4a — Pick a small change · 3 min

**1. What we're doing & why.** A change small enough to check line by line in ten minutes.

**2. Where we are now.** The pipeline works.

**3. What we're about to change.** Choose one:
- a `--limit N` option for `python -m src.pipeline.pipeline`, to answer only the first N questions;
- a line in `main()` printing the slowest question and its latency;
- a `--batch-size N` option that overrides the setting for one run;
- a `tokens_in` / `tokens_out` pair on `Answer` and in the `answers` table (careful: an existing `data/answers.db` already has the old table — what does your assistant do about that?).

**4. Make the change.** Write the choice at the top of `docs/lab2-assistant-notes.md` before you open the assistant.

**5–7.** Nothing to run yet. Deciding the scope first is what keeps the diff small.

## 4b — Use the assistant, with the five steps · 10 min

**1. What we're doing & why.** The habit from slide 44: **ask → read the diff → run it → check security → accept.**

**2. Where we are now.** A chosen change.

**3. What we're about to change.** Your pipeline, through the assistant.

**4. Make the change.** Ask for the change in one clear prompt. Read every changed line. Then:

**5. Run it.**

```bash
python -m src.pipeline.pipeline        # and your new option, if you added one
git diff --stat
```

**6. What you should see.** Your change working, nothing else changed: `git diff --stat` lists only the files you expected.

**7. What just happened.** You accepted only what you read and ran.

**Watch for.**
- A new line in `requirements.txt` you didn't ask for → question it before accepting.
- Changes outside the scope you wrote down → revert them.

## 4c — Write the note · 7 min

Create `docs/lab2-assistant-notes.md`:

```markdown
# Lab 2 — Coding-assistant verification note

## The change
<one paragraph: what, why, which files>

## The ask
<the prompt you sent>

## What it produced
<a short summary of the diff>

## What I verified before accepting
- Diff read: <what stood out>
- Run: <the command, and what you saw>
- Security: <new dependencies? secrets? unchecked input?>

## What I changed before committing
<anything you edited, or "nothing">
```

Fill it in honestly; the empty template is not the deliverable.

### ✅ Checkpoint 4

```bash
git add docs/lab2-assistant-notes.md src/
git commit -m "W2 Step 4: <your change> + assistant verification note"
```

---

## Submit

Paste your **repository URL** into the cohort tracker, or the output of `git log --oneline` if your repo is local-only.

## Definition of done

- [ ] `requirements.txt` and a `.venv` it installs into; `.gitignore` covers `.venv/`, `data/*.db`, `logs/`.
- [ ] `src/__init__.py` loads `.env`; `src/pipeline/` has `models.py`, `settings.py`, `logging_config.py`, `pipeline.py`, `store.py`.
- [ ] Day 1 notebook §7 matches 1d's block exactly.
- [ ] `data/questions.csv` with at least 10 questions about your corpus.
- [ ] Day 2 notebook §6b matches exactly; at least two runs in `data/answers.db`.
- [ ] `docs/lab2-assistant-notes.md` filled in.
- [ ] Repo URL (or `git log --oneline`) in the tracker.

---

# Troubleshooting

| Symptom | Likely cause → fix |
|---|---|
| `ModuleNotFoundError: No module named 'src'` | Terminal: not at the repo root. Notebook: not in `notebooks/` |
| `ModuleNotFoundError: No module named 'pydantic'` (terminal) | `.venv` not active → `source .venv/bin/activate` |
| `ModuleNotFoundError: No module named 'wk02_helpers'` | Copy `wk02_helpers.py` next to the notebooks |
| `RuntimeError: asyncio.run() cannot be called from a running event loop` | You're in a notebook: write `await ...` instead |
| `RuntimeWarning: coroutine '...' was never awaited` | A missing `await` (notebook) or `asyncio.run` (terminal) |
| `openai.OpenAIError: Missing credentials` or `AuthenticationError` | The key isn't in this environment. Vocareum: open a new terminal (or restart the kernel). Own machine: `OPENAI_API_KEY=sk-...` in `.env` at the repo root |
| `openai.RateLimitError` / `n_failed` > 0 | Too many at once → lower `batch_size` in `settings.py` to 3 and run again |
| `RuntimeError: all ... questions failed, so no run was saved` | Read the `not retried` lines in `logs/pipeline.log`: they carry the real error, usually the key |
| `ValueError: ... needs a 'text' column` | The CSV's first line must be `text` |
| The notebook runs your old code | Restart the kernel and run §0 again: Python imports a module once per kernel |
| `AttributeError: ... has no attribute 'run'` in §6c | Same: restart the kernel after Step 3b |
| `pydantic_core._pydantic_core.ValidationError` when creating `Settings` | A setting breaks its rule; the error names the field |
| `sqlite3.OperationalError: table runs has no column named …` | Your `data/answers.db` was made by an older `store.py`. It's generated: delete it and run again |
| `git status` lists `data/answers.db` or `logs/` | The two `.gitignore` lines from 1b are missing |

## Optional stretch goals

- Add a `--limit N` option and use it while you change code, to spend fewer calls.
- Store the run's settings (`SETTINGS.model_dump_json()`) in a column of `runs`, so every row records what produced it.
- Replace the retry loop with `tenacity` and write one paragraph on which you prefer.

---

# Next — Week 3

**Week 3 — FastAPI, a minimal UI, and tests.** A web API puts your `ask_llm` behind `/ask`, and tests check it by swapping `ask_llm` for a stand-in, as §6b did. The pre-read is on the course page. Bring anything you got stuck on: Week 3 opens with it.
