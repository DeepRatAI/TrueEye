"""
Vision module for TrueEye.

Provides mock image analysis capabilities for caption and VQA tasks.
All outputs are deterministic and do not require GPU or network access.
"""

from pathlib import Path
from typing import Any


def analyze_image(image_path: str, task: str = "caption") -> dict[str, Any]:
    """
    Analyze an image with a mock vision model.

    Args:
        image_path: Path to the image file
        task: Task type ("caption" or "vqa")

    Returns:
        Dictionary with analysis results
    """
    # Verify the image exists
    path = Path(image_path)
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    # Mock deterministic output based on task
    if task == "caption":
        return {
            "caption": "mock caption: a sample image for testing purposes",
            "confidence": 0.95,
        }
    elif task == "vqa":
        return {
            "answer": "mock answer: this is a test response",
            "confidence": 0.92,
        }
    else:
        return {
            "result": f"mock result for task: {task}",
            "confidence": 0.90,
        }


def generate_caption(image_path: str) -> str:
    """
    Generate a caption for an image.

    Args:
        image_path: Path to the image file

    Returns:
        Caption string
    """
    result = analyze_image(image_path, task="caption")
    return result["caption"]


def answer_question(image_path: str, question: str) -> str:
    """
    Answer a question about an image (VQA).

    Args:
        image_path: Path to the image file
        question: Question to answer about the image

    Returns:
        Answer string
    """
    result = analyze_image(image_path, task="vqa")
    return f"{result['answer']} (question: {question})"
