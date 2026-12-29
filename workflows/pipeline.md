# Pipeline
- Draft: Kling 4.5 480p; Final: Kling 4.5 1080p after approval
- Never Seedance 2.6 (50 credits/s)
- Watermark platform name (not model) + aronhouyu, ffmpeg drawtext bottom-right
- Deliver as online watch/download link

## Lesson: character consistency (2026-12-29)
Multi-segment videos generated segment-by-segment from text-only prompts drift:
costume colors changed between segments (monk white robe -> red outfit).
Rule: for any multi-segment video, lock characters first with a character
reference sheet and generate every segment in reference mode with the same
anchor images. Never stitch text-only segments and expect consistency.
