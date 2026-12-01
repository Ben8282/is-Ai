# is-ai

Upload a photo and find out whether it's AI-generated or not It also runs on your own computer heres the ai we used
[Smaug AI Image Detector](https://huggingface.co/abacusai/Smaug-AI-Image-Detector).
please note It is not 100% accurate.

## Setup

You need [uv](https://docs.astral.sh/uv/).

```
uv venv
uv pip install -e . --torch-backend=auto
```

`--torch-backend=auto` finds your GPU and installs the matching version of PyTorch:
NVIDIA (CUDA), AMD (ROCm, Linux only), or CPU if there's no supported GPU.

If your only GPU is an Intel integrated one, use `--torch-backend=cpu` instead.
The Intel build is several GB bigger, and the detector can't use it.

## Run

```
uv run --no-sync is-ai
```

Then open http://127.0.0.1:7860. The first run downloads the model (about 880 MB).

## Notes

- Don't use plain `uv run`, `uv sync` or `uv add` in this project. They would replace the
  PyTorch build that `--torch-backend` picked. Always add `--no-sync` to `uv run`.
- To add a package: type it into `dependencies` in `pyproject.toml`, then run the install
  command again.
