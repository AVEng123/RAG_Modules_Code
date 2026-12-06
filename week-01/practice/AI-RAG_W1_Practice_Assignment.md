# Week 1 — Practice Assignment

**One question, many settings: the system prompt, temperature, and what the model remembers**
Take-home · self-paced · ~45 min (A ~20, B ~15, C ~10 stretch) · due before Wednesday

**Runs in:** `wk01_day1_hello_llm.ipynb`, §5 · **Prerequisite:** Lab Step 2 done (`src/hello_llm.py` exists, §4 runs with `RUN_CAPSTONE = True`) · **Cost:** under a cent.

---

## Why this matters

On Day 1 you changed one line, the system prompt, and the answer's voice changed while its facts stayed. This assignment makes that lesson yours: on a question about **your** corpus, through **your** `ask()`. It also answers two questions you'll meet again: how much does temperature really change, and what does the model know about a conversation? The habit is the one the programme runs on: **change one thing, keep everything else fixed, write down what moved.**

---

## Activity A · Four system prompts (~20 min)

### Step 1 · Choose your question (3 min)
In §5 set `MY_QUESTION` to a question someone would really ask about your corpus. Example for an HR-policies corpus:
```python
MY_QUESTION = "How many days of annual leave do new employees get?"
```
Keep this question for all three activities.

### Step 2 · Predict (2 min)
Before running, write one line: which of the four prompts (concise, new-starter guide, poet, impatient expert) will change the answer most, and what will stay the same in all four?

### Step 3 · Run Part A (5 min)
Run the Part A cell. It sends the same question four times, changing only the system prompt, and writes all four answers to `docs/runs/week1-practice.md`. It writes that file only if it doesn't exist yet, so running the cell again never erases what you've written; to start the file afresh, delete it first.

### See *(example — the answers are model-dependent; the last line is exact)*
```
--- A · concise
<one or two sentences>

--- B · new-starter guide
<plain words and an example>

--- C · poet
<four short rhyming lines>

--- D · impatient expert
<accurate, blunt, no pleasantries>

wrote ../docs/runs/week1-practice.md
```

### Step 4 · Write "What changed?" (10 min)
Open `docs/runs/week1-practice.md`. Under **What changed?**, replace the placeholder with 2–3 sentences:
- What stayed the same in all four answers?
- What changed most: length, vocabulary, tone, structure?
- When would you change the system prompt rather than the model, or rather than fine-tuning?

Look closely at one thing: the model hasn't read your corpus. If all four answers state a specific fact (a number of days, a limit), where did it come from? Note it.

---

## Activity B · Temperature (~15 min)

### Step 1 · Predict (2 min)
How many distinct answers out of three will you get at temperature 0? At 1.0?

### Step 2 · Run Part B (3 min)
Run the Part B cell: three calls at 0 and three at 1.0, same question, same system prompt.

### See *(example — the counts are model-dependent)*
```
temperature 0: 1 distinct answer(s) out of 3
   · <answer>
   · <answer>
   · <answer>
temperature 1.0: 3 distinct answer(s) out of 3
   · <answer>
   · <answer>
   · <answer>
```

### Step 3 · Read the answers, not just the count (10 min)
Add a section **Temperature** to `docs/runs/week1-practice.md` with:
- the two counts you got;
- whether the 1.0 answers differ in **content** (what is said) or only in **wording** (how it is said), with one example;
- which setting your capstone should use for answers you will test, and why — one sentence.

---

## Activity C · Stretch — what the model remembers (~10 min)

### Step 1 · Run Part C (3 min)
The cell asks your question, then a follow-up — *"Give one example of that."* — twice: once with the earlier turn included in `messages`, once alone.

### See *(example — both answers are model-dependent)*
```
with the earlier turn : <an example that fits your question>
alone                 : <a guess, or a request for more context>
```

### Step 2 · Explain it (7 min)
Add a section **Memory** to `docs/runs/week1-practice.md`: in 2–3 sentences, why the two answers differ, and which **Canvas field** in your ADR this decides.

---

## Submit

```bash
git add docs/runs/week1-practice.md
git commit -m "docs: Week 1 practice — system prompts, temperature, memory"
```

## What good looks like

- [ ] `MY_QUESTION` is about your corpus, not the default.
- [ ] Predictions written **before** running.
- [ ] *What changed?* names what stayed the same, not only what differed.
- [ ] The Temperature section separates content from wording, with an example.
- [ ] (Stretch) The Memory section names the Canvas field.

A worked solution is in `AI-RAG_W1_Practice_Assignment_Solution.md`. Try the assignment first.
