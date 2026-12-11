"""
ProjectLens AI - Output Validation

Validates the LLM response structure, source references,
record completeness and selected factual attributes.
"""

import json
import re

from pydantic import BaseModel, Field
from config import Config
from source_loader import load_source, clean_source


# ==================================================
# 1. DEFINE THE EXPECTED RESPONSE STRUCTURE
# ==================================================

class Milestone(BaseModel):
    name: str
    target_date: str
    status: str
    source_ref: str


class Issue(BaseModel):
    issue_id: str
    description: str
    severity: str
    owner: str
    due_date: str
    status: str
    response: str
    source_ref: str


class Risk(BaseModel):
    risk_id: str
    description: str
    type: str
    probability_score: int
    impact_score: int
    risk_score: int
    probability_percent: float
    impact_eur: float
    owner: str
    response: str
    source_ref: str


class QualityMetric(BaseModel):
    metric_id: str
    metric: str
    target: str
    measured: str
    status: str
    owner: str
    source_ref: str


class QualityAction(BaseModel):
    priority: str
    action: str
    owner: str
    source_ref: str


class ManagementDecision(BaseModel):
    decision: str
    proposed_cost_eur: float | None
    status: str
    source_ref: str


class Schedule(BaseModel):
    baseline_finish: str
    forecast_finish: str
    forecast_delay_working_days: int
    critical_path: str
    total_float: str
    forecast_basis: str
    source_refs: list[str] = Field(min_length=1)


class RiskExposure(BaseModel):
    threat_emv_eur: float
    opportunity_emv_eur: float
    remaining_contingency_eur: float
    management_reserve_eur: float
    reserve_status: str
    source_refs: list[str] = Field(min_length=1)


class ReleaseReadiness(BaseModel):
    current_status: str
    release_criteria: list[str] = Field(min_length=1)
    pending_evidence: list[str] = Field(min_length=1)
    source_refs: list[str] = Field(min_length=1)


class Finding(BaseModel):
    finding: str
    source_refs: list[str] = Field(min_length=1)


class Recommendation(BaseModel):
    action: str
    rationale: str
    source_refs: list[str] = Field(min_length=1)


class MissingInformation(BaseModel):
    information: str
    impact: str
    source_refs: list[str] = Field(min_length=1)


class ExecutiveAnalysis(BaseModel):
    summary: Finding
    financial_implications: Finding
    key_implications: list[Finding] = Field(min_length=1)
    recommended_actions: list[Recommendation] = Field(
        min_length=1
    )
    missing_information: list[MissingInformation] = Field(
        min_length=1
    )


# Combine individual schemas into the complete response.
class ProjectBrief(BaseModel):
    project_name: str
    reporting_date: str
    case_type: str
    schedule: Schedule
    milestones: list[Milestone]
    open_issues: list[Issue]
    risks: list[Risk]
    risk_exposure: RiskExposure
    quality_metrics: list[QualityMetric]
    quality_actions: list[QualityAction]
    release_readiness: ReleaseReadiness
    management_decisions: list[ManagementDecision]
    executive_analysis: ExecutiveAnalysis


# ==================================================
# 2. EXTRACT REFERENCE RECORDS FROM THE SOURCE
# ==================================================

def get_section(context, section_id):
    """Retrieve one document section using its source ID."""

    marker = f"## [{section_id}]"

    if marker not in context:
        raise ValueError(f"Missing source section: {section_id}")

    section = context.split(marker, 1)[1]

    return section.split("\n## ", 1)[0]


def get_table_rows(context, section_id):
    """Convert a source Markdown table into a list of rows."""

    section = get_section(context, section_id)

    rows = []

    for line in section.splitlines():

        if line.strip().startswith("|"):

            cells = [
                cell.strip()
                for cell in line.strip().strip("|").split("|")
            ]

            rows.append(cells)

    # Skip the Markdown header and separator rows.
    return rows[2:]


def normalize(value):
    """Normalize capitalization and whitespace for comparison."""

    return " ".join(str(value).lower().split())


def currency_number(value):
    """Convert a formatted euro value into a number."""

    return float(
        value.replace("€", "").replace(",", "").strip()
    )


# ==================================================
# 3. VALIDATE SOURCE REFERENCES
# ==================================================

