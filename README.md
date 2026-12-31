# Observation Index

Observation Index is intended to preserve comparable observations about demand, supply and actual outcomes over time. It will make this knowledge independently usable by software researchers and practitioners, with the distinctions needed to interpret and compare it.

## Development status

The [adopted review process](ADOPTION.md) includes executable, synthetic examples for comparable-series, attribute-count, report-interval, align-labor-basis, document-switch-costs, measure-completion, compare-defect-totals, document-follow-up. The charter below describes intended coverage. Scientific review, qualification and distribution remain open.

## Can missing answers reverse a comparison?

Four of five people who answered a question said yes in one group.
Seven of ten said yes in another. Both groups had ten eligible people.
Try the [interactive lesson](research/response_example/lesson.md) to see
which group could lead if everyone answered.

~~~sh
python -B -m research.response_example.model 10 5 4 10 10 7
~~~

This synthetic example uses Python 3.12. It compares possible outcomes
within the two invented groups. It supplies no estimates about a wider
population or evidence for a comparable series.

## Which businesses are being counted?

A survey can give a total sample, the number interviewed for one question
and a weighted base for that same item. These answer different questions.
Follow the [worked example](research/survey-counts-findings.md) from the
UK survey report to the worksheet, then check the
[independent reading](research/survey-counts-review.md). The displayed
weighted total differs from the sum of the displayed groups. The reason
remains unknown.

The [discovery snapshot](registry/coverage/snapshots/survey-counts.json)
keeps two studies separate. Three reported values are provisional.
No observation is admitted. No comparison across studies, estimate of
prevalence or decision about a product follows from these readings.
The synthetic lesson above uses none of the survey data.

## Purpose

Preserve comparable observations about demand, supply and actual outcomes over time. This domain merits independent stewardship because its identities, evidence, revisions, and maintenance cadence differ from those of its neighbors. A completed index should let a reader identify the relevant subject, distinguish its variants and conditions, trace its evidence, and understand where the answer is unknown.

## Information coverage

The intended inventory includes: Period, population, geography, source, method, sample, uncertainty, overlap and limitations for prevalence, effort, wages, price paid, switching costs, performance, accessibility, reliability, quality, adoption and realized effects. Records should preserve stable identities and aliases, applicable classifications and relationships, source editions, version or time boundaries, historical changes, and conditions that affect interpretation. Where quantities or results are relevant, record their units, method, context and uncertainty rather than treating a bare value as universal. Expected evidence includes attributed statistics, surveys, controlled studies, versioned benchmarks, measured deployments and reviewed economic data with reuse rights.

## Examples

These are illustrative modeling examples, not qualified research findings:

- A benchmark result identifies its workload, environment, method, period, sample and uncertainty.
- A survey estimate and a controlled measurement are distinct evidence types; a missing survey wave is unknown, not zero.

## Scope limits

Require a resolvable subject or defined population. Cite the original claim once and keep assumptions and forecasts outside observed series. Use topic-specific exports.

[Software Commons knowledge architecture](https://github.com/software-commons/.github/blob/main/docs/KNOWLEDGE_ARCHITECTURE.md)

## Evidence and methodology

Future work should identify authoritative primary sources for each kind of claim, inspect exact editions and relevant passages, and record provenance, scope, conditions and reuse restrictions. Claims need stable identities and revisions, explicit evidence and independent verification; preserve conflicting evidence and distinguish unknown, untested and inapplicable from negative results. Explain discovery methods, coverage, exclusions and remaining gaps without implying completeness. Publish reproducible versioned outputs with immutable references and qualification evidence only when applicable gates have been satisfied.

The [index policy](https://github.com/software-commons/.github/blob/main/docs/INDEX_POLICY.md), [index repository standard](https://github.com/software-commons/.github/blob/main/docs/standards/INDEX_REPOSITORY_STANDARD.md), and [evidence standard](https://github.com/software-commons/.github/blob/main/docs/standards/EVIDENCE_STANDARD.md) govern future work. SCES adoption is required before substantive research. Verify the protected checks against each candidate before relying on them.

## License and attribution

For authorized original contributions, [Apache-2.0](LICENSE) covers code and tests. [CC BY 4.0](LICENSE-DATA) covers data and documentation. Credit Software Commons Observation Index contributors and retain individual credits. See [NOTICE](NOTICE) for attribution, exclusions and upstream terms. Existing grants and specific notices remain in effect.
