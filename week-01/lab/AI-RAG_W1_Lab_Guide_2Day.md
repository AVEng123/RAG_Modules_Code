# Week 1 — Lab Guide (2-Day)

**AI Systems Thinking & Decision Frameworks**
Phase 1 · Foundations, Eval Literacy & System Design · OPENING WEEK

**Companion files:** deck `AI-RAG_W1_Deck_2Day.pptx` (51 slides) · notebooks `wk01_day1_hello_llm.ipynb` and `wk01_day2_measure_and_decide.ipynb` · no helper module this week

---

## What you'll be able to do by the end of this lab

1. Set up a capstone repository with secrets discipline in place from the first commit.
2. Write a first OpenAI call as `src/hello_llm.py` and explain every line.
3. Read a response object: the text, the finish reason, the token counts, and the cost.
4. Save model runs as evidence, with what produced them.
5. Frame your capstone with the seven-field Solution Framing Canvas and write it as ADR v1.

## How this week is organised

Every demo runs in a **Jupyter notebook — one per day**. Your capstone code lives in your repo's `src/` folder; the notebooks sit in `notebooks/` and import it. There is no helper module this week: every line of the call is written in the open, in the notebook and in your own file.

| When | In class | Your lab work | Time |
|---|---|---|---|
| **Day 1** (Sat) | Day 1 notebook §0–§3 on screen (~30 min) | Sandbox: start **Step 1** | 20 min |
| **Saturday evening** | — | Finish **Step 1** · **Step 2** `src/hello_llm.py` and three saved runs | ~55 min |
| **Day 2** (Sun) | Day 2 notebook §1–§3 on screen, inside the concept blocks | — | — |
| **Sunday evening** | — | **Step 3** ADR v1 | ~60 min |
| **Before Wednesday** | — | Practice assignment (Day 1 notebook §5) | ~45 min |

**API spend:** well under 10 cents per learner for the whole week, re-runs included. Every call uses `gpt-4o-mini`.

**If you must cut something,** this is the priority order: Step 1 → Step 2 → Step 3 → the practice assignment. Steps 1–3 are due before Wednesday, so you start Week 2 with a repo that works.

---

## Prerequisites checklist

- [ ] You can open **Vocareum** and start a Jupyter notebook and a terminal (Week 0).
- [ ] You were in Day 1, or watched the recording up to the *In the Lab* slide.
- [ ] A GitHub account helps but isn't required: your repo can stay local, and you submit `git log --oneline` instead of a URL.

## Finding things in Vocareum

1. Open **Vocareum** from the course menu → open the lab in a new window → **Week 1**.
2. The **Files** tab holds the two notebooks — the only two files this week.
3. Open a notebook by double-clicking it. Open a terminal with **File → New → Terminal**.
4. `OPENAI_API_KEY` is preset in Vocareum, and `openai` and `python-dotenv` are installed. Check the key in a terminal with `echo ${OPENAI_API_KEY:0:7}` — you should see `sk-...`.

## Files for this week

| File | Put it in your repo at | Used in |
|---|---|---|
| `wk01_day1_hello_llm.ipynb` | `notebooks/` | Day 1 demo · Step 2 (§4) · practice assignment (§5) |
| `wk01_day2_measure_and_decide.ipynb` | `notebooks/` | Day 2 demo · Step 3 (§3 writes the ADR template) |

That's all. `src/hello_llm.py` is the file you write in Step 2; this guide prints it in full. The ADR template is written for you by the Day 2 notebook and printed in Step 3a.

---

## How to read this guide

Every sub-step follows the same seven-beat shape, so you always know where you are:

1. **What we're doing & why** — the goal in plain language, before any code.
2. **Where we are now** — what your repo looks like at the start.
3. **What we're about to change** — the plan, in words.
4. **Make the change** — the exact code and commands, with line-by-line notes where useful.
5. **Run it** — the literal command or cell.
6. **What you should see** — the expected output. Blocks marked *(example)* show typical output: model wording, token counts and times will differ. Unmarked blocks are exact.
7. **What just happened** — what the output means and why it matters.

Where useful, a **Watch for** box lists the common ways the sub-step fails.

---

# Day 1 hands-on — the Day 1 notebook

Open `wk01_day1_hello_llm.ipynb` and run it top to bottom. Each section matches a block of slides:

