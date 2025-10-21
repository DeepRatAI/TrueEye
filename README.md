# TrueEye v0.1.0# 🧿 TrueEye v0.1.0![TrueEye Banner](banner.gif)



[![Tests](https://github.com/DeepRatAI/TrueEye/actions/workflows/tests.yml/badge.svg)](https://github.com/DeepRatAI/TrueEye/actions/workflows/tests.yml)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)[![Tests](https://github.com/DeepRatAI/TrueEye/actions/workflows/tests.yml/badge.svg)](https://github.com/DeepRatAI/TrueEye/actions/workflows/tests.yml)[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)



Mock-based vision and text analysis tool for testing and development. Provides image captioning, VQA, and text generation without GPU or network dependencies.[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)



## Quickstart[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)[![FastAPI](https://img.shields.io/badge/FastAPI-0.68+-green.svg)](https://fastapi.tiangolo.com)



```bash[![LangFlow Ready](https://img.shields.io/badge/LangFlow-Ready-purple.svg)](https://github.com/logspace-ai/langflow)

# Install

pip install -e .**TrueEye** is a mock-based vision and text analysis tool designed for testing and development. It provides captioning, Visual Question Answering (VQA), and text generation capabilities without requiring GPU, network access, or heavy model downloads.[![NixOS](https://img.shields.io/badge/NixOS-Reproducible-blue.svg)](https://nixos.org/)



# Generate caption

trueeye caption --image sample.png

This v0.1.0 release provides a lightweight, deterministic package suitable for CI/CD pipelines, testing workflows, and offline development environments.# 🧿 TrueEye — Intelligent Media Literacy System

# Visual Question Answering

trueeye vqa --image sample.png --question "What is this?"



# Python API## ✨ Features**TrueEye** is an AI‑powered tool designed to analyze news articles and web

python -c "from trueeye.pipeline import run_task; print(run_task('caption', 'sample.png'))"

```content to detect narrative bias, identify the target audience and reveal



See [examples/00_quickstart.ipynb](examples/00_quickstart.ipynb) for interactive examples.- 🖼️ **Image Captioning** - Generate mock captions for imageshidden intentions or manipulative rhetorical structures. In other words, it



## Features- ❓ **Visual Question Answering (VQA)** - Answer questions about imagesdoesn't just detect fake news — it analyzes **who** the content is written



- Image captioning with mock outputs- 📝 **Text Generation** - Generate mock text from promptsfor and **why**.

- Visual Question Answering (VQA)

- Text generation and analysis- 📊 **Text Analysis** - Analyze text content (word count, entities, etc.)

- Deterministic, reproducible results

- Zero ML model dependencies- 🎯 **Deterministic Output** - Consistent, predictable mock responsesThis repository provides a production‑grade Python package containing both

- No GPU or network required

- CLI and Python API- 🚀 **Zero Dependencies on ML Models** - No GPU, no model downloads, no networkthe REST API and a simple frontend. The code is structured under

- CI/CD friendly

- 🧪 **Test-Friendly** - Perfect for CI/CD and automated testing`src/trueeye` with proper type hints, tests, continuous integration and

## Installation

- 🔧 **CLI & Python API** - Use via command-line or programmaticallydevelopment tooling. A local analysis stub is provided for offline testing.

### From Source



```bash

git clone https://github.com/DeepRatAI/TrueEye.git## 📦 Installation## 🚀 Demo

cd TrueEye

pip install -e .

```

### From PyPI (when published)The previous Hugging Face Space demo is no longer maintained. You can run

### Optional Dependencies

your own instance locally using the instructions below.

```bash

# For future LLM integration```bash

pip install trueeye[llm]

pip install trueeye## 🚀 Usage Options

# For future OCR capabilities

pip install trueeye[ocr]```



# For legacy FastAPI modeTrueEye offers **two usage modes** depending on your needs:

pip install trueeye[api]

### From Source

# For development

pip install trueeye[dev]### 🏗️ **Option A: Complete Application (Recommended for production)**

```

```bash

## Usage

# Clone the repository- ✅ **Modern web interface** with custom UI

### Command-Line Interface

git clone https://github.com/DeepRatAI/TrueEye.git- ✅ **Robust REST API** with FastAPI

```bash

# Generate captioncd TrueEye- ✅ **Reproducible environment** with Nix/NixOS

trueeye caption --image photo.jpg

- ✅ **Automatic setup** with a single command

# Visual Question Answering

trueeye vqa --image photo.jpg --question "What color is the sky?"# Install in editable mode- ✅ **Integrated tests** and complete documentation



# Full analysispip install -e .- ✅ **Offline mode** for development without external APIs

trueeye analyze --image photo.jpg --mode full

```

# Save output

trueeye caption --image photo.jpg --output result.txt👉 **Quick start**: `./start.sh` (See complete instructions below)



# Check version### With Optional Dependencies

trueeye --version

```### ⚡ **Option B: Direct LangFlow Flow (Quick to try)**



### Python API```bash



```python# For future LLM integration (not used in v0.1.0)- ✅ **5-minute setup** by importing `TrueEyeBeta.json`

from trueeye import pipeline

pip install trueeye[llm]- ✅ **No complex configurations** - just import and use

# Caption generation

caption = pipeline.run_task("caption", image_path="photo.jpg")- ✅ **Visual playground** integrated in LangFlow

print(caption)

# For future OCR integration (not used in v0.1.0)- ✅ **Easy to modify** prompts and logic from the UI

# Visual Question Answering

answer = pipeline.run_task("vqa", image_path="photo.jpg", text="What is this?")pip install trueeye[ocr]- ✅ **Cross-platform** - works on any OS

print(answer)



# Text generation

from trueeye import textgen# For FastAPI legacy mode (not used in v0.1.0)👉 **See**: [`README_FLOW.md`](README_FLOW.md) for flow instructions

text = textgen.generate_text("Tell me a story", max_length=100)

print(text)pip install trueeye[api]

```

---

## Testing

# For development

```bash

# Run all testspip install trueeye[dev]## 🧩 What Does TrueEye Do?

pytest

```

# Run with coverage

pytest --cov=trueeye --cov-report=term-missingWhen given a news article URL, **TrueEye** performs three consecutive



# Run specific test## 🚀 Usageanalyses:

pytest tests/test_smoke.py::test_pipeline_caption

```



All tests use temporary images and produce deterministic outputs. No GPU or network required.### Command-Line Interface (CLI)1. **Bias & Narrative Tone** — Detects narrative polarity (positive,



## Project Structure   negative, neutral), identifies rhetorical strategies (fear, polarization,



```#### Generate Image Caption   irony) and summarizes the content while flagging questionable claims.

TrueEye/

├── src/trueeye/2. **Audience Profiling** — Infers demographic and emotional profile of

│   ├── __init__.py      # Package initialization

│   ├── pipeline.py      # Task orchestration```bash   the target reader and identifies values, beliefs or cognitive biases being

│   ├── vision.py        # Image analysis

│   ├── textgen.py       # Text generationtrueeye caption --image photo.jpg   exploited.

│   ├── cli.py           # Command-line interface

│   └── api.py           # FastAPI app (optional)```3. **Intent & Risk Evaluation** — Detects manipulative discourse or hidden

├── tests/

│   ├── test_smoke.py    # Smoke tests   agendas and highlights information gaps and potential societal risk.

│   └── test_api.py      # API tests (optional)

├── examples/Output:

│   └── 00_quickstart.ipynb

├── .github/```The report includes links to trustworthy sources for fact‑checking.

│   └── workflows/

│       └── tests.yml    # CI/CDmock caption: a sample image for testing purposes

└── pyproject.toml       # Package configuration

``````## ⚙️ Architecture Overview



## Development



```bash#### Visual Question AnsweringThe project consists of two main components:

# Clone and setup

git clone https://github.com/DeepRatAI/TrueEye.git

cd TrueEye

python -m venv venv```bash- 🧠 **Backend** — A REST API built with **FastAPI** and packaged as a

source venv/bin/activate  # On Windows: venv\Scripts\activate

pip install -e ".[dev]"trueeye vqa --image photo.jpg --question "What color is the sky?"  Python library. The API is created via `trueeye.create_app()` and can be



# Run tests```  run using `uvicorn`.

pytest

- 🧱 **Frontend** — A minimal static web interface built with TailwindCSS

# Run linters

ruff check src/Output:  (served from the package's static directory). It allows users to input a

mypy src/

``````  URL, trigger analysis and view the result.



## Roadmapmock answer: this is a test response (question: What color is the sky?)



### v0.1.0 (Current)```The heavy lifting is performed by a remote LangFlow pipeline via the

- Mock-based vision and text analysis

- CLI with caption, vqa, analyze commands`FLOW_API_URL` environment variable. For offline testing you can set

- Python API

- Comprehensive tests#### Analyze Image`TE_PROVIDER=local` and the API will return a stubbed response.

- CI/CD with GitHub Actions



### v0.2.0 (Planned)

- Real computer vision models (optional)```bash## 📁 Project Structure

- Hugging Face Transformers integration

- OCR capabilitiestrueeye analyze --image photo.jpg --mode full

- Enhanced CLI features

- Batch processing``````



### v0.3.0 (Future)TrueEye_v1/

- Media literacy analysis

- Bias detection#### Save Output to File├── src/trueeye/

- Web UI and API server

- LangFlow integration│   ├── __init__.py      # Exposes create_app()



## Contributing```bash│   ├── api.py           # FastAPI application factory and endpoints



Contributions are welcome. Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.trueeye caption --image photo.jpg --output caption.txt│   ├── models.py        # Pydantic models



## License```│   ├── utils.py         # Helper functions



This project is licensed under the MIT License. See [LICENSE.txt](LICENSE.txt) for details.│   └── static/



## Author#### Check Version│       └── index.html   # Frontend UI



**Gonzalo Romero (DeepRat)**├── tests/               # Test suite



- Website: [deeprat.tech](https://deeprat.tech)```bash├── pyproject.toml       # Project metadata and dependencies

- Hugging Face: [@DeepRat](https://huggingface.co/DeepRat)

- GitHub: [@DeepRatAI](https://github.com/DeepRatAI)trueeye --version├── .pre-commit-config.yaml

- LinkedIn: [Gonzalo Romero](https://www.linkedin.com/in/gonzalo-romero-b9b5b4355)

- Medium: [@hermmes.ia](https://medium.com/@hermmes.ia)```├── .github/workflows/ci.yml



## Support├── CONTRIBUTING.md



- Issues: [GitHub Issues](https://github.com/DeepRatAI/TrueEye/issues)### Python API├── CODE_OF_CONDUCT.md

- Discussions: [GitHub Discussions](https://github.com/DeepRatAI/TrueEye/discussions)

- Email: info@deeprat.tech├── SECURITY.md


#### Basic Usage├── LICENSE.txt          # Non‑commercial license

└── README.md            # Project documentation (this file)

```python```

from trueeye import pipeline

## 💻 Running on NixOS/Nix

# Generate caption

caption = pipeline.run_task("caption", image_path="photo.jpg")### 🚀 Quick Start (One Command)

print(caption)

# Output: mock caption: a sample image for testing purposes```bash

# Option 1: Using start.sh script (recommended)

# Visual Question Answering./start.sh

answer = pipeline.run_task("vqa", image_path="photo.jpg", text="What is this?")

print(answer)# Option 2: Using Makefile

# Output: mock answer: this is a test response (question: What is this?)make start

```

# Option 3: Direct Nix command

#### Using Vision Module Directlynix-shell --run "trueeye-dev"

```

```python

from trueeye import vision### 🔧 Initial Setup



# Generate captionThe project includes automatic configuration. On first use:

caption = vision.generate_caption("photo.jpg")

print(caption)1. An `.env` file will be automatically created from `.env.example`

2. The Python environment will be configured with all dependencies

# Answer question about image3. The application will start in local mode (no external connection)

answer = vision.answer_question("photo.jpg", "What color is it?")

print(answer)### ⚙️ Environment Variables Configuration

```

```bash

#### Using Text Generation# To edit configuration:

./start.sh config

```python# or

from trueeye import textgenmake config



# Generate text# For manual configuration:

text = textgen.generate_text("Tell me a story", max_length=100)cp .env.example .env

print(text)# Then edit .env with your favorite editor

```

# Analyze text

analysis = textgen.analyze_text("This is a sample text.")Main variables:

print(analysis)

# Output: {'word_count': 5, 'char_count': 22, 'sentiment': 'mock neutral', ...}- `TE_PROVIDER=local` → Test mode (no external API)

```- `TE_PROVIDER=remote` → Production mode (requires `FLOW_API_URL`)

- `PORT=8000` → Server port

#### Process Image with Full Results- `HOST=0.0.0.0` → Server host



```python### 🧪 Available Commands

from trueeye import pipeline

```bash

# Get detailed analysis# Commands with start.sh:

results = pipeline.process_image("photo.jpg", mode="full")./start.sh start    # Start application (default)

print(results)./start.sh test     # Run tests

```./start.sh config   # Edit configuration

./start.sh shell    # Open development shell

## 🧪 Testing./start.sh help     # Show help



TrueEye includes comprehensive smoke tests that verify functionality without requiring GPU or network access.# Commands with Makefile:

make start         # Start application

### Run Testsmake test          # Run tests

make config        # Edit configuration

```bashmake shell         # Open development shell

# Run all testsmake clean         # Clean temporary files

pytestmake check         # Verify configuration

make help          # Show help

# Run with verbose output```

pytest -v

### 🏗️ Estructura del Proyecto

# Run specific test

pytest tests/test_smoke.py::test_pipeline_caption## 🐚 Nix Development Shell

```

The project includes a fully configured `shell.nix` that provides:

### Test Coverage

- ✅ **Python 3.10+** with all dependencies

The test suite includes:- ✅ **FastAPI and Uvicorn** pre-configured

- ✅ **Testing tools** (pytest, httpx)

- ✅ Package import and version verification- ✅ **Development utilities** (mypy, curl, jq)

- ✅ Pipeline caption and VQA tasks- ✅ **Custom scripts** to make usage easy

- ✅ Vision module functions- ✅ **Automatic loading** of environment variables

- ✅ Text generation and analysis- ✅ **Automatic PYTHONPATH** configuration

- ✅ CLI commands (caption, vqa, analyze)

- ✅ Error handling (missing files, invalid tasks)### 💡 Special Features



All tests use temporary 1x1 images and produce deterministic outputs.- **Automatic configuration**: Creates `.env` if it doesn't exist

- **Environment validation**: Verifies configuration at startup

### CI/CD Integration- **Multiple interfaces**: Bash script, Makefile, Nix commands

- **Development mode**: Auto-reload with `--reload`

TrueEye is designed to work seamlessly in CI/CD pipelines:- **Integrated testing**: Test suite ready to use

- **Automatic cleanup**: Temporary file management

```yaml

# Example GitHub Actions workflow### 🎯 Recommended Usage for NixOS

- name: Install TrueEye

  run: pip install trueeye```bash

# 1. Clone/access the project

- name: Run testscd /path/to/trueeye_v1

  run: pytest

```# 2. Run (everything gets configured automatically)

./start.sh

See `.github/workflows/tests.yml` for the complete CI configuration.

# 3. Access the application

## 📚 Project Structurefirefox http://localhost:8000

```

```

TrueEye/## 🔍 System Verification

├── src/trueeye/

│   ├── __init__.py      # Package initialization with __version__To verify that everything is properly configured:

│   ├── pipeline.py      # Main entry point for tasks

│   ├── vision.py        # Vision/image analysis functions```bash

│   ├── textgen.py       # Text generation and analysis# Verify dependencies and configuration

│   ├── cli.py           # Command-line interfacemake check

│   ├── api.py           # FastAPI app (legacy, optional)

│   ├── models.py        # Data models# View environment information

│   └── utils.py         # Helper functionsmake dev-info

├── tests/

│   ├── test_smoke.py    # Smoke tests for v0.1.0# Run tests to validate functionality

│   └── test_api.py      # API tests (legacy)./start.sh test

├── .github/```

│   └── workflows/

│       └── tests.yml    # CI/CD workflow## 📚 Technologies and Tools

├── pyproject.toml       # Package configuration

├── pytest.ini           # Pytest configuration### Backend

├── README.md            # This file

└── LICENSE.txt          # MIT License- **FastAPI** — High-performance Python web framework

```- **Uvicorn** — ASGI server with asyncio support

- **Pydantic** — Data validation with type hints

## 🛣️ Roadmap- **Requests** — HTTP client for API integration



### v0.1.0 (Current)### Frontend

- ✅ Mock-based vision and text analysis

- ✅ CLI with caption, vqa, and analyze commands- **HTML5/JavaScript** — Minimal and functional frontend

- ✅ Python API with pipeline, vision, and textgen modules- **TailwindCSS** — Utility-first CSS framework

- ✅ Comprehensive smoke tests- **Marked.js** — Markdown processing for responses

- ✅ CI/CD with GitHub Actions

### Development

### v0.2.0 (Planned)

- 🔜 Real computer vision models (optional, with GPU support)- **Nix/NixOS** — Reproducible environment management

- 🔜 Integration with Hugging Face Transformers- **pytest** — Testing framework

- 🔜 OCR capabilities with pytesseract- **mypy** — Static type checking

- 🔜 Enhanced CLI with more options- **Shell Scripts** — Task automation

- 🔜 Batch processing support

### Integration

### v0.3.0 (Future)

- 🔜 Media literacy analysis (original TrueEye vision)- **LangFlow API** — AI analysis pipeline (remote mode)

- 🔜 Bias detection and narrative analysis- **Local mode** — Stub responses for offline development

- 🔜 Web UI and API server

- 🔜 Integration with LangFlow## ✍️ Author



## 🤝 Contributing**Gonzalo Romero (DeepRat)**



Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.AI, Software & Systems Engineer · Prompt Engineer · Full‑Stack Developer



### Development Setup🔗 [Web](https://deeprat.tech) | [Hugging Face](https://huggingface.co/DeepRat) | [GitHub](https://github.com/DeepRatAI) | [LinkedIn](https://www.linkedin.com/in/gonzalo-romero-b9b5b4355) | [Medium](https://medium.com/@hermmes.ia)



```bash
# Clone repository
git clone https://github.com/DeepRatAI/TrueEye.git
cd TrueEye

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in editable mode with dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run linters
ruff check src/
mypy src/
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE.txt](LICENSE.txt) file for details.

## ✍️ Author

**Gonzalo Romero (DeepRat)**

AI, Software & Systems Engineer · Prompt Engineer · Full‑Stack Developer

- 🌐 Website: [deeprat.tech](https://deeprat.tech)
- 🤗 Hugging Face: [@DeepRat](https://huggingface.co/DeepRat)
- 💻 GitHub: [@DeepRatAI](https://github.com/DeepRatAI)
- 💼 LinkedIn: [Gonzalo Romero](https://www.linkedin.com/in/gonzalo-romero-b9b5b4355)
- 📝 Medium: [@hermmes.ia](https://medium.com/@hermmes.ia)

## 🙏 Acknowledgments

TrueEye v0.1.0 is a foundation release designed to support testing and development workflows. The full vision analysis capabilities will be introduced in future releases.

## 📞 Support

- 🐛 **Issues**: [GitHub Issues](https://github.com/DeepRatAI/TrueEye/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/DeepRatAI/TrueEye/discussions)
- 📧 **Email**: info@deeprat.tech

---

**Made with ❤️ for the AI testing and development community**