def validate_references(data, context):
    """Check that every generated source reference exists."""

    valid_refs = set(
        re.findall(
            r"^## \[(D\d+)\]",
            context,
            flags=re.MULTILINE
        )
    )

    used_refs = set()

    # Recursively inspect nested dictionaries and lists.
    def collect_refs(value):

        if isinstance(value, dict):

            for key, item in value.items():

                if key == "source_ref":
                    used_refs.add(item)

                elif key == "source_refs":
                    used_refs.update(item)

                else:
                    collect_refs(item)

        elif isinstance(value, list):

            for item in value:
                collect_refs(item)

    collect_refs(data)

    invalid_refs = used_refs - valid_refs

    if invalid_refs:
        raise ValueError(
            f"Invalid source references: {sorted(invalid_refs)}"
        )

    return sorted(used_refs)


# ==================================================
# 4. VALIDATE RECORD COMPLETENESS AND CONSISTENCY
# ==================================================

def check_records(
    records,
    source_rows,
    identifier,
    field_mapping,
    expected_ref
):
    """Compare extracted records with their source rows."""

    expected = {
        row[0]: row
        for row in source_rows
    }

    actual = {
        record[identifier]: record
        for record in records
    }

    # Reject duplicated, omitted or invented records.
    if len(actual) != len(records):
        raise ValueError(
            f"Duplicate records in {expected_ref}"
        )

    if set(expected) != set(actual):
        raise ValueError(
            f"Record mismatch in {expected_ref}. "
            f"Missing: {sorted(set(expected) - set(actual))}. "
            f"Unexpected: {sorted(set(actual) - set(expected))}."
        )

    # Compare selected factual fields with the source.
    for record_id, record in actual.items():

        source_row = expected[record_id]

        if record["source_ref"] != expected_ref:
            raise ValueError(
                f"Incorrect source reference for {record_id}"
            )

        for field, column in field_mapping.items():

            if normalize(record[field]) != normalize(
                source_row[column]
            ):
                raise ValueError(
                    f"Factual mismatch for {record_id}: "
                    f"{field}"
                )

    return len(actual)


def validate_facts(data, context):
    """Run source-derived factual consistency checks."""

    results = {}

    # Validate all milestone dates and acceptance statuses.
    results["milestones"] = check_records(
        data["milestones"],
        get_table_rows(context, "D11"),
        "name",
        {
            "target_date": 2,
            "status": 3
        },
        "D11"
    )

    # Only open issues belong in the open-issues section.
    issue_rows = [
        row for row in get_table_rows(context, "D09")
        if row[5].lower().startswith("open;")
    ]

    results["open_issues"] = check_records(
        data["open_issues"],
        issue_rows,
        "issue_id",
        {
            "description": 1,
            "severity": 2,
            "owner": 3,
            "due_date": 4
        },
        "D09"
    )

    # Check issue status and corrective response separately.
    for issue in data["open_issues"]:

        row = next(
            row for row in issue_rows
            if row[0] == issue["issue_id"]
        )

        status, response = row[5].split(";", 1)

        if (
            normalize(issue["status"]) != normalize(status)
            or normalize(issue["response"]) != normalize(response)
        ):
            raise ValueError(
                f"Issue status/action mismatch: {row[0]}"
            )

    # Validate individual risks and their documented attributes.
    risk_rows = get_table_rows(context, "D27")

    results["risks"] = check_records(
        data["risks"],
        risk_rows,
        "risk_id",
        {
            "description": 1,
            "probability_score": 2,
            "impact_score": 3,
            "risk_score": 4,
            "owner": 7,
            "response": 8
        },
        "D27"
    )

    # Validate numerical risk fields.
    for risk in data["risks"]:

        row = next(
            row for row in risk_rows
            if row[0] == risk["risk_id"]
        )

        if risk["probability_percent"] != float(
            row[5].replace("%", "")
        ):
            raise ValueError(
                f"Risk probability mismatch: {row[0]}"
            )

        if risk["impact_eur"] != currency_number(row[6]):
            raise ValueError(
                f"Risk impact mismatch: {row[0]}"
            )

        if risk["risk_score"] != (
            risk["probability_score"] * risk["impact_score"]
        ):
            raise ValueError(
                f"Invalid risk score: {row[0]}"
            )

        expected_type = (
            "Opportunity"
            if row[0].startswith("OP")
            else "Threat"
        )

        if risk["type"] != expected_type:
            raise ValueError(
                f"Incorrect risk type: {row[0]}"
            )

    # Validate all quality measurements and statuses.
    results["quality_metrics"] = check_records(
        data["quality_metrics"],
        get_table_rows(context, "D19"),
        "metric_id",
        {
            "metric": 1,
            "target": 2,
            "measured": 3,
            "status": 4,
            "owner": 5
        },
        "D19"
    )

    # Validate documented corrective-action priorities.
    results["quality_actions"] = check_records(
        data["quality_actions"],
        get_table_rows(context, "D21"),
        "priority",
        {
            "action": 1,
            "owner": 2
        },
        "D21"
    )

    # Validate management decisions and approval statuses.
    decision_rows = get_table_rows(context, "D28")

    results["management_decisions"] = check_records(
        data["management_decisions"],
        decision_rows,
        "decision",
        {"status": 2},
        "D28"
    )

    for decision in data["management_decisions"]:

        row = next(
            row for row in decision_rows
            if row[0] == decision["decision"]
        )

        expected_cost = (
            None
            if row[1] == "Not estimated"
            else currency_number(row[1])
        )

        if decision["proposed_cost_eur"] != expected_cost:
            raise ValueError(
                f"Decision cost mismatch: {row[0]}"
            )

    return results


