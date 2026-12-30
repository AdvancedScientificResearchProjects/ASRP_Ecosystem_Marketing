# The film "How ASRP earns": how to rebuild it

The film on [docs/VIDEO.md](../../docs/VIDEO.md) is built by the scripts in this folder. Nothing is drawn by hand: the 3D scene, the captions, the voice, the music and the edit all come from `story.json`.

## What is where

| File | What it does |
|---|---|
| `story.json` | The locked script: scenes, narration in Russian and English (with a spelled-out form for the voice), captions, the stage of every step and link |
| `film.py` | The timeline. Each sentence gets a slot as long as the longer of the two languages, so both versions share one picture |
| `world.py`, `stage.py` | Materials, models, the wheel, lights, render settings |
| `scene.py` | Blender script: poses every frame and renders it; writes the screen positions of the captions |
| `overlay.py` | Draws the captions for one language over the frames and encodes the picture |
| `narrate.py` | Local synthetic voice, one clip per sentence, checked by transcription; writes `timing.json`, the narration tracks and the subtitles |
| `music.py` | Synthesises the music bed and the sound effects |
| `edit.py` | Mix, loudness, grade, encode, chapters, subtitle track |
| `package.py` | Posters, the silent loop, the narration scripts |
| `qc.py` | Review of a finished file: container, loudness, speech against script, subtitles against speech, contact sheets, numbers |

## What you need

- Blender 5.3 (EEVEE), FFmpeg 8 with libx264.
- Python 3.11+ with `numpy`, `scipy`, `soundfile`, `pillow`, `matplotlib` (for the DejaVu Sans font files), `torch`, `torchaudio`, `transformers`, `mlx-whisper`.
- A local copy of the OmniVoice-Studio code and the open `k2-fsa/OmniVoice` weights. The voice is made on your computer; no text is sent anywhere.
- About 25 GB of free space for the frames. Frames, stems and caches stay in a work folder outside the repository.

## Commands

`WORK` is the work folder, `OV` the path to OmniVoice-Studio. Run from the repository root.

```sh
# 1. Voice, timing, subtitles (about 35 minutes for both languages on an Apple M-series laptop)
python3 tools/video/narrate.py --work $WORK --omnivoice $OV

# 2. Picture: 7,556 frames at 1920x1080, 12 samples. Three processes side by side, about 80 minutes in total
blender -b -P tools/video/scene.py -- --out $WORK --timing $WORK/timing.json --frames 1 2520 --samples 12 &
blender -b -P tools/video/scene.py -- --out $WORK --timing $WORK/timing.json --frames 2521 5040 --samples 12 &
blender -b -P tools/video/scene.py -- --out $WORK --timing $WORK/timing.json --frames 5041 7556 --samples 12 &
wait

# 3. Captions, per language
python3 tools/video/overlay.py --work $WORK --timing $WORK/timing.json --lang ru --out $WORK/picture.ru.mp4
python3 tools/video/overlay.py --work $WORK --timing $WORK/timing.json --lang en --out $WORK/picture.en.mp4

# 4. Music and effects (15 seconds)
python3 tools/video/music.py --work $WORK

# 5. Final files with sound, chapters and subtitles
python3 tools/video/edit.py --work $WORK --lang ru --dest docs/assets/video
python3 tools/video/edit.py --work $WORK --lang en --dest docs/assets/video

# 6. Posters, loop, narration scripts
python3 tools/video/package.py --work $WORK --dest docs/assets/video

# 7. Review
python3 tools/video/qc.py --film docs/assets/video/how-asrp-earns.ru.mp4 --lang ru --work $WORK
python3 tools/video/qc.py --film docs/assets/video/how-asrp-earns.en.mp4 --lang en --work $WORK
```

Useful while working:

```sh
# a few stills with captions, without rendering the film
blender -b -P tools/video/scene.py -- --out $WORK/stills --timing $WORK/timing.json --stills 1700,4900,6000
python3 tools/video/overlay.py --work $WORK/stills --timing $WORK/timing.json --lang en --png 4900 --out still.png

# only rebuild timing, tracks and subtitles from existing voice clips
python3 tools/video/narrate.py --work $WORK --assemble
```

## Rules the scripts enforce

- A gold coin is created only for a step whose stage is `on` or `built`; gold dots run only on rail arcs with those stages. The planned return from the platform's share to research carries a hollow coin.
- The stage words on screen are read from `docs/data/money_wheel.json`, so the film uses the same four words as the pages.
- A voice clip is accepted only if its transcription matches the sentence; otherwise it is made again with another seed.
- Voice clips are named by a hash of the sentence: editing one sentence re-makes one clip.
- The mix is brought to -16 LUFS with a true peak of at most -1.5 dBTP in two passes; `qc.py` measures the delivered file again.

## Changing the film

Edit `story.json`, then repeat the steps. If only captions change, steps 3, 5, 6 and 7 are enough. If the narration changes, the timeline changes with it and the picture has to be rendered again. A human voice can replace the synthetic one: record each sentence, save it under the clip's file name, run `narrate.py --assemble`, and render again if the durations changed.
