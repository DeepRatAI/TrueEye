"""
TrueEye - Intelligent Media Literacy System

A mock-based vision and text analysis tool for testing and development.
Provides captioning, VQA, and text generation capabilities without GPU/network requirements.

Usage::

    # CLI usage
    $ trueeye caption --image photo.jpg
    $ trueeye vqa --image photo.jpg --question "What is this?"

    # Python API usage
    from trueeye import pipeline
    result = pipeline.run_task("caption", image_path="photo.jpg")
    print(result)

    # FastAPI application (legacy)
    from trueeye import create_app
    app = create_app()
"""

__version__ = "0.1.0"

from . import pipeline, textgen, vision

# Optional API import (requires 'api' extra dependencies)
try:
    from .api import create_app
    _has_api = True
except ImportError:
    _has_api = False

    def create_app(*args, **kwargs):
        """Placeholder for create_app when FastAPI is not installed."""
        raise ImportError(
            "FastAPI is not installed. Install with: pip install trueeye[api]"
        )


__all__ = [
    "__version__",
    "create_app",
    "pipeline",
    "vision",
    "textgen",
]