# ==================================================
# 5. COMBINE ALL VALIDATION STEPS
# ==================================================

def validate_output(response_text, context):
    """Validate the response and return usable project data."""

    # Parse the model response into a Python dictionary.
    try:
        raw_data = json.loads(response_text)

    except json.JSONDecodeError:
        raise ValueError(
            "The LLM response is not valid JSON."
        ) from None

    # Check the expected schema and field types.
    validated = ProjectBrief.model_validate(raw_data)

    data = validated.model_dump()

    # Verify source references.
    references = validate_references(data, context)

    # Compare extracted factual records against the source.
    fact_checks = validate_facts(data, context)

    validation_summary = {
        "json_validation": "Passed",
        "schema_validation": "Passed",
        "source_reference_validation": "Passed",
        "record_validation": "Passed",
        "source_references": references,
        "validated_record_groups": fact_checks,
        "validated_records": sum(fact_checks.values())
    }

    return data, validation_summary


# ==================================================
# 6. TEST USING THE EXISTING V3 RESPONSE
# ==================================================

if __name__ == "__main__":

    try:

        context = clean_source(
            load_source(Config.SOURCE_PATH)
        )

        response_path = (
            Config.OUTPUT_DIR
            / "experiments"
            / "v3_response.json"
        )

        response_text = response_path.read_text(
            encoding="utf-8"
        )

        data, validation_summary = validate_output(
            response_text,
            context
        )

        print("=== PROJECTLENS AI: OUTPUT VALIDATION ===")

        print(
            json.dumps(
                validation_summary,
                indent=4
            )
        )

        print("\nOutput validation completed successfully.")

    except (OSError, ValueError) as error:

        print(f"Output validation failed: {error}")

        raise SystemExit(1)



def normalize_release_criterion(value):
    """
    Normalize known equivalent release criteria.

    Preserve numerical thresholds and business meaning.
    Do not use unrestricted fuzzy matching.
    """

    value = normalize(value)

    aliases = {
        "all must requirements met":
            "all must requirements",

        "uat pass rate ≥95%":
            "uat ≥95%"
    }

    return aliases.get(value, value)