| § | Topic | Slides | You should finish the section knowing… |
|---|---|---|---|
| 0 | Setup | 24 | your Python version is 3.10 or later and your key is set |
| 1 | One call, by hand | 25 | a call is a list of messages in, one response out |
| 2 | What came back | 26–27 | what `finish_reason` and the two token counts mean, and how to work out the cost |
| 3 | System prompt and temperature | 28 | that the system prompt changes the voice, not the facts; temperature 0 for anything you test |
| 4 | **Your capstone** | 29 | — this is **Lab Step 2**, tonight |
| 5 | Practice assignment | — | — take-home, see `AI-RAG_W1_Practice_Assignment.md` |

§0–§3 run without your repo. §4 and §5 need `src/hello_llm.py`, so they wait for Step 2.

---

# Step 1 — Set up your capstone repo (~30 min · Day 1 sandbox, finish Saturday evening)

You set up the home your capstone lives in for the whole programme. Three sub-steps: choose the corpus, create the repo with secrets discipline, add the skeleton.

## 1a — Choose your corpus · 5 min

**1. What we're doing & why.** Your capstone answers questions over a small, real set of documents. Choosing them now gives every later design decision something concrete to point at.

**2. Where we are now.** You may have an idea from Day 1 (slide 14), but nothing written down.

**3. What we're about to change.** Commit to one corpus, in one sentence. The four kinds from slide 14:

- **HR policies** — an employee handbook, a leave policy, a benefits guide.
- **Product manuals** — a small set of technical product PDFs.
- **Public regulatory PDFs** — a published regulation or guidance set.
- **Open-source project docs or wikis** — e.g. a library's tutorial pages.

The rule: **5 to 20 documents, and no real personal or confidential data.** If you'd hesitate to let a peer review it, swap it. The source must be reachable without a login.

**4. Make the change.** Write one sentence: the corpus and where it comes from. Example:

```
My capstone corpus: FastAPI documentation (5 pages: tutorial intro, dependencies,
security, testing, deployment). Source: https://fastapi.tiangolo.com/
```

Don't download anything yet.

**5. Run it.** Nothing to run: the sentence is the deliverable.

**6. What you should see.** One sentence, saved somewhere you'll find it. It goes into your README in 1c and your ADR in Step 3.

**7. What just happened.** You made the decision that shapes most of the others: what's easy and what's hard in your capstone depends on these documents. Writing it down means later decisions have an anchor.

**Watch for.**
- *"I can't choose between two."* → pick the one with **fewer** documents. A corpus can grow later; an over-ambitious one is hard to shrink.
- *"My corpus is confidential."* → swap it. Peers will read your repo at design reviews.

## 1b — Create the repository · 15 min

**1. What we're doing & why.** Create the folder and git history your capstone will live in. The `.gitignore` goes in **first**, because it's the promise that your API key never reaches GitHub.

**2. Where we are now.** No repo yet; a Vocareum terminal open in your home folder.

**3. What we're about to change.** Create a folder, initialise git on the `main` branch, add a `.gitignore`.

**4. Make the change.** In the terminal:

```bash
mkdir <your-name>-capstone           # e.g. priya-capstone
cd <your-name>-capstone
git init
git branch -M main                   # use 'main' as the default branch
```

Create `.gitignore` at the repo root with this content:

```
# Python
__pycache__/
*.pyc
.venv/
venv/
.ipynb_checkpoints/

# Secrets — never commit these
.env
.env.local
*.key

# OS
.DS_Store
```

**Reading this `.gitignore`:**
- `__pycache__/`, `*.pyc` — Python's compiled cache; not source code.
- `.venv/`, `venv/` — virtual environments; everyone builds their own.
- `.ipynb_checkpoints/` — Jupyter's autosave copies.
- `.env`, `.env.local`, `*.key` — **secrets**. Off Vocareum, your OpenAI key lives in `.env`. Never in a tracked file.
- `.DS_Store` — macOS folder metadata.

**5. Run it.**

```bash
git status
```

**6. What you should see.**

```
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore

nothing added to commit but untracked files present (use "git add" to track)
```

**7. What just happened.** You have an empty repo on `main` with one file, the `.gitignore`. Putting it in before anything else is the habit: no later file can leak a key by accident.

**(Optional) Push to GitHub.** After creating an empty repo at `github.com/<your-username>/<your-name>-capstone`:

