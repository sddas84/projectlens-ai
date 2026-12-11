"""
ProjectLens AI - Comparative Briefing Generator

Creates readable Markdown briefings from original
and repeated prompt experiments.

Preserves original model claims for fair comparison.
No additional API calls are required.
"""

import json

from config import Config


# Register the prompt techniques and response formats.
VERSIONS = {
    "v1": ("Zero-shot baseline", "md"),
    "v2": ("Structured instructions", "json"),
    "v3": ("Schema-driven task decomposition", "json"),
    "v3_1": ("Production prompt refinement", "json")
}


def json_to_markdown(data, level=2):
    """Convert nested JSON into readable Markdown."""

    lines = []

    # Process dictionary fields.
    if isinstance(data, dict):

        for key, value in data.items():

            label = key.replace("_", " ").capitalize()

            if isinstance(value, (dict, list)):

                heading = "#" * min(level, 6)

                lines.append(f"{heading} {label}")
                lines.append("")

                lines.extend(
                    json_to_markdown(value, level + 1)
                )

            else:

                display_value = (
                    "null (original response)"
                    if value is None
                    else value
                )

                lines.append(
                    f"- **{label}:** {display_value}"
                )

        lines.append("")

    # Process lists of records or individual values.
    elif isinstance(data, list):

        for index, item in enumerate(data, start=1):

            if isinstance(item, (dict, list)):

                heading = "#" * min(level, 6)

                lines.append(f"{heading} Record {index}")
                lines.append("")

                lines.extend(
                    json_to_markdown(item, level + 1)
                )

            else:

                lines.append(f"- {item}")

        lines.append("")

    return lines


def generate_briefing(version, run_id):
    """Generate one comparative executive briefing."""

    technique, extension = VERSIONS[version]

    experiment_dir = Config.OUTPUT_DIR / "experiments"

    comparison_dir = (
        Config.OUTPUT_DIR / "briefing_comparison"
    )

    # Read the saved response and execution metrics.
    response = (
        experiment_dir
        / f"{run_id}_response.{extension}"
    ).read_text(encoding="utf-8")

    metrics = json.loads(
        (
            experiment_dir / f"{run_id}_metrics.json"
        ).read_text(encoding="utf-8")
    )

    # Add experiment metadata to the briefing.
    report = [
        f"# ProjectLens AI — {run_id.upper()}",
        "",
        f"**Prompt technique:** {technique}",
        "",
        f"**Model:** {metrics['model']}",
        "",
        f"**Input tokens:** {metrics['input_tokens']}",
        "",
        f"**Output tokens:** {metrics['output_tokens']}",
        "",
        f"**Total tokens:** {metrics['total_tokens']}",
        "",
        f"**Response time:** "
        f"{metrics['response_time_seconds']} seconds",
        "",
        "> Experimental output for comparative evaluation.",
        "> Original claims, errors and omissions are preserved.",
        "> This is not a validated production briefing.",
        "",
        "---",
        "",
        "# Original Model Output",
        ""
    ]

    # V1 already contains a Markdown response.
    if extension == "md":

        report.append(response)

    # Convert the JSON responses into readable Markdown.
    else:

        data = json.loads(response)

        report.extend(
            json_to_markdown(data)
        )

    comparison_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = (
        comparison_dir
        / f"{run_id}_executive_brief.md"
    )

    content = "\n".join(report) + "\n"

    # Prevent accidental overwriting of existing briefings.
    if output_path.exists():

        existing = output_path.read_text(
            encoding="utf-8"
        )

        if existing != content:

            raise FileExistsError(
                f"Different briefing already exists: "
                f"{output_path.name}"
            )

        print(f"UNCHANGED: {output_path.name}")

    else:

        output_path.write_text(
            content,
            encoding="utf-8"
        )

        print(f"CREATED: {output_path.name}")

    return output_path


def generate_all_briefings():
    """Generate briefings for all saved experiments."""

    experiment_dir = Config.OUTPUT_DIR / "experiments"

    generated = []

    for version in VERSIONS:

        # Generate the original experiment briefing.
        generated.append(
            generate_briefing(version, version)
        )

        # Discover subsequent versioned experiment runs.
        repeated_runs = sorted(
            experiment_dir.glob(
                f"{version}_run_*_metrics.json"
            )
        )

        for path in repeated_runs:

            run_id = path.name.removesuffix(
                "_metrics.json"
            )

            generated.append(
                generate_briefing(version, run_id)
            )

    print("\n=== COMPARATIVE BRIEFING GENERATION ===")
    print("Available briefings:", len(generated))
    print("Additional API calls: 0")
    print("All comparative briefings generated.")


if __name__ == "__main__":

    generate_all_briefings()
