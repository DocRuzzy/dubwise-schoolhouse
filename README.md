# Dubwise Schoolhouse

Lessons for [Dubwise FM](https://github.com/DocRuzzy/dubwise-fm), the reggae and dub groovebox firmware for the
M-VAVE FM-1. They are written for a first-time owner who has never used a groovebox.

**Where it stands:** the plan is approved. Lesson 1 is written as the sample for the format.

| Path | What it is |
| --- | --- |
| `plan/LESSON-PLAN.md` | The twelve lessons: what each one teaches, what it depends on, and its challenge |
| `plan/checks/` | Simulator scripts that try each lesson's main moves, and `run.sh` to run them all |
| `lessons/` | One folder a lesson, and `FORMAT.md`, how a lesson is written |
| `docs/` | The built site. Don't edit it: `tools/make.py` makes it |
| `tools/` | The builder, and the site's style and fonts (Barlow, SIL Open Font License) |
| `FINDINGS.md` | What the lessons showed to be confusing or wrong in Dubwise |
| `host/` | The host character: his picture and notes (to come) |

## Building the site

```
git clone --recurse-submodules --branch v0.11.0-beta https://github.com/DocRuzzy/dubwise-fm
(cd dubwise-fm && ./build.sh --host)
tools/make.py --fm dubwise-fm      # performs every lesson in the simulator, then builds docs/
```

Needs Python 3.9 or later, a C compiler and ffmpeg. To publish it: Settings, Pages, "Deploy from a branch", `main`, `/docs`.