```bash
git remote add origin git@github.com:<your-username>/<your-name>-capstone.git
git add .gitignore
git commit -m "chore: initialise repo with .gitignore"
git push -u origin main
```

If GitHub authentication isn't set up yet, skip this: a local repo is fine this week.

**Watch for.**
- `git status` says `master` → run `git branch -M main`.
- `Permission denied (publickey)` on push → your SSH key isn't on GitHub yet. Skip the push this week.

## 1c — Add the project skeleton · 10 min

**1. What we're doing & why.** Create the folders the capstone needs, so every file you make this week (and later) has an obvious home.

**2. Where we are now.** Only `.gitignore`.

**3. What we're about to change.** Add four folders and a README:

- `src/` — your capstone code (`hello_llm.py` arrives in Step 2).
- `notebooks/` — the weekly notebooks; they import from `src/`.
- `docs/adr/` — Architecture Decision Records (ADR v1 arrives in Step 3).
- `docs/runs/` — saved model runs (three arrive in Step 2).
- `README.md` — the front page of the repo.

**4. Make the change.** From the repo root:

```bash
mkdir -p src notebooks docs/adr docs/runs
touch src/.gitkeep notebooks/.gitkeep docs/adr/.gitkeep docs/runs/.gitkeep
```

Create `README.md` (fill the two `<…>`):

```markdown
# Capstone — <your capstone name>

A question-answering assistant over a small document corpus, built through the
*Agentic AI & RAG Engineering* programme.

## Corpus

<your sentence from Step 1a>

## Structure

- `src/` — the capstone's code
- `notebooks/` — the weekly notebooks, which import from `src/`
- `docs/adr/` — Architecture Decision Records, one per major design choice
- `docs/runs/` — saved model runs, as evidence

## Week 1

- [x] Repo and secrets discipline
- [ ] `src/hello_llm.py` and three saved runs (Lab Step 2)
- [ ] ADR v1 (Lab Step 3)
```

