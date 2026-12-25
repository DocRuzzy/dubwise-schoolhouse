#!/usr/bin/env python3
"""Builds the Schoolhouse site, and checks every lesson against the Dubwise simulator while it does.

  tools/make.py --fm PATH_TO_DUBWISE_FM    run each lesson's script, take its pictures and sounds, build the pages
  tools/make.py                            build the pages only, from the pictures and sounds already taken
  add --pdf to either                      also make the printable lessons: one PDF a lesson, and all of them as a booklet

Lessons are lessons/NN-name/lesson.md (what the learner reads) and play.txt (the same steps, in the simulator's script
language). The site goes to docs/, ready for GitHub Pages. Needs Python 3.9 or later; --fm also needs git, ffmpeg and a
simulator built with ./build.sh --host. --pdf also needs Node with Playwright, and the Python packages segno (the QR
codes) and pypdf. A lesson stops the build if its script fails, if its steps and its script's
steps don't match, or if it shows a picture or sound that its script didn't make.
"""
import argparse
import html
import itertools
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs"
SITE = "https://docruzzy.github.io/dubwise-schoolhouse/"     # where the QR codes on the printed lessons lead
FIRMWARE = "https://docruzzy.github.io/dubwise-fm/"
BOOKLET = "dubwise-schoolhouse.pdf"
HOST = "Your host"          # the host's name goes here once his character sheet is approved
LINES = [("say", f"{HOST} says"), ("hands", "Your hands"), ("screen", "On the screen"), ("hear", "What you hear")]
FIELDS = {"say", "hands", "keys", "screen", "hear", "picture", "sound", "text", "do", "word", "include", "bar"}
BLACK_AFTER = [1, 2, 3, 5, 6, 8, 9, 10, 12, 13, 15]   # the FM-1's 11 black keys, each by the white key on its left


class Broken(Exception):
    pass


def text(s):
    """Plain text to HTML: [PLAY] is a control on the FM-1, [words](address) a link, **so** is strong."""
    s = html.escape(s, quote=False).replace("FM-1", '<span class="nb">FM-1</span>')     # (never split over two lines)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\[([^\]]+)\]", r"<kbd>\1</kbd>", s)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


def read_lesson(folder):
    """lesson.md: 'name: value' lines at the top, then '## heading' sections of 'name: value' lines."""
    head, sections = {}, []
    for n, line in enumerate((folder / "lesson.md").read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        if line.startswith("## "):
            sections.append((line[3:].strip(), []))
            continue
        name, sep, value = line.partition(":")
        if not sep or (sections and name not in FIELDS):
            raise Broken(f"lesson.md line {n}: not 'name: value': {line[:50]}")
        if name == "include":            # another file's lines, in place (lessons/NAME.md)
            for more in (folder.parent / f"{value.strip()}.md").read_text(encoding="utf-8").splitlines():
                a, _, b = more.partition(":")
                sections[-1][1].append((a, b.strip()))
        elif sections:
            sections[-1][1].append((name, value.strip()))
        else:
            head[name] = value.strip()
    steps = [h for h, _ in sections if h.startswith("Step ")]
    if [int(re.match(r"Step (\d+):", h).group(1)) for h in steps] != list(range(1, len(steps) + 1)):
        raise Broken("lesson.md: the steps aren't numbered 1, 2, 3 ...")
    for h, fields in sections:
        if h.startswith("Step ") and {k for k, _ in LINES} - {k for k, _ in fields}:
            raise Broken(f"lesson.md: '{h}' needs say, hands, screen and hear")
    in_script = re.findall(r"^# step (\d+)\b", (folder / "play.txt").read_text(encoding="utf-8"), re.M)
    if [int(x) for x in in_script] != list(range(1, len(steps) + 1)):
        raise Broken(f"play.txt marks steps {in_script}, lesson.md has {len(steps)}")
    return head, sections


def release(fm):
    """The Dubwise release the simulator was built from: its tag, or a stop if the checkout isn't at a release."""
    r = subprocess.run(["git", "-C", str(fm), "describe", "--tags", "--exact-match"], capture_output=True, text=True)
    if r.returncode:
        raise Broken(f"{fm} isn't checked out at a Dubwise release")
    return r.stdout.strip()


def perform(folder, fm):
    """Runs play.txt in the simulator, then its #wav checks; new pictures and sounds replace the lesson's media/."""
    script = folder / "play.txt"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        r = subprocess.run([str(fm / "app/build/host/dubwise_host"), str(script), str(tmp)],
                           capture_output=True, text=True)
        fails = [x for x in r.stdout.splitlines() if x.startswith("FAIL")]
        for name, checks in re.findall(r"^#wav (\S+) (.+)$", script.read_text(encoding="utf-8"), re.M):
            w = subprocess.run([sys.executable, "-I", str(fm / "tests/wavstat.py"), str(tmp / name), *checks.split()],
                               capture_output=True, text=True)
            if w.returncode:
                fails.append(f"FAIL sound {name}: {w.stdout.strip()} {w.stderr.strip()}")
        if r.returncode or fails:
            raise Broken("the simulator says no:\n  " + "\n  ".join(fails or [r.stdout[-400:] + r.stderr[-400:]]))
        media = folder / "media"
        shutil.rmtree(media, ignore_errors=True)
        media.mkdir()
        for f in sorted(tmp.glob("*.png")):
            subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), str(media / f.name)], check=True)   # (compressed)
        for f in sorted(tmp.glob("*.wav")):
            subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-map_metadata", "-1", "-b:a", "160k",
                            str(media / (f.stem + ".mp3"))], check=True)
        (media / "checked.json").write_text(json.dumps({"release": release(fm)}) + "\n")


