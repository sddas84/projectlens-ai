"""
ProjectLens AI - Main Application

A source-grounded project intelligence application
combining deterministic Python calculations with
LLM-powered feature extraction and management analysis.

Run:
    python app.py
"""

import json
import time
from datetime import datetime, timezone

from config import Config
from run_archive import archive_run

from source_loader import (
    load_source,
    clean_source,
    inspect_source,
    select_context,
    count_tokens
)

from project_metrics import (
    extract_financial_data,
    calculate_evm
)

from prompt_builder import (
    DEFAULT_TASK,
    build_prompt_v3_1
)

from llm_client import call_llm

from output_validator import (
    validate_production_output
)

from output_writer import (
    generate_report,
    save_report
)


# ==================================================
# 1. APPLICATION INTRODUCTION
# ==================================================

def show_intro():
    """Explain the application purpose and audience."""

    print("\n" + "=" * 65)
    print("PROJECTLENS AI")
    print("Evidence-Grounded Project Intelligence")
    print("=" * 65)

    print(
        "\nPurpose: Transform project documentation "
        "into an actionable executive briefing."
    )

    print(
        "Audience: Project sponsor and steering committee."
    )

    print("Source type: Synthetic training case.")
    print("Context method: Direct context injection.")
    print("Prompt strategy: V3.1 structured task decomposition.")


# ==================================================
# 2. ACCEPT USER INPUT
# ==================================================

def get_user_input():
    """Allow the user to select a task and execution mode."""

    print("\n=== STEP 1: SELECT EXECUTION MODE ===")

    print("1. Live generation using OpenAI")
    print("2. Replay the verified V3.1 experiment")

    mode = input(
        "Select mode [1/2]: "
    ).strip() or "1"

    if mode not in ["1", "2"]:
        raise ValueError(
            "Invalid mode. Please select 1 or 2."
        )

    # Replay uses the original experiment task.
    if mode == "2":

        print(
            "\nReplay mode uses the original source, "
            "task and saved model response."
        )

        return mode, DEFAULT_TASK

    # Live mode accepts a content-task input.
    print("\n=== STEP 2: ENTER CONTENT TASK ===")

    print("Default task:")
    print(DEFAULT_TASK)

    task = input(
        "\nEnter your briefing task "
        "(or press Enter for default): "
    ).strip()

    if not task:
        task = DEFAULT_TASK

    return mode, task


# ==================================================
# 3. HANDLE SOURCE PREPARATION
# ==================================================

def prepare_source():
    """Load, inspect and select source context."""

    print("\n=== SOURCE PROCESSING ===")

    raw_text = load_source(Config.SOURCE_PATH)

    cleaned_text = clean_source(raw_text)

    information = inspect_source(cleaned_text)

    context = select_context(cleaned_text)

    print("Source:", Config.SOURCE_PATH.name)
    print("Source words:", information["words"])
    print("Source tokens:", information["tokens"])
    print("Context tokens:", count_tokens(context))
    print("Context method: Direct injection")

    print("\nSource sections:")

    for heading in information["headings"]:
        print(heading)

    # Show the actual selected context.
    print("\n=== EXACT SELECTED SOURCE CONTEXT ===")
    print(context)

    return context, information


# ==================================================
# 4. CALCULATE PROJECT PERFORMANCE
# ==================================================

def prepare_metrics(context):
    """Extract financial data and calculate EVM."""

    financial_data = extract_financial_data(context)

    metrics = calculate_evm(financial_data)

    print("\n=== DETERMINISTIC PROJECT METRICS ===")

    print(
        json.dumps(
            metrics,
            indent=2,
            ensure_ascii=False
        )
    )

    return metrics


# ==================================================
# 5. EXECUTE LIVE OR REPLAY MODE
# ==================================================

def generate_intelligence(mode, context, metrics, task):
    """Obtain the model response and exact prompt evidence."""

    if mode == "2":

        # Reuse actual experiment artifacts.
        experiment_dir = (
            Config.OUTPUT_DIR / "experiments"
        )

        response_text = (
            experiment_dir / "v3_1_response.json"
        ).read_text(encoding="utf-8")

        statistics = json.loads(
            (
                experiment_dir / "v3_1_metrics.json"
            ).read_text(encoding="utf-8")
        )

        prompt_text = (
            experiment_dir / "v3_1_prompt.txt"
        ).read_text(encoding="utf-8")

        # Verify that the replay source matches the
        # context originally supplied to the model.
        original_context = (
            prompt_text.split("<source>\n", 1)[1]
            .split("\n</source>", 1)[0]
        )

        if original_context != context:
            raise ValueError(
                "Replay source differs from the original "
                "experiment context."
            )

        result = {
            "content": response_text,
            **statistics
        }

        print("\n=== REPLAY MODE ===")
        print("Using saved V3.1 experiment response.")
        print("New API calls: 0")

    else:

        # Construct the production prompt.
        system_prompt, user_prompt = build_prompt_v3_1(
            context,
            metrics,
            task
        )

        prompt_text = (
            f"SYSTEM PROMPT:\n{system_prompt}\n\n"
            f"USER PROMPT:\n{user_prompt}"
        )

        print("\n=== LIVE LLM GENERATION ===")
        print("Model:", Config.OPENAI_MODEL)
        print("Prompt version: V3.1")
        print("Strategy: Schema-driven task decomposition")
        print("Generating structured project intelligence...",
              flush=True)

        # Execute one LLM generation request.
        result = call_llm(
            system_prompt,
            user_prompt,
            json_output=True
        )

    return result, prompt_text


