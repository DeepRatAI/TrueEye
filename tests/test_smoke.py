"""
Smoke tests for TrueEye v0.1.0

Tests basic functionality without GPU, network, or heavy dependencies.
All tests use deterministic mock outputs and temporary 1x1 images.
"""

import tempfile
from pathlib import Path

import pytest
from click.testing import CliRunner
from PIL import Image


def create_test_image() -> Path:
    """Create a temporary 1x1 test image."""
    # Create a 1x1 white pixel image
    img = Image.new("RGB", (1, 1), color="white")

    # Save to temporary file
    temp_file = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
    img.save(temp_file.name)
    temp_file.close()

    return Path(temp_file.name)


def test_import_version():
    """Test that trueeye package imports and has correct version."""
    import trueeye

    assert hasattr(trueeye, "__version__")
    assert trueeye.__version__ == "0.1.0"


def test_import_modules():
    """Test that all main modules can be imported."""
    import trueeye
    from trueeye import pipeline, textgen, vision

    assert pipeline is not None
    assert textgen is not None
    assert vision is not None


def test_pipeline_caption():
    """Test caption task with pipeline.run_task()."""
    from trueeye import pipeline

    # Create temporary test image
    test_image = create_test_image()

    try:
        # Run caption task
        result = pipeline.run_task("caption", image_path=str(test_image))

        # Verify result contains 'mock'
        assert isinstance(result, str)
        assert "mock" in result.lower()
        assert len(result) > 0

    finally:
        # Cleanup
        test_image.unlink(missing_ok=True)


def test_pipeline_vqa():
    """Test VQA task with pipeline.run_task()."""
    from trueeye import pipeline

    # Create temporary test image
    test_image = create_test_image()

    try:
        # Run VQA task
        result = pipeline.run_task(
            "vqa", image_path=str(test_image), text="What is this?"
        )

        # Verify result contains 'mock'
        assert isinstance(result, str)
        assert "mock" in result.lower()
        assert len(result) > 0

    finally:
        # Cleanup
        test_image.unlink(missing_ok=True)


def test_vision_generate_caption():
    """Test vision.generate_caption() function."""
    from trueeye import vision

    # Create temporary test image
    test_image = create_test_image()

    try:
        # Generate caption
        caption = vision.generate_caption(str(test_image))

        # Verify caption contains 'mock'
        assert isinstance(caption, str)
        assert "mock" in caption.lower()
        assert len(caption) > 0

    finally:
        # Cleanup
        test_image.unlink(missing_ok=True)


def test_vision_answer_question():
    """Test vision.answer_question() function."""
    from trueeye import vision

    # Create temporary test image
    test_image = create_test_image()

    try:
        # Answer question
        answer = vision.answer_question(str(test_image), "What color is it?")

        # Verify answer contains 'mock'
        assert isinstance(answer, str)
        assert "mock" in answer.lower()
        assert len(answer) > 0

    finally:
        # Cleanup
        test_image.unlink(missing_ok=True)


def test_textgen_generate_text():
    """Test textgen.generate_text() function."""
    from trueeye import textgen

    # Generate text
    result = textgen.generate_text("Tell me a story", max_length=50)

    # Verify result contains 'mock'
    assert isinstance(result, str)
    assert "mock" in result.lower()
    assert len(result) > 0


def test_textgen_analyze_text():
    """Test textgen.analyze_text() function."""
    from trueeye import textgen

    # Analyze text
    analysis = textgen.analyze_text("This is a test sentence.")

    # Verify analysis structure
    assert isinstance(analysis, dict)
    assert "word_count" in analysis
    assert "char_count" in analysis
    assert analysis["word_count"] > 0


def test_cli_caption():
    """Test CLI caption command with CliRunner."""
    from trueeye.cli import main

    runner = CliRunner()

    # Create temporary test image
    test_image = create_test_image()

    try:
        # Run CLI command
        result = runner.invoke(main, ["caption", "--image", str(test_image)])

        # Verify exit code
        assert result.exit_code == 0, f"CLI failed: {result.output}"

        # Verify output contains 'mock'
        assert "mock" in result.output.lower()

    finally:
        # Cleanup
        test_image.unlink(missing_ok=True)


def test_cli_vqa():
    """Test CLI vqa command with CliRunner."""
    from trueeye.cli import main

    runner = CliRunner()

    # Create temporary test image
    test_image = create_test_image()

    try:
        # Run CLI command
        result = runner.invoke(
            main,
            ["vqa", "--image", str(test_image), "--question", "What is this?"],
        )

        # Verify exit code
        assert result.exit_code == 0, f"CLI failed: {result.output}"

        # Verify output contains 'mock'
        assert "mock" in result.output.lower()

    finally:
        # Cleanup
        test_image.unlink(missing_ok=True)


def test_cli_analyze():
    """Test CLI analyze command with CliRunner."""
    from trueeye.cli import main

    runner = CliRunner()

    # Create temporary test image
    test_image = create_test_image()

    try:
        # Run CLI command
        result = runner.invoke(main, ["analyze", "--image", str(test_image)])

        # Verify exit code
        assert result.exit_code == 0, f"CLI failed: {result.output}"

        # Verify output contains expected content
        assert "Analysis Results" in result.output or "mock" in result.output.lower()

    finally:
        # Cleanup
        test_image.unlink(missing_ok=True)


def test_cli_version():
    """Test CLI --version flag."""
    from trueeye.cli import main

    runner = CliRunner()

    # Run CLI version command
    result = runner.invoke(main, ["--version"])

    # Verify exit code
    assert result.exit_code == 0

    # Verify version appears in output
    assert "0.1.0" in result.output


def test_pipeline_missing_image():
    """Test that pipeline raises error when image is missing."""
    from trueeye import pipeline

    with pytest.raises((ValueError, FileNotFoundError)):
        pipeline.run_task("caption", image_path="/nonexistent/image.png")


def test_pipeline_invalid_task():
    """Test that pipeline raises error for invalid task."""
    from trueeye import pipeline

    test_image = create_test_image()

    try:
        with pytest.raises(ValueError, match="Unknown task"):
            pipeline.run_task("invalid_task", image_path=str(test_image))

    finally:
        test_image.unlink(missing_ok=True)
