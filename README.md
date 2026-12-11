# ProjectLens AI

### Evidence-Grounded Project Intelligence

Ironhack — AI Consulting & Integration  
Week 2 — Mini AI Creator Project

## Project Team

**Developed by:**

- Soma Deb Das
- Patricia Luengo

**Programme:** Ironhack — AI Consulting & Integration

**Project:** Week 2 — Mini AI Creator Project

**Date:** 11 December 2026

This application was developed as a collaborative pair project,
combining AI consulting, prompt engineering, Python integration,
project management intelligence and software quality assurance.

---

## 1. Project Purpose

ProjectLens AI is a one-source, NotebookLM-style Python
application that transforms project documentation into an
evidence-grounded executive management briefing.

The application combines LLM-generated management analysis
with deterministic financial calculations, structured factual
validation and reproducible output generation.

The intended audience is the project sponsor and steering
committee.

## 2. Required Project Decisions

| Decision | Selected approach |
| --- | --- |
| Source | Synthetic Northvale Freight Carbon Intelligence Platform project status document |
| Content task | Generate an executive project performance briefing highlighting project health, critical risks, open issues, quality and sustainability readiness, management decisions and recommended actions |
| Audience | Project sponsor and steering committee |
| Content artifact | Management-focused short article in executive briefing format, with a supporting evidence appendix |
| Output format | Markdown |
| LLM provider and model | OpenAI, GPT-4o mini |
| Context method | Direct context injection |
| Context-method rationale | See Section 4 |
| Known limitation | Source-specific Markdown parsing and incomplete independent validation of free-text interpretations |

## 3. Selected Source

[ProjectLens_MVP_Source.md](data/ProjectLens_MVP_Source.md)

The source is a fictional project management case involving
the development of a freight carbon intelligence platform.

- Reporting cutoff: 30 April 2027
- Source length: 1,494 words
- Estimated source tokens: 2,134
- Ten project evidence sections
- Data type: Synthetic training data

The source contains financial forecasts, issue logs,
milestones, quality measurements, risks, management
decisions, schedule data and release requirements.

Section identifiers such as D07 and D09 preserve
traceability to the fictional supporting documents.

No private personal data or confidential company
documentation is required.

## 4. Context Selection Decision

**Selected method: Direct context injection.**

The selected source contains approximately 2,134 tokens,
making the complete cleaned document small enough to include
directly in the LLM prompt.

Because the executive briefing requires information across
financial, schedule, risk, quality and governance sections,
retaining the complete source reduces the risk of excluding
relevant cross-section evidence.

Direct injection avoids the additional implementation time,
embedding costs and retrieval complexity of a RAG pipeline,
making it appropriate for this one-day MVP.

## 5. Application Workflow

    Synthetic project source
            |
            v
    Source loading, inspection and cleaning
            |
            v
    Direct context selection
            |
            v
    Deterministic EVM calculations
            |
            v
    V3.1 production prompt
            |
            v
    OpenAI structured response
            |
            v
    Schema and factual validation
            |
            v
    Executive briefing generation
            |
            v
    Output files and historical archive

The application accepts a content task through an
interactive command-line interface.

The default task produces the executive project briefing.
Custom tasks should remain within this report's business
scope and structured output format.

The exact selected source context is displayed and saved.

## 6. Repository Structure

    projectlens-ai/
    ├── README.md
    ├── app.py
    ├── config.py
    ├── source_loader.py
    ├── project_metrics.py
    ├── prompt_builder.py
    ├── llm_client.py
    ├── output_validator.py
    ├── output_writer.py
    ├── prompt_experiments.py
    ├── experiment_runner.py
    ├── briefing_comparison.py
    ├── run_archive.py
    ├── test_projectlens.py
    ├── requirements.txt
    ├── .env.example
    ├── .gitignore
    ├── data/
    │   └── ProjectLens_MVP_Source.md
    └── output/
        ├── executive_project_brief.md
        ├── selected_context.md
        ├── production_prompt.txt
        ├── raw_model_response.json
        ├── validated_project_data.json
        ├── run_summary.json
        ├── prompt_evaluation.md
        ├── experiments/
        ├── briefing_comparison/
        └── runs/

## 7. Setup Instructions

Tested using Python 3.11.18 on macOS.

Clone the repository:

    git clone https://github.com/sddas84/projectlens-ai.git
    cd projectlens-ai

Create and activate a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install the required dependencies:

    python -m pip install -r requirements.txt

Required packages:

- openai
- python-dotenv
- pydantic
- tiktoken
- pytest

## 8. Environment Variables

For live generation, create a local environment file:

    cp .env.example .env

Configure the following variables locally:

    OPENAI_API_KEY=your_openai_key
    OPENAI_MODEL=gpt-4o-mini

