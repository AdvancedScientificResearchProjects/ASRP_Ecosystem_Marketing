# Credits and licences: "How ASRP earns"

Everything in the film was made for it by script. Nothing was bought, downloaded as a stock asset or recorded.

| Part | Source | Licence |
|---|---|---|
| 3D models, materials, lighting, animation | built by `tools/video/world.py`, `stage.py`, `scene.py` | this repository's licence |
| Rendering | Blender 5.3, EEVEE | Blender is GPL; its output carries no licence of its own |
| Captions | drawn by `tools/video/overlay.py` with the DejaVu Sans typeface (the copy shipped with matplotlib) | Bitstream Vera / DejaVu fonts licence, free to use and embed |
| Voice, Russian and English | **synthetic**: the OmniVoice model (`k2-fsa/OmniVoice`), run locally through the OmniVoice-Studio code; the reference voice was designed from a text instruction, not cloned from a person | model and its code Apache-2.0; OmniVoice-Studio AGPL-3.0 (used unmodified, locally) |
| Check of the voice against the script | Whisper large-v3-turbo through mlx-whisper, run locally | MIT |
| Music and sound effects | synthesised by `tools/video/music.py` from sine waves and noise | this repository's licence |
| Edit, sound levels, encoding | FFmpeg 8.0.1 (libx264, AAC) | LGPL/GPL tools; the output carries no licence of its own |

No company or personal data was sent to an outside service at any stage.

The narration stems (one file per sentence and one track per language) are kept outside the repository with the render frames; a human voice can replace the synthetic one without re-rendering the picture, as long as each sentence fits its slot in `timing.json`.
