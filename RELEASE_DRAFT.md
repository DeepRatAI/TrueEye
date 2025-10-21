# TrueEye v0.1.0 — Mock-friendly multimodal toolkit

**Release Date:** October 2025  
**Status:** Stable  
**Python:** 3.10+

## Overview

TrueEye v0.1.0 is a lightweight, deterministic vision and text analysis toolkit designed for testing, development, and CI/CD pipelines. This release provides mock-based implementations that require no GPU, network access, or model downloads.

## Highlights

### Package Installation
- Installable via pip (`pip install -e .` or future PyPI release)
- Clean package structure under `src/trueeye`
- Minimal dependencies (click, Pillow, opencv-python-headless)
- Optional dependency groups (llm, ocr, api, dev)

### Functional CLI
- `trueeye caption` - Generate image captions
- `trueeye vqa` - Visual Question Answering
- `trueeye analyze` - Full image analysis
- Version checking with `trueeye --version`

### Comprehensive Testing
- 14 smoke tests passing (100% pass rate)
- 1 optional test (API mode, requires FastAPI)
- Deterministic outputs for reproducibility
- No external dependencies in tests
- Fast execution (< 1 second)

### CI/CD Integration
- GitHub Actions workflow configured
- Ubuntu 24.04 + Python 3.11
- Automated testing on push and PR
- Coverage reporting with pytest-cov
- Badge display in README

### Zero External Dependencies
- No GPU required
- No network calls
- No model downloads
- No dataset downloads
- Fully offline operation

## What's New

### Core Modules
- `pipeline.py` - Task orchestration for caption, VQA, text generation
- `vision.py` - Mock image analysis functions
- `textgen.py` - Mock text generation and analysis
- `cli.py` - Command-line interface with Click

### Python API
```python
from trueeye import pipeline

# Generate caption
caption = pipeline.run_task("caption", image_path="photo.jpg")

# Visual Question Answering
answer = pipeline.run_task("vqa", image_path="photo.jpg", text="What is this?")
```

### CLI Usage
```bash
# Generate caption
trueeye caption --image photo.jpg

# VQA
trueeye vqa --image photo.jpg --question "What color is the sky?"
```

### Documentation
- Professional README with quickstart guide
- Interactive Jupyter notebook (`examples/00_quickstart.ipynb`)
- Comprehensive delivery summary
- Issue and PR templates

## Installation

### From Source
```bash
git clone https://github.com/DeepRatAI/TrueEye.git
cd TrueEye
git checkout v0.1.0
pip install -e .
```

### Verify Installation
```bash
trueeye --version
# Output: trueeye, version 0.1.0

pytest
# Output: 14 passed, 1 skipped
```

## Use Cases

- **Testing Workflows** - Mock vision models for unit tests
- **CI/CD Pipelines** - Fast, deterministic testing without GPU
- **Offline Development** - Work without network dependencies
- **Educational Purposes** - Learn vision/text APIs without heavy models
- **Prototyping** - Rapid development before integrating real models

## Technical Details

### Dependencies
**Core (required):**
- click >= 8.1
- Pillow >= 10.0
- opencv-python-headless >= 4.8

**Optional:**
- `[llm]` - transformers, torch (for future features)
- `[ocr]` - pytesseract (for future features)
- `[api]` - fastapi, uvicorn (legacy mode)
- `[dev]` - pytest, ruff, mypy (development)

### Test Coverage
- Package imports and versioning
- Pipeline caption and VQA tasks
- Vision module functions
- Text generation and analysis
- CLI commands (caption, vqa, analyze, version)
- Error handling (missing files, invalid tasks)

### CI/CD Workflow
- Automated on push to `main` and `feature/**` branches
- Pull request validation
- Python 3.11 on Ubuntu 24.04
- Coverage reporting
- Green badge status

## Roadmap

### v0.2.0 (Planned)
- Real computer vision models (optional, GPU support)
- Hugging Face Transformers integration
- OCR capabilities with pytesseract
- Enhanced CLI features
- Batch processing

### v0.3.0 (Future)
- Media literacy analysis (original TrueEye vision)
- Bias detection and narrative analysis
- Web UI and API server
- LangFlow integration

## Breaking Changes

None - this is the initial release.

## Known Issues

None - all acceptance criteria met.

## Contributors

- Gonzalo Romero (@DeepRatAI) - Lead Developer

## Links

- **Repository:** https://github.com/DeepRatAI/TrueEye
- **Documentation:** [README.md](README.md)
- **Issues:** https://github.com/DeepRatAI/TrueEye/issues
- **License:** MIT

## Acknowledgments

Built for the AI testing and development community with a focus on simplicity, reliability, and offline operation.

---

**Ready for Production** ✓  
**CI Passing** ✓  
**Tests Green** ✓  
**Documentation Complete** ✓
