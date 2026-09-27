# LLMs from Scratch

Build and understand large language models from the ground up with PyTorch, step by step.

This repository is a hands-on learning project and companion codebase for developing a ChatGPT-like LLM without relying on a black-box framework. It walks through the core ideas behind tokenization, embeddings, attention, transformer blocks, pretraining, finetuning, and inference.


## Why this project matters

Modern LLMs are powerful, but many of their essential building blocks are surprisingly approachable once broken down properly:

- tokenization and text preprocessing
- embeddings and positional encoding
- attention and multi-head attention
- transformer architecture
- pretraining on large corpora
- evaluation and finetuning
- practical inference and model loading

This project turns those concepts into real code, so you can read theory, implement the model, and see the behavior in practice.


## What is included

- executable Jupyter notebooks for each main chapter
- reusable Python modules and helper functions
- bonus materials for performance, optimization, and experimentation
- optional package support for importing chapter code
- setup guidance for local development, Docker, and cloud environments


## Repository layout

```text
.
├── ch01/                     # Getting started and concept framing
├── ch02/                     # BPE/tokenization, data pipelines, embeddings
├── ch03/                     # Attention mechanisms and transformer basics
├── ch04/                     # Transformer blocks, efficiency, KV cache, variants
├── ch05/                     # Pretraining, weight loading, and model training
├── ch06/                     # Classification and finetuning workflows
├── ch07/                     # Instruction tuning and evaluation
├── appendix-A/               # Supplementary appendices and supporting material
├── appendix-B/               # Additional reference content
├── appendix-C/               # Additional reference content
├── appendix-D/               # Supplementary implementations
├── appendix-E/               # Supplementary implementations
├── pkg/                      # Python package code for llms_from_scratch
├── setup/                    # Local setup and environment guidance
├── requirements.txt          # Base project dependencies
├── pyproject.toml            # Package metadata and project configuration
├── pixi.toml                 # Pixi environment configuration
├── LICENSE.txt               # Repository license
├── CITATION.cff              # Citation metadata
└── README.md                 # Project overview
```


## Learning path

The chapters are designed to be read in order, with each one building on the previous implementation.

### Chapter 1
Introduction and conceptual groundwork for understanding LLMs.

### Chapter 2
Dataset creation, tokenization, batching, and the basics of model input pipelines.

### Chapter 3
Self-attention, causal masking, and multi-head attention.

### Chapter 4
Transformer blocks, feed-forward layers, training/inference behavior, and efficiency topics.

### Chapter 5
Pretraining on unlabeled text and loading pretrained GPT-style weights.

### Chapter 6
Classification pipelines, evaluation, and practical finetuning patterns.

### Chapter 7
Instruction tuning and model evaluation for follow-up generation tasks.


## Quick start

### 1) Clone the repository

```bash
git clone https://github.com/rasbt/LLMs-from-scratch.git
cd LLMs-from-scratch
```

### 2) Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

You can also install the project as an editable package:

```bash
pip install -e .
```


## Extra environment options

This repository supports several developer setups:

- standard Python virtual environments
- uv-based installs
- [setup/README.md](setup/README.md) for Docker, cloud, and local setup guidance
- optional bonus dependency group for extra experiments and interfaces

For example:

```bash
uv pip install --group bonus
```


## Running notebooks

Most of the learning experience lives in the chapter notebooks. Open them with Jupyter Lab or VS Code:

```bash
jupyter lab
```

Then navigate into the relevant chapter folder and start with the main chapter notebook.


## Importing the project package

The repository also includes a reusable package for importing chapter code:

```python
from llms_from_scratch.ch02 import GPTDatasetV1, create_dataloader_v1
from llms_from_scratch.ch03 import SelfAttention_v1, MultiHeadAttention
from llms_from_scratch.ch04 import GPTModel, generate_text_simple
from llms_from_scratch.ch05 import train_model_simple, load_weights_into_gpt
```

See [pkg/llms_from_scratch/README.md](pkg/llms_from_scratch/README.md) for package-specific usage details.


## Recommended workflow

For the best learning experience, use the repository in this order:

1. Read the chapter conceptually before coding.
2. Run the notebook code in order.
3. Try the exercises and compare your results.
4. Review bonus materials for deeper explorations.
5. Use the ideas in your own experiments or side projects.


## Main project goals

- demystify how LLMs work internally
- implement training and generation from scratch
- emphasize understanding over memorization
- make the concepts practical and reproducible
- provide a path from theory to working models


## Project status

This is an educational and research-oriented repository focused on learning, experimentation, and reproducibility. It is designed for developers, students, and ML practitioners who want to understand the mechanics behind modern language models.


## License

This project is licensed under the terms of the MIT-style license included in [LICENSE.txt](LICENSE.txt).


## Additional resources

- [setup/README.md](setup/README.md) for local setup and environment instructions
- [pkg/llms_from_scratch/README.md](pkg/llms_from_scratch/README.md) for package usage
- chapter-specific readmes under each folder for deeper implementation guidance


## Contributing and learning

This project is primarily educational, so the emphasis is on clarity, reproducibility, and practical understanding. If you are working through the chapters, the best way to get value is to read the notebooks, run the code, and experiment with the model behavior.


---

Made for learning, building, and understanding modern LLMs from the ground up.
