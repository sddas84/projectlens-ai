"""
ProjectLens AI - Prompt Experiments

Evaluates different prompt designs using the same
source, business task, calculated metrics and LLM.
"""

import json

from config import Config
from source_loader import (
    load_source,
    clean_source,
    select_context
)
from project_metrics import (
    extract_financial_data,
    calculate_evm
)
from prompt_builder import (
    DEFAULT_TASK,
    build_prompt_v1
)
from llm_client import call_llm


def run_experiment(version, prompt_builder, json_output=False):
    """Run one prompt experiment and save its results."""

    # Step 1: Load and prepare the project source.
    raw_text = load_source(Config.SOURCE_PATH)
    cleaned_text = clean_source(raw_text)
    context = select_context(cleaned_text)

    # Step 2: Calculate reliable financial indicators.
    financial_data = extract_financial_data(context)
    metrics = calculate_evm(financial_data)

    # Step 3: Construct the selected prompt.
    system_prompt, user_prompt = prompt_builder(
        context,
        metrics,
        DEFAULT_TASK
    )

    print(f"\n=== PROMPT EXPERIMENT: {version.upper()} ===")

    print(f"Source: {Config.SOURCE_PATH.name}")
    print(f"Model: {Config.OPENAI_MODEL}")
    print(f"Task: {DEFAULT_TASK}")

    # Step 4: Execute the LLM request.
    result = call_llm(
        system_prompt,
        user_prompt,
        json_output=json_output
    )

    # Step 5: Display the generated content.
    print("\n=== GENERATED RESPONSE ===\n")
    print(result["content"])

    # Separate execution statistics from generated content.
    statistics = {
        key: value
        for key, value in result.items()
        if key != "content"
    }

    print("\n=== EXECUTION METRICS ===")
    print(json.dumps(statistics, indent=2))

    # Step 6: Save reproducible experiment evidence.
    experiment_dir = Config.OUTPUT_DIR / "experiments"

    experiment_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save the exact system and user prompts.
    prompt_path = experiment_dir / f"{version}_prompt.txt"

    prompt_path.write_text(
        f"SYSTEM PROMPT:\n{system_prompt}\n\n"
        f"USER PROMPT:\n{user_prompt}",
        encoding="utf-8"
    )

    # Save the actual generated model response.
    extension = "json" if json_output else "md"

    response_path = (
        experiment_dir / f"{version}_response.{extension}"
    )

    response_path.write_text(
        result["content"],
        encoding="utf-8"
    )

    # Save actual token usage and execution time.
    metrics_path = experiment_dir / f"{version}_metrics.json"

    metrics_path.write_text(
        json.dumps(statistics, indent=2),
        encoding="utf-8"
    )

    print("\n=== SAVED EXPERIMENT FILES ===")
    print(prompt_path)
    print(response_path)
    print(metrics_path)

    return result


# Run the baseline experiment.
if __name__ == "__main__":

    try:
        run_experiment(
            version="v1",
            prompt_builder=build_prompt_v1,
            json_output=False
        )

        print("\nBaseline experiment completed.")

    except (OSError, ValueError, RuntimeError) as error:

        print(f"Experiment failed: {error}")
        raise SystemExit(1)
