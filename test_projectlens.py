"""
ProjectLens AI - Automated Test Suite

Tests source handling, model failure handling,
structured output validation, deterministic calculations,
production reporting and historical output preservation.

No live LLM requests are required.
"""

import json
from pathlib import Path

import pytest

import app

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

from output_validator import (
    validate_output,
    validate_production_output
)

from run_archive import (
    ARTIFACT_FILES,
    archive_run
)


# Shared test fixtures avoid repeating source setup.
@pytest.fixture
def context():

    return select_context(
        clean_source(
            load_source(Config.SOURCE_PATH)
        )
    )


@pytest.fixture
def valid_response():

    path = (
        Config.OUTPUT_DIR
        / "experiments"
        / "v3_1_response.json"
    )

    return json.loads(
        path.read_text(encoding="utf-8")
    )


# --------------------------------------------------
# 1. SOURCE HANDLING
# --------------------------------------------------

def test_missing_source_file(tmp_path):

    missing = tmp_path / "missing_source.md"

    with pytest.raises(FileNotFoundError):

        load_source(missing)


def test_empty_source_file(tmp_path):

    empty = tmp_path / "empty_source.md"

    empty.write_text("   \n", encoding="utf-8")

    with pytest.raises(ValueError):

        load_source(empty)


# --------------------------------------------------
# 2. LLM FAILURE HANDLING
# --------------------------------------------------

def test_failed_llm_request(monkeypatch, context):

    def simulated_failure(*args, **kwargs):

        raise RuntimeError("Simulated API failure")

    # Replace the real model call with a simulated failure.
    monkeypatch.setattr(
        app,
        "call_llm",
        simulated_failure
    )

    metrics = calculate_evm(
        extract_financial_data(context)
    )

    with pytest.raises(
        RuntimeError,
        match="Simulated API failure"
    ):

        app.generate_intelligence(
            "1",
            context,
            metrics,
            app.DEFAULT_TASK
        )


# --------------------------------------------------
# 3. OUTPUT FORMAT VALIDATION
# --------------------------------------------------

def test_invalid_json(context):

    with pytest.raises(ValueError):

        validate_output(
            "This is not valid JSON.",
            context
        )


def test_invalid_schema(context):

    with pytest.raises(ValueError):

        validate_output(
            json.dumps({"project_name": "Incomplete"}),
            context
        )


# --------------------------------------------------
# 4. VALID EXPERIMENT RESPONSES
# --------------------------------------------------

@pytest.mark.parametrize(
    "run_id",
    [
        "v3",
        "v3_run_002",
        "v3_1",
        "v3_1_run_002"
    ]
)
def test_valid_experiment_response(context, run_id):

    path = (
        Config.OUTPUT_DIR
        / "experiments"
        / f"{run_id}_response.json"
    )

    response = path.read_text(encoding="utf-8")

    data, summary = validate_production_output(
        response,
        context
    )

    assert summary["validated_records"] == 27
    assert summary["schedule_validation"] == "Passed"
    assert summary["risk_exposure_validation"] == "Passed"
    assert summary["release_criteria_validation"] == "Passed"


# --------------------------------------------------
# 5. RECORD-LEVEL FACTUAL VALIDATION
# --------------------------------------------------

def test_incorrect_issue_severity(context, valid_response):

    for issue in valid_response["open_issues"]:

        if issue["issue_id"] == "I03":

            issue["severity"] = "High"

    with pytest.raises(ValueError, match="Factual mismatch"):

        validate_output(
            json.dumps(valid_response),
            context
        )


def test_missing_record(context, valid_response):

    valid_response["risks"].pop()

    with pytest.raises(ValueError, match="Record mismatch"):

        validate_output(
            json.dumps(valid_response),
            context
        )


def test_duplicate_record(context, valid_response):

    valid_response["open_issues"].append(
        valid_response["open_issues"][0].copy()
    )

    with pytest.raises(ValueError, match="Duplicate records"):

        validate_output(
            json.dumps(valid_response),
            context
        )


def test_invalid_source_reference(context, valid_response):

    valid_response["open_issues"][0][
        "source_ref"
    ] = "D999"

    with pytest.raises(
        ValueError,
        match="Invalid source references"
    ):

        validate_output(
            json.dumps(valid_response),
            context
        )


# --------------------------------------------------
# 6. CRITICAL PROJECT FACTS
# --------------------------------------------------

def test_incorrect_schedule_forecast(context, valid_response):

    valid_response["schedule"][
        "forecast_delay_working_days"
    ] = 20

    with pytest.raises(
        ValueError,
        match="Forecast delay mismatch"
    ):

        validate_production_output(
            json.dumps(valid_response),
            context
        )


def test_incorrect_risk_exposure(context, valid_response):

    valid_response["risk_exposure"][
        "threat_emv_eur"
    ] = 10000

    with pytest.raises(
        ValueError,
        match="Threat EMV mismatch"
    ):

        validate_production_output(
            json.dumps(valid_response),
            context
        )


# --------------------------------------------------
# 7. RELEASE CRITERIA REGRESSION TESTS
# --------------------------------------------------

