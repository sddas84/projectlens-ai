"""
ProjectLens AI - Executive Report Generator

Combines deterministic calculations, validated source
records and AI-generated management insights.

No additional LLM call is required.
"""

from pathlib import Path


# ==================================================
# 1. REUSABLE FORMATTING FUNCTIONS
# ==================================================

def euro(value):
    """Format financial values consistently."""

    if value is None:
        return "Not estimated"

    if value < 0:
        return f"-€{abs(value):,.2f}"

    return f"€{value:,.2f}"


def refs(references):
    """Display source references in readable form."""

    return "[" + ", ".join(references) + "]"


def markdown_table(headers, rows):
    """Convert Python lists into a Markdown table."""

    def clean_cell(value):
        return (
            str(value)
            .replace("|", "\\|")
            .replace("\n", " ")
        )

    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |"
    ]

    for row in rows:

        cells = [clean_cell(value) for value in row]

        lines.append(
            "| " + " | ".join(cells) + " |"
        )

    return "\n".join(lines)


# ==================================================
# 2. DETERMINISTIC FINANCIAL INTERPRETATION
# ==================================================

def financial_narrative(metrics):
    """
    Generate financial interpretation using Python.

    This prevents the LLM from confusing current
    cost variance with forecast variance at completion.
    """

    if metrics["CV"] < 0:

        cost_message = (
            f"Current cost performance is unfavorable. "
            f"The value of completed work is "
            f"{euro(abs(metrics['CV']))} below actual cost."
        )

    elif metrics["CV"] > 0:

        cost_message = (
            f"Current cost performance is favorable "
            f"by {euro(metrics['CV'])}."
        )

    else:

        cost_message = "Current cost performance is on budget."

    if metrics["SV"] < 0:

        schedule_message = (
            f"Earned value is "
            f"{euro(abs(metrics['SV']))} below planned value. "
            f"This is a monetary schedule variance, "
            f"not a calendar delay."
        )

    elif metrics["SV"] > 0:

        schedule_message = (
            "Earned value exceeds planned value, "
            "indicating favorable schedule performance."
        )

    else:

        schedule_message = "Earned value matches planned value."

    if metrics["VAC"] < 0:

        forecast_message = (
            f"The forecast final cost is "
            f"{euro(metrics['EAC'])}, representing an "
            f"expected baseline overrun of "
            f"{euro(abs(metrics['VAC']))}."
        )

    else:

        forecast_message = (
            f"The forecast final cost is "
            f"{euro(metrics['EAC'])}, which does not "
            f"exceed the current cost baseline."
        )

    return (
        cost_message + "\n\n"
        + schedule_message + "\n\n"
        + forecast_message + "\n\n"
        + "The forecast assumes current cost efficiency "
        "continues and is not an approved revised budget. "
        "[D07]"
    )


# ==================================================
# 3. DOCUMENTED ACTION TRACKER
# ==================================================

def build_action_tracker(data):
    """
    Build an operational action tracker from
    validated source records.

    No owners or deadlines are invented.
    """

    rows = []

    # Sort open issues by their documented severity.
    severity_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    issues = sorted(
        data["open_issues"],
        key=lambda item: severity_order.get(
            item["severity"], 4
        )
    )

    for issue in issues:

        rows.append([
            issue["issue_id"],
            issue["severity"],
            issue["response"],
            issue["owner"],
            issue["due_date"],
            issue["source_ref"]
        ])

    # Include documented quality actions separately.
    # Their individual deadlines are not in D21.
    for action in data["quality_actions"]:

        rows.append([
            "Quality action",
            action["priority"],
            action["action"],
            action["owner"],
            "Not specified in D21",
            action["source_ref"]
        ])

    return markdown_table(
        [
            "Record", "Priority", "Action",
            "Owner", "Target date", "Source"
        ],
        rows
    )


# ==================================================
# 4. COMPLETE EXECUTIVE BRIEFING
# ==================================================

