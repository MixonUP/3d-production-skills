# Discover the Topaz installation

Record the Topaz Video edition and version, FFmpeg build, GPU and driver relevant to this shot. Use Topaz's bundled FFmpeg to inspect `-h filter=tvai_up`, `-encoders` and `-decoders`. Ordinary FFmpeg/ffprobe can handle input inspection and delivery QC.

Locate the model definitions and model weights separately. Set `TVAI_MODEL_DIR` and `TVAI_MODEL_DATA_DIR` in the child process when required. An installed model definition does not establish that weights, licence or inference are available. Confirm that the selected model accepts the input and writes a small new output before rendering a full shot.

For the supplied planning script invoke `python scripts/prepare_baseline.py --help`. It reads source metadata and current CLI capabilities, then writes a plan only when requested. Use `--topaz-dir`, `--ffprobe`, `--model-dir` and `--data-dir` to override discovered locations. Record input/output path, model, parameters, frame range and version in your shot's own working directory.
