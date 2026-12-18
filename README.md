# Observation Index

Observation Index is intended to preserve comparable observations about demand, supply and actual outcomes over time. It will make this knowledge independently usable by software researchers and practitioners, with the distinctions needed to interpret and compare it.

## Development status

This repository is in preparation for development. The descriptions and examples below describe intended scope; they do not assert that a dataset, implementation, research result, qualification process, or release exists.

## Purpose

Preserve comparable observations about demand, supply and actual outcomes over time. This domain merits independent stewardship because its identities, evidence, revisions, and maintenance cadence differ from those of its neighbors. A completed index should let a reader identify the relevant subject, distinguish its variants and conditions, trace its evidence, and understand where the answer is unknown. Software Commons can reuse that reference across domains; engineers can use it to make decisions without conflating different meanings or contexts.

## Information coverage

The intended inventory includes: Period, population, geography, source, method, sample, uncertainty, overlap and limitations for prevalence, effort, wages, price paid, switching costs, performance, accessibility, reliability, quality, adoption and realized effects. Records should preserve stable identities and aliases, applicable classifications and relationships, source editions, version or time boundaries, historical changes, and conditions that affect interpretation. Where quantities or results are relevant, record their units, method, context and uncertainty rather than treating a bare value as universal. Expected evidence includes attributed statistics, surveys, controlled studies, versioned benchmarks, measured deployments and reviewed economic data with reuse rights.

## Examples

These are illustrative modeling examples, not qualified research findings:

- A benchmark result identifies its workload, environment, method, period, sample and uncertainty.
- A survey estimate and a controlled measurement are distinct evidence types; a missing survey wave is unknown, not zero.

## Scope and ownership boundaries

Each observation requires a resolvable subject or defined study population. Use topic-specific exports. The originating index retains its own qualified claim. Reference it once. Keep assumptions and forecasts outside the observed series. References to entities governed elsewhere should identify the owner and immutable release or revision; they do not transfer authority. Distinguish an external source citation from a cross-index data dependency.

## Dependencies

Required inputs apply to the named cross-index output at the proposed scope, not to all independent research. Conditional inputs become necessary for the specific assertion or question that activates them. An external source can be consulted without requiring a Commons release.

### Required upstream data

- [measurement-index](https://github.com/software-commons/measurement-index) — metric, denominator, method and comparability.

### Conditional upstream data

- [language-index](https://github.com/software-commons/language-index) — language usage.
- [task-index](https://github.com/software-commons/task-index) — task effort or incidence.
- [capability-index](https://github.com/software-commons/capability-index) — ability under test.
- [context-index](https://github.com/software-commons/context-index) — cohort and geographic scope.
- [workflow-index](https://github.com/software-commons/workflow-index) — observed process and outcomes.
- [software-index](https://github.com/software-commons/software-index) — product, price paid, adoption or benchmark.
- [workload-index](https://github.com/software-commons/workload-index) — load and workload sample.
- [platform-index](https://github.com/software-commons/platform-index) — execution setting.
- [failure-index](https://github.com/software-commons/failure-index) — failure occurrence.
- [runtime-index](https://github.com/software-commons/runtime-index) — engine mode.
- [integration-index](https://github.com/software-commons/integration-index) — tested connection.

### Independent external evidence

Attributed statistics, surveys, controlled studies, versioned benchmarks, measured deployments and reviewed economic data with reuse rights.

### Direct downstream consumers

- [software-atlas](https://github.com/software-commons/software-atlas) — observed effort, reach, cost and effects.

## Evidence and methodology

Future work should identify authoritative primary sources for each kind of claim, inspect exact editions and relevant passages, and record provenance, scope, conditions and reuse restrictions. Claims need stable identities and revisions, explicit evidence and independent verification; preserve conflicting evidence and distinguish unknown, untested and inapplicable from negative results. Explain discovery methods, coverage, exclusions and remaining gaps without implying completeness. Publish reproducible versioned outputs with immutable references and qualification evidence only when applicable gates have been satisfied.

The [index policy](https://github.com/software-commons/.github/blob/main/docs/INDEX_POLICY.md), [index repository standard](https://github.com/software-commons/.github/blob/main/docs/standards/INDEX_REPOSITORY_STANDARD.md), and [evidence standard](https://github.com/software-commons/.github/blob/main/docs/standards/EVIDENCE_STANDARD.md) govern future work. SCES adoption is required before substantive research. This charter does not claim those controls have already been implemented or passed.

## Relationship to Software Atlas

[Software Atlas](https://github.com/software-commons/software-atlas) is intended to use independently versioned knowledge to compare existing alternatives and evaluate opportunities for improvement. For example, a benchmark result identifies its workload, environment, method, period, sample and uncertainty. Atlas would combine the applicable evidence with a user's requirements and scenario, retaining uncertainty rather than treating this example as a finding.

## Related repositories

- [measurement-index](https://github.com/software-commons/measurement-index) — Make numerical and qualitative comparisons interpretable.
- [language-index](https://github.com/software-commons/language-index) — Describe languages, dialects and editions and the conditions under which features hold.
- [task-index](https://github.com/software-commons/task-index) — Identify the human outcome that must be achieved, independently of the current tool.
- [capability-index](https://github.com/software-commons/capability-index) — Define what a solution must be able to do in terms that demand and supply can share.
- [Software Commons governance](https://github.com/software-commons/.github) — shared mission, policies and standards.
