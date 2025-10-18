"""
Pipeline module for TrueEye.

Main entry point for running vision and text tasks.
Provides a unified interface for caption, VQA, and text generation.
"""

from pathlib import Path
from typing import Any

from . import vision, textgen


def run_task(task: str, image_path: str | None = None, text: str | None = None, **kwargs: Any) -> str:
    """
    Run a specific task on an image or text.

    Args:
        task: Task name ("caption", "vqa", "text_gen", "text_analysis")
        image_path: Path to image file (for vision tasks)
        text: Text input (for text tasks or VQA question)
        **kwargs: Additional task-specific arguments

    Returns:
        String result of the task

    Raises:
        ValueError: If task is unknown or required inputs are missing
    """
    task = task.lower().strip()

    if task == "caption":
        if not image_path:
            raise ValueError("image_path is required for caption task")
        caption = vision.generate_caption(image_path)
        return caption

    elif task == "vqa":
        if not image_path:
            raise ValueError("image_path is required for vqa task")
        question = text or kwargs.get("question", "What is in this image?")
        answer = vision.answer_question(image_path, question)
        return answer

    elif task == "text_gen":
        if not text:
            raise ValueError("text is required for text_gen task")
        max_length = kwargs.get("max_length", 100)
        result = textgen.generate_text(text, max_length=max_length)
        return result

    elif task == "text_analysis":
        if not text:
            raise ValueError("text is required for text_analysis task")
        analysis = textgen.analyze_text(text)
        return f"Analysis: {analysis}"

    else:
        raise ValueError(f"Unknown task: {task}. Supported tasks: caption, vqa, text_gen, text_analysis")


def process_image(image_path: str, mode: str = "caption") -> dict[str, Any]:
    """
    Process an image with multiple analysis modes.

    Args:
        image_path: Path to the image file
        mode: Processing mode ("caption", "full")

    Returns:
        Dictionary with processing results
    """
    path = Path(image_path)
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    results = {
        "image_path": str(path),
        "mode": mode,
    }

    if mode == "caption":
        results["caption"] = vision.generate_caption(image_path)
    elif mode == "full":
        results["caption"] = vision.generate_caption(image_path)
        results["analysis"] = vision.analyze_image(image_path, task="caption")
    else:
        raise ValueError(f"Unknown mode: {mode}")

    return results
