# ProjectLens AI — Prompt Engineering and Evaluation

## 1. Evaluation Objective

Evaluate how different prompt-engineering strategies affect
the factual accuracy, completeness, actionability, consistency
and resource consumption of AI-generated project briefings.

The objective is not simply to generate fluent text, but to
produce evidence-grounded management intelligence supported
by deterministic calculations and validation controls.

## 2. Experimental Configuration

- Source: ProjectLens_MVP_Source.md
- Source type: Synthetic project management case
- Reporting cutoff: 30 April 2027
- Audience: Project sponsor and steering committee
- Model: gpt-4o-mini-2024-07-18
- Temperature: 0.2
- Context strategy: Direct context injection
- Source words: 1,494
- Estimated source tokens: 2,134
- Prompt versions: 4
- Experimental executions per version: 2
- Total experimental executions: 8
- Additional successful live application executions: 2

All experiments used the same curated project source and
default business task.

The completion-token allowance was increased during development.
Therefore, the comparison is exploratory rather than a fully
controlled experiment isolating prompt design as the only variable.

## 3. Prompt Engineering Evolution

| Version | Technique | Objective |
| --- | --- | --- |
| V1 | Zero-shot baseline | Establish initial briefing quality |
| V2 | Structured instructions and JSON output | Improve grounding and organization |
| V3 | Schema-driven task decomposition | Separate evidence extraction from management interpretation |
| V3.1 | Targeted prompt refinement | Address omissions in reserve status, future actuals and release evidence |
| Production | V3.1 with Python controls | Improve reliability through deterministic calculations and factual validation |

V3 and V3.1 perform logical task decomposition within one
LLM generation request. They do not use multiple sequential
LLM agents or separate extraction and analysis API calls.

## 4. Measured Experimental Performance

| Version | Run | Input tokens | Output tokens | Total tokens | Latency (s) |
| --- | --- | ---: | ---: | ---: | ---: |
| V1 | 1 | 2396 | 713 | 3109 | 9.55 |
| V1 | 2 | 2396 | 749 | 3145 | 12.14 |
| V2 | 1 | 3553 | 1114 | 4667 | 17.57 |
| V2 | 2 | 3553 | 949 | 4502 | 16.44 |
| V3 | 1 | 3833 | 2728 | 6561 | 40.71 |
| V3 | 2 | 3833 | 2759 | 6592 | 42.71 |
| V3.1 | 1 | 4221 | 2870 | 7091 | 42.77 |
| V3.1 | 2 | 4221 | 2861 | 7082 | 41.88 |

### Average Performance

| Version | Average total tokens | Average latency (s) |
| --- | ---: | ---: |
| V1 | 3127.0 | 10.85 |
| V2 | 4584.5 | 17.01 |
| V3 | 6576.5 | 41.71 |
| V3.1 | 7086.5 | 42.33 |

V3.1 consumed approximately 7.8% more tokens than V3,
with approximately 1.5% higher average response latency.

The additional resource consumption supported more detailed
evidence extraction and explicit governance instructions.
However, increased token consumption alone does not establish
higher output quality.

## 5. Qualitative Output Evaluation

### V1 — Zero-shot Baseline

Strengths:

- Produced a concise management-oriented briefing.
- Identified unfavorable cost and schedule performance.
- Captured important risks and open issues in the first run.

Limitations observed in the original response:

- Incomplete financial indicators.
- Limited risk and quality evidence.
- Missing systematic source references.
- Missing explicit evidence-gap assessment.
- Limited governance traceability.

### V2 — Structured Instructions

Strengths:

- Introduced structured JSON output.
- Added source-section references.
- Improved organization of management findings.
- Explicitly distinguished several management implications.

Recurring factual error:

Both V2 executions incorrectly classified all three open
issues as High severity.

Source D09 establishes:

- I01: High
- I02: High
- I03: Medium

This demonstrates that structured output and source references
do not independently guarantee factual correctness.

Additional limitations included incomplete quality evidence,
limited decision-status detail and insufficiently specific actions.

### V3 — Schema-driven Task Decomposition

