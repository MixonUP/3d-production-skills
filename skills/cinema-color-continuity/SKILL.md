---
name: cinema-color-continuity
description: Define a project palette and diagnose color mismatch or temporal drift in AI film shots. Use for look bibles, reference matching, grading plans and color review; route actual Resolve editing through the installed postproduction workflow.
metadata:
  version: "1.0.0"
---

# Connect the project look to measured footage

Identify the intended emotional arc, accepted look references and delivery target. Keep deliberate scene changes separate from unintended drift. A repeated palette phrase is a useful shared brief, not a deterministic color lock.

## Specify the look

Record palette roles (dominant, support, accent), saturation, tonal contrast, shadow/highlight character, skin and product-color priorities, texture and allowed variation between scenes. Use a versioned short prompt block and a reference frame. For a series, compare contrasting situations such as portrait, environment, daylight and night before calling the look robust.

Keep the approved camera, focus, depth of field and framing fixed while matching the grade. Match grain and movement separately if the shot calls for them.

## Diagnose before grading

Inspect actual media metadata, project color management and reference provenance. Do not assume all AI outputs are Rec.709, log or an invented "AI Gamma". Where interpretation is unknown, label the working assumption and check it rather than adding a speculative transform. Avoid applying both an input transform and a LUT that repeats it.

Use playback and scopes with stable or tracked regions. Whole-frame histogram changes can come from subject motion, cuts or motivated lighting. Compare reference moments and adjacent shots for exposure, balance, skin, product color and clipped detail. Skin-tone guides are diagnostic references; colored lighting and the accepted look may justify deviations.

## Prepare a correction plan

Establish consistent input/output interpretation, then correct exposure and balance, match shots, make localized adjustments and apply the creative look at a strength justified by the images. Preserve intended temporal lighting changes. Temporal noise reduction, deflicker and color matching solve different problems; choose based on the observed defect and check for trails or softened detail.

For execution use the film-postproduction skill and the available Resolve tools. Check the actual edition and installed effects before relying on noise reduction, Magic Mask or grain.

Deliver a look record, mismatch diagnosis, correction sequence and comparison plan. Inspect the actual export as well as the viewer; target settings follow the delivery contract, not a universal social-media saturation boost. See [review template](references/color-review.md).
