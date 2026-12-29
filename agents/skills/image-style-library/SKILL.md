---
name: image-style-library
description: Pick a tested image-style prompt by commercial scene (e-commerce, UGC realism, anime action, game style, posters, character consistency, portrait) from the Image Style Repo data, fill its variables, and return a ready-to-run prompt with parameters and pitfalls.
---

# Image Style Library

Data source: `data/image-styles.json` in this repository
(https://github.com/aronhy/video-repo).

## How to use

1. Match the user's scene to a category:
   `ecommerce`, `ugc-realism`, `anime-action`, `game-style`,
   `poster-ads`, `character`, `portrait`.
2. Prefer `status: verified` entries; fall back to `seed` and say so.
3. Fill every `{variable}` from the user's request. Ask only if a variable
   cannot be inferred.
4. Return: the filled prompt, aspect ratio/quality params, and the entry's
   pitfalls as a short checklist.
5. If the user needs character consistency across images, start from
   `character-six-view-001` and reuse that sheet as the identity anchor.
6. Never invent brand lettering in prompts; keep packaging plain and logos
   accurate-only.
