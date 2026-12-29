# Contributing

We accept **tested** styles only. A style is tested when you generated the
preview image yourself from the exact prompt you submit.

## What to submit

Add one entry to `data/image-styles.json` and its preview image under `images/`:

- `id`: kebab-case, prefixed with the category, e.g. `ugc-night-market-001`
- `title` / `title_zh`: short, descriptive
- `category`: one of the existing category ids (propose new ones in an issue first)
- `status`: `verified` if the preview came from this exact prompt, else `seed`
- `preview`: path to your generated image (watermark optional, keep it small)
- `prompt`: the full prompt, with `{variables}` for swappable parts
- `variables`: list every `{variable}` used
- `params`: aspect ratio, quality, seed if relevant
- `models_tested`: model + platform + result for each model you ran
- `pitfalls`: what went wrong and how you fixed it — this is the most valuable field
- `source`: `Original`, or credit the original author/post if inspired by one

## Rules

- No copied prompt dumps. Rewritten, tested, credited — or not at all.
- No garbled brand lettering in previews. Plain packaging, accurate logos only.
- You keep credit in the entry; prompts/images are CC BY 4.0.