def validate_critical_facts(data, context):
    """
    Extend validation to critical schedule, risk exposure
    and release facts.

    Expected values are derived from the source rather
    than hardcoded Northvale project results.
    """

    results = {}

    # ==============================================
    # 1. VALIDATE SCHEDULE FORECAST
    # ==============================================

    # Convert the D29 schedule table into a dictionary.
    schedule_rows = get_table_rows(context, "D29")

    schedule_source = {
        row[0]: row[1]
        for row in schedule_rows
    }

    schedule = data["schedule"]

    schedule_fields = {
        "baseline_finish": "Baseline finish",
        "forecast_finish": "Forecast finish",
        "critical_path": "Critical path"
    }

    # Compare extracted schedule values with the source.
    for field, source_field in schedule_fields.items():

        if normalize(schedule[field]) != normalize(
            schedule_source[source_field]
        ):
            raise ValueError(
                f"Schedule mismatch: {field}"
            )

    # Extract the number of forecast working days.
    delay_match = re.search(
        r"\d+",
        schedule_source["Forecast slip"]
    )

    if not delay_match:
        raise ValueError(
            "Forecast delay could not be extracted."
        )

    expected_delay = int(delay_match.group())

    if (
        schedule["forecast_delay_working_days"]
        != expected_delay
    ):
        raise ValueError("Forecast delay mismatch.")

    # Verify the documented total float.
    schedule_text = get_section(context, "D29")

    float_match = re.search(
        r"total float\s+(\w+)",
        schedule_text,
        flags=re.IGNORECASE
    )

    if float_match:

        if normalize(schedule["total_float"]) != normalize(
            float_match.group(1)
        ):
            raise ValueError("Total float mismatch.")

    if "D29" not in schedule["source_refs"]:
        raise ValueError(
            "Schedule forecast must reference D29."
        )

    results["schedule_validation"] = "Passed"

    # ==============================================
    # 2. VALIDATE AGGREGATE RISK EXPOSURE
    # ==============================================

    exposure = data["risk_exposure"]

    # Calculate expected monetary values from the
    # individually validated risk records.
    threat_emv = sum(
        risk["probability_percent"] / 100
        * risk["impact_eur"]
        for risk in data["risks"]
        if risk["type"] == "Threat"
    )

    opportunity_emv = sum(
        risk["probability_percent"] / 100
        * risk["impact_eur"]
        for risk in data["risks"]
        if risk["type"] == "Opportunity"
    )

    # Compare calculated EMV with the extracted totals.
    if abs(
        exposure["threat_emv_eur"] - threat_emv
    ) > 0.01:
        raise ValueError("Threat EMV mismatch.")

    if abs(
        exposure["opportunity_emv_eur"]
        - opportunity_emv
    ) > 0.01:
        raise ValueError("Opportunity EMV mismatch.")

    risk_text = get_section(context, "D28")

    # Verify aggregate values and reserves against D28.
    patterns = {
        "threat_emv_eur":
            r"Threat EMV\s*€([\d,]+)",

        "opportunity_emv_eur":
            r"opportunity EMV\s*€([\d,]+)",

        "remaining_contingency_eur":
            r"Contingency remaining\s*€([\d,]+)",

        "management_reserve_eur":
            r"management reserve\s*€([\d,]+)"
    }

    for field, pattern in patterns.items():

        match = re.search(
            pattern,
            risk_text,
            flags=re.IGNORECASE
        )

        if not match:
            raise ValueError(
                f"Source value unavailable: {field}"
            )

        expected_value = float(
            match.group(1).replace(",", "")
        )

        if abs(
            exposure[field] - expected_value
        ) > 0.01:
            raise ValueError(
                f"Risk exposure mismatch: {field}"
            )

    if "D28" not in exposure["source_refs"]:
        raise ValueError(
            "Risk exposure must reference D28."
        )

    results["risk_exposure_validation"] = "Passed"

    # ==============================================
    # 3. VALIDATE RELEASE CRITERIA
    # ==============================================

    release_text = get_section(context, "D33")

    # Extract the release requirements from the source.
    criteria_match = re.search(
        r"Release requires (.*?)\.",
        release_text,
        flags=re.IGNORECASE
    )

    if not criteria_match:
        raise ValueError(
            "Release criteria could not be extracted."
        )

    criteria_text = criteria_match.group(1)

    expected_criteria = re.split(
        r",\s*|\s+and\s+",
        criteria_text
    )

    # Normalize extracted and generated criteria.
    expected = {
        normalize_release_criterion(item)
        for item in expected_criteria
    }

    actual = {
        normalize_release_criterion(item)
        for item in data["release_readiness"][
            "release_criteria"
        ]
    }

    if expected != actual:
        raise ValueError(
            f"Release criteria mismatch. "
            f"Missing: {sorted(expected - actual)}. "
            f"Unexpected: {sorted(actual - expected)}."
        )

    if "D33" not in data["release_readiness"][
        "source_refs"
    ]:
        raise ValueError(
            "Release criteria must reference D33."
        )

    results["release_criteria_validation"] = "Passed"

    return results


def validate_production_output(response_text, context):
    """
    Apply the original validation and the additional
    critical business-fact checks.
    """

    data, summary = validate_output(
        response_text,
        context
    )

    critical_checks = validate_critical_facts(
        data,
        context
    )

    # Combine the original and extended results.
    summary.update(critical_checks)

    return data, summary