Strengths:

- Extracted all 27 required individual source records
  correctly in both experimental executions.
- Preserved issue severity, ownership and resolution dates.
- Preserved risks, opportunities and quality measurements.
- Captured management decision amounts and statuses.
- Distinguished preliminary tests from release requirements.

Remaining limitations:

- Untouched management reserve status was not explicitly stated.
- Future-period actuals were omitted from the missing-information
  assessment.
- Sponsor approval was omitted from the pending-evidence list.
- Some management recommendations remained generic.

### V3.1 — Targeted Production Refinement

Improvements:

- Explicitly identified unavailable May and June actuals.
- Clarified that management reserve remained untouched.
- Included outstanding sponsor approval.
- Retained all 27 required structured source records
  in both experimental executions.

Recurring limitations:

- Incorrect classification of approximately EUR 14,295
  as current cost variance.
- Misleading claim that corrective-action owners
  required confirmation.
- Recommendations did not consistently preserve all
  documented responsibilities and resolution dates.

These limitations motivated deterministic production controls
rather than another round of prompt expansion.

## 6. Recurring Financial Interpretation Error

Both V3.1 experimental responses confused current Cost
Variance (CV) with forecast Variance at Completion (VAC).

Correct source-grounded calculations:

- BAC: EUR 222,000
- PV: EUR 144,000
- EV: EUR 132,000
- AC: EUR 140,500

CV = EV - AC = EUR -8,500

EAC = BAC / (EV / AC) = EUR 236,295.45

VAC = BAC - EAC = EUR -14,295.45

The current cost variance and forecast completion variance
represent different project management concepts.

Production mitigation:

Python calculates the indicators and generates the financial
interpretation deterministically. The original LLM financial
interpretation remains preserved in the raw response for audit
and comparison but is not used as the production financial
narrative.

## 7. Validation Architecture

The production pipeline applies seven validation categories:

1. JSON syntax validation
2. Pydantic schema validation
3. Source-reference validation
4. Record-level factual validation
5. Schedule validation
6. Risk exposure validation
7. Release criteria validation

The record validator checks 27 expected records:

| Record category | Count |
| --- | ---: |
| Milestones | 6 |
| Open issues | 3 |
| Risks and opportunities | 6 |
| Quality metrics | 6 |
| Quality actions | 3 |
| Management decisions | 3 |
| Total | 27 |

## 8. Validation Regression and Refinement

During repeatability testing, the original validator rejected
the second V3 response despite equivalent release criteria.

Examples:

- All Must requirements
- All Must requirements met

And:

- UAT >=95%
- UAT pass rate >=95%

A targeted normalization function was introduced for the
observed equivalent expressions.

The underlying governance thresholds were not relaxed.

| Experiment | Record validation | Initial production validation | After refinement |
| --- | --- | --- | --- |
| V3 Run 1 | 27/27 | Pass | Pass |
| V3 Run 2 | 27/27 | Fail | Pass |
| V3.1 Run 1 | 27/27 | Pass | Pass |
| V3.1 Run 2 | 27/27 | Pass | Pass |

Negative regression tests confirmed rejection of:

- Incorrect UAT threshold of 90%.
- Missing sponsor sign-off.
- Incorrect critical-defect tolerance.

Normalization is limited to known equivalent expressions.
It is not unrestricted semantic or fuzzy matching.

## 9. Production Architecture and Mitigation Controls

| Observed problem | Production mitigation |
| --- | --- |
| Incorrect issue severity | Record-level source validation |
| Missing or duplicate records | Expected-record and uniqueness checks |
| Invalid source reference | Source-section identifier validation |
| Incorrect CV/VAC interpretation | Deterministic Python financial reporting |
| Incorrect schedule forecast | Source-grounded schedule validation |
| Incorrect risk exposure | EMV recalculation and comparison |
| Incorrect release requirements | Release criteria validation |
| Equivalent wording rejected | Targeted criterion normalization |
| Missing-owner misinterpretation | Source-grounded evidence-gap reporting |
| Generic recommendations | Documented operational action tracker |
| Historical output overwritten | Versioned experiment and application archives |