**Reading it:** the corpus sentence tells any reader the scope. The `.gitkeep` files make git track folders that are still empty (git doesn't track empty folders). The checklist is your progress bar for the week.

**5. Run it.**

```bash
find . -path ./.git -prune -o -print | LC_ALL=C sort
```

**6. What you should see.**

```
.
./.gitignore
./README.md
./docs
./docs/adr
./docs/adr/.gitkeep
./docs/runs
./docs/runs/.gitkeep
./notebooks
./notebooks/.gitkeep
./src
./src/.gitkeep
```

**7. What just happened.** The capstone has its shape. Each folder waits for something specific: `notebooks/` and `src/` for Step 2, `docs/runs/` for Step 2's three runs, `docs/adr/` for Step 3.

**Commit:**

```bash
git add .gitignore README.md src notebooks docs
git commit -m "feat: project skeleton (src, notebooks, docs/adr, docs/runs, README)"
```

### ✅ Checkpoint 1

- A repo `<your-name>-capstone` on `main`.
- `.gitignore` excludes `.env`, `__pycache__/`, `.venv/`, `.ipynb_checkpoints/`.
- `README.md` names your corpus.
- `src/`, `notebooks/`, `docs/adr/`, `docs/runs/` exist.

---

# Step 2 — Write `src/hello_llm.py` (~45 min · Saturday evening)

The call you saw in the Day 1 notebook, written by you as the capstone's first module, then imported from the notebook. Five sub-steps; take your time on 2c.

## 2a — Copy the notebooks into `notebooks/` · 5 min

**1. What we're doing & why.** The notebooks run from inside your repo, so they can import your code from `src/` and write runs into `docs/`.

**2. Where we are now.** The skeleton from Step 1; `notebooks/` holds only `.gitkeep`.

**3. What we're about to change.** Copy both Week 1 notebooks from the Vocareum **Files** tab into `notebooks/`.

**4. Make the change.** Copy `wk01_day1_hello_llm.ipynb` and `wk01_day2_measure_and_decide.ipynb` into `<your-name>-capstone/notebooks/` (drag them in the file browser, or `cp` in the terminal).

**5. Run it.** Open `notebooks/wk01_day1_hello_llm.ipynb` and run the **§0** cell.

**6. What you should see.** (your Python version may differ; it must be 3.10 or later)

```
Python     : 3.10.x ✓
OpenAI key : set ✓
Model      : gpt-4o-mini
```

**7. What just happened.** The notebook now runs from inside your repo. Its working folder is `notebooks/`, so the repo root is one level up, `..` — which is how §4 finds `src/` and `docs/`.

**Watch for.**
- `OpenAI key : MISSING ✗` → on Vocareum, restart the kernel (**Kernel → Restart**). Off Vocareum, see *Your own machine* in Troubleshooting.

## 2b — Create `src/hello_llm.py`: imports, `.env`, client · 5 min

**1. What we're doing & why.** Start the file with the settings and the client. The key is read from the environment, never written in code: that's the secrets discipline for the whole programme.

**2. Where we are now.** `src/` holds only `.gitkeep`.

**3. What we're about to change.** Create `src/hello_llm.py` with a docstring, two imports, `load_dotenv()`, two settings and the client. No call yet.

**4. Make the change.** Create `src/hello_llm.py` (in Jupyter: **File → New → Python File**, then rename) with exactly this:

```python
"""hello_llm.py — the capstone's first LLM call (Week 1).

Use it from a notebook in your repo's notebooks/ folder:

    import sys; sys.path.insert(0, "..")
    from src.hello_llm import ask, call

    ask("What is RAG in one sentence?")          # the answer text
    call("What is RAG in one sentence?")         # the whole response: text, finish reason, token usage

Week 2 builds the capstone's pipeline in `src/pipeline/` from the same call; this file stays as it is.
"""
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()           # reads OPENAI_API_KEY from a .env file if there is one; a key already set (Vocareum's) wins

MODEL = "gpt-4o-mini"
SYSTEM_PROMPT = "You are concise."

client = OpenAI()       # reads OPENAI_API_KEY from the environment: the key never appears in code
```

**Reading it line by line:**
- The **docstring** says what the file is and how to use it. Every module starts with one.
- `from dotenv import load_dotenv` and `load_dotenv()` — read `KEY=value` lines from a `.env` file, if one exists, into the environment. On Vocareum there's no `.env` and the key is already set, so nothing changes. A key that's already set always wins.
- `from openai import OpenAI` — the official SDK's client class.
- `MODEL = "gpt-4o-mini"` — the programme's default model, in one place. Change it here and every call changes.
- `SYSTEM_PROMPT = "You are concise."` — the default instruction for how the model behaves, also in one place.
- `client = OpenAI()` — the client finds `OPENAI_API_KEY` in the environment by itself. Passing the key as an argument would put it in code, which is what we're avoiding.

**5. Run it.** In the terminal, from the repo root:

```bash
python -c "import src.hello_llm as h; print('OK:', h.MODEL, '·', repr(h.SYSTEM_PROMPT))"
```

**6. What you should see.**

```
OK: gpt-4o-mini · 'You are concise.'
```

**7. What just happened.** Python imported your file as the module `src.hello_llm`: both imports worked, `load_dotenv()` ran, and the client was created, which means it found the key. Nothing has called the model yet.

**Watch for.**
- `openai.OpenAIError: Missing credentials…` (older SDKs say `The api_key client option must be set…`) → the key isn't in the environment. See Troubleshooting.
- `ModuleNotFoundError: No module named 'src'` → you're not in the repo root. `cd ~/<your-name>-capstone`.

## 2c — Write `call()` and `ask()` · 15 min

**1. What we're doing & why.** Two functions: `call()` sends one question and returns the **whole** response (you'll need the token counts for cost); `ask()` returns just the answer text. This is the same call as Day 1 notebook §1, now in your capstone.

**2. Where we are now.** `src/hello_llm.py` has the settings and the client, but no function.

**3. What we're about to change.** Append the two functions to the end of the file.

**4. Make the change.** Append:

```python


def call(question: str, system: str = SYSTEM_PROMPT, temperature: float = 0.0):
    """Send one question to the model. Returns the whole response object."""
    return client.chat.completions.create(
        model=MODEL,
        temperature=temperature,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": question},
        ],
    )


def ask(question: str, system: str = SYSTEM_PROMPT, temperature: float = 0.0) -> str:
    """Send one question to the model. Returns the answer text."""
    return call(question, system, temperature).choices[0].message.content
```