OPENAI_API_KEY is required for live generation.
OPENAI_MODEL defaults to gpt-4o-mini.

Never commit the .env file or real API credentials.

Replay mode does not require an OpenAI API key or a new
LLM generation request.

## 9. Run the Application

    python app.py

Execution modes:

1. Live generation using OpenAI.
2. Replay the saved and verified V3.1 experiment.

For live generation, select 1 and press Enter to accept
the default briefing task.

For a reproducible demonstration without a new model call,
select 2.

Replay mode uses the original saved response and executes
the validation, reporting and archiving pipeline again.
It is explicitly labelled as replay, not live generation.

The application displays source details, selected context,
project metrics, validation results and the final briefing.

## 10. Generated Output and Evidence

| Artifact | Description |
| --- | --- |
| [Executive briefing](output/executive_project_brief.md) | Latest generated management report |
| [Selected context](output/selected_context.md) | Exact selected source evidence |
| [Production prompt](output/production_prompt.txt) | System and user prompt |
| [Raw model response](output/raw_model_response.json) | Unmodified LLM response |
| [Validated project data](output/validated_project_data.json) | Structured validated records |
| [Execution summary](output/run_summary.json) | Execution metadata and validation results |
| [Historical runs](output/runs/) | Timestamped execution archives |
| [Comparative briefings](output/briefing_comparison/) | Original and repeated experimental outputs |
| [Prompt evaluation](output/prompt_evaluation.md) | Experimental findings and limitations |

Each successful application execution updates the latest
output files and preserves a separate historical archive.

Original and repeated experiment responses are also
retained independently.

## 11. Prompt Engineering and Evaluation

Four prompt versions were evaluated:

| Version | Technique |
| --- | --- |
| V1 | Zero-shot baseline |
| V2 | Structured instructions and JSON output |
| V3 | Schema-driven task decomposition |
| V3.1 | Targeted production refinement |

Two experimental executions were conducted per version.

The production application uses V3.1 with deterministic
Python calculations and selected factual validation.

Recurring experimental errors included incorrect issue
severity and confusion between current Cost Variance (CV)
and forecast Variance at Completion (VAC).

Python controls mitigate these errors in the production
briefing rather than relying exclusively on prompt refinement.

The experimental outputs preserve the original model
claims for transparent comparison.

## 12. Error Handling

The application handles the four required failure cases:

| Failure case | Handling |
| --- | --- |
| Missing source file | File existence check and clear error |
| No usable source text | Empty-content validation |
| Failed LLM request | API exception handling and error reporting |
| Incorrect output format | JSON parsing and Pydantic schema validation |

Additional controls validate expected source records,
source references, duplicate records, schedule facts,
risk exposure and release requirements.

## 13. Testing

Run the automated test suite:

    python -m pytest test_projectlens.py -v

Verified result on 11 December 2026:

    24 passed in 0.37s

The suite uses saved experimental responses, synthetic
test artifacts and a simulated API failure.

No new LLM generation requests are needed for testing.

The evidence-based tests depend on retaining the saved
experimental responses and historical live executions.

Two live application executions also completed successfully,
each validating 27 structured records across seven
validation categories.

## 14. Limitations and Next Improvement

The application is designed for one synthetic project
source and depends on its existing Markdown structure.

It validates selected structured facts and business rules,
but does not independently verify every free-text
management interpretation.

The generated briefing requires human review before
business decisions are taken.

The next improvement would be supporting additional
project document structures and expanding narrative-level
factual validation.

## 15. Demonstration

The short demonstration covers:

- Source, content task, audience and output artifact.
- Application execution.
- Exact selected source context.
- Production prompt.
- Generated executive briefing.
- Direct context injection rationale.
- One limitation and one next improvement.

## 16. Project Conclusion

ProjectLens AI demonstrates how a source-grounded LLM
application can combine prompt engineering with traditional
software-engineering controls to produce reproducible,
auditable and actionable management intelligence.


## 17. Clean-Environment Verification

On 11 December 2026, the application was independently
tested in a fresh Python 3.11.18 virtual environment.

Dependencies were installed using requirements.txt.

| Verification | Result |
| --- | --- |
| Dependency installation | Passed |
| pip check | No broken requirements |
| Automated tests | 24/24 passed |
| Test execution time | 1.35 seconds |
| Application replay | Passed |
| Validated records | 27 |
| Replay execution time | 0.55 seconds |
| New LLM generation requests | 0 |

Verified direct dependency versions:

- openai 3.66.0
- python-dotenv 1.2.4
- pydantic 2.14.4
- tiktoken 0.14.0
- pytest 9.2.0

The clean-environment check used replay mode without
an API key. Live LLM integration was verified separately
through two successful live application executions.

The original project and historical outputs remained unchanged.
