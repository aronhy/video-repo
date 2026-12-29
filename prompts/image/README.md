# Image Prompts · 图片提示词

Tested image-style prompts organized by commercial scene, not by model.
Every entry: full prompt, `{variables}`, parameters, pitfalls, source credit.
`verified` entries include our own preview generated from the listed prompt
on the listed model — public-source prompts are adapted and credited,
original images are never reused.

| Category | What it covers |
|---|---|
| [ecommerce](ecommerce/) | Product hero shots, luxury bags, jewelry, skincare |
| [ugc-realism](ugc-realism/) | Raw phone-selfie look that doesn't read as AI |
| [anime-action](anime-action/) | Fight keyframes, standoffs, impact frames |
| [game-style](game-style/) | GTA-style key art, PS1 real-person, pixel scenes |
| [poster-ads](poster-ads/) | Sale posters, travel posters, ink posters, meme stills |
| [character](character/) | Six-view sheets, concept sheets, outfit swaps |
| [portrait](portrait/) | CCD flash, cinematic minimal, cyberpunk, hanfu, film |

Raw data: [`data/image-styles.json`](../../data/image-styles.json) —
single source of truth; these pages and the gallery are generated from it
via `scripts/build.py`.
