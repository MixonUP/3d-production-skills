---
name: topaz-video-finishing
description: Enhance, denoise, upscale and retime video with the installed Topaz Video on Windows, prepare reproducible CLI jobs, compare models and return verified media to Resolve through MCP. Use for Topaz video finishing; not Topaz Photo/Gigapixel or game DLSS.
metadata:
  version: "1.0.0"
---

# Topaz video finishing

Use the existing Topaz installation to solve a visible shot defect. Preserve composition, character identity, intended cadence, sound and colour. Choose the lightest treatment that passes a moving comparison; a newer or more expensive model is a candidate, not a quality result.

## Check the active installation

- Identify the host edition and the exact Topaz release before choosing application, CLI or plugin integration.
- Check which model definitions and weights are available on the target host.
- For frame-accurate handoff, write a new media file and import it into a duplicate timeline in Resolve.
- Estimate GPU headroom for the shot and observe progress on a short representative interval.

## Pick the relevant depth

| Task | Read |
|---|---|
| Installed model, runtime and binary locations | [Installation discovery](references/local-state.md) |
| Faces, noise, sharpness, newer diffusion models | [Models and controls](references/models-controls.md) |
| CLI job, missing encoder/model, memory error | [Windows CLI](references/windows-cli.md) |
| Timing, audio, colour and Resolve MCP return | [Round trip](references/resolve-roundtrip.md) |
| Model comparison, moving QA, acceptance | [Evaluation](references/evaluation.md) |
| Tutorials, GitHub skills and claim provenance | [Learning and sources](references/learning-sources.md) |

For editing/grades/audio design beyond the Topaz handoff use `film-postproduction`. For DLSS Neural Rendering use `dlss5-video-finishing`; DLSS relighting and Topaz restoration are different operations. Don't add both merely because both exist.

## Operational loop

1. Identify the source and delivery contract: source hash/path, progressive/interlaced, rational FPS and cadence, integer source range, dimensions/SAR, SDR/HDR/colour tags, audio tracks, output size and approved motion. Inspect media; filenames and presets are not measurements.
2. For a clean AI-generated shot, compare bypass against a conservative Proteus candidate. Pick another model only for a specific visible defect.
3. Freeze a recipe with exact model ID/version, GUI mode or exported command, source range, encoder, model directories, colour/audio treatment and output path. `scripts/prepare_baseline.py` writes a **plan only** for the narrow historical H.264 SDR progressive 2x route. It does not process video, download weights or validate activation. Unsupported input needs a tailored plan, not forced conversion to fit the helper.
4. When processing is requested, compare a short moving interval, then render the selected settings to a new revision. Use non-overwriting outputs, argv lists rather than shell interpolation, explicit logs and exit codes. GUI slider numbers do not map universally to CLI floats; derive unfamiliar modes from the installed app's exported command and local help.
5. Validate frames/PTS, dimensions, audio and colour, then inspect motion. A successful filter call, licence heartbeat, metadata probe or still frame alone is not final acceptance. Reimport through MCP only into the intended project/timeline revision and read back the result.
6. Save the settings and evidence alongside the shot, including motion-review findings and unresolved artifacts.

Report separately: prepared, locally executed, technically passed, visually/audibly reviewed, accepted by user. Do not claim a universal best model or infer a fresh account entitlement from an old successful run.
