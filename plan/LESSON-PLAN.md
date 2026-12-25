# The lesson plan

Twelve lessons, one new idea each. No lesson is written until this plan is approved.

Checked against: **Dubwise v0.12.0-beta**, in the simulator. [What was checked](#what-was-checked-and-what-wasnt) is at
the end.

## How the course works

- **Your order is kept.** It builds well: hear it, take things away, add echo, then make and keep your own music.
- **Each lesson aims for about ten minutes** and ends with a challenge. That length is a target, not yet timed.
- **Button names are the ones in the hardware test guide.** White 1 to 16 and Black 1 to 11 count from the left. The
  Big Knob is the knob marked SELECT. SEL is a separate button.
- **Each lesson starts from a clean start:** SETUP's NEW PROJECT, taught as a short card. It wipes the current music,
  so from lesson 8 the learner first keeps their work in a song slot. NEW PROJECT leaves the slots alone.
- **Before lesson 1 there is one short page, not a lesson:** installing Dubwise, plugging in headphones, and how to
  follow along in the browser emulator without an FM-1.

## At a glance

| | Lesson | The one new idea | Needs |
| --- | --- | --- | --- |
| 1 | First sound | PLAY starts a whole band | Nothing |
| 2 | Mutes on the one | Changes wait for the bar line | 1 |
| 3 | Throws and the echo | Send one hit into the echo | 1, 2 |
| 4 | The Big Knob and the spring | Thin the whole band, then snap it back | 2, 3 |
| 5 | The black keys | Moves that last only while you hold them | 3, 4 |
| 6 | Riddims and patterns | The music is steps you can swap and change | 2 |
| 7 | Playing an instrument | The keys become a keyboard | 3, 6 |
| 8 | Recording and capture | Keep the notes you played | 6, 7 |
| 9 | Scenes | Store the whole desk on one key | 2, 4 |
| 10 | Building a song | The FM-1 remembers your dub | 2, 3, 9 |
| 11 | Sounds | Each channel can wear a different sound | 7 |
| 12 | A full dub, start to finish | Nothing new: put it together | 1 to 11 |

---

## 1. First sound

**The idea:** press PLAY and a whole band plays. This riddim (a drum and bass pattern that a tune is built on) is called
ONE DROP.

**At the end you can:** start and stop the music, set the volume with MASTER, and match the eight strips on the screen
to what you hear.

**Depends on:** nothing.

**Now you try:** start the band, watch the bar counter at the top, and stop it as bar 5 arrives. Then do it with your
eyes shut, counting out loud.

## Between 1 and 2: Saving and loading

**The idea:** the FM-1 holds the music you're working on, and four more pieces in slots. A new project clears the first and
never the slots.

**At the end you can:** save to a slot, start something new, load the old one back, and save over it on purpose.

**Why here:** every lesson after this one can ask for a clean start, so saving has to come first.

## 2. Mutes on the one

**The idea:** tap a white key and its channel drops out, but not at once. It waits for "the one", the first beat of the
next bar, so you're always in time.

**At the end you can:** mute and unmute any channel (White 1 to 8), solo one with two quick taps, and read the
"lands in" countdown.

**Depends on:** 1.

**Now you try:** take the bass out for exactly four bars and bring it back on the one. The bass should feel twice as big
when it returns.

## 3. Throws and the echo

**The idea:** a throw sends one channel into the echo while you hold its key. White 9 to 16 throw channels 1 to 8.

**At the end you can:** throw a single snare hit, choose how long the repeats last (KNOB 2, FB), and throw a channel
that is muted, so only its echo is heard.

**Depends on:** 1 and 2.

**Now you try:** play eight bars. Throw the snare on beat 3 of every fourth bar, and nowhere else. Leaving it alone is
the hard part.

**To watch in the writing:** ONE DROP's snare hits once a bar, on beat 3. A quick tap at any other moment throws nothing.
The lesson must say "press just before beat 3 and hold through it".

## 4. The Big Knob and the spring

**The idea:** the Big Knob (SELECT) removes the low sounds a step at a time until the band is thin as paper. Turn it back
to OFF and the weight returns. The spring (Black 1) is the thunderclap that marks the moment.

**At the end you can:** climb the Big Knob on the beat, snap it back to OFF on the one, crash the spring, and add spring
to a throw.

**Depends on:** 2 for "the one", and 3 for throws.

**Now you try:** one click up on each beat for a bar, back to OFF on the next one, and hit Black 1 as it lands.

**Extra, for the curious:** the SEL button turns the filter round, so it removes the highs instead.

## 5. The black keys

**The idea:** these are held moves. Hold the key and it happens. Let go and the band is back.

**At the end you can:** play both sirens (Blacks 6 and 7), sound the horn (Black 9: one tap plays all three blasts),
drop to wet so only the echo and spring are left (Black 5), and strip down to drum and bass (Black 11).

**Depends on:** 3, because drop to wet needs something in the echo first, and 4.

**Now you try:** eight bars: siren, throw the snare, drop to wet while it rings, let go on the one, horn.

**Extra, for the curious:** Black 2 freezes the echo, Black 3 pushes it towards a scream, Black 4 bends it down. Your
list didn't place these three. They fit here because they are held moves too.

## 6. Riddims and patterns

**The idea:** the music is a row of steps. You can load a different row, or change one step yourself.

**At the end you can:** open the steps (SEQ), load another riddim (KNOB 4), turn a step on or off, copy a pattern to B,
change it, and swap A and B while the band plays.

**Depends on:** 2, because a pattern change also waits for the line.

**Now you try:** pick a riddim you like. Make a B version of the kick with one extra hit. Play A for three bars and B for
the fourth.

**To watch in the writing:** choose the riddim first, then change steps. Browsing afterwards overwrites your changes. Since
v0.11.2-beta, one undo brings them back ([finding 1](../FINDINGS.md)).

## 7. Playing an instrument

**The idea:** hold White 7 (the lead) and press REC, and the keys become a keyboard. Nothing is being recorded. You're
just playing.

**At the end you can:** play a melody over the band, use the lock (HOME + ARP) so notes outside the key stay silent, and
tap FX to throw what you play into the echo until the end of the bar.

**Depends on:** 3 for throws, and 6 for the page it opens on.

**Now you try:** make a tune from only three notes. Leave a gap after it, and throw the last note into the gap.

## 8. Recording and capture

**The idea:** the FM-1 can keep the notes you play. Either you press record first, or you play something good and tell
it afterwards.

**At the end you can:** record a one-bar part, undo it, keep a phrase you didn't record (hold SAVE and press REC), and
save it in a slot.

**Depends on:** 6 and 7.

**Now you try:** play along without recording until you surprise yourself, then keep it. Save it in a slot.

## 9. Scenes

**The idea:** a scene is a photograph of the whole desk: every mute, level and filter. One key brings it all back, on
the line.

**At the end you can:** store a scene, call it back, and step between scenes from the desk with PRESET.

**Depends on:** 2 and 4, since mutes and the Big Knob are what the scene remembers.

**Now you try:** store "everyone's here" as scene 1 and "after midnight" (bass, drums, not much else) as scene 2. Go from
one to the other and back, four bars each.

## 10. Building a song

**The idea:** press REC on the desk and the FM-1 remembers your dub: every mute, throw and knob. Then it plays it back.

**At the end you can:** record a dub, play it back, put name tags on its parts (INTRO, VERSE, DUB), loop the song, and
loop just one part with SECTION.

**Depends on:** 2, 3 and 9.

**Now you try:** record sixteen bars. Mark where the dub begins, then loop only that part and play over it.

**To watch in the writing:**
- The lessons say "keep what you played" for the notes in lesson 8 and "record your dub" for the song here. Since
  v0.11.2-beta the screen helps: it says KEPT for the notes and SONG CAPTURE for the song.
- A rewind while recording starts the take again. Since v0.11.2-beta, undo brings the first take back
  ([finding 2](../FINDINGS.md)).

## 11. Sounds

**The idea:** each channel can wear a different sound. The notes stay the same.

**At the end you can:** pick a channel (ALGORITHM), open its sound (EDIT), step through ready-made patches (PRESET), and
turn the lead into a horn section.

**Depends on:** 7, to play the horns.

**Now you try:** give the bass a new patch, turn the lead into horns, and play your lesson 7 tune again.

**Extra, needs a computer:** your own recorded instrument on the lead. It needs Python and a command typed on a computer,
which is a big step for a beginner, so I suggest a separate box at the end that nobody has to do.

## 12. A full dub, start to finish

**The idea:** nothing new. The lesson is a map of a short dub: the band in, the bass out, throws, the Big Knob, a scene,
a siren, and an ending.

**At the end you can:** play a dub of about two minutes in one go, record it, and keep it in a slot.

**Depends on:** all of them, most of all 2 to 5 and 10.

**Now you try:** the same riddim again, a completely different dub. Then play the better one to somebody.

---

## What was checked, and what wasn't

**Checked in the simulator.** The files in [`plan/checks`](checks) press the main buttons each lesson relies on, and all
twelve pass on v0.12.0-beta. They show that the moves work in this order from a fresh start. They are not the
lesson scripts, which come with each lesson, with pictures and sound. To run them: `plan/checks/run.sh PATH_TO_DUBWISE_FM`.

**Not checked:**
- A real FM-1. The simulator can't say how the keys feel, or how it sounds through the speaker.
- How it sounds to a person. I measured that sound is there, not whether it's good.
- Sending your own instrument from a computer to the FM-1 (lesson 11's extra).
- Every challenge as a performance. The moves in them work, but nobody has played them yet.
- Lesson length.
