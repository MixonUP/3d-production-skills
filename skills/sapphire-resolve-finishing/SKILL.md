---
name: sapphire-resolve-finishing
description: Apply and evaluate Boris FX Sapphire OFX effects in DaVinci Resolve or Fusion, including restrained glow, tracked masks, reusable Builder presets and verified exports. Use for Sapphire shot finishing and plugin-specific troubleshooting.
---

# Sapphire in Resolve

Check the project's effect requirements, active timeline and working colour space. Confirm the Sapphire plugin is registered and licensed for the selected host.

Use the parameter names exposed by this installation. Reinspect the controls after changing the host or plugin release.

## Establish the live host

Read Resolve edition/version and installed Sapphire version. An OFX bundle on disk does not prove Resolve loaded it; a full Sapphire license does not imply Resolve Studio. Consult the matching official supported-hosts table and release notes, preserving uncertainty for unlisted versions. Do not update a pinned host to solve discovery.

Use the existing Resolve MCP connection. After a user-completed installation, save before a necessary Resolve restart, then restore the bridge. Do not interrupt an installer or render. Inspect registered effects and actual inputs before assigning parameters: UI labels are not guaranteed scripting IDs. If API coverage is insufficient, use the available approved UI tools for that operation.

## Build a shot-specific test

Work on a new timeline/comp version. State the intended visual improvement and choose a representative moving interval plus a difficult edge/occlusion frame. Keep an identical bypass reference at the same resolution and color settings. Check upstream effects to avoid doubling bloom or sharpening.

For glow, distinguish emission selection from output blending. S_Glow's Mask gates the source before generating the halo; clipping the finished output with a tight matte can cut off that halo. Tune selection, extent and intensity independently; judge faces, highlight detail and temporal stability. See [S_Glow reference](https://borisfx.com/documentation/sapphire/ofx/glow/). Use host bypass for A/B; `Bypass Mocha` only disables the Mocha mask.

If tracked masks are needed, confirm integrated Mocha works in this host edition. Track from a clear reference frame in both directions, inspect occlusions and save back to the effect. When unavailable, use supported Fusion tracking/masks and verify the actual OFX mask connection; do not assume a generic Fusion EffectMask is equivalent to the plugin's emission input.

Use S_Effect/Builder for a reusable combination only after its constituent effects work. Expose a small number of meaningful artistic controls and test saving/reloading the preset. Preserve a host project backup alongside the preset.

## Verify the result

Read back parameters and graph connections after MCP writes. A successful Lua return is insufficient: inactive Fusion comps have previously accepted commands without creating visible nodes. Activate the intended comp/page, verify node identity and render a small test. Use matching-frame A/B images and inspect motion before a full export. Reject watermark, missing frames, clipping, mask chatter or unexpected color shifts.

Check existing color management before introducing Sapphire OCIO transforms; avoid applying an output transform twice. Record effect version, settings, mask source, timeline, frame interval, render format and output location. Validate final dimensions, frame count, frame rate and decode errors. Distinguish technical verification from artistic acceptance.

## References

- [OFX manual and effect index](https://borisfx.com/documentation/sapphire/ofx/intro/)
- [Compatibility, presets, Builder, Mocha and color management](https://borisfx.com/documentation/sapphire/ofx/general-info/)
- [Supported hosts](https://borisfx.com/products/sapphire/supported-hosts/)
- [Builder training](https://vfx.borisfx.com/sapphire-essentials-working-in-builder)

This skill is an authored workflow based on documentation and project experience. It is not evidence that Sapphire has been installed, licensed, rendered or artistically accepted on a particular machine.
