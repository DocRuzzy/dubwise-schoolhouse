# Dubwise Schoolhouse

Lessons for [Dubwise FM](https://github.com/DocRuzzy/dubwise-fm), the reggae and dub groovebox firmware for the
M-VAVE FM-1. They are written for a first-time owner who has never used a groovebox.

**Where it stands:** the plan is approved. All twelve lessons are written, on the web and to print,
with a page on saving and loading after lesson 1.

| Path | What it is |
| --- | --- |
| `plan/LESSON-PLAN.md` | The twelve lessons: what each one teaches, what it depends on, and its challenge |
| `plan/checks/` | Simulator scripts that try each lesson's main moves, and `run.sh` to run them all |
| `lessons/` | One folder a lesson, and `FORMAT.md`, how a lesson is written |
| `docs/` | The built site. Don't edit it: `tools/make.py` makes it |
| `tools/` | The builder, and the site's style and fonts (Barlow, SIL Open Font License) |
| `FINDINGS.md` | What the lessons showed to be confusing or wrong in Dubwise |
| `host/` | The host character: his picture, `throwsome-drifter.jpg`, and `CHARACTER.md`, who he is (waiting for approval) |

## Building the site

```
git clone --recurse-submodules --branch v0.12.0-beta https://github.com/DocRuzzy/dubwise-fm
(cd dubwise-fm && ./build.sh --host)
tools/make.py --fm dubwise-fm --pdf      # performs every lesson in the simulator, then builds docs/
```

Needs Python 3.9 or later, a C compiler and ffmpeg. `--pdf` makes the printable lessons (`docs/dubwise-schoolhouse.pdf`,
and one PDF in each lesson's folder), and also needs Node with Playwright, and `pip install segno pypdf`. Leave it out and
the site has no PDFs.

To publish it: Settings, Pages, "Deploy from a branch", `main`, `/docs`.