**Reading it line by line — the most important block in the file:**
- `def call(question: str, system: str = SYSTEM_PROMPT, temperature: float = 0.0):` — one required argument, the question; two optional ones with defaults. The `: str` and `: float` are type hints: they document the contract and don't change what runs.
- `client.chat.completions.create(...)` — the network call to the chat completions endpoint. Everything inside the brackets configures it.
- `model=MODEL` — the setting from 2b.
- `temperature=temperature` — 0 by default: the most likely answer each time. Your capstone uses 0 for anything you'll test or measure (slide 28).
- `messages=[...]` — the conversation: the **system** message says how to behave, the **user** message carries the question.
- `ask(...)` calls `call(...)` and pulls the text out: `choices[0]` is the first (and here only) candidate answer, `.message.content` its text.

**5. Run it.** In the terminal, from the repo root:

```bash
python -c "from src.hello_llm import ask; print(ask('Say hello in one sentence.'))"
```

**6. What you should see** *(example)*

```
Hello! How can I help you today?
```

**7. What just happened.** Your first call from your own code: the module built a two-message conversation, sent it to `gpt-4o-mini`, got a structured response back, and `ask()` returned its text. It cost a small fraction of a cent. You can explain every line of the file — that's the Week 1 promise.

**Watch for.**
- `openai.AuthenticationError` → the key is set but wrong. On Vocareum, restart the terminal; off Vocareum, check `.env`.
- `openai.RateLimitError` → wait 30 seconds and run again.
- It prints `None` → a `return` is missing. Compare your file with the block above.

## 2d — Import it in the notebook (§4) and say hello · 5 min

**1. What we're doing & why.** From now on the notebooks use **your** code. §4 imports `src/hello_llm.py` instead of writing its own client.

**2. Where we are now.** `src/hello_llm.py` works from the terminal. The Day 1 notebook's §4 is switched off (`RUN_CAPSTONE = False`).

**3. What we're about to change.** Switch §4 on.

**4. Make the change.** In `notebooks/wk01_day1_hello_llm.ipynb`, §4, set:

```python
RUN_CAPSTONE = True
```

**5. Run it.** Run §0, then the two §4 cells down to the hello.

**6. What you should see** *(example — the hello is model-dependent)*

```
model: gpt-4o-mini · system prompt: 'You are concise.'
Hello! It's nice to meet you.
```

**7. What just happened.** The notebook added the repo root (`..`) to Python's search path and imported `ask`, `call`, `MODEL` and `SYSTEM_PROMPT` from your module. The notebook is now a client of your capstone code, which is how every later week works.

**Watch for.**
- `ModuleNotFoundError: No module named 'src'` → the notebook isn't in your repo's `notebooks/` folder (2a).
- You edited `hello_llm.py` but the notebook uses the old version → **Kernel → Restart**, then run from §0. Python imports a module once per kernel.

## 2e — Save three runs from §4 · 15 min

**1. What we're doing & why.** Save three answers as evidence, each with what produced it: time, model, system prompt, token counts, finish reason. A saved run is one a reader can trust and you can compare with later.

**2. Where we are now.** §4 is on; `docs/runs/` holds only `.gitkeep`.

**3. What we're about to change.** Put three questions about **your** corpus into `QUESTIONS`, then run the cell that saves them.

**4. Make the change.** In §4, edit the list. Example for a FastAPI corpus:

```python
QUESTIONS = [                             # <- three questions about YOUR corpus
    "What is dependency injection in FastAPI?",
    "Why use Pydantic models to validate API requests?",
    "How does FastAPI handle async endpoints?",
]
```

**5. Run it.** Run the cell.

**6. What you should see.** With the default questions, exactly these names (yours are named after your own questions):

```
wrote ../docs/runs/01-what-is-rag-in.md
wrote ../docs/runs/02-why-might-an-llm.md
wrote ../docs/runs/03-name-three-uses-of.md
```

Each file looks like this *(example)*:

```markdown
# Run 01

- **When:** 2026-11-07 18:42 UTC
- **Model:** gpt-4o-mini-2024-07-18 · temperature 0
- **System prompt:** You are concise.
- **Tokens:** 23 in / 31 out · finish: stop

## Question

What is RAG in one sentence?

## Answer

Retrieval-augmented generation (RAG) combines a search over your documents with a language model, so answers are based on the retrieved text.
```

**7. What just happened.** Three calls through your own `call()`, three files. The header lines are what make a run evidence rather than a screenshot: anyone can see what produced the answer. Note that the model hasn't read your corpus — it answers from what it was trained on. Giving it your documents is what the capstone builds towards.

