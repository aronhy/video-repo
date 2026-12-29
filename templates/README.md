# Templates

Reusable prompt skeletons with variable tables. Each template generalizes a
family of styles from `data/styles.json`.

## UGC realism skeleton

```
Raw front-camera phone selfie of a {person} in {lived_in_setting},
arm's-length framing, real skin texture with natural shine, no beauty filter,
casual plain clothing, candid mid-sentence expression, uneven natural light,
photorealistic phone photo, vertical 9:16
```

| Variable | Examples |
|---|---|
| `{person}` | woman in her 30s, young man with glasses |
| `{lived_in_setting}` | messy bedroom, warehouse aisle, kitchen |

Rules: no "beautiful/glamorous" adjectives; plain clothing only;
text-only beats reference anchors for the raw look.

## Product hero skeleton

```
{product} on {surface} in {setting}, {lighting}, photorealistic product
photography, centered composition, shallow depth of field, no text,
no readable brand lettering except accurate hardware logo
```

Rules: product must match the reference exactly; verify logos zoomed-in;
reserve negative space if text will be added in post.
