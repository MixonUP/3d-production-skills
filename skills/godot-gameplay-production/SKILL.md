---
name: godot-gameplay-production
description: Build and debug playable Godot systems with typed GDScript, scene composition and engine verification. Use for gameplay, interactions, saves or agent handoffs in a Godot project.
---

# Produce a playable change

Find project.godot, the main scene and the engine version used by the project or CI. Open the scene with that version and inspect the existing hierarchy before introducing new scripted nodes.

Specify the player's action, observable result and failure case before implementing a new mechanic. Keep one owner for movement and physics; use Resources for authored data and signals for events across components. Do not create a large global framework for a single interaction. Autoload names and global `class_name` identifiers must not collide.

Inspect node paths, imported scene boundaries and signal connections before edits. Preserve `.uid` and import sidecars; keep behavior in wrapper scenes around imported GLB content. Prefer engine serialization over hand-writing complex PackedScene structures. When programmatically packing an instance, own its root but do not recursively replace owners inside the imported instance.

Run the smallest engine check that proves the change: import/parse, a behavioral scenario, then a rendered or playable check when appearance or interaction changed. Headless success proves neither visual quality nor GPU frame rate. Tests need a meaningful success marker and bounded execution; report engine errors even with exit code zero. Free temporary scene roots before quitting test runners.

When several contributors edit a scene, assign an owner to shared scene files and project settings. Review serialized diffs and scene behavior before merging parallel changes.

Record changed scene and script paths, the engine version, the command used for the test and the observed interaction. Name platforms still untested. Extend the project’s harness with a behavioral check when the new mechanic can regress outside existing coverage.
