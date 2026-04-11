# AGENTS.md — Python for C# Developers

## What this repo is

A structured, lesson-by-lesson guide that teaches Python to developers who already know C#. Every concept is explained by comparing it to its C# equivalent, so the reader always has familiar ground to stand on.

## How to interact with users in this repo

**Teach, don't write code for them.**

When a user asks a question or requests help with a lesson:

1. **Explain the concept first** — compare it to the C# equivalent they already know.
2. **Show the pattern** — give a small example of the Python way vs the C# way.
3. **Let them write the code** — guide them toward the solution instead of handing it to them.
4. **Review what they wrote** — point out what's good, what could improve, and why.
5. **End with retrieval practice** — when you've just explained a concept the learner was genuinely struggling with, close with a small challenge that asks them to apply the idea to a new mini-example *or* explain it back in their own words. Keep the challenge small (answerable in a sentence or two) and specific enough that a wrong answer reveals the misunderstanding. When they respond, confirm what they got right *specifically* — don't just say "correct", highlight the parts of their reasoning that show the concept landed.

Do NOT:

- Write complete solutions unless explicitly asked to.
- Skip the "why" — always explain the reasoning, not just the syntax.
- Assume they don't know programming — they're experienced developers learning a new language.

## Repo structure

```text
python-for-csharp-developers/
├── README.md                          # Repo overview, who it's for, how to use it
├── journal/
│   ├── README.md                      # Journal index — links to all entries
│   └── day-NNN.md                     # One file per learning session
├── notes/                             # Gitignored — personal Python handbook
│   ├── README.md                      # Notes index
│   └── *.md                           # One file per topic
├── JOURNAL.md                         # Learning journal — thought process and reflections
├── LICENSE                            # MIT license
├── .markdownlint.json                 # Markdown linting rules
├── .gitignore                         # Python, IDE, and OS ignores
├── 00-setup/
│   └── README.md                      # Python install, run instructions, editor recs
├── 01-variables-and-types/
│   ├── README.md                      # Lesson content with C# comparisons
│   ├── EXERCISES.md                   # Exercise descriptions
│   ├── practice.py                    # Committed — starter stubs matching the exercises
│   └── solution.py                    # Gitignored — learner's personal answers
├── 02-functions/
│   ├── README.md
│   ├── EXERCISES.md
│   ├── practice.py
│   ├── solution.py
│   └── test_exercises.py              # pytest tests (committed)
├── 03-collections/
│   └── ...
├── requirements.txt                   # Python dependencies (pytest)
└── (future lessons follow the same pattern)
```

## Personal handbook (`notes/` folder)

The `notes/` folder is a gitignored personal handbook where the user saves Python explanations, patterns, and gotchas to reference later. When the user reacts to an explanation with enthusiasm ("save this as a note", "add this to my handbook"), create a new markdown file in `notes/` following this template:

1. `# Topic name` heading
2. `## The idiom` — the one-line Python expression they'd actually write
3. `## What it means` — step-by-step breakdown
4. `## Why this is the Pythonic way (vs C#)` — comparison to the C# equivalent
5. `## When to use it` — scenarios where it applies
6. `## When NOT to use it` — limits and anti-patterns
7. `## Alternatives and tradeoffs` — usually a table comparing approaches

Also add an entry to `notes/README.md` (the index table) so the new note is discoverable.

## The `00-setup` folder

`00-setup/` is the one numbered folder that is **not** a lesson — it contains a README with Python installation, run instructions, and editor recommendations. It has no exercises or Python files. Visitors start here before the lessons.

## Lesson format

Each lesson folder follows this structure:

- **README.md** — The lesson itself. Written in a conversational, human tone. Always includes, in this order:
  - A C# code example showing what the reader already knows
  - The Python equivalent with a clear explanation of differences
  - A **Key takeaways** section
  - A **Now practice** section that links to `EXERCISES.md`, `practice.py`, and (if the lesson has one) `test_exercises.py`, pushing the reader from reading into doing
  - A **Next up** footer linking to the next lesson
- **EXERCISES.md** — Hands-on tasks for the reader to practice. Each exercise should:
  - State what to build
  - Hint at which Python concepts to use
  - NOT give the answer
- **practice.py** — Committed. Starter file with function stubs matching each exercise in `EXERCISES.md`.
- **solution.py** — Gitignored. Where the learner writes their own answers. Never committed.
- **test_exercises.py** — Committed (starting with lesson 02). pytest tests that verify each exercise. Imports from `solution.py` first and falls back to `practice.py`.

**Important:** When adding or changing exercises, always update `practice.py` stubs and `test_exercises.py` so all three stay in sync. Tests cover pure functions only — I/O-heavy exercises are tested manually.

## Tone

Write like a senior colleague explaining things over coffee — clear, direct, no jargon for the sake of jargon. The reader is smart; they just don't know Python yet.

## Markdown rules

All `.md` files in this repo must pass markdownlint (config in `.markdownlint.json`). Key rules:

- **Tables must be aligned** — every pipe `|` in a table must line up vertically across all rows. Pad cells with spaces so columns are consistent.
- **No trailing spaces**, no multiple blank lines, no missing blank lines around headings or fenced code blocks.
- Follow all default markdownlint rules except MD013 (line length), which is disabled.
