# Templates for skin and makeup

## Makeup-only prompt

Use the identity reference for the same character, preserving face geometry, age, eye color, base skin tone and permanent marks. Use the cosmetics reference only for [specific colors, placement and blending]. Apply [style], with [eyes], [zone-specific finish], [blush], [lips] and [brows]. Preserve the approved hair, clothing, pose, camera, lighting and background. Keep cosmetics attached to the face with believable texture. Translate any exclusions to the provider's supported controls.

Useful combinations to adapt: natural makeup + satin finish + soft lip stain; soft glam + soft smokey eye + restrained lip gloss; editorial + duochrome eyeshadow + localized pearlescent highlight. These are starting choices, not personal preferences of the user.

## Skin descriptor

Character/version: [accepted identity]. Shot scale: [close-up/medium/wide]. Base: [existing or requested skin behavior]. Finish by zone: [T-zone, cheeks, eyelids]. Microtexture: [feature + scale + zone + intensity]. Persistent marks: [from bible]. Temporary state: [from scene]. Do not infer every feature from age or occupation.

## 3D handoff

| Visual property | Candidate representation | Check |
|---|---|---|
| Pigment variation, freckles, tattoo | Color/albedo and masks | Do not bake directional illumination into color |
| Dry versus shiny zones | Roughness/specular response | Check under more than one light direction |
| Fine pores and folds | Normal/bump | Scale, orientation and strength at delivery distance |
| Silhouette-relevant relief | Geometry/displacement where justified | Actual subdivision and renderer support |
| Fine facial hair | Hair/geometry or appropriate representation | Close-up scale and rim light |

The table is a planning map. It does not establish a particular shader model or medical interpretation.