def picture(folder, value):
    name, _, alt = (x.strip() for x in value.partition("|"))
    if not (folder / "media" / name).exists():
        raise Broken(f"no picture {name}: does play.txt take it?")
    return (f'<img class="screen" src="media/{html.escape(name)}" width="240" height="240" '
            f'alt="{html.escape(alt)}">')


def sound(folder, value):
    name, _, words = (x.strip() for x in value.partition("|"))
    if not (folder / "media" / f"{name}.mp3").exists():
        raise Broken(f"no sound {name}: does play.txt record it?")
    label = html.escape(words)
    return (f'<figure class="sound"><figcaption>{label}</figcaption><audio controls preload="none" '
            f'src="media/{html.escape(name)}.mp3" aria-label="{label}"></audio></figure>')


def keyboard(value):
    """The 27 keys, with the ones to press filled in: 'White 4, White 5' or 'Black 1'."""
    pressed = [x.strip() for x in value.split(",")]
    known = {f"White {i}" for i in range(1, 17)} | {f"Black {i}" for i in range(1, 12)}
    if set(pressed) - known:
        raise Broken(f"keys: no such key: {', '.join(sorted(set(pressed) - known))}")
    svg = ""
    for i in range(1, 17):
        on = f"White {i}" in pressed
        svg += f'<rect class="w{" on" if on else ""}" x="{(i - 1) * 20 + 1}" y="1" width="18" height="70" rx="3"/>'
        if on:
            svg += f'<text x="{(i - 1) * 20 + 10}" y="64">{i}</text>'
    for i, left in enumerate(BLACK_AFTER, 1):
        on = f"Black {i}" in pressed
        svg += f'<rect class="b{" on" if on else ""}" x="{left * 20 - 6}" y="1" width="12" height="42" rx="2"/>'
        if on:
            svg += f'<text class="small" x="{left * 20}" y="37">{i}</text>'
    return f'<svg class="keys" viewBox="0 0 320 72" role="img" aria-label="Keys to press: {", ".join(pressed)}">{svg}</svg>'


def bars(rows):
    """What to do on each beat, a row a bar: '4 | - | hold White 10 | crack! | let go', or '1-3 | play on'."""
    out = '<tr><th scope="col">Bar</th>' + "".join(f'<th scope="col">{b}</th>' for b in ("One", "Two", "Three", "Four")) + "</tr>"
    for row in rows:
        bar, *beats = (x.strip() for x in row.split("|"))
        if len(beats) not in (1, 4):
            raise Broken(f"bar: needs one cell or four: {row}")
        cells = "".join(f"<td>{'' if x == '-' else text(x)}</td>" for x in beats)
        if len(beats) == 1:
            cells = f'<td class="all" colspan="4">{text(beats[0])}</td>'
        out += f'<tr><th scope="row">{html.escape(bar.replace("-", " to "))}</th>{cells}</tr>'
    return f'<table class="bars">{out}</table>'


