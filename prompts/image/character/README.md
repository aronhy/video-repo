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
