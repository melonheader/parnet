# PanRBPNet: A RBP-binding-informed RNA Foundation Model

[![codecov](https://codecov.io/gh/melonheader/parnet/branch/main/graph/badge.svg)](https://codecov.io/gh/melonheader/parnet)

PanRBPNet - or `parnet` - is a multi-task extension of our previous [RBPNet](https://genomebiology.biomedcentral.com/articles/10.1186/s13059-023-03015-7) model for prediction RNA-protein binding at nucleotide resolution. 

> [!WARNING]  
> This package is under heavy development and while it's API is somewhat stable, it can change at any time and without warning. If you are using this package in your own research, it's highly recommended to either 1) fork the respository or 2) pin the version / commit of the package you are using. 

## Installation

### 1. Install `uv` (recommended)

If you already have `uv`, skip to step 2.

Linux / macOS:
```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Alternative with `pipx`:
```
pipx install uv
```

Verify:
```
uv --version
```

### 2. Create the project environment

From the repository root:
```
uv sync
```

This creates `.venv` from `pyproject.toml` and `uv.lock`.

`uv` environment policy:
- Do not commit `.venv`.
- Commit `uv.lock` for reproducibility.
- Re-create `.venv` any time with `uv sync`.

### 3. Run commands in the correct environment

Always use `uv run ...` to avoid accidentally using the wrong Python:
```
uv run parnet --help
uv run parnet predict --help
```

Run Python scripts:
```
uv run python your_script.py
```

Run inline Python one-liners:
```
uv run python -c "import parnet; print(parnet.__version__)"
```

### 4. Optional dependency groups

Install extra groups when needed:
```
uv sync --extra dev --extra test --extra docs --extra bioio --extra hf
```

Common workflows:
```
uv sync --extra test
uv run -m pytest -q

uv sync --extra docs
uv run mkdocs build --strict
```

### 5. Reproducible installs

Regenerate lockfile after dependency changes:
```
uv lock
```

Use frozen lockfile resolution in CI/repro runs:
```
uv sync --frozen
```

### 6. Editable install from repository

If you explicitly want editable install semantics:
```
uv pip install -e .
```

For most development tasks in this repo, `uv sync` + `uv run` is sufficient.

### 7. If `uv` is not available

Fallback with standard `pip`:
```
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .
```

With optional extras:
```
python -m pip install -e ".[dev,test,docs,bioio,hf]"
```


## Dataset

Parnet's training datasets are stored in Huggingface's dataset format (HFDS). The primary training dataset of this study, which is composed of 223 eCLIP tracks from the ENCODE project, can be obtained via: 

### Download compressed TFDS dataset
```
wget https://zenodo.org/records/14176118/files/encode.filtered.5.hfds.tar.gz
```

### Unpack TFDS dataset
```
tar -xJf encode.hfds.tar.xz
```

## Usage

```
Usage: parnet [OPTIONS] COMMAND [ARGS]...

Options:
  --help  Show this message and exit.

Commands:
  build-dataset
  predict
  train
```

### CLI

Use the CLI through `uv`:
```
uv run parnet --help
uv run parnet train --help
uv run parnet predict --help
```

### Python scripts

Example script `run_predict.py`:
```python
import torch

model = torch.load('models/RBPNet_11M_0.5.0.pt', map_location='cpu', weights_only=False)
out = model.predict_from_sequence('A' * 50)
print(out['total'].shape)
```

Run with the managed environment:
```
uv run python run_predict.py
```

### Notebooks (`marimo` and Jupyter)

`parnet` works with both `marimo` and Jupyter. The key rule is: launch notebook tools via `uv run` so they use this repo's environment.

Notebook tooling options:
- Ephemeral (no changes to `pyproject.toml` / `uv.lock`):
```
uv run --with marimo --with jupyterlab --with ipykernel marimo edit
```
- Reproducible team setup (recommended for shared notebook workflows):
```
uv add --dev marimo jupyterlab ipykernel
uv lock
uv sync --frozen
```

Run `marimo`:
```
uv run marimo edit
```

Run JupyterLab:
```
uv run jupyter lab
```

If you need a dedicated kernel for this environment:
```
uv run python -m ipykernel install --user --name parnet --display-name "Python (parnet)"
```

Notebook compatibility guidance:
- `marimo`: reproducible app-style notebooks, great for sharing analysis workflows.
- Jupyter: fully compatible, widely used for exploratory work.
- In either tool, import paths and package versions are correct when launched with `uv run`.
