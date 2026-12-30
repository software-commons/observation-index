# Observation Index review proposal

The [charter](README.md) defines the scope. This first adoption has no predecessor selection.
See [NOTICE](NOTICE) for authorized original material and exclusions.
This proposal establishes no external facts or product qualification.

## Protection and review

The [main ruleset](https://github.com/software-commons/observation-index/rules/30917169) requires pull requests, resolved review threads
and an up-to-date branch. Both `Evidence / SCES validation` and `Domain fixtures`
must come from GitHub Actions (app 15368). The ruleset blocks force pushes and
branch deletion and lists no bypass actors.

The ruleset requires zero approvals and no code owner review. A matching check
name alone cannot authenticate the workflow. Before merging this adoption or
changes to the workflows, pins, manifest, source filters, selection or publication
paths, record an authorized review of the exact commit in an authenticated GitHub
context with limited permissions.

Verify both jobs on the pull request, on any merge queue entry and on the resulting
push to `main`. Defer substantive research until protected adoption is verified.
Withhold canonical publication while any mandatory control is unavailable.

## Scientific review

Attributed sample records, survey methods, benchmark logs and published correction notices are the starting points. Check exact editions and corrections.
Scope predicates to the dimensions in [the manifest](sces/adoption.json).
Documented claims require official documentation. Limit normative claims to governing
text and reported claims to the original study. Derive results from exact qualified
premises. Retain failed and disputed cases and seek independent counterevidence.

Hold the reported value fixed and vary sampling, denominator, unit, period, population and overlaps. Distinguish missing responses from observed zeros. Preserve corrections and uncertainty.

## Proposed operations

- [comparable-series](fixtures/comparable-series/knowledge.json) — Compare equal definitions and durations for disjoint half-open windows before or after [7,14). For seven-day windows the latest earlier start is zero. Match population and method. The conflict case disputes `method`.
- [attribute-count](fixtures/attribute-count/knowledge.json) — Bind a count to a named cohort and subject with a positive sample denominator. A reported zero is admissible. The conflict case disputes `sample`.
- [report-interval](fixtures/report-interval/knowledge.json) — Report an uncertainty interval only for the named sampling design and confidence level when its endpoints bracket the measured percentage. Keep the point estimate separately. The conflict case disputes `design`.
- [align-labor-basis](fixtures/align-labor-basis/knowledge.json) — Combine pay per labor hour and effort per completed task only when both series use the same labor hour definition, task revision and worker cohort. The conflict case disputes `laborUnit`.
- [document-switch-costs](fixtures/document-switch-costs/knowledge.json) — Report a joint purchase and switching cost only for a settled transaction and recorded migration expenses in the same currency and transition. A recorded zero expense is admissible. The conflict case disputes `transition`.
- [measure-completion](fixtures/measure-completion/knowledge.json) — Use sampled user attempts to report completion for the named interaction and input mode. A checklist pass supplies no measured completion rate. The conflict case disputes `method`.
- [compare-defect-totals](fixtures/compare-defect-totals/knowledge.json) — Compare raw counts of defective items only for complete inspections of equally sized lots under the same inspection protocol. Sampled lots require a separate analysis. The conflict case disputes `lotSize`.
- [document-follow-up](fixtures/document-follow-up/knowledge.json) — Require a measured follow-up for the adoption cohort with a matched comparison and a baseline before adoption. This screen alone cannot establish causality. The conflict case disputes `adoptionDay`.

The supported state models a premise inside a synthetic fixture only.
Source is SHA-256 of the compact, sorted JSON array containing the records array
and the sole operation definition, without a trailing newline. Recheck each premise
on correction, new edition, dispute, expiry or withdrawal.

## External scope

The [dependency register](https://github.com/software-commons/.github/blob/6f4a00c43d0fa31469294469ce9df0bf785f534f/docs/DEPENDENCY_ARCHITECTURE.md#register)
names the combined output `comparable series`. R inputs are required whenever
this output is asserted. C inputs are required when the listed condition applies.

- Algorithm (C) for benchmark identifies an abstract variant.
- Capability (C) for ability under test.
- Computer Architecture (C) for benchmark identifies a hardware mechanism.
- Context (C) for cohort and geographic scope.
- Data Model (C) for trial tests a logical invariant.
- Engineering Practice (C) for study compares review methods.
- Failure (C) for failure occurrence.
- Instructional Method (C) for study tests a teaching procedure.
- Integration (C) for tested connection.
- Interaction Pattern (C) for study reports a named interaction.
- Language (C) for language usage.
- Measurement (R) for metric, denominator, method and comparability.
- Platform (C) for execution setting.
- Runtime (C) for engine mode.
- Software (C) for product, price paid, adoption or benchmark.
- Software Design (C) for study names a structural variant.
- Software Interface (C) for run exercises a specific command.
- Task (C) for task effort or incidence.
- Workflow (C) for observed process and outcomes.
- Workload (C) for load and workload sample.

Check the owner, edition, record revision, digest, rights, evidence and applicability
before using a peer. Missing or withdrawn premises withhold the dependent conclusion.

## Records and replay

Allocate opaque lowercase UUIDs without hyphens once. Use registry/entities/SHARD/ID.json
with the first two characters as SHARD. Retain prior IDs and directed changes.
Record leads in registry/candidates/, cutoffs and dispositions in registry/coverage/current.json
and immutable snapshots in registry/coverage/snapshots/. Store domain schemas in schemas/domain/,
plans in research/, SCES revisions in sces/records/ and permitted bytes in sces/artifacts/.

Use SCES at the [protected baseline](https://github.com/software-commons/.github/tree/ab26f278422772f2d9e5d4dd016407d14372a710)
and the [SCIRS standard](https://github.com/software-commons/.github/tree/6f4a00c43d0fa31469294469ce9df0bf785f534f).
Use a clean Python 3.12 virtual environment with the packages pinned in
`$POLICY/tools/sces/requirements.txt`. Set `POLICY` and `STANDARD` to the absolute
paths of the respective clean checkouts above. Set `READER` to the absolute path
of a clean [Commons Engine 1.1.1 checkout](https://github.com/software-commons/commons-engine/tree/a86b40ced8a6c064b47033a14bcfcbd16f16a35f)
and `BASE_SHA` to the full trusted base commit of this index. From this index's
root, run these commands in a POSIX shell.

```sh
set -eu
test "$(git -C "$POLICY" rev-parse HEAD)" = "ab26f278422772f2d9e5d4dd016407d14372a710"
test "$(git -C "$STANDARD" rev-parse HEAD)" = "6f4a00c43d0fa31469294469ce9df0bf785f534f"
test "$(git -C "$READER" rev-parse HEAD)" = "a86b40ced8a6c064b47033a14bcfcbd16f16a35f"
export PYTHONPATH="$READER"
python -I -B "$POLICY/tools/sces/validate.py" --repo . --base "$BASE_SHA" --repository software-commons/observation-index
python -B -m unittest discover -s tests -v
for p in fixtures/*/; do
  python -B "$STANDARD/tools/qualification/knowledge.py" "$p" "${p}cases.json" --fixture
done
```

For a real selection freeze the source in an earlier commit, bind the exact report to
the protected knowledge workflow and replace the bootstrap restriction with active
selection verification. Require separate research, independent review and release
authority. Keep prior reports and reader pins available for historical replay.
