
# python-sandbox

A lightweight sandbox for building **durable Python skill** (not just finishing courses).
The goal is long-term retention + the ability to explain and apply concepts under pressure.

This repo follows a simple loop:
**Study → Recall → Micro-lab → Wrap-up → Spaced reviews (Day+1, Day+7)**

Why this works (high level):
- **Retrieval practice** (recalling without notes) improves long-term retention more than rereading.
- **Spacing** (revisiting later) makes knowledge stick longer than cramming.
Sources:
- Roediger & Karpicke (testing effect): https://psychology.ecu.edu/wp-content/pv-uploads/sites/216/2019/03/Roediger-Karpicke-2006.pdf
- Cepeda et al. (spacing meta-analysis): https://augmentingcognition.com/assets/Cepeda2006.pdf


## Repo rules (keep this small)
- No big projects here.
- Every lab is **1 concept** and **<= 45 minutes**.
- Prefer simple scripts or tiny modules.
- If you add tests, keep them minimal and focused.


## Folder structure
python-sandbox/README.md
notes/retention_log.md spaced_reviews.md
labs/ 03_magic_methods/lab_01_str_repr.py lab_02_eq_lt.py lab_03_getattr_call.py 04_dataclasses/ lab_01_basic_dataclass.py lab_02_post_init.py lab_03_defaults_frozen.py
scratch/temp_experiments.py

- `notes/retention_log.md` is where recall notes go (short, searchable).
- `notes/spaced_reviews.md` is where you track Day+1 / Day+7.
- `labs/` contains your actual code.
- `scratch/` is for quick messy experiments (can be deleted anytime).


## The Retention Loop (do this after every study session)

### 1) Study (60–90 min)
Watch a chunk of the course (usually 2–4 videos or ~15–25 mins).

### 2) Recall (8–12 min, no notes)
Write answers from memory in `notes/retention_log.md`:

- What is the concept? (1–2 lines)
- Why does it exist? (purpose)
- When would I use it?
- 1–2 pitfalls / common mistakes
- Tiny example or pseudo-code

Important: The recall attempt is the training. It’s okay if it’s imperfect.

### 3) Micro-lab (25–45 min)
Create or update one small lab file in `labs/`.
Keep it minimal. Run it. If useful, add 1–2 asserts.

### 4) Wrap-up (2 min)
Add 2–4 bullets to the same log entry:
- what clicked
- what confused you
- one rule you want to remember

### 5) Spacing (2 min)
Add a short review task in `notes/spaced_reviews.md`:
- Day+1: 10–15 mins (rewrite from memory + rerun a variant)
- Day+7: 15–20 mins (rebuild from scratch or do a new variant)


## How to backfill logs (if you didn’t recall during the videos)
If you completed a chapter without recall notes:
- Do one “chapter recall” now:
  - write the key concepts you remember (no notes first)
  - then quickly check the course to fill missing gaps
- Add at least one micro-lab file so it becomes runnable knowledge.

This is still valuable. Then continue normally from the next chapter.


## Suggested daily minimum
- One retention loop session per day (90–150 mins total).
That’s enough to compound quickly without burnout.


## Quick start checklist (first time setup)
- [ ] Create folders: `notes/`, `labs/`, `scratch/`
- [ ] Create `notes/retention_log.md` and `notes/spaced_reviews.md`
- [ ] Add your first entry (Magic Methods) + at least 1 lab file
- [ ] Commit: "init python-sandbox structure + first retention logs"