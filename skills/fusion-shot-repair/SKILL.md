---
name: fusion-shot-repair
description: Diagnose and repair local shot defects in Resolve Fusion using masks, planar tracking, patches and optional mesh workflows. Use for compositing repair and Blender pass integration; not general editing or promises to reconstruct severely inconsistent AI geometry.
metadata:
  version: "1.1.0"
---

# Repair the measured defect

Identify the source clip, affected frame range, frame rate, repair target and available handles. Check the active project and timeline before editing. Use the [repair examples](references/operations.md) to choose an appropriate test. A single still supports a spatial check only.

## Select by failure type

- Rigid planar patch: begin with native Planar Tracker/Planar Transform and masks.
- Deforming cloth/skin: consider mesh tracking and unwarp/edit/rewarp; first determine if pixels remain visible and geometry remains coherent.
- Mask from Blender: verify exported channels/metadata and host support. Native Cryptomatte and the open Fuse are separate implementations. Use separate mattes when support is unresolved.
- Noise: compare temporal detail and ghosting before denoising. Denoising does not restore changing anatomy.
- Color/look: establish the actual input transform before grade, grain or halation. Respect intended animation texture and motion.
- Large topology change or disappearing object: compare repair effort with a shorter edit or regenerated shot; do not promise a tracker will recover missing content.

## Build a reversible repair

For local edits, use the [repair contract](references/repair-contract.md): bind the exact source and clock, separate the editable core, blend region, occlusion holdouts and allowed shadow/reflection changes, and verify preservation outside their union. A generative mask or preserve prompt is not proof of pixel preservation. Enforce it by compositing over source pixels when needed.

Preserve source media and original composition. Use a new comp/timeline revision. Keep tracking region, reference frame, patch source, mask/feather, mix and bypass accessible. Separate tracking from final appearance adjustments. Match occlusions, lighting, sharpness, motion blur and grain only as needed for the shot.

For mesh workflows, edit between unwarp and rewarp stages; watch fold collapse, stretching and newly revealed areas. This is not a guarantee of recovered information. Consult the installed plugin's actual docs and license status before executing commercial operations.

Use existing Resolve MCP after verifying project identity and capability. A successful API call does not prove the node exists in Free or that pixels are correct. When a GUI/API step cannot be completed, save a concrete composition/recipe and state which operation remains unverified rather than inventing a result.

## Accept and preserve

Review the full repaired range at normal speed and inspect difficult frames. Compare baseline/bypass with track drift, edge artifacts, color continuity and temporal stability; inspect exported output, not only viewer stills. Technical and artistic acceptance are separate.

Save source identity, exact frames/FPS, node/plugin versions, parameters, before/after and editable comp. Record failures and effort. For repeated gaps, use the build-or-buy procedure; create the narrowest own macro/Fuse/script with a test instead of claiming equivalence to an entire commercial package. Keep old dependencies for old projects until migration is verified.
