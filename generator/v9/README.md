# Pixel Bible Shorts generator v9 (Dec 2026)
Channel look (scene6 backgrounds + chars2 characters, DejaVu Bold titles/captions, bloom + vignette) with the v8 pipeline
(hook first, narrator and character lines never overlap, one voice per character, CTA over last scene, -14 LUFS).
- `python3 gen9.py KEY` -> out9/KEY/KEY.mp4 (stories in stories8.py, TTS models in models/: kokoro-v1.0.onnx, voices-v1.0.bin)
- `python3 prev9.py [KEY..]` one still per scene; `python3 review.py KEY` contact sheet + duration/LUFS/first-frame check
- `plan9.py` builds titles/descriptions/schedule (meta8.py); posted.tsv = already-posted titles (never repeat a story)
