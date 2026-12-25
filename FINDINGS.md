# Findings

Things in Dubwise that the lessons showed to be confusing or wrong, for the firmware's owner to take back to
dubwise-fm. Nothing here has been changed there.

Findings 1 to 8 were seen in the simulator on **v0.11.0-beta**, not on a real FM-1.

The answers are in dubwise-fm's `docs/schoolhouse-questions.md` (2026-12-24). "Fixed" below means fixed in v0.11.2-beta.
Findings 9 to 17 came later, on v0.11.2-beta. **All of them are fixed in v0.12.0-beta**, and the lessons' workarounds
are out. Findings 6 and 18 are open.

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

## From lessons 4 and 5

### 9. Adding the spring to a throw often does nothing you can hear

**Fixed in v0.12.0-beta. Leaning on Black 1 gives a channel that already goes to the spring up to twice as much.** Lesson 4
still uses the kick.

- **Do this:** hold White 10 (throw the snare), then lean on Black 1.
- **Expected:** more spring, as the screen says: THROW PLUS SPRING.
- **Happens:** the sound is exactly the same, because the snare already goes to both the echo and the spring. The skank and
  the organ don't change either. On the hats the spring is there, but about 40 dB under the band.
- **Why it matters:** the snare is the first thing anybody throws. Lesson 4 uses the kick, where it works.
- **A question for the firmware:** could it lift the spring's share on a channel that already goes there, or say so?

### 10. Drop to wet is still very quiet after an ordinary throw

**Fixed in v0.12.0-beta. The echo comes up as the band goes.** Lesson 5 still turns the echo up first.

- **Do this:** new project, throw one snare, hold Black 5 firmly right after it.
- **Happens:** the first repeat is about 22 dB under the snare, and the second is close to nothing. The big moment sounds
  like a gap.
- **What the lesson does:** turns KNOB 2 up to about 5 s and KNOB 3 (ECHO) up to 120 first. The first repeat is then about
  10 dB louder.
- **A question for the firmware:** should Black 5 lift the echo's return while it's held?

## From lessons 6 to 8

### 11. "Keep what you just played" usually misses, on a new project

**Fixed in v0.12.0-beta. You have the whole of the next bar to decide, and a downbeat counts.** Lesson 8 no longer makes the
pattern longer first.

- **Do this:** new project, lead keyboard on, play a phrase in one bar. As the next bar starts, hold SAVE and press REC.
- **Expected:** the phrase is kept. The manual says it keeps "the notes of the last pattern's length".
- **Happens:** KEEP NOTHING PLAYED. The pattern is one bar long, and the window is the bar playing now, from its first
  beat to its end. A phrase from the bar before is outside it, although it was played seconds ago.
- **Also:** a note played right on beat one of the oldest bar in the window is dropped, because REC OFFSET moves it a few
  milliseconds before the line. With a two-bar pattern, a three-note phrase from the bar before kept 2 notes of 3.
- **Where:** `capture()` in `app/steps.c`: `end` is the end of the current bar and `from` is one pattern length earlier.
- **Why it matters:** people decide they liked something after they've finished playing it.
- **What lesson 8 does:** makes the lead's pattern four bars long first (HOME + OCT+, twice).
- **A question for the firmware:** early in a bar, could it take the bar before instead? And could it start a little
  earlier, so a downbeat counts, as it already does for a recorded pass?

### 12. After keeping, the notes can be on a page you can't see

**Fixed in v0.12.0-beta. The screen turns to the first kept note.**

- **Do this:** with a pattern of 64 steps, keep a phrase. The screen says KEPT 3 NOTES, and shows an empty steps 1-16.
- **What the lesson does:** says to press OCT+ or OCT- to find them.
- **A question for the firmware:** could it turn to the page with the first kept note?

## From lessons 9 and 10

### 13. SECTION jumps to the wrong part once a LOOP has come round

**Fixed in v0.12.0-beta.** Lesson 10 now chooses SECTION the second time round.

- **Do this:** an eight-bar song with INTRO at bar 1, DUB at bar 3 and VERSE at bar 5. Choose LOOP and press PLAY. During
  bar 3 the *second* time round, choose SECTION (HOME + LFO).
- **Expected:** bars 3 and 4 go round, as they do when you choose it the first time round.
- **Happens:** it plays bars 5 to 8 round and round. I tried it at bars 9, 10, 11, 12, 13, 19 and 20 of playing, and it
  always goes to the last part of the song. The first time round, every bar I tried worked.
- **Likely cause (from reading `song_line()` in `app/engine/engine.c`, not proven):** when LOOP wraps, `song_shift` isn't
  moved on, so in SECTION `pos` is past `len`, and `pos >= len` is taken as "the end of the song's last section".
- **What lesson 10 does:** says to stop, play from the start, and choose SECTION the first time the part comes by.

### 14. The old song's name tags stay on a new recording

**Fixed in v0.12.0-beta. A new take from bar 1 clears them from the bars it records.**

- **Do this:** put DUB on bar 3. Record a new song from bar 1.
- **Happens:** DUB is still on bar 3 of the new song, where it means nothing.
- **What lesson 10 does:** says so under "If something goes wrong", and starts the challenge clean.

### 15. PRESET doesn't count from the scene you've just stored

**Fixed in v0.12.0-beta. It counts from the last scene stored or called back.**

- **Do this:** call back scene 1, turn the Big Knob, store that as scene 3, and turn PRESET one click left.
- **Expected:** scene 2, since the desk is scene 3 now.
- **Happens:** scene 3 again. PRESET counts from the last scene called back (1), so left goes round to the last one.

### 16. Storing over a scene can't be undone

**Fixed in v0.12.0-beta. It says UNDO, SCENE 1 AS IT WAS.**

- **Do this:** store scene 1, change the desk, store scene 1 again, and press HOME + REC.
- **Happens:** it says UNDO, but takes back the change on the desk. Scene 1 is still the new one. The manual lists "a
  scene" among the things undo takes back, which reads as if this would work.

## From lesson 12

### 17. While a song plays back, the screen says mutes are CUED that never land

**Fixed in v0.12.0-beta. The screen follows the song.**

- **Do this:** store two scenes, one without channels 5 and 6. Record a song that starts on that scene, calls the other
  at bar 5, and ends on the first again. Choose ONCE and press PLAY. (With mutes tapped by hand it's fine.)
- **Expected:** from bar 5 the screen shows the desk as it sounds.
- **Happens:** the sound is right, but whenever the song differs from the desk you left, the screen says CUED 5 6, LANDS
  IN 1 BAR, with boxes 5 and 6 flashing, bar after bar. Nothing is cued, and nothing lands.
- **What lesson 12 does:** says to ignore it, under "If something goes wrong".

## From Saving and loading

### 18. NEW PROJECT says CLEAR ALL, and doesn't say the slots are safe

- **Do this:** SETUP, NEW PROJECT. It says K2: CLEAR ALL, and then AGAIN TO CONFIRM.
- **Happens:** it clears only the music you're working on. The four slots stay. But "all" sounds like everything, and nothing on
  the screen says otherwise, or suggests saving first.
- **What the lessons do:** explain it, and put saving to a slot before every clean start.
- **A question for the firmware:** could it say SLOTS STAY when it asks again, and NOT SAVED when the music has changes that
  aren't in a slot?
