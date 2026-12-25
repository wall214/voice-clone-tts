# voice-clone-tts

Note: This work is not affiliated with Anthropic.

A voice-cloning text-to-speech skill based on [x-half/voice-clone-tts](https://github.com/x-half/voice-clone-tts), powered by VoxCPM2 via the free public OpenBMB demo on Hugging Face Spaces. No API key, no local GPU, Python 3 standard library only (ffmpeg optional but recommended).

This repository ships a reference voice clip and generated samples (audio files are stored as `.b64` text and can be decoded with `tools/decode_audio.py`). Only clone voices you have the right to use (your own, or with the speaker's consent).

## Contents

- `SKILL.md` — skill definition and usage notes
- `scripts/voxcpm_say.py` — CLI that calls the VoxCPM2 demo
- `reference/ref.mp3.b64` — reference voice clip (5.3 s); decode to `reference/ref.wav`
- `reference/prompt.txt` — exact transcript of the reference clip: `ロミオ、ロミオ、ロミオ、どうしてあなたはロミオなの?`
- `samples/hello.mp3.b64` — generated sample: “你好”
- `samples/love_soft.mp3.b64` — generated sample: “最爱你了，亲爱的。”（轻软版）
- `tools/decode_audio.py` — decode `.b64` files to audio

## Quick start

1. Decode the reference clip and samples:

```bash
python3 tools/decode_audio.py reference/ref.mp3.b64 reference/ref.wav
python3 tools/decode_audio.py samples/love_soft.mp3.b64 samples/love_soft.wav
```

2. Generate speech with the bundled reference voice:

```bash
python3 scripts/voxcpm_say.py --text "最爱你了，亲爱的。" --out out.wav
```

Or in controllable mode with a style description:

```bash
python3 scripts/voxcpm_say.py --text "最爱你了，亲爱的。" --out out.wav \
  --control "用非常轻、非常软的气声轻声说"
```

## Reference voice

- Clip: `reference/ref.mp3` (decode from `reference/ref.mp3.b64`), 5.3 seconds, Japanese speech
- Transcript: `ロミオ、ロミオ、ロミオ、どうしてあなたはロミオなの?`
- `ultimate` mode clones timbre most faithfully, but with a Japanese reference clip it may read Chinese target text with Japanese pronunciation. `control` mode gives standard Chinese pronunciation with somewhat weaker timbre match.

## Notes and limits

- Depends on a free public demo: it can be slow, queued, or briefly unavailable. One automatic retry is built in.
- Long text is split at sentence boundaries and joined with short pauses.
- Punctuation is prosody; write text the way it should be read aloud.
- Only clone voices you have the right to use.

## Disclaimer

Note: This work is not affiliated with Anthropic.
