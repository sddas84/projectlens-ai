"""
ProjectLens AI - Application Configuration

Centralizes API credentials, model settings
and application file paths.
"""

import os
from pathlib import Path
from dotenv import load_dotenv


# Identify the project root directory.
BASE_DIR = Path(__file__).resolve().parent

# Load credentials from the private .env file.
load_dotenv(BASE_DIR / ".env")


class Config:
    """Central configuration for ProjectLens AI."""

    # OpenAI connection settings
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    OPENAI_MODEL = os.getenv(
        "OPENAI_MODEL",
        "gpt-4o-mini"
    )

    # Input source document
    SOURCE_PATH = (
        BASE_DIR / "data" / "ProjectLens_MVP_Source.md"
    )

    # Directory for generated reports
    OUTPUT_DIR = BASE_DIR / "output"

    # Maximum API waiting time in seconds
    REQUEST_TIMEOUT = 60

    @classmethod
    def validate(cls):
        """Check configuration before running the application."""

        # Ensure an API key has been provided.
        if (
            not cls.OPENAI_API_KEY
            or cls.OPENAI_API_KEY.startswith("your_")
        ):
            raise ValueError(
                "Missing OpenAI API key. Check your .env file."
            )

        # Create the output directory if necessary.
        cls.OUTPUT_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        print("Configuration validated successfully.")


# Test this module independently.
if __name__ == "__main__":

    try:
        Config.validate()

        print(f"Model: {Config.OPENAI_MODEL}")
        print(f"Source: {Config.SOURCE_PATH.name}")
        print(f"Source exists: {Config.SOURCE_PATH.is_file()}")
        print(f"Output directory: {Config.OUTPUT_DIR.name}")
        print("API key: Present")

    except ValueError as error:
        print(f"Configuration error: {error}")
        raise SystemExit(1)