def section(folder, heading, fields):
    get = lambda k: [v for n, v in fields if n == k]
    pics = "".join(picture(folder, v) for v in get("picture"))
    kind, title = "more", html.escape(heading)
    m = re.match(r"Step (\d+): (.+)", heading)
    if m:
        kind, title = "step", f'<span class="n">{m[1]}</span> {html.escape(m[2])}'
    elif heading == "Now you try":
        kind = "try"
    body = ""
    for name, run in itertools.groupby((f for f in fields if f[0] in ("text", "do")), key=lambda f: f[0]):
        if name == "do":
            body += "<ol>" + "".join(f"<li>{text(v)}</li>" for _, v in run) + "</ol>"
        else:
            body += "".join(f"<p>{text(v)}</p>" for _, v in run)
    if get("word"):
        pairs = [v.partition("|") for v in get("word")]
        body += "<dl>" + "".join(f"<dt>{text(a.strip())}</dt><dd>{text(b.strip())}</dd>" for a, _, b in pairs) + "</dl>"
    for key, label in LINES:
        for v in get(key):
            drawn = "".join(keyboard(k) for k in get("keys")) if key == "hands" else ""
            body += f'<div class="line {key}"><h3>{label}</h3><p>{text(v)}</p>{drawn}</div>'
    if get("bar"):
        body += bars(get("bar"))
    body += "".join(sound(folder, v) for v in get("sound"))
    shape = " has-picture" if pics else ""
    if heading == "Start clean":        # folded away: only needed when the last player left things changed
        return f'<details class="more"><summary>{title}, and keep what\'s on it</summary><div class="words">{body}</div></details>\n'
    return f'<section class="{kind}{shape}"><h2>{title}</h2><div class="words">{body}</div>{pics}</section>\n'


def page(title, body, up):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
{body}<footer><p>These lessons are for <a href="{FIRMWARE}">Dubwise FM</a>, free firmware for the FM-1. It also has a
<a href="{FIRMWARE}manual/">manual</a> and a one-page <a href="{FIRMWARE}cheat/">cheat sheet</a>.</p></footer>
</body>
</html>
"""


def name_of(folder, head):
    """'Lesson 4: ...' for the folder 04-..., and the title alone for a page between two lessons (01a-...)."""
    number = folder.name.partition("-")[0]
    return f"Lesson {int(number)}: {head['title']}" if number.isdigit() else head["title"]


def pdf_of(folder):
    number, _, words = folder.name.partition("-")
    return f"lesson-{int(number)}.pdf" if number.isdigit() else f"{words}.pdf"


def rows_of(lessons, row):
    """The list of lessons: a page between two lessons has no number."""
    return "".join(f'<li{"" if folder.name.partition("-")[0].isdigit() else " class=\"between\""}>{row(folder, head)}'
                   f'<span>{text(head["idea"])}</span></li>\n' for folder, head in lessons)


def lesson_page(folder, head, sections, after, extra=""):
    """The lesson's page. extra goes in the header: the link to the PDF, or on paper the QR code."""
    rel = json.loads((folder / "media" / "checked.json").read_text())["release"]
    top = f"""<header class="top"><p><a href="../">All lessons</a></p>
<h1>{html.escape(name_of(folder, head))}</h1>
<p class="idea">{text(head["idea"])}</p>
<p class="checked">Checked against Dubwise {html.escape(rel)}, in the simulator.</p>{extra}</header>
<main>
<section class="start"><p><strong>At the end you can</strong> {text(head["can"])}.</p>
<p><strong>Before this:</strong> {text(head["needs"])}</p><p><strong>You need:</strong> {text(head["bring"])}</p></section>
"""
    return page(name_of(folder, head), top + "".join(section(folder, h, f) for h, f in sections)
                + after + "</main>\n", "../")


def index_page(lessons, pdf):
    rows = rows_of([(f, h) for f, h, _ in lessons], lambda f, h: f'<a href="{f.name}/">{html.escape(h["title"])}</a>')
    booklet = (f'<p class="print"><a href="{BOOKLET}">All the lessons, to print (PDF)</a></p>' if pdf else "")
    return page("Dubwise Schoolhouse", f"""<header class="top"><h1>Dubwise Schoolhouse</h1>
<p class="idea">Learn to play dub on the FM-1, one small idea at a time. You don't need to know anything yet.</p></header>
<main><ol class="lessons">
{rows}</ol>
{booklet}
<section class="more"><h2>No FM-1 yet?</h2><div class="words"><p>You can follow along in
<a href="https://docruzzy.github.io/dubwise-fm/emu/">the browser version of Dubwise</a>. It's the same instrument, played
with a mouse, a touch screen or your computer's keyboard.</p>
<p>Got an FM-1 without Dubwise? <a href="https://docruzzy.github.io/dubwise-fm/install/">Install it from your browser</a>.</p>
</div></section></main>
""", "")


