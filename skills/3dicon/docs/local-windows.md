# 3dicon on Windows

From this skill folder, create a Python virtual environment and install the dependencies. Put FFmpeg on PATH. The CLI reads provider keys from the environment or a local .env file.

```powershell
py -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m iconloop --help
```

With a prepared still image, inspect the motion request before rendering.

```powershell
.venv/Scripts/python -m iconloop --out output/icon animate --still example.png --strategy event --energy calm --motion "The latch opens once and closes again" --dry-run
```

Use the static PNG or an alpha image sequence when the target engine needs a sprite atlas. Test playback, timing and edge transparency in the target application. See [the workflow](../SKILL.md) and [upstream provenance](../UPSTREAM.json).
