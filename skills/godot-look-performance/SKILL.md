---
name: godot-look-performance
description: Develop and verify Godot lighting, materials, atmosphere and rendering performance together. Use for visual quality passes, shader work and optimization on target hardware.
---

# Judge appearance and cost together

Record the selected renderer, target hardware, target resolution and frame-time budget. Take reference captures on the authoring machine and gather performance measurements on hardware representative of the players.

Build a reference frame at player height using large shapes, material values and a motivated key light before adding postprocessing. For mostly static final layouts evaluate LightmapGI with UV2 and reflection probes. Evaluate VoxelGI for bounded spaces or SDFGI for suitable larger/dynamic-layout cases; choose one based on constraints, leaks and cost. Do not enable every GI and screen-space effect by default.

Make a baseline using direct and ambient lighting. Compare it to a baked or dynamic GI configuration in the same scene. Look for actual light transfer, shadow leaks and reflection changes, then measure frame time.

Use the engine's actual shader language and ClassDB. In Godot 4 use `source_color` for relevant color uniforms and declared screen samplers for screen reads. `vertex()` is a stage, not a `shader_type vertex`. Read property names from the installed version when a snippet fails; do not repair by guessing similarly named API members.

Optimize the measured bottleneck: shader fill/overdraw, shadows, materials/draw calls, mesh complexity, physics or scripting. Split MultiMeshes spatially so culling can work; automatic LOD does not repair every skinned mesh. Alpha-heavy foliage and fog require motion checks, not just triangle counts.

Capture before and after with the same camera, exposure, resolution and scene state. Measure representative gameplay after warm-up, record frame-time distribution and hitches, and note GPU, CPU and renderer. Inspect the moving shot for temporal artifacts before accepting an optimization.
