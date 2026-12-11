"""
ProjectLens AI - Version-Safe Experiment Runner

Runs repeated prompt experiments without overwriting
the original experimental evidence.
"""

import shutil

from config import Config

from prompt_builder import (
    build_prompt_v1,
    build_prompt_v2,
    build_prompt_v3,
    build_prompt_v3_1
)

from prompt_experiments import run_experiment


# Register each prompt version and its output format.
EXPERIMENTS = {
    "v1": (build_prompt_v1, False, "md"),
    "v2": (build_prompt_v2, True, "json"),
    "v3": (build_prompt_v3, True, "json"),
    "v3_1": (build_prompt_v3_1, True, "json")
}


def next_run_id(version):
    """Find the next unused experiment identifier."""

    directory = Config.OUTPUT_DIR / "experiments"

    # Original experiments represent run 001.
    run_number = 2

    while True:

        run_id = f"{version}_run_{run_number:03d}"

        # Check existing experiment files.
        existing_files = list(
            directory.glob(f"{run_id}_*")
        )

        # Check existing historical archives.
        archive_path = (
            directory / "history" / run_id
        )

        # Return the identifier if it is unused.
        if not existing_files and not archive_path.exists():

            return run_id

        run_number += 1


def run_versioned_experiment(version):
    """Execute and preserve a new experiment."""

    if version not in EXPERIMENTS:

        raise ValueError(
            f"Unsupported experiment version: {version}"
        )

    builder, json_output, extension = EXPERIMENTS[version]

    run_id = next_run_id(version)

    print("\n=== VERSIONED EXPERIMENT ===")
    print("Prompt version:", version)
    print("Run ID:", run_id)

    # Reuse the existing experiment pipeline.
    result = run_experiment(
        version=run_id,
        prompt_builder=builder,
        json_output=json_output
    )

    directory = Config.OUTPUT_DIR / "experiments"

    archive_path = (
        directory / "history" / run_id
    )

    # Identify the three generated artifacts.
    filenames = [
        f"{run_id}_prompt.txt",
        f"{run_id}_response.{extension}",
        f"{run_id}_metrics.json"
    ]

    # Verify that all generated files exist.
    for filename in filenames:

        path = directory / filename

        if not path.is_file() or path.stat().st_size == 0:

            raise ValueError(
                f"Missing experiment artifact: {filename}"
            )

    # Prevent overwriting historical experiments.
    archive_path.mkdir(
        parents=True,
        exist_ok=False
    )

    # Archive all three experiment artifacts.
    for filename in filenames:

        shutil.copy2(
            directory / filename,
            archive_path / filename
        )

    print("\nExperiment preserved successfully.")
    print("Archive:", archive_path)

    return result


# Interactive menu for running experiments.
if __name__ == "__main__":

    print("=== PROJECTLENS AI: EXPERIMENT RUNNER ===")

    print("1. V1 — Zero-shot baseline")
    print("2. V2 — Structured instructions")
    print("3. V3 — Schema-driven decomposition")
    print("4. V3.1 — Production refinement")
    print("5. Run all four experiments")

    selection = input("Select experiment: ").strip()

    choices = {
        "1": "v1",
        "2": "v2",
        "3": "v3",
        "4": "v3_1"
    }

    if selection == "5":

        for version in EXPERIMENTS:

            run_versioned_experiment(version)

    elif selection in choices:

        run_versioned_experiment(
            choices[selection]
        )

    else:

        raise SystemExit("Invalid experiment selection.")
