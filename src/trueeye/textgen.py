"""
Text generation module for TrueEye.

Provides mock text generation capabilities without requiring LLM downloads.
All outputs are deterministic and do not require GPU or network access.
"""

from typing import Any


def generate_text(prompt: str, max_length: int = 100) -> str:
    """
    Generate text from a prompt using a mock LLM.

    Args:
        prompt: Input prompt
        max_length: Maximum length of generated text

    Returns:
        Generated text string
    """
    # Mock deterministic response
    return f"mock generated text for prompt: '{prompt[:50]}...' (max_length: {max_length})"


def analyze_text(text: str) -> dict[str, Any]:
    """
    Analyze text content.

    Args:
        text: Input text to analyze

    Returns:
        Dictionary with analysis results
    """
    word_count = len(text.split())
    char_count = len(text)

    return {
        "word_count": word_count,
        "char_count": char_count,
        "sentiment": "mock neutral",
        "summary": f"mock summary of {word_count} words",
    }


def extract_entities(text: str) -> list[dict[str, str]]:
    """
    Extract named entities from text.

    Args:
        text: Input text

    Returns:
        List of entity dictionaries
    """
    # Mock deterministic entities
    return [
        {"text": "mock entity 1", "type": "PERSON"},
        {"text": "mock entity 2", "type": "ORG"},
    ]
