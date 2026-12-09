---
name: blender-ai-surface-control
description: Prepare camera matches, stable 3D textures, masks and depth references using fSpy, Camera Shakify, StableGen and ComfyUI-Blender. Use for controlled Blender-to-AI/Fusion handoffs; not character training or selecting a video model without a request.
metadata:
  version: "1.0.0"
---

# Controlled surfaces and camera handoffs

Start from the source shot and intended edit. Check the Blender version, the selected add-on and one representative operation. Use the [handoff checks](references/operations.md) for the camera, surface and receiver.

## Choose the smallest useful route

- Perspective from a still: fSpy, then proxy geometry and a camera comparison. A generated image may have inconsistent vanishing points; solve the required region and report approximation.
- Repeated prop appearance across views: StableGen on a fixed mesh, then unseen-view and bake checks. Do not infer face consistency from a prop test.
- Comfy controls inside Blender: ComfyUI-Blender only when it improves the current iteration loop. First validate the workflow in ComfyUI. A bridge does not create temporal consistency.
- Camera character: Camera Shakify on an approved base move; compare bypass and avoid double shake in generation.
- Fusion handoff: beauty plus the necessary masks/data. Prefer separate masks when EXR/Cryptomatte support is unverified.

## Preserve the control contract

Record output dimensions, frame rate and frame range convention, camera transforms, focal length, sensor size, object IDs, alpha association and the color space of each pass. Export depth as data. Use one near/far mapping throughout the shot and verify polarity with the receiving tool. Inspect empty background and a foreground silhouette before running the full range.

Choose controls the receiving workflow actually accepts. A model that expects a camera-space depth sequence may interpret normalized disparity differently. Run one known near/far arrangement through the receiver before committing to a sequence.

## Execute and judge

Use the existing Blender MCP for live work after inspecting addon/scene status. Preserve the user scene. Background Blender is appropriate for isolated installation or functional tests; factory startup belongs only in a new process. Keep project revisions, not a reset of the active scene. Read the actual installed API before manipulating unfamiliar operators.

For ComfyUI, distinguish the running process from newly installed files. Do not clear or interrupt an unrelated queue. Save workflow JSON, node/model versions, seed, source hashes and output provenance. Serialize GPU tasks; do not infer permission to interrupt training.

Inspect the camera render and full temporal result. Check perspective, contact, occlusion, seams, temporal stability and identity separately. Save a bypass or baseline and list remaining defects with their frame ranges.