**Watch for.**
- A file with an unexpected name → the name comes from the first four words of the question. Rename the file if you like; keep the `01-`, `02-`, `03-` prefix.

### ✅ Checkpoint 2

```bash
git add src/hello_llm.py notebooks/ docs/runs/
git commit -m "feat: src/hello_llm.py, Week 1 notebooks, three saved runs"
git status --short          # prints nothing: everything committed, and no .env listed
```

- `src/hello_llm.py` with `call()` and `ask()`, written by you.
- Both notebooks in `notebooks/`; Day 1 §4 runs with `RUN_CAPSTONE = True`.
- Three runs in `docs/runs/`, about your own corpus.
- `.env` (if you have one) **not** in the commit.

---

# Day 2 in class — the Day 2 notebook demos

Day 2's notebook, `wk01_day2_measure_and_decide.ipynb`, runs on its own with its own copy of Day 1's call. With `RUN_CAPSTONE = True` in §0 it uses the `src/hello_llm.py` you wrote last night instead. The instructor runs it on screen inside the concept blocks; run it yourself afterwards from your `notebooks/` folder, with `RUN_CAPSTONE = True`.

| § | Topic | Slides | You should finish the section knowing… |
|---|---|---|---|
| 0 | Setup: Day 1's call, or your `src/hello_llm.py` | 32 | with `RUN_CAPSTONE = True`, your module imports |
| 1 | Two of the eight KPIs, measured | 36–37 | your cost per query and latency p50/p95, and what the other six KPIs need |
| 2 | When NOT to use AI, side by side | 38–39 | which boring tool wins for a lookup, an exact sum and a fresh fact, and why |
| 3 | Canvas → ADR | 44–46 | — this is **Lab Step 3**, tonight |

---

# Step 3 — Write ADR v1 (~60 min · Sunday evening)

Your first Architecture Decision Record: the Solution Framing Canvas from Day 2, written down for your capstone. It's the document a reviewer reads in two minutes to understand what you're building and why.

## 3a — Write the template with Day 2 notebook §3 · 5 min

**1. What we're doing & why.** Start from the same template as everyone else, so the structure is right and you spend the hour on decisions, not formatting.

**2. Where we are now.** `docs/adr/` holds only `.gitkeep`.

**3. What we're about to change.** Run the Day 2 notebook's §3 cell. It writes `docs/adr/0001-capstone-framing.md` **only if the file doesn't exist**, so it never overwrites your work.

