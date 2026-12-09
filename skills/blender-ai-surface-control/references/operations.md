# Handoff checks

- **Camera match.** Select two directions that are parallel in the photographed scene; solve the camera, set a known length and compare a proxy render to the plate. If a synthetic image suggests competing vanishing points, prioritize the region receiving the edit. [fSpy](https://fspy.io/)
- **Projected texture.** Save the source view and inspect a side and rear view of the textured mesh. Reproject or paint view-dependent holes before handing the prop to a moving camera.
- **Depth and masks.** Render a tiny range with two objects at different distances. Import the pass at the receiving end and verify front/back order, silhouette and frame alignment. Check sample frames at the ends of the shot for depth flicker.
- **Handoff.** Include a color-managed beauty image, untouched data passes, camera/frame metadata and an example frame. For blockout use [Blender film blockout](../../blender-film-blockout/SKILL.md). For optional integrations use [toolchain maintenance](../../film-toolchain-maintenance/SKILL.md).
