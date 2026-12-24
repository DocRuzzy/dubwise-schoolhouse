# Findings

Things in Dubwise that the lessons showed to be confusing or wrong, for the firmware's owner to take back to
dubwise-fm. Nothing here has been changed there.

All seen in the simulator on **v0.11.0-beta**, not on a real FM-1.

The answers are in dubwise-fm's `docs/schoolhouse-questions.md` (2026-12-24). "Fixed" below means fixed on dubwise-fm's
main, for the release after v0.11.0-beta.

## Behaviour

### 1. Browsing riddims can lose your own steps for good

**Fixed. A run of riddims now undoes in one step, and the work before it is still there.**

- **Do this:** new project, SEQ, White 3 to add a kick. Turn KNOB 4 through 12 riddims in one go. Press HOME + REC to undo.
- **Expected:** back to your own pattern, since a knob's turning is one undo step.
- **Happens:** one undo stops at a riddim passed on the way, the next says NOTHING MORE, and the added kick is gone. The
  same happens with 38 clicks. Undoing a single click works.
- **Likely cause (from reading `app/undo.c`, not proven):** the history holds 1,024 changes, and a run of riddims
  overflows it.
- **Lessons affected:** 6.

### 2. Rewinding while recording a song throws the take away

**Changed. The take still starts again, but HOME + REC now brings the first one back.**

- **Do this:** press REC on the desk, press PLAY, dub for eight bars, press HOME + PLAY (the rewind), play a bar or two
  more, stop, press REC.
- **Expected:** the take is kept, or at least undo brings it back.
- **Happens:** the song is now only the 2 bars after the rewind, and HOME + REC doesn't bring the longer take back.
- **Why it matters:** a rewind is just what an excited player does in the middle of a good dub.
- **Lessons affected:** 10 and 12.

### 3. The screen reader says MUTE LEAD when the lead isn't muted

**Fixed. It now ends by saying KEYS NOT MUTED.**

- **Do this:** stopped, hold White 7 and press REC to open its keyboard.
- **Happens:** it says MUTE LEAD, then KEYS. The lead isn't muted afterwards, but nothing says so.
- **Lessons affected:** 7 and 8.

## Easy to misunderstand

### 4. Drop to wet is almost silent if nothing has been thrown

**The manual now says to throw something first.**

Holding Black 5 on a fresh ONE DROP leaves next to nothing (about -76 dB in the simulator), because no channel feeds the
echo until you throw. A beginner may think it's broken. Lesson 5 will throw the snare first.

### 5. "Capture" means two different things

**Changed. Keeping notes now says KEPT. The song still says SONG CAPTURE.**

SAVE + REC on the steps page says CAPTURED and keeps notes. REC on the desk says SONG CAPTURE and records the song.

### 6. SELECT and SEL are different controls

SELECT is the Big Knob and SEL is a button. The names are so close that every lesson has to spell it out.

## The documents

### 7. The manual and test guide disagree about holding a white key and pressing REC

**Fixed. KEYS first is final, and the documents and the help card now say so.**

In v0.11 this opens KEYS, where nothing is written, and REC again records. These places still say it records at once:
- `app/docs/MANUAL.md`: the quick start ("To record a part, hold its white key and press REC") and the controls table
  ("Record that channel now").
- `docs/hardware-test-guide.md`: section 8, "Record a channel now".

The manual's "Playing an instrument, and recording it" section has it right.

### 8. Text runs together on the lead's sound page

**Fixed. A wide value is now drawn smaller.**

On LEAD BANK 1, the value MELODICA touches the next value, so it reads MELODICA64.
