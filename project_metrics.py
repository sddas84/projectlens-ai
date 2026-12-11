"""
ProjectLens AI - Project Performance Engine

Extracts financial data from the project source and
calculates Earned Value Management (EVM) indicators.

Python performs the calculations.
The LLM will interpret the calculated results.
"""

import re
import json

from config import Config
from source_loader import load_source, clean_source


def extract_financial_data(context):
    """Extract financial inputs from the D07 section."""

    # Identify the Cost Forecast section.
    if "## [D07]" not in context:
        raise ValueError("Cost Forecast section D07 is missing.")

    # Isolate D07 from the remaining project document.
    cost_section = context.split("## [D07]", 1)[1]
    cost_section = cost_section.split("\n## ", 1)[0]

    # Find the Budget at Completion in the source text.
    bac_match = re.search(
        r"BAC\s*€([\d,]+)",
        cost_section
    )

    if not bac_match:
        raise ValueError("Budget at Completion not found.")

    # Remove currency formatting and convert to a number.
    bac = float(
        bac_match.group(1).replace(",", "")
    )

    # Store valid monthly financial observations.
    observations = []

    for line in cost_section.splitlines():

        # Only process Markdown table rows.
        if not line.startswith("|"):
            continue

        cells = [
            cell.strip()
            for cell in line.strip("|").split("|")
        ]

        if len(cells) < 4:
            continue

        # Skip headings, separators and unavailable values.
        if not all(
            cell.startswith("€")
            for cell in cells[1:4]
        ):
            continue

        # Convert formatted currency values to numbers.
        try:
            pv = float(
                cells[1].replace("€", "").replace(",", "")
            )

            ev = float(
                cells[2].replace("€", "").replace(",", "")
            )

            ac = float(
                cells[3].replace("€", "").replace(",", "")
            )

        except ValueError:
            continue

        # Save one financial observation.
        observations.append({
            "period": cells[0],
            "BAC": bac,
            "PV": pv,
            "EV": ev,
            "AC": ac,
            "source": "D07"
        })

    if not observations:
        raise ValueError(
            "No usable financial observations found."
        )

    # The source table is in chronological order.
    # Select the latest available financial observation.
    return observations[-1]


def calculate_evm(financial_data):
    """Calculate project performance indicators."""

    bac = financial_data["BAC"]
    pv = financial_data["PV"]
    ev = financial_data["EV"]
    ac = financial_data["AC"]

    # Prevent invalid inputs and division by zero.
    if bac <= 0 or pv <= 0 or ac <= 0 or ev <= 0:
        raise ValueError(
            "EVM calculations require positive inputs."
        )

    # Performance indices
    cpi = ev / ac
    spi = ev / pv

    # Current performance variances
    cv = ev - ac
    sv = ev - pv

    # Forecast final cost assuming current cost
    # efficiency continues.
    eac = bac / cpi

    # Forecast variance and remaining cost
    vac = bac - eac
    etc = eac - ac

    # Round only the final results, not intermediate values.
    return {
        "period": financial_data["period"],
        "currency": "EUR",
        "BAC": bac,
        "PV": pv,
        "EV": ev,
        "AC": ac,
        "CPI": round(cpi, 3),
        "SPI": round(spi, 3),
        "CV": round(cv, 2),
        "SV": round(sv, 2),
        "EAC": round(eac, 2),
        "VAC": round(vac, 2),
        "ETC": round(etc, 2),
        "cost_status": (
            "Over budget"
            if cv < 0
            else "Under budget"
            if cv > 0
            else "On budget"
        ),
        "schedule_status": (
            "Behind schedule"
            if sv < 0
            else "Ahead of schedule"
            if sv > 0
            else "On schedule"
        ),
        "forecast_assumption": (
            "Current cost efficiency continues."
        ),
        "source": financial_data["source"]
    }


# Test this module independently.
if __name__ == "__main__":

    try:
        # Load the original source document.
        context = clean_source(
            load_source(Config.SOURCE_PATH)
        )

        # Extract the financial inputs.
        financial_data = extract_financial_data(context)

        print("=== EXTRACTED FINANCIAL DATA ===")

        print(
            json.dumps(
                financial_data,
                indent=4
            )
        )

        # Calculate project performance indicators.
        metrics = calculate_evm(financial_data)

        print("\n=== CALCULATED EVM METRICS ===")

        print(
            json.dumps(
                metrics,
                indent=4
            )
        )

        print("\nEVM calculation completed successfully.")

    except (OSError, ValueError, KeyError) as error:

        print(f"Project metrics error: {error}")

        raise SystemExit(1)
