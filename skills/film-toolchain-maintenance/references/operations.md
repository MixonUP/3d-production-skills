# Change record and rollback

Record the host version, old and new extension versions, source URL or repository commit, and files or preferences touched. Stage the new version in an isolated profile or a copy of the project when the host permits this.

1. Open a small project that exercises the affected feature. Retain its pre-change output and note the expected result.
2. Test registration, exercise one real operation, save/reopen the project and compare its output. Check existing project compatibility where projects share a profile.
3. If the test fails, restore the previous component and preferences, reopen the same project and repeat the failing operation. Preserve the observed error for the next attempt.

When comparing two plugins, use the same material, frame range and delivery settings. Record manual repair time along with render time. In Blender, cross-check host compatibility in the [official extensions directory](https://extensions.blender.org/).
