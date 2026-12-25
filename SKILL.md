---
name: voice-clone-tts
description: Clone a voice from a short reference clip and speak any text with it, using VoxCPM2 through the free public OpenBMB demo. Use when the user wants a voice note / spoken audio in a specific person's voice, or wants to swap in a new reference clip to clone a different voice.
---

# Voice Clone TTS (VoxCPM2)

Turn a 3–10 second reference voice clip into a voice that can say anything.

Note: This work is not affiliated with Anthropic.

## How it works

`scripts/voxcpm_say.py` calls the public VoxCPM2 demo hosted by OpenBMB on Hugging Face Spaces (no API key, Python 3 stdlib only; ffmpeg optional):

1. uploads the reference clip,
2. submits the text for generation (long text is auto-split into sentence chunks, generated piece by piece and joined),
3. downloads the audio, detects the real format, and converts it with ffmpeg when available.

## Usage

Default slot — clip at `reference/ref.wav`, exact transcript in `reference/prompt.txt`:

```bash
python3 scripts/voxcpm_say.py --text "要说的话" --out /path/to/output.wav
```

- `--mode ultimate` (default): high-fidelity clone; `--prompt-text` must be the exact transcript of the reference clip.
- `--mode control`: style-guided generation (`--control "语气描述"`); timbre match is weaker, but works without a transcript and handles Chinese text in standard Mandarin.

Only clone voices you have the right to use (your own, or with the speaker's consent).
