---
name: blender-game-asset-factory
description: Prepare, clean and export Blender or AI-generated assets into Godot with scale, PBR, collision and provenance checks. Use for game props, modular kits and Tripo handoffs, not film-only previs.
---

# Turn candidates into engine assets

Identify the active Blender scene, target collection, export location and game project. If driving Blender remotely, confirm the responding instance by reading the current scene and application version. A separate background process can test export from a disposable copy.

Preserve original generated/downloaded input and make a working revision. Record source, model/version, request parameters when available, permitted use, task ID, seed, attempts and manual repair time. A successful generation is `generated_candidate`, not an accepted game asset.

Prefer modular modeling for architecture and mechanical parts with fixed dimensions. For a generated prop, inspect baked-in lighting, projection seams, unseen sides and thin features. Check that the asset relights correctly under a moving key light before adopting its textures.

Use meters. Apply transforms deliberately before rigging/export; do not blindly apply an armature's transforms after animation authoring. Export glTF 2.0 with the exporter converting Blender Z-up to Godot Y-up; avoid a second manual 90-degree correction. Keep the DCC source outside Godot's runtime asset tree and publish the selected GLB revision into it.

Retopologize for silhouette and deformation needs, unwrap UVs, bake detail, and validate normal orientation and PBR channels. Procedural Blender node graphs need baking or an intentional engine shader. Produce gameplay collision independently of render detail. Reserve UV2 for lightmapping when required. LODs must preserve important silhouettes and character deformation.

Import the selected GLB into Godot. Measure bounds against the authored dimensions, inspect pivot and materials from several angles, then exercise the intended collision. Retain the source revision, export settings and the measured runtime cost.