def test_equivalent_release_criteria(context, valid_response):

    valid_response["release_readiness"][
        "release_criteria"
    ] = [
        "All Must requirements met",
        "Zero critical defects",
        "UAT pass rate ≥95%",
        "Sponsor sign-off"
    ]

    data, summary = validate_production_output(
        json.dumps(valid_response),
        context
    )

    assert summary[
        "release_criteria_validation"
    ] == "Passed"


@pytest.mark.parametrize(
    "criteria",
    [
        [
            "All Must requirements",
            "Zero critical defects",
            "UAT ≥90%",
            "Sponsor sign-off"
        ],
        [
            "All Must requirements",
            "Zero critical defects",
            "UAT ≥95%"
        ],
        [
            "All Must requirements",
            "One critical defect allowed",
            "UAT ≥95%",
            "Sponsor sign-off"
        ]
    ],
    ids=[
        "incorrect_uat_threshold",
        "missing_sponsor_approval",
        "incorrect_defect_tolerance"
    ]
)
def test_invalid_release_criteria(
    context,
    valid_response,
    criteria
):

    valid_response["release_readiness"][
        "release_criteria"
    ] = criteria

    with pytest.raises(
        ValueError,
        match="Release criteria mismatch"
    ):

        validate_production_output(
            json.dumps(valid_response),
            context
        )


# --------------------------------------------------
# 8. DETERMINISTIC FINANCIAL CALCULATIONS
# --------------------------------------------------

def test_evm_calculations(context):

    metrics = calculate_evm(
        extract_financial_data(context)
    )

    expected = {
        "BAC": 222000,
        "PV": 144000,
        "EV": 132000,
        "AC": 140500,
        "CPI": 0.940,
        "SPI": 0.917,
        "CV": -8500,
        "SV": -12000,
        "EAC": 236295.45,
        "VAC": -14295.45,
        "ETC": 95795.45
    }

    for key, value in expected.items():

        assert metrics[key] == pytest.approx(value)


# --------------------------------------------------
# 9. PRODUCTION BRIEFING VERIFICATION
# --------------------------------------------------

def test_live_output_files():

    runs_dir = Config.OUTPUT_DIR / "runs"

    live_archives = []

    for archive in runs_dir.iterdir():

        if not archive.is_dir():

            continue

        summary = json.loads(
            (archive / "run_summary.json").read_text(
                encoding="utf-8"
            )
        )

        if summary["execution_mode"] == "live":

            live_archives.append(archive)

    assert len(live_archives) >= 2

    # Check saved live runs independently of the latest
    # working output, which may later contain a replay.
    for archive in live_archives:

        for filename in ARTIFACT_FILES:

            path = archive / filename

            assert path.is_file()
            assert path.stat().st_size > 0

        summary = json.loads(
            (archive / "run_summary.json").read_text(
                encoding="utf-8"
            )
        )

        assert summary["new_generation_requests"] == 1

        assert summary["validation"][
            "validated_records"
        ] == 27

        report = (
            archive / "executive_project_brief.md"
        ).read_text(encoding="utf-8")

        assert "Execution mode: Live generation" in report
        assert "-€8,500.00" in report
        assert "-€14,295.45" in report

        assert (
            "Confirmation of owners and deadlines"
            not in report
        )


# --------------------------------------------------
# 10. HISTORICAL OUTPUT PRESERVATION
# --------------------------------------------------

def test_archive_creation(tmp_path):

    # Generate temporary execution artifacts.
    summary = {
        "execution_timestamp":
            "2026-12-11T12:00:00+00:00",
        "execution_mode": "live",
        "prompt_version": "V3.1"
    }

    for filename in ARTIFACT_FILES:

        content = (
            json.dumps(summary)
            if filename == "run_summary.json"
            else "Synthetic test artifact"
        )

        (tmp_path / filename).write_text(
            content,
            encoding="utf-8"
        )

    archive = archive_run(tmp_path)

    assert archive.is_dir()

    for filename in ARTIFACT_FILES:

        assert (
            (archive / filename).read_bytes()
            ==
            (tmp_path / filename).read_bytes()
        )


def test_archive_prevents_overwrite(tmp_path):

    summary = {
        "execution_timestamp":
            "2026-12-11T12:00:00+00:00",
        "execution_mode": "live",
        "prompt_version": "V3.1"
    }

    for filename in ARTIFACT_FILES:

        content = (
            json.dumps(summary)
            if filename == "run_summary.json"
            else "Original test artifact"
        )

        (tmp_path / filename).write_text(
            content,
            encoding="utf-8"
        )

    archive = archive_run(tmp_path)

    original_report = (
        archive / "executive_project_brief.md"
    ).read_bytes()

    # Attempt to overwrite the same historical execution.
    (tmp_path / "executive_project_brief.md").write_text(
        "Modified test artifact",
        encoding="utf-8"
    )

    with pytest.raises(FileExistsError):

        archive_run(tmp_path)

    assert (
        archive / "executive_project_brief.md"
    ).read_bytes() == original_report


def test_comparative_briefings_preserved():

    directory = (
        Config.OUTPUT_DIR
        / "briefing_comparison"
    )

    for version in ["v1", "v2", "v3", "v3_1"]:

        for run_id in [version, f"{version}_run_002"]:

            path = (
                directory
                / f"{run_id}_executive_brief.md"
            )

            assert path.is_file()
            assert path.stat().st_size > 0


