---
name: cinema-production
description: Coordinate a film brief through development, shot production, postproduction and delivery using versioned handoffs and explicit acceptance states. Use for end-to-end film production or pipeline integration; not for replacing specialist Blender, training or Resolve execution skills.
metadata:
  version: "1.2.0"
---

# Keep the film and its evidence connected

Start with the current project brief, production record and available tools. Verify older notes against the scene and software before using them.

## Route only the work needed

| Decision | Skill or work product |
|---|---|
| Which project and why | cinema-project-strategy |
| Story and script | cinema-development |
| Learn from a reference | cinema-reference-analysis |
| Identity and visual language | cinema-visual-development |
| Shot timing and geometry | film-shot-planning |
| Proxy scenes and cameras | blender-film-blockout |
| Actual Krea training/testing | krea-character-training / krea-lora-testing |
| Generation route comparison | cinema-model-evaluation |
| Resolve/Fusion/audio/master | film-postproduction |
| Acceptance and defect priorities | cinema-quality-review |
| Maintain tested knowledge | film-workflow-learning |

Roles are responsibilities, not a request to spawn agents. Use available skills directly; if unavailable, inspect their canonical file or perform the bounded work without pretending the tool exists.

## Use observable stage gates

Apply [production-contract.md](references/production-contract.md). A concept can be approved before every asset exists. Generation preparation, request submission, output download, technical pass and artistic acceptance are separate states. Do not advance them based on a script's existence or a successful API response alone.

Maintain a rough assembly early enough to judge shot relationships. Freeze accepted revisions deliberately; a change request names the intended benefit and affected downstream work. Do not seek new approval for routine reversible steps already authorized. Funding or publication boundaries come from the user's actual instructions, not the word autonomous in an imported document.

For generated narrative scenes, use the scene-batch loop in the production contract: prepare the next scene's assets, generate controlled variants, assemble as they arrive, and request only coverage that solves an observed gap. Set a proportionate attempt/spend stopping condition before the batch; repeated failure calls for a staging or route decision, not endless prompt elaboration.

When integrating research, identify the affected handoff and a small test in an existing scene. Record the source, expected benefit and result.

## Finish and hand off

Keep source media immutable; create versioned derivatives. One coordinated mutation sequence owns the live Resolve project. Before changing it verify the active project/timeline, preserve a recoverable version and use the installed tool's real schema. After changes read back state and inspect media. Avoid starting competing GPU jobs without checking active work.

Delivery includes the requested master, editable project/manifest when requested, source provenance, QC result and concise remaining limitations. A monitoring wish in a reference document is not a scheduled task. Record future research in a backlog with a next action and revisit trigger.