**4. Make the change.** Open `notebooks/wk01_day2_measure_and_decide.ipynb`, set `RUN_CAPSTONE = True` in §0, and run §0, then §3. (With `False`, §3 only counts the template's placeholders and writes nothing.)

**5. Run it.** (the §3 cell)

**6. What you should see.**

```
wrote ../docs/adr/0001-capstone-framing.md
15 placeholders left to fill (Lab Step 3)
```

The file it writes:

```markdown
# ADR-0001: Capstone Framing — <Your Capstone Name>

- **Status:** Draft v1
- **Date:** <YYYY-MM-DD>
- **Author:** <your name>

## Context

<2–3 sentences: what problem this capstone solves, for whom, and why it matters to them.>

## Corpus

<one sentence: which documents (5–20, no real personal or confidential data) and where they come from.>

## Decision — Solution Framing Canvas

| Field | Your answer (one sentence each) |
|---|---|
| **Inputs** | <what the user sends: a question in plain language, a file, parameters> |
| **Tools** | <what the system can call: the LLM, later a retriever or a database> |
| **Memory** | <what it remembers between questions: nothing, this conversation, or more> |
| **Outputs** | <what it returns: an answer, its sources, a structured result> |
| **Autonomy level** | <where it sits on the spectrum (chatbot, Q&A app, workflow, agentic system) and why> |
| **Decision boundaries** | <what it may do on its own, and what it must refuse or hand to a person> |
| **Success metrics** | <which of the eight KPIs matter most for this capstone, and why> |

## Consequences

- **Positive:** <2–3 bullets: what this design makes possible>
- **Negative / risks:** <2–3 bullets: what is harder, costlier or riskier because of it>
- **To revisit:** <1–2 bullets: decisions you expect to change once the system has more parts>
```

**7. What just happened.** You have the skeleton of ADR v1: a header, Context, Corpus, the seven Canvas fields, and Consequences. Each `<…>` is one decision still to make; the cell counts them for you.

**Watch for.**
- `already there, not overwritten` → the file exists (perhaps from class). That's fine: the cell never replaces your work. Open it and carry on.

## 3b — Fill it in for your capstone · 45 min

**1. What we're doing & why.** Replace every `<placeholder>` with a decision. Expect thinking, not typing: if a field won't fit in one sentence, the decision isn't made yet.

**2. Where we are now.** The template, 15 placeholders.

**3. What we're about to change.** Every section, for **your** corpus. The example below is an HR-policies capstone, to show what a good answer looks like. Don't copy it; adapt it.

**4. Make the change.**

**Title, Status, Date, Author.** A specific name (`Capstone Framing — HR Policy Assistant`), `Draft v1`, today's date as `YYYY-MM-DD`, your name.

**Context** — *why does this need to exist, and for whom?*
> *Example.* Employees ask HR the same policy questions every week (leave, benefits, expense limits), and the answers are already in the handbook. An assistant that answers from the handbook, and says when it can't, saves HR time and gives employees an answer at any hour.

**Corpus** — your sentence from Step 1a.

**The seven Canvas fields** (one sentence each; slides 44–45):

- **Inputs.** *Example: a question in plain English, e.g. "How many sick days do I get in my first year?"*
- **Tools.** *Example: one call to `gpt-4o-mini` today; a retriever over the handbook once the system can search it.*
- **Memory.** *Example: none — every question stands alone in v1.*
- **Outputs.** *Example: a 2–4 sentence answer with the handbook section it came from.*
- **Autonomy level.** *Example: a Q&A app — it answers and never acts (slide 9).*
- **Decision boundaries.** *Example: it answers only from the handbook; anything else, or anything personal, it hands to HR.*
- **Success metrics.** Name KPIs from the eight (slide 36) and say why. *Example: task success rate (the answer is right), grounded response rate (it comes from the handbook, not invented), retrieval hit rate (it found the right section).*

**Consequences:**
- **Positive.** *Example: routine questions answered at any hour; honest "I can't answer that" instead of a guess.*
- **Negative / risks.** *Example: only as good as the handbook is current; one wrong answer can cost more trust than ten right ones earn.*
- **To revisit.** *Example: whether follow-up questions need memory; how a hand-off to HR works in practice.*

**5. Run it.** Re-run the Day 2 notebook's §3 cell.

**6. What you should see.**

```
already there, not overwritten: ../docs/adr/0001-capstone-framing.md
0 placeholders left to fill (Lab Step 3)
```

**7. What just happened.** Your design is now written down and versioned. When a later week asks you to choose — how to split documents, which model, when to refuse — you can check the choice against this file. It's v1, not final: you revise it at every design review.

**Watch for.**
- *"My Consequences are empty."* → the Canvas is too vague to have trade-offs. Make the fields more specific.
- *"I listed five tools."* → for v1 there's one, the LLM, and perhaps a retriever. Don't commit to tools you haven't built.
- *"My autonomy level depends on the day."* → pick the lowest level that solves the problem. Autonomy adds risk.
- *"Success metrics: accuracy."* → use the KPI names from the eight, so the design and the scoreboard match.

## 3c — Read it aloud and commit · 10 min

**1. What we're doing & why.** A design that sounds vague out loud is vague. Reading it is the cheapest review there is.

**2. Where we are now.** A filled ADR, 0 placeholders.

**3. What we're about to change.** Fix any sentence that hedges, then commit.

**4. Make the change.** Read the file aloud, slowly. Rewrite any sentence with "maybe", "might", "etc." or two ideas in one.

**5. Run it.**

```bash
git add docs/adr/0001-capstone-framing.md README.md
git commit -m "docs(adr): 0001 capstone framing — Solution Framing Canvas v1"
git log --oneline
```

Tick the last two boxes in your README before you commit.

**6. What you should see** *(example — your hashes differ)*

```
c41e9a2 docs(adr): 0001 capstone framing — Solution Framing Canvas v1
8b07d13 feat: src/hello_llm.py, Week 1 notebooks, three saved runs
2f5a6c0 feat: project skeleton (src, notebooks, docs/adr, docs/runs, README)
```

**7. What just happened.** Three commits, one per step. The repo now holds the week's three artefacts — working code, evidence, a written design — and its history shows how you got there.

### ✅ Checkpoint 3

- `docs/adr/0001-capstone-framing.md` with all seven Canvas fields filled and **0 placeholders**.
- Success metrics name KPIs from the eight.
- One commit for the ADR.

---

## Submit

If you pushed to GitHub in Step 1b, push this week's commits first:

```bash
git push
```

Then paste your **repository URL** into the cohort tracker. If the repo is local-only, paste the output of `git log --oneline` instead.

## Definition of done

- [ ] A repo `<your-name>-capstone` on `main`, with `src/`, `notebooks/`, `docs/adr/`, `docs/runs/`.
- [ ] `.gitignore` excludes `.env`, `__pycache__/`, `.venv/`, `.ipynb_checkpoints/`, `*.key`.
- [ ] `README.md` names your corpus.
- [ ] `src/hello_llm.py` with `call()` and `ask()`, written by you; Day 1 notebook §4 imports it.
- [ ] Three saved runs in `docs/runs/`, about your corpus.
- [ ] `docs/adr/0001-capstone-framing.md` filled in, 0 placeholders.
- [ ] Repo URL (or `git log --oneline`) in the cohort tracker.

---

# Troubleshooting

| Symptom | Likely cause → fix |
|---|---|
| `OpenAI key : MISSING ✗` in §0 | On Vocareum: **Kernel → Restart**, re-run §0; if still missing, open the lab again from the course menu. Own machine: see below |
| `openai.OpenAIError: Missing credentials…` (or `The api_key client option must be set…`) | `OPENAI_API_KEY` isn't in the environment when `hello_llm.py` is imported. Same fix as above |
| `openai.AuthenticationError` | The key is set but wrong or expired. Vocareum: reopen the lab. Own machine: check `.env` |
| `openai.RateLimitError` | Too many calls at once → wait 30 seconds and re-run the cell |
| `ModuleNotFoundError: No module named 'src'` | The notebook isn't in `notebooks/` inside your repo, or the terminal isn't in the repo root |
| `ModuleNotFoundError: No module named 'dotenv'`, `'openai'` or `'numpy'` | Own machine only: `pip install openai python-dotenv numpy` (or uncomment the `%pip` line in Day 1 §0) |
| `RuntimeError: src/hello_llm.py not found in ...` in Day 2 §0 | `RUN_CAPSTONE = True`, but Step 2 isn't done or the notebook isn't in your repo's `notebooks/`. The message names the folder it looked in |
| Day 2 §3 says `RUN_CAPSTONE is False: nothing written` | Set `RUN_CAPSTONE = True` in §0, run §0 again, then §3 |
| Edited `hello_llm.py`, notebook still runs the old code | **Kernel → Restart**, then run from §0 |
| `Python : 3.9.x ✗` | Use a Python 3.10+ kernel (Vocareum's default is 3.10) |
| A run prints `None` | `ask()` is missing its `return` |
| Day 2 §3 says `already there, not overwritten` | Expected after the first run: your file is safe |
| Placeholder count won't reach 0 | A `<…>` is left somewhere, often in the title or Date line → search the file for `<` |
| `git status` shows `.env` | `.gitignore` is missing the line or misnamed → fix it before any commit |
| `Permission denied (publickey)` on push | Skip the push this week; a local repo is fine |

**Your own machine (off Vocareum).** Python 3.10 or later; `pip install openai python-dotenv numpy`; create a file named `.env` at the repo root containing one line, `OPENAI_API_KEY=sk-...`; check `git status` doesn't list it. Restart the kernel after creating it.

## Optional stretch goals

- Add a `max_tokens` argument to `call()` and set it to 5: what does `finish_reason` say, and what happened to the answer?
- Ask one question your corpus can answer and one it can't. Save both as runs and note in your ADR's *To revisit* what the model did with the second.
- Time three `ask()` calls with `time.perf_counter()` and compare with your Day 2 latency numbers.

---

# Next — Week 2

**Week 2 — async Python and Pydantic.** The call in your `src/hello_llm.py` becomes the capstone's pipeline in `src/pipeline/`: many questions at once, with typed settings and retries. The pre-read (async Python) is on the course page. Bring anything you got stuck on this week: Week 2 opens with it.
