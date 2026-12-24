# The lesson format

One file, two uses: the page a learner reads, and the script a video is shot from. Lesson 1 is the sample.

## What a lesson is made of

Each lesson is a folder, `lessons/NN-name/`:

| File | What it is |
| --- | --- |
| `lesson.md` | The words |
| `play.txt` | The same steps, in the simulator's script language |
| `media/` | Pictures and sounds taken from `play.txt`. Never edited by hand. |

A lesson has five to eight steps, then **Now you try**, then help if it goes wrong, then the new words.

## A step

Every step has these four lines, always in this order:

| Line | On the page | In the video |
| --- | --- | --- |
| `say` | What the host says | His voice, word for word |
| `hands` | What your hands do | The close-up of the FM-1 |
| `screen` | What the screen shows | The close-up of the screen |
| `hear` | What you hear | The sound, with the host quiet |

A step can also have a `picture` and a `sound`. Both must come from `play.txt`. `keys: White 4, White 5` draws the
keyboard with those keys filled in. `include: clean-start` brings in lines that several lessons share, from
`lessons/clean-start.md`.

```
## Step 2: Wake the band
say: Now press PLAY, and let go.
hands: Tap [PLAY].
screen: The square turns into a triangle.
hear: Drums, a deep bass, and short choppy chords.
sound: 2-band | Four bars of ONE DROP, then stop
```

`[PLAY]` draws a button. Use the names in the hardware test guide: White 1 to 16, Black 1 to 11, KNOB 1 to 4, and the
names printed on the FM-1.

## How it's written

- Short sentences. One action in each step.
- A new word is explained the first time it's used, and again in "Words you met".
- The host is funny about the band, the box and himself. He is never funny about the learner.
- Anything that wipes the learner's music says so, in bold, before the button press.
- Until the host is approved, the page calls him "Your host". His name goes in one place, `HOST` in `tools/make.py`.

## How it's checked

`play.txt` marks each step with `# step N`, performs it, and checks the result. Then:

```
tools/make.py --fm PATH_TO_DUBWISE_FM
```

runs every script in the simulator, takes the pictures and sounds, and builds the site in `docs/`. The build stops at a
lesson if its script fails, if the steps don't match, or if it shows a picture or sound its script didn't make. The
release at the top of each page comes from the Dubwise checkout itself, which must be at a release.

The simulator checks what the buttons do. It can't check the jokes, or how the FM-1 feels under a finger.
