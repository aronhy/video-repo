# Character Consistency · 角色一致性

## Six-view character consistency sheet · 角色六面图一致性锚

- ID: `character-six-view-001` · Status: verified · Aspect: 16:9

![Six-view character consistency sheet](../../../images/image/character/character-six-view-001.jpg)

```
Character reference sheet of the same {character} in six views — front, three-quarter, side, back, close-up face, full body — identical face, hairstyle and outfit in every view, neutral expression, plain light-grey background, even studio lighting, clean grid layout, photorealistic
```

Variables: {character}

- ✅ Tested: gpt-image-2 via Kolbo, 8 credits, pass (2026-12-29)
- ⚠️ Generate this sheet first and use it as the identity anchor for every later segment
- ⚠️ Face and hairstyle consistency outranks outfit details

Source: Original production workflow

## Same person, outfit change, face locked · 换装不换脸

- ID: `character-outfit-swap-001` · Status: verified · Aspect: 9:16

![Same person, outfit change, face locked](../../../images/image/character/character-outfit-swap-001.jpg)

```
The exact same person as the reference image, identical face and hairstyle, now wearing {outfit}, standing in {setting}, natural pose, photorealistic, face and hair must match the reference exactly — highest priority
```

Variables: {outfit}, {setting}

- ✅ Tested: gpt-image-2 via Kolbo, 8 credits, pass (2026-12-29)
- ⚠️ Cultural costumes pull the face toward that ethnicity — state face/hair match as first priority and reject drifted takes

Source: Original production workflow

## Vertical character concept sheet, pink noir · 竖版角色概念设定页粉黑风

- ID: `character-concept-sheet-001` · Status: verified · Aspect: 3:4

![Vertical character concept sheet, pink noir](../../../images/image/character/character-concept-sheet-001.jpg)

```
High-resolution vertical character concept poster with a luxurious pink and white aesthetic blending elegance with edgy modern fashion, premium magazine profile layout with clean sections and precise grid alignment, no text. Main subject: an original young woman with long silky dark hair with subtle pink highlights, confident calm expression, black and pink hybrid streetwear-idol outfit with glossy textures, lace details and metallic accents. Large hero portrait on one side, smaller full-body and detail panels on the other, soft dramatic lighting with neon pink glow against dark tones, color palette swatches as plain color blocks
```

- ✅ Tested: gpt-image-2 via Kolbo, 8 credits, pass (2026-12-29)
- ⚠️ Profile text panels garble — keep panels text-free and typeset in post

Source: Adapted from Evolink-AI/awesome-gpt-image-2-API-Prompts Case 368 by @iamaiistudio (CC0 repo), https://x.com/iamaiistudio/status/2065118633198829601

## Kawaii character and animal companion · 治愈系角色与动物伙伴

- ID: `character-kawaii-companion-001` · Status: verified · Aspect: 4:5

![Kawaii character and animal companion](../../../images/image/character/character-kawaii-companion-001.jpg)

```
Cute minimalist pastel doodle illustration, kawaii character with oversized sweater wide pants sneakers and glasses standing side by side with an adorable {animal} companion, modern Japanese stationery art and children's picture book style, clean vector linework, soft cream background, muted pastel palette of pink blue mint lavender and yellow, simple geometric shapes, tiny confetti dots, cozy seaside boardwalk background, flat illustration, no text
```

Variables: {animal}

- ✅ Tested: gpt-image-2 via Kolbo, 8 credits, pass (2026-12-29)
- ⚠️ Swap the animal freely; keep palette words fixed for series consistency

Source: Adapted from Evolink-AI/awesome-gpt-image-2-API-Prompts character Case 377 by @Taaruk_ (CC0 repo)

## Cozy lifestyle sticker grid, same character · 治愈日常贴纸九宫格

- ID: `character-sticker-grid-001` · Status: verified · Aspect: 1:1

![Cozy lifestyle sticker grid, same character](../../../images/image/character/character-sticker-grid-001.jpg)

```
3x3 grid collage of 9 illustrated sticker-style panels, all featuring the same young woman with curly brown hair in a messy bun, soft anime-inspired illustration, warm pastel palette of blush pink cream warm brown and soft teal, white background per panel with sparkle and heart decorations, each panel a different cozy activity: cooking in a kitchen, reading in a chair with a blanket and coffee, watering plants, baking, knitting, journaling, playing with a cat, drinking tea by a window, sleeping with a plush toy, no text
```

- ✅ Tested: gpt-image-2 via Kolbo, 8 credits, pass (2026-12-29)
- ⚠️ List all 9 activities explicitly or panels repeat

Source: Adapted from Evolink-AI/awesome-gpt-image-2-API-Prompts character Case 360 by @RuzainaMeer (CC0 repo)

## Grayscale dance movement reference sheet · 灰度舞蹈动作参考表

- ID: `character-dance-sheet-001` · Status: verified · Aspect: 1:1

![Grayscale dance movement reference sheet](../../../images/image/character/character-dance-sheet-001.jpg)

```
Monochromatic grayscale illustration, 3D-rendered character, clean instructional reference sheet, white background, comic-style cell grid layout, technical diagram aesthetic, 4x4 grid of 16 panels separated by thin black border lines, same young female dancer with athletic build and ponytail in crop top baggy pants and sneakers in every panel, each panel a different full-body dance pose, no text, no numbers
```

- ✅ Tested: gpt-image-2 via Kolbo, 8 credits, pass (2026-12-29)
- ⚠️ Number badges garble; add numbering in post

Source: Adapted from Evolink-AI/awesome-gpt-image-2-API-Prompts poster Case 130 by @Ciri_ai (CC0 repo)