def qr(folder):
    import segno
    url = f"{SITE}{folder.name}/"
    code = segno.make(url, error="m").svg_inline(scale=1, border=0, omitsize=True)
    return (f'<div class="qr">{code}<p><strong>Paper can\'t play sound.</strong> Point your phone at this square, and '
            f'every sound in this lesson is there.</p></div>')


def print_pdfs(jobs):
    """[(html file, pdf file)] through Chromium: Letter paper, with room to spare on A4."""
    subprocess.run(["node", str(ROOT / "tools/pdf.js"), *(str(x) for job in jobs for x in job)], check=True)


def make_pdfs(lessons):
    """One PDF a lesson, then the booklet: a cover with the page each lesson starts on, and every lesson after it."""
    from pypdf import PdfReader
    jobs = []
    for folder, head, sections in lessons:
        paper = OUT / folder.name / "print.html"
        made = lesson_page(folder, head, sections, "", qr(folder))
        paper.write_text(re.sub(r'href="\.\./(?=[0-9])', f'href="{SITE}', made), encoding="utf-8")      # (paper isn't next to the site)
        jobs.append((paper, OUT / folder.name / pdf_of(folder)))
    print_pdfs(jobs)
    at, pages_at, inside = 2, {}, ""
    for (folder, _, _), (paper, pdf) in zip(lessons, jobs):
        pages_at[folder] = at
        at += len(PdfReader(pdf).pages)
        whole = paper.read_text(encoding="utf-8")
        inside += ('<div class="lesson">' + whole[whole.index("<body>") + 6:whole.index("<footer>")]
                   .replace('src="media/', f'src="{folder.name}/media/') + "</div>")
        paper.unlink()
    rows = rows_of([(f, h) for f, h, _ in lessons], lambda f, h: f'{html.escape(h["title"])}<b>{pages_at[f]}</b>')
    book = OUT / "print.html"
    book.write_text(page("Dubwise Schoolhouse", f"""<header class="top cover"><h1>Dubwise Schoolhouse</h1>
<p class="idea">Learn to play dub on the FM-1, one small idea at a time. You don't need to know anything yet.</p></header>
<main><ol class="lessons">
{rows}</ol></main>{inside}""", ""), encoding="utf-8")
    print_pdfs([(book, OUT / BOOKLET)])
    book.unlink()
    pages = [p.extract_text() for p in PdfReader(OUT / BOOKLET).pages]
    if len(pages) != at - 1:
        raise Broken(f"the booklet has {len(pages)} pages, its cover says {at - 1}")
    print(f"ok      {BOOKLET} ({len(pages)} pages), and a PDF a lesson")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fm", type=Path, help="a dubwise-fm checkout at a release, with its simulator built")
    ap.add_argument("--pdf", action="store_true", help="also make the printable lessons")
    args = ap.parse_args()
    fm = args.fm
    bad, lessons = 0, []
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / "tools/site", OUT)
    (OUT / ".nojekyll").touch()
    folders = sorted((ROOT / "lessons").glob("[0-9][0-9]*-*"))
    for folder, following in zip(folders, folders[1:] + [None]):
        try:
            head, sections = read_lesson(folder)
            if fm:
                perform(folder, fm)
            after = (f'<p class="next"><a href="../{following.name}/">Next: '
                     f'{html.escape(name_of(following, read_lesson(following)[0]))}</a></p>\n' if following else "")
            made = lesson_page(folder, head, sections, after, args.pdf and
                               f'<p class="print"><a href="{pdf_of(folder)}">This page, to print (PDF)</a></p>' or "")
        except Broken as e:
            bad += 1
            print(f"BROKEN  {folder.name}: {e}")
            continue
        (OUT / folder.name).mkdir()
        (OUT / folder.name / "index.html").write_text(made, encoding="utf-8")
        shutil.copytree(folder / "media", OUT / folder.name / "media", ignore=shutil.ignore_patterns("*.json"))
        lessons.append((folder, head, sections))
        print(f"ok      {folder.name}" + (" (performed in the simulator)" if fm else " (pages only)"))
    (OUT / "index.html").write_text(index_page(lessons, args.pdf), encoding="utf-8")
    if args.pdf:
        make_pdfs(lessons)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