# ==================================================
# 6. VALIDATE MODEL OUTPUT
# ==================================================

def check_output(result, context):
    """Apply all production validation checks."""

    print("\n=== OUTPUT VALIDATION ===")

    data, validation = validate_production_output(
        result["content"],
        context
    )

    print(
        json.dumps(
            validation,
            indent=2
        )
    )

    return data, validation


# ==================================================
# 7. SAVE THE RESULT AND RUN EVIDENCE
# ==================================================

def save_run(
    report,
    context,
    prompt_text,
    data,
    metrics,
    result,
    validation,
    mode,
    task,
    source_information,
    elapsed_time
):
    """Save a complete reproducible execution record."""

    output_dir = Config.OUTPUT_DIR

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save the executive management artifact.
    report_path = save_report(
        report,
        output_dir / "executive_project_brief.md"
    )

    # Save the exact source context sent to the model.
    (
        output_dir / "selected_context.md"
    ).write_text(
        context,
        encoding="utf-8"
    )

    # Save the exact system and user prompts.
    (
        output_dir / "production_prompt.txt"
    ).write_text(
        prompt_text,
        encoding="utf-8"
    )

    # Preserve the original model response.
    (
        output_dir / "raw_model_response.json"
    ).write_text(
        result["content"],
        encoding="utf-8"
    )

    # Save validated structured data.
    (
        output_dir / "validated_project_data.json"
    ).write_text(
        json.dumps(
            data,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    # Record execution and validation statistics.
    run_summary = {
        "application": "ProjectLens AI",
        "execution_timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "execution_mode": (
            "live" if mode == "1" else "replay"
        ),
        "prompt_version": "V3.1",
        "task": task,
        "source": Config.SOURCE_PATH.name,
        "source_words": source_information["words"],
        "context_tokens": count_tokens(context),
        "context_method": "Direct injection",
        "model": result["model"],
        "model_input_tokens": result["input_tokens"],
        "model_output_tokens": result["output_tokens"],
        "model_total_tokens": result["total_tokens"],
        "original_model_response_time_seconds":
            result["response_time_seconds"],
        "new_generation_requests": (
            1 if mode == "1" else 0
        ),
        "pipeline_execution_seconds": round(
            elapsed_time,
            2
        ),
        "evm_metrics": metrics,
        "validation": validation,
        "report_words": len(report.split()),
        "output_file": report_path.name
    }

    (
        output_dir / "run_summary.json"
    ).write_text(
        json.dumps(
            run_summary,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    # Preserve a permanent snapshot of this execution.
    archive_run(output_dir)

    return report_path, run_summary


# ==================================================
# 8. MAIN APPLICATION PIPELINE
# ==================================================

def main():
    """Connect all application modules."""

    show_intro()

    mode, task = get_user_input()

    # Start measuring execution after user input.
    start_time = time.perf_counter()

    print("\n=== SELECTED BUSINESS TASK ===")
    print(task)

    # API credentials are required only for live mode.
    if mode == "1":
        Config.validate()

    # Load and inspect our single source.
    context, source_information = prepare_source()

    # Calculate project financial performance.
    metrics = prepare_metrics(context)

    # Generate or replay structured intelligence.
    result, prompt_text = generate_intelligence(
        mode,
        context,
        metrics,
        task
    )

    # Validate the model output before publishing it.
    data, validation = check_output(
        result,
        context
    )

    # Build the final management report.
    report = generate_report(
        data,
        metrics,
        validation,
        Config.SOURCE_PATH.name,
        task
    )

    # Label the execution mode in the saved artifact.
    mode_label = (
        "Live generation"
        if mode == "1"
        else "Replay of saved V3.1 experiment"
    )

    report = (
        f"> Execution mode: {mode_label}\n\n"
        + report
    )

    elapsed_time = (
        time.perf_counter() - start_time
    )

    # Save the final report and supporting evidence.
    report_path, run_summary = save_run(
        report,
        context,
        prompt_text,
        data,
        metrics,
        result,
        validation,
        mode,
        task,
        source_information,
        elapsed_time
    )

    # Display the complete generated artifact.
    print("\n=== GENERATED EXECUTIVE BRIEFING ===\n")
    print(report)

    print("\n=== EXECUTION SUMMARY ===")

    print("Mode:", run_summary["execution_mode"])
    print("Model:", run_summary["model"])
    print("Prompt: V3.1")

    print(
        "Validated records:",
        validation["validated_records"]
    )

    print(
        "Model tokens:",
        run_summary["model_total_tokens"]
    )

    print(
        "Original model response time:",
        run_summary[
            "original_model_response_time_seconds"
        ],
        "seconds"
    )

    print(
        "New generation requests:",
        run_summary["new_generation_requests"]
    )

    print(
        "Current pipeline execution time:",
        run_summary["pipeline_execution_seconds"],
        "seconds"
    )

    print("Report saved to:", report_path)

    print(
        "\nProjectLens AI completed successfully."
    )


# ==================================================
# 9. APPLICATION ERROR HANDLING
# ==================================================

if __name__ == "__main__":

    try:
        main()

    except FileNotFoundError as error:
        print(f"\nFile error: {error}")
        raise SystemExit(1)

    except ValueError as error:
        print(f"\nInput or validation error: {error}")
        raise SystemExit(1)

    except RuntimeError as error:
        print(f"\nLLM execution error: {error}")
        raise SystemExit(1)

    except OSError as error:
        print(f"\nFile processing error: {error}")
        raise SystemExit(1)

    except (KeyboardInterrupt, EOFError):
        print("\nApplication cancelled.")
        raise SystemExit(1)