def generate_report(
    data,
    metrics,
    validation,
    source_name,
    task
):
    """Combine validated project data into one report."""

    report = []

    analysis = data["executive_analysis"]
    schedule = data["schedule"]
    exposure = data["risk_exposure"]
    release = data["release_readiness"]

    # ==============================================
    # REPORT HEADER
    # ==============================================

    report.append("# ProjectLens AI — Executive Briefing")

    report.append(
        f"**Project:** {data['project_name']}\n\n"
        f"**Reporting date:** {data['reporting_date']}\n\n"
        f"**Audience:** Project sponsor and steering committee\n\n"
        f"**Case type:** {data['case_type']}\n\n"
        f"**Source:** {source_name}\n\n"
        f"**Task:** {task}"
    )

    report.append(
        "> Synthetic training case. AI-assisted "
        "management analysis requires human review."
    )

    # ==============================================
    # PART A: MANAGEMENT BRIEFING
    # ==============================================

    report.append("# Part A — Management Briefing")

    report.append("## 1. Executive Summary")

    report.append(
        analysis["summary"]["finding"]
        + " "
        + refs(analysis["summary"]["source_refs"])
    )

    # Financial values and interpretation are
    # generated directly by Python.

    report.append("## 2. Financial Performance")

    report.append(
        f"**Cost status:** {metrics['cost_status']}\n\n"
        f"**Schedule status:** {metrics['schedule_status']}"
    )

    financial_rows = [
        ["Budget at Completion (BAC)", euro(metrics["BAC"])],
        ["Planned Value (PV)", euro(metrics["PV"])],
        ["Earned Value (EV)", euro(metrics["EV"])],
        ["Actual Cost (AC)", euro(metrics["AC"])],
        ["Cost Performance Index (CPI)", metrics["CPI"]],
        ["Schedule Performance Index (SPI)", metrics["SPI"]],
        ["Cost Variance (CV)", euro(metrics["CV"])],
        ["Schedule Variance (SV)", euro(metrics["SV"])],
        ["Estimate at Completion (EAC)", euro(metrics["EAC"])],
        ["Variance at Completion (VAC)", euro(metrics["VAC"])],
        ["Estimate to Complete (ETC)", euro(metrics["ETC"])]
    ]

    report.append(
        markdown_table(
            ["Indicator", "Value"],
            financial_rows
        )
    )

    report.append(
        financial_narrative(metrics)
    )

    report.append(
        "*Financial indicators and interpretation "
        "generated deterministically by Python.*"
    )

    # Schedule forecast is extracted from the source
    # and checked by the production validator.

    report.append("## 3. Schedule Performance")

    report.append(
        markdown_table(
            ["Schedule indicator", "Value"],
            [
                ["Baseline finish", schedule["baseline_finish"]],
                ["Forecast finish", schedule["forecast_finish"]],
                [
                    "Forecast delay",
                    f"{schedule['forecast_delay_working_days']} "
                    "working days"
                ],
                ["Critical path", schedule["critical_path"]],
                ["Total float", schedule["total_float"]],
                ["Forecast basis", schedule["forecast_basis"]]
            ]
        )
    )

    report.append(
        "The calendar delay is a source-reported forecast, "
        "not a calculation from SPI. "
        + refs(schedule["source_refs"])
    )

    # Risk exposure values have been validated
    # against individual risks and source totals.

    report.append("## 4. Risk Exposure")

    exposure_gap = (
        exposure["threat_emv_eur"]
        - exposure["remaining_contingency_eur"]
    )

    report.append(
        markdown_table(
            ["Exposure indicator", "Value"],
            [
                [
                    "Threat EMV",
                    euro(exposure["threat_emv_eur"])
                ],
                [
                    "Opportunity EMV",
                    euro(exposure["opportunity_emv_eur"])
                ],
                [
                    "Remaining contingency",
                    euro(exposure["remaining_contingency_eur"])
                ],
                [
                    "Management reserve",
                    euro(exposure["management_reserve_eur"])
                ],
                [
                    "Threat EMV less remaining contingency",
                    euro(exposure_gap)
                ]
            ]
        )
    )

    report.append(
        exposure["reserve_status"]
        + " "
        + refs(exposure["source_refs"])
    )

    report.append(
        "**Governance note:** EMV is expected exposure, "
        "not guaranteed expenditure. Management reserve "
        "is separate from contingency. Reserve release "
        "must not be assumed."
    )

    # The following sections contain AI interpretation.

    report.append("## 5. Key Management Implications")

    report.append(
        "*AI-generated interpretation of project evidence.*"
    )

    for item in analysis["key_implications"]:

        report.append(
            f"- {item['finding']} "
            f"{refs(item['source_refs'])}"
        )

    report.append("## 6. Recommended Management Actions")

    report.append(
        "*AI-generated recommendations for management review; "
        "not approved instructions.*"
    )

    for number, item in enumerate(
        analysis["recommended_actions"],
        start=1
    ):

        report.append(
            f"{number}. **{item['action']}**\n"
            f"   - Rationale: {item['rationale']}\n"
            f"   - Evidence: {refs(item['source_refs'])}"
        )

    # Add a deterministic operational action tracker
    # with documented owners and target dates.

    report.append("### Documented Operational Action Tracker")

    report.append(
        build_action_tracker(data)
    )

    report.append(
        "Issue and quality actions may overlap. "
        "Their documented priorities and responsibilities "
        "are retained without inventing additional dates."
    )

    # Management decisions retain their original
    # proposed costs and approval status.

    report.append("## 7. Decisions Requiring Management Attention")

    decision_rows = []

    for decision in data["management_decisions"]:

        decision_rows.append([
            decision["decision"],
            euro(decision["proposed_cost_eur"]),
            decision["status"],
            decision["source_ref"]
        ])

    report.append(
        markdown_table(
            ["Decision", "Proposed cost", "Status", "Source"],
            decision_rows
        )
    )

    report.append(
        "Pending or proposed decisions are not "
        "approved expenditure."
    )

    # Release criteria have been checked against D33.

    report.append("## 8. Release Readiness")

    report.append(
        f"**Current status:** {release['current_status']}"
    )

    report.append("**Required release criteria:**")

    for criterion in release["release_criteria"]:
        report.append(f"- {criterion}")

    report.append("**Outstanding evidence:**")

    for item in release["pending_evidence"]:
        report.append(f"- {item}")

    report.append(
        "**Source:** " + refs(release["source_refs"])
    )

    # Separate AI-identified information gaps from
    # verified source records.

    report.append("## 9. Missing Information")

    report.append(
        "*Source-grounded evidence gaps and outstanding "
        "management requirements.*"
    )

    # Future actuals are not expected at the reporting cutoff.
    report.append(
        "- **Future-period actuals:** May and June EV and AC "
        "are not yet available at the April reporting cutoff. "
        "These are future observations, not missing historical "
        "records. [D07, D30]"
    )

    # Identify outstanding quality tests from validated records.
    for item in data["quality_metrics"]:

        if item["status"] == "Pending":

            report.append(
                f"- **Outstanding test evidence:** "
                f"{item['metric']} ({item['metric_id']}) — "
                f"{item['measured']}. "
                f"Responsible owner: {item['owner']}. "
                f"[{item['source_ref']}]"
            )

    # Identify the release authorization requirement.
    report.append(
        "- **Release authorization:** Sponsor sign-off "
        "is required, but completed authorization is "
        "not evidenced in the source. [D33]"
    )

    # Identify unestimated costs and pending decisions
    # directly from the validated decision records.
    for decision in data["management_decisions"]:

        if decision["proposed_cost_eur"] is None:

            report.append(
                f"- **Missing cost estimate:** "
                f"{decision['decision']}. "
                f"Status: {decision['status']}. "
                f"[{decision['source_ref']}]"
            )

        else:

            report.append(
                f"- **Outstanding management decision:** "
                f"{decision['decision']} "
                f"({euro(decision['proposed_cost_eur'])}). "
                f"Status: {decision['status']}. "
                f"[{decision['source_ref']}]"
            )

    report.append(
        "- **Quality-action target dates:** Individual "
        "deadlines are not specified in D21. "
        "Responsible owners are already documented. "
        "[D21]"
    )

    report.append(
        "**Note:** Open-issue owners and planned resolution "
        "targets are available in D09 and are included "
        "in the operational action tracker."
    )

    # ==============================================
    # PART B: SUPPORTING PROJECT EVIDENCE
    # ==============================================

    report.append("# Part B — Supporting Project Evidence")

    report.append("## 10. Milestone Status")

    report.append(
        markdown_table(
            ["Milestone", "Target", "Status", "Source"],
            [
                [
                    item["name"],
                    item["target_date"],
                    item["status"],
                    item["source_ref"]
                ]
                for item in data["milestones"]
            ]
        )
    )

    report.append("## 11. Open Issues")

    report.append(
        markdown_table(
            [
                "ID", "Issue", "Severity", "Owner",
                "Due date", "Response", "Source"
            ],
            [
                [
                    item["issue_id"],
                    item["description"],
                    item["severity"],
                    item["owner"],
                    item["due_date"],
                    item["response"],
                    item["source_ref"]
                ]
                for item in data["open_issues"]
            ]
        )
    )

    report.append("## 12. Risks and Opportunities")

    report.append(
        markdown_table(
            [
                "ID", "Risk", "Type", "Score",
                "Probability", "Impact", "Owner",
                "Response", "Source"
            ],
            [
                [
                    item["risk_id"],
                    item["description"],
                    item["type"],
                    item["risk_score"],
                    f"{item['probability_percent']:g}%",
                    euro(item["impact_eur"]),
                    item["owner"],
                    item["response"],
                    item["source_ref"]
                ]
                for item in data["risks"]
            ]
        )
    )

    report.append("## 13. Quality and Sustainability")

    report.append(
        markdown_table(
            [
                "ID", "Metric", "Target", "Measured",
                "Status", "Owner", "Source"
            ],
            [
                [
                    item["metric_id"],
                    item["metric"],
                    item["target"],
                    item["measured"],
                    item["status"],
                    item["owner"],
                    item["source_ref"]
                ]
                for item in data["quality_metrics"]
            ]
        )
    )

    report.append("## 14. Documented Quality Actions")

    report.append(
        markdown_table(
            ["Priority", "Action", "Owner", "Source"],
            [
                [
                    item["priority"],
                    item["action"],
                    item["owner"],
                    item["source_ref"]
                ]
                for item in data["quality_actions"]
            ]
        )
    )

    # ==============================================
    # VALIDATION AND LIMITATIONS
    # ==============================================

    report.append("## 15. Validation and Limitations")

    report.append(
        markdown_table(
            ["Validation check", "Result"],
            [
                [
                    key.replace("_", " ").title(),
                    value
                ]
                for key, value in validation.items()
                if isinstance(value, str)
            ]
        )
    )

    report.append(
        f"**Validated individual records:** "
        f"{validation['validated_records']}\n\n"
        f"**Referenced source sections:** "
        f"{', '.join(validation['source_references'])}"
    )

    report.append(
        "**Limitation:** The application validates "
        "structured records, selected schedule facts, "
        "risk exposure amounts and release criteria. "
        "Not every free-text interpretation is "
        "independently verified. The current implementation "
        "depends on the supplied Markdown document structure."
    )

    report.append(
        "**Next improvement:** Support additional "
        "project document structures and extend "
        "validation of executive narrative claims."
    )

    return "\n\n".join(report) + "\n"


# ==================================================
# 5. SAVE THE GENERATED ARTIFACT
# ==================================================

def save_report(report, output_path):
    """Save the complete executive briefing."""

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path.write_text(
        report,
        encoding="utf-8"
    )

    return output_path
