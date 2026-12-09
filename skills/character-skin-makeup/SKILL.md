---
name: character-skin-makeup
description: Specify believable character skin and transfer makeup while preserving an existing identity. Use for portrait or beauty prompts, makeup variants, localized skin repairs and 3D skin-material briefs; not medical diagnosis or a new character identity bible.
metadata:
  version: "1.0.0"
---

# Keep identity, skin structure and cosmetics separate

Read the accepted character reference or bible. Choose the requested operation: makeup-only edit, skin-texture specification, or 3D material handoff. Preserve the chosen style; photoreal pores are not mandatory for a stylized character.

## Makeup transfer

Assign the identity image and makeup reference different roles. The second supplies pigment placement, blending, liner shape, lip finish and cosmetic surface treatment; it does not supply face geometry, age, skin tone, pose, hair, lighting or wardrobe. Distinguish changing apparent contours with makeup from reshaping facial anatomy.

Describe makeup through six components: overall style, eyes, skin finish, blush, lips and brows. Style names are search vocabulary; add visible details when the name is ambiguous. Pick compatible finishes or specify different zones. A matte cheek and glossy eyelid can coexist; globally matte and globally oily skin conflict.

For a makeup-only request, keep other appearance variables fixed unless explicitly changed. Do not add pores, scars, freckles, ethnicity or age changes merely to make the image more realistic. Inspect identity drift as well as makeup fidelity.

## Skin specification

Use only the attributes needed for the shot: base behavior, finish, pore scale, pigmentation, microtexture and any requested story marks. Give each local attribute a body zone and qualitative intensity (barely visible, subtle, naturally visible, pronounced). These words are art direction, not calibrated numeric controls.

Separate persistent identity marks from temporary state such as perspiration, cold redness, makeup or pressure marks. Keep microtexture consistent with image scale and lighting; a wide shot should not gain macro-sized pores. Avoid accumulating conditions from the glossary without a character reason.

For 3D, distinguish albedo/color, roughness/specular behavior, normal/bump, displacement and local masks. A text request for a realistic skin shader does not create those maps or prove their suitability. Inspect the actual renderer and material before proposing socket values. See [templates and QA](references/skin-makeup-briefs.md).

## Review

Compare the identity reference and result for face proportions, age, eye color, base skin tone, permanent marks, hairline and approved expression. Check eyeliner edges, lip boundaries, cosmetic blending, pore scale, lighting-dependent highlights and transitions to ears/neck/hands. For video, sample several moments and review playback for crawling texture and jumping makeup. Accurate transfer requires an observed result, not only an identity-preservation prompt.

Return the reference-role map, editable specification/prompt and acceptance criteria. If generation or shader editing is requested, use the applicable image tool or existing Blender integration; drafting alone does not authorize paid generation or training.
