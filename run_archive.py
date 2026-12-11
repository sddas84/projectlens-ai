"""
ProjectLens AI - Execution History

Preserves complete snapshots of application executions
without overwriting previous generated artifacts.
"""

import json
import shutil

from datetime import datetime
from pathlib import Path

from config import Config


# Files required to reproduce an application execution.
ARTIFACT_FILES = [
    "executive_project_brief.md",
    "selected_context.md",
    "production_prompt.txt",
    "raw_model_response.json",
    "validated_project_data.json",
    "run_summary.json"
]


def archive_run(output_dir):
    """
    Archive all artifacts from a completed execution.

    Use the original execution timestamp, prompt version
    and execution mode to identify the historical run.
    """

    output_dir = Path(output_dir)

    summary_path = output_dir / "run_summary.json"

    summary = json.loads(
        summary_path.read_text(encoding="utf-8")
    )

    # Confirm that every required artifact exists.
    for filename in ARTIFACT_FILES:

        path = output_dir / filename

        if not path.is_file() or path.stat().st_size == 0:

            raise ValueError(
                f"Cannot archive missing or empty file: "
                f"{filename}"
            )

    # Convert the recorded timestamp into a folder name.
    timestamp = datetime.fromisoformat(
        summary["execution_timestamp"]
    ).strftime("%Y%m%d_%H%M%S_%f")

    mode = summary["execution_mode"]

    version = (
        summary["prompt_version"]
        .lower()
        .replace(".", "_")
    )

    run_id = f"{timestamp}_{mode}_{version}"

    archive_path = output_dir / "runs" / run_id

    # Prevent any existing historical run from being
    # overwritten, including repeated archive requests.
    archive_path.mkdir(
        parents=True,
        exist_ok=False
    )

    # Copy the complete execution evidence.
    for filename in ARTIFACT_FILES:

        shutil.copy2(
            output_dir / filename,
            archive_path / filename
        )

    print("\n=== EXECUTION ARCHIVED ===")
    print("Run ID:", run_id)
    print("Archive:", archive_path)
    print("Preserved artifacts:", len(ARTIFACT_FILES))

    return archive_path


if __name__ == "__main__":

    path = archive_run(Config.OUTPUT_DIR)

    print("\nHistorical execution preserved successfully.")