The production solution deliberately combines LLM reasoning
with traditional software-engineering controls.

The LLM is responsible for interpretation and recommendations.
Python is responsible for deterministic calculations, selected
factual validation, report assembly and artifact preservation.

## 10. Live Application Verification

| Metric | Live Run 1 | Live Run 2 |
| --- | ---: | ---: |
| Total model tokens | 7102 | 7130 |
| LLM response time (s) | 43.25 | 47.99 |
| Pipeline execution time (s) | 43.49 | 48.24 |
| Validated individual records | 27 | 27 |
| Validation categories passed | 7/7 | 7/7 |
| New logical generation requests | 1 | 1 |

Both live executions generated the required executive briefing
and associated execution evidence.

Historical output verification confirmed that:

- Both live execution archives were preserved.
- Each archive contains six nonempty artifacts.
- The latest artifacts match the corresponding archive byte-for-byte.
- All eight comparative experimental briefings remain available.
- Ten distinct briefing executions are preserved.

## 11. Automated Testing

Test command:

    python -m pytest test_projectlens.py -v

Verified environment:

- Python: 3.11.18
- pytest: 9.2.0
- Platform: macOS

Observed result on 11 December 2026:

    24 passed in 0.37s

| Test category | Passed |
| --- | ---: |
| Source handling | 2 |
| Simulated LLM failure | 1 |
| Output format validation | 2 |
| Valid structured responses | 4 |
| Record-level factual validation | 4 |
| Schedule and risk exposure | 2 |
| Release criteria | 4 |
| Deterministic EVM | 1 |
| Production briefing verification | 1 |
| Archive preservation | 3 |
| Total | 24 |

The four required error-handling scenarios are covered:

- Missing source file.
- No usable source text.
- Failed LLM request.
- Incorrect output format.

The LLM failure is simulated. The test suite does not require
paid model-generation requests.

## 12. Evidence and Reproducibility

Original and repeated prompts, responses and metrics:

- [Experiment files](experiments/)
- [Original experiment archive](experiments/history/original_baseline/)
- [Experiment execution history](experiments/history/)

Readable experimental outputs:

- [Comparative executive briefings](briefing_comparison/)

Production outputs:

- [Latest executive briefing](executive_project_brief.md)
- [Exact selected source context](selected_context.md)
- [Production prompt](production_prompt.txt)
- [Raw model response](raw_model_response.json)
- [Validated project data](validated_project_data.json)
- [Execution summary](run_summary.json)
- [Historical application executions](runs/)

Comparative experimental briefings preserve the original
model claims, including errors and omissions. They are
formatted for readability but are not retrospectively corrected.

## 13. Limitations

- Only two experimental executions per prompt version were
  performed; the sample is not statistically conclusive.
- Prompt versions differ in structure, output format and
  level of detail.
- Completion-token settings changed during development.
- The source represents one synthetic project.
- Source parsing depends on the current Markdown structure.
- Validation checks selected facts rather than independently
  verifying every free-text narrative claim.
- Source-reference existence does not establish that every
  referenced section supports every generated interpretation.
- Targeted normalization may reject unfamiliar paraphrases.
- Human review remains necessary before management decisions.
- The observed response times depend on model and service conditions.

## 14. Recommended Next Improvements

1. Support additional project document structures.
2. Expand narrative-level factual verification.
3. Evaluate more project sources and repeated executions.
4. Introduce retrieval when document volume or query-specific
   context selection justifies additional complexity.
5. Introduce configurable report formats for different
   management audiences.

## 15. Conclusion

V3.1 was selected as the production prompt because it
provided detailed and repeatable structured evidence extraction
in the tested case while addressing important V3 omissions.

However, prompt refinement did not eliminate all model errors.

The principal reliability improvement came from integrating
the LLM with deterministic Python calculations, source-level
validation, regression testing and controlled report assembly.

ProjectLens AI demonstrates a practical hybrid architecture
for evidence-grounded project management intelligence, rather
than relying exclusively on prompt engineering.

