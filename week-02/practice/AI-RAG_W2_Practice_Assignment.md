# Week 2 — Practice Assignment

**Answers as they finish, a concurrency cap, and batch size on your capstone**
Take-home · self-paced · ~45 min (A ~20, B ~15, C ~10 stretch) · due before Wednesday

**Runs in:** `wk02_day2_pipeline.ipynb`, §7 · **Prerequisite:** run §0 and §4 first (A and B use §4's functions on the fake model); Part C also needs Lab Steps 2–3 · **Cost:** A and B are free; C makes about 60 real calls, about a third of a cent.

---

## Why this matters

`gather` waits for every call, then hands back the results in the order you asked. That is what a pipeline usually wants, but it hides the order in which calls really finish, and a batch always waits for its slowest call. This assignment shows both: `as_completed` gives you each answer the moment it's ready, and a `Semaphore` keeps a fixed number of calls in flight without waiting for a whole batch. The habit is the week's: **change one thing, measure, write down what moved.**

Write your answers in `docs/runs/week2-practice.md`.

---

## Part A · `as_completed`: answers in the order they finish (~20 min)

### Step 1 · Predict (3 min)
Six questions on the fake model, which takes a random 0.3–1.5 s per call. With `as_completed`, in what order will they print? With a 40% failure rate, which ones will print last?

### Step 2 · Run it (2 min)
Run the Part A cell. It runs the six questions twice: clean, then with `fail_rate=0.4`. Each line is printed the moment that answer arrives.

### See *(example — `h.seed(3)` makes the times repeat, but which question lands on which line can change from run to run)*
```
fail_rate=0.0
   0.4s  retries=0  Explain async and await in plain language.
   0.6s  retries=0  What is the difference between a chatbot and
   0.7s  retries=0  What is a Pydantic BaseModel and when would y
   1.0s  retries=0  Name three real-world uses of vector database
   1.0s  retries=0  What is retrieval-augmented generation in one
   1.1s  retries=0  Why might an LLM produce confident but incorr
fail_rate=0.4
   0.6s  retries=0  Name three real-world uses of vector database
   1.0s  retries=0  What is the difference between a chatbot and
   1.1s  retries=0  Explain async and await in plain language.
   2.7s  retries=1  What is retrieval-augmented generation in one
   3.0s  retries=1  What is a Pydantic BaseModel and when would y
   5.6s  retries=2  Why might an LLM produce confident but incorr
```
A question that fails every try prints `failed`.

### Step 3 · Explain it (15 min)
Under **Part A** in your notes, answer in 3–4 sentences:
- What does `as_completed` show that `gather` hides?
- Why do the retried questions arrive last? Use the waits (1 s, then 2 s) to explain the times you saw.
- Name one situation where you'd want `as_completed` and one where you'd want `gather`.

---

## Part B · A concurrency cap with `Semaphore` (~15 min)

### Step 1 · Predict (3 min)
Nine calls of exactly 0.5 s each, at most three running at a time. How long in total?

### Step 2 · Run it (2 min)
Run the Part B cell.

### See (exact to one decimal)
```
9 calls, 3 at a time: 1.5 s
```

### Step 3 · Compare with batching (10 min)
Under **Part B**, answer:
- Why 1.5 s? Show the arithmetic.
- Batches of 3 would give the same 1.5 s here. Describe a case where a semaphore beats batches of the same size. (Hint: what happens when one call in a batch takes 3 s?)
- Change the latency in the cell from `latency=0.5` to `latency=None` (random 0.3–1.5 s) and run it twice. Record both times.

---

## Part C (stretch) · Batch size on your capstone (~10 min)

### Step 1 · Run it
In the Part C cell set `RUN_PRACTICE_C = True` (with `RUN_CAPSTONE = True` from §6) and run it. It answers your questions three times, with batch sizes 1, 5 and 10. It doesn't save to the database.

### See *(example — real times vary)*
```
batch size  1: 20/20 answered in  23.4 s
batch size  5: 20/20 answered in   6.1 s
batch size 10: 20/20 answered in   3.9 s
```

### Step 2 · Recommend
Under **Part C**, write two sentences: which batch size would you keep in `settings.py`, and what would make you lower it?

---

## Submit

```bash
git add docs/runs/week2-practice.md
git commit -m "docs: Week 2 practice — as_completed, Semaphore, batch size"
```

## What good looks like

- [ ] Predictions written **before** running.
- [ ] Part A explains the late arrivals with the actual waits (1 s, 2 s), not just "because of retries".
- [ ] Part B shows the arithmetic and names a case where a semaphore beats a batch.
- [ ] (Stretch) Part C recommends a batch size with a reason.

A worked solution is in `AI-RAG_W2_Practice_Assignment_Solution.md`. Try the assignment first.
