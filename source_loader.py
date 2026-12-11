"""
ProjectLens AI - Source Processing

Loads, validates, cleans and inspects the project
document before sending its content to the LLM.
"""

from pathlib import Path
import tiktoken

from config import Config


def load_source(file_path):
    """Read the source document and validate its content."""

    file_path = Path(file_path)

    # Check whether the source file exists.
    if not file_path.is_file():
        raise FileNotFoundError(
            f"Source file not found: {file_path.name}"
        )

    # Read the Markdown document as plain text.
    text = file_path.read_text(encoding="utf-8")

    # Prevent an empty document from reaching the LLM.
    if not text.strip():
        raise ValueError(
            "The source document contains no usable text."
        )

    return text


def clean_source(text):
    """Remove unnecessary whitespace."""

    # Split the document into individual lines.
    lines = text.splitlines()

    # Remove trailing whitespace from each line.
    cleaned_lines = [
        line.rstrip() for line in lines
    ]

    # Reconstruct the document while preserving its structure.
    cleaned_text = "\n".join(cleaned_lines).strip()

    if not cleaned_text:
        raise ValueError("No usable text after cleaning.")

    return cleaned_text


def count_tokens(text):
    """Estimate the number of tokens in the source."""

    try:
        # Use the tokenizer associated with our model.
        encoding = tiktoken.encoding_for_model(
            Config.OPENAI_MODEL
        )

    except KeyError:
        # Use a compatible fallback if the model is unknown.
        encoding = tiktoken.get_encoding("o200k_base")

    return len(encoding.encode(text))


def inspect_source(text):
    """Extract basic information about the document."""

    # Identify Markdown headings.
    headings = [
        line.strip()
        for line in text.splitlines()
        if line.strip().startswith("#")
    ]

    # Store inspection results in a dictionary.
    return {
        "characters": len(text),
        "words": len(text.split()),
        "tokens": count_tokens(text),
        "heading_count": len(headings),
        "headings": headings
    }


def select_context(text):
    """Select the context that will be sent to the LLM."""

    # Direct injection is appropriate for our compact source.
    # Retain all sections to preserve project relationships.
    return text


# Independent module test.
if __name__ == "__main__":

    try:
        raw_text = load_source(Config.SOURCE_PATH)

        cleaned_text = clean_source(raw_text)

        information = inspect_source(cleaned_text)

        context = select_context(cleaned_text)

        print("=== PROJECTLENS AI: SOURCE INSPECTION ===")

        print(f"Source: {Config.SOURCE_PATH.name}")
        print(f"Characters: {information['characters']}")
        print(f"Words: {information['words']}")
        print(f"Estimated tokens: {information['tokens']}")
        print(f"Headings: {information['heading_count']}")

        print("\n=== DOCUMENT HEADINGS ===")

        for heading in information["headings"]:
            print(heading)

        print("\n=== CONTEXT SELECTION ===")
        print("Method: Direct context injection")
        print(f"Context tokens: {count_tokens(context)}")
        print(
            "Source retained:",
            context == cleaned_text
        )

        print("\n=== SOURCE PREVIEW ===")
        print(context[:1000])

        print("\nSource processing completed successfully.")

    except (OSError, ValueError) as error:
        print(f"Source processing error: {error}")
        raise SystemExit(1)
