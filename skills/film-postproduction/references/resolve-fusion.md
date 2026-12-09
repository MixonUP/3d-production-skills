# Resolve / Fusion operations

## The connection

Identify the bridge, Resolve edition/version and scripting mode advertised by the active host. Record the session identity before editing.

Read the Scripting README shipped with this Resolve build to confirm API and installation requirements.

Check .GetCurrentProject(), timeline and media-pool access through the available interface. Use the actual method names advertised by that bridge.

## Editorial assembly

Plan clip placement from source ranges and record-frame positions. Resolve 21.0 lacks general position/trim setters for existing timeline items; reconstruct a new timeline from clipInfos when appropriate instead of claiming a nonexistent move operation. Re-list items and confirm source, track, start and length. Check transition handles and actual rendered transition behavior.

Explicitly read both timeline frame rate and playback rate after a change. If a setter is unavailable, the host UI can supply that setting.

## Build a reusable effect

Prefer a Fusion node graph with a small set of meaningful controls. For a cast shadow those might be geometry/mask transform, opacity, softness and timed motion; for snow, depth layers, particle size/density and speed. Preserve independent art direction and avoid baking the entire scene into one uncontrollable effect.

First make one composition render correctly on a disposable or authorized timeline. Verify MediaIn/MediaOut connections, alpha premultiplication, frame range and color treatment. Then package as .setting with public controls and reapply it to a second clip of different length. A successful graph import is not enough: confirm visible output and compare parameter changes.

Refer to the Fusion documentation for the installed Resolve version when publishing a macro or template.

Do not promise generic access to every third-party plugin parameter through Resolve MCP. When API access is missing, prefer a supported preset, file-based handoff or justified UI step. Keep that limitation visible in the result.
