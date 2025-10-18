"""
Command-line interface for TrueEye.

Provides commands for image captioning, VQA, and text generation.
"""

import sys
from pathlib import Path

import click

from . import pipeline


@click.group()
@click.version_option(version="0.1.0", prog_name="trueeye")
def main() -> None:
    """TrueEye - Intelligent Media Literacy System

    A mock-based vision and text analysis tool for testing and development.
    """
    pass


@main.command()
@click.option(
    "--image",
    "-i",
    required=True,
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    help="Path to the image file",
)
@click.option(
    "--output",
    "-o",
    type=click.Path(path_type=Path),
    help="Output file (optional, prints to stdout if not provided)",
)
def caption(image: Path, output: Path | None) -> None:
    """Generate a caption for an image.

    Example:
        trueeye caption --image photo.jpg
    """
    try:
        result = pipeline.run_task("caption", image_path=str(image))

        if output:
            output.write_text(result)
            click.echo(f"Caption saved to: {output}")
        else:
            click.echo(result)

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command()
@click.option(
    "--image",
    "-i",
    required=True,
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    help="Path to the image file",
)
@click.option(
    "--question",
    "-q",
    default="What is in this image?",
    help="Question to answer about the image",
)
@click.option(
    "--output",
    "-o",
    type=click.Path(path_type=Path),
    help="Output file (optional, prints to stdout if not provided)",
)
def vqa(image: Path, question: str, output: Path | None) -> None:
    """Answer a question about an image (Visual Question Answering).

    Example:
        trueeye vqa --image photo.jpg --question "What color is the sky?"
    """
    try:
        result = pipeline.run_task("vqa", image_path=str(image), text=question)

        if output:
            output.write_text(result)
            click.echo(f"Answer saved to: {output}")
        else:
            click.echo(result)

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command()
@click.option(
    "--image",
    "-i",
    required=True,
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    help="Path to the image file",
)
@click.option(
    "--mode",
    "-m",
    type=click.Choice(["caption", "full"], case_sensitive=False),
    default="caption",
    help="Processing mode",
)
def analyze(image: Path, mode: str) -> None:
    """Analyze an image with detailed results.

    Example:
        trueeye analyze --image photo.jpg --mode full
    """
    try:
        results = pipeline.process_image(str(image), mode=mode)

        click.echo("Analysis Results:")
        click.echo("=" * 50)
        for key, value in results.items():
            click.echo(f"{key}: {value}")

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
