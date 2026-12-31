# Independent review of the survey bases

The [three proposed readings](survey-counts-findings.md) match the UK
government study within their stated limits. **All remain provisional.**
The report and workbook share one study and supply no independent
corroboration. This review covers two leads under the [second brief](survey-counts-02.md).
It makes no decision on admission, operations, comparability or publication.

| Review record | What the study reports | Where to check |
| --- | --- | --- |
| [Achieved sample](../sces/records/verification/uk-ai-2026-interviews-review--1.json) | 3,503 quantitative interviews | Report pp. 16–17 and 85–91. Workbook Table 1, B7. |
| [B9/1 interview base](../sces/records/verification/uk-ai-2026-b9-raw-review--1.json) | 230 unweighted interviews | Figure 6, p. 28. Table 43, B951. |
| [B9/1 weighted base](../sces/records/verification/uk-ai-2026-b9-weighted-review--1.json) | 200 at displayed precision | Table 43, B952. Cross-check Table 42, B933. The report supplies the design and filter. |

## What would change the answer?

**Change the sample.** Pages 16–17 describe a telephone survey from
7 January to 21 April 2026, using a commercial business frame and a
technology knowledge screen. The target covered UK private businesses
with at least five employees in the listed sectors, excluding O–Q and T–U.
A target of 3,500 and a prior wave of that size can both mislead. Appendix B
includes the 36 pilot interviews despite minor questionnaire changes.
Adding them again would double count. Cognitive testing, attempted calls,
50 follow-ups and seven site visits are outside the achieved survey total.
Selection and nonresponse limit interpretation.

**Change the filter.** Read the heading, eligibility line and total
column at A945 through B949 before reading the two bases. B9/1 concerns
current machine learning use and routes such as developing or buying
software. The survey counts piloting as current use (B3/1, A132).
A business can use multiple technologies (pp. 45–46). Adding technology
rows cannot recover the number of distinct businesses.

* Figure 7, p. 29 puts the earlier wave's 169 alongside the 2026 base.
  Figure 18, p. 46 gives 228 for E7, an importance question. The reason
  for that difference is unknown.
* Duration of use (B6/1, B635–B636) repeats both B9/1 values. Intention
  (B7/1, B801–B802) gives 403 and 352. None of those cells identifies
  the adoption route question.
* Table 43 separates routes from uncertainty and refusal. Rows 961–964
  include a nonzero displayed unknown response and a displayed zero for
  refusal. A zero at published precision cannot establish complete response
  or recover the raw count. The difference between 230 and 200 says
  nothing about missing answers.

**Change the unit.** The [arithmetic checks](../sces/artifacts/survey-counts-02/review-arithmetic.md)
show why adding groups cannot replace B952. Both splits sum to 201.
Rounding is plausible but unconfirmed. Survey-wide weighting by size and
sector also leaves different displayed quantities in Table 9 and the
workbook's weighting details. B2574 gives an effective sample size,
another distinct measure. No exact weight reconstruction is warranted.

Two other discrepancies remain open. The awareness screen-out percentage in
Table 8 does not reconcile against all calls. For the other-technology row
in Figure 6, the unknown response appears below 0.5% in the report and at
2% in the workbook (F944 and B1066). Neither changes the completed count
or either machine learning base. Reopen the affected material before using
any of these adjacent values.

## Review log

Times are UTC on 31 December 2026. Codex execution
`01a2cab2-1752-7f33-8457-9478bc61792c` started its recorded review at
06:03:33. The [receipts](../sces/artifacts/survey-counts-02/review.jsonl)
identify the two attachment reads by tool call and source. Inputs were the
second brief, exact claims, bindings and sources, and governing materials.
The policy files matched the pinned Git objects. The review began against
`ee73a6fa0805a24de73cce363fd5552f1948cee1`. The subsequent change to
`e56c7c45e29ac4895efb3559bd32ae8be7360477` left the evidence controls and
registry unchanged.

* **06:05:12** · Checked the [publication](https://www.gov.uk/government/publications/ai-adoption-survey-2026)
  and exact attachment URLs. The publisher appears on the cover. Page 10
  separately credits the Department for Science, Innovation and Technology
  as commissioner and BMG Research as investigator.
* **06:05:20** · The web reader failed to open the National Archives
  licence. Direct HTTPS resolved it. Checked attribution and exclusions
  against the publication and report p. 116.
* **06:05:24 and 06:05:35** · Read the [report](../sces/records/source/uk-adoption-2026-report--1.json)
  and [tables](../sces/records/source/uk-adoption-2026-tables--1.json) directly
  over HTTPS. Both complete SHA-256 values matched before parsing.
  Used pypdf 6.21.4 for page labels and text and Python 3.12.14 for ODS
  ZIP and XML inspection. Counted repeated rows, repeated columns and
  covered cells. Executed no formulas. The screenshot reader returned
  no usable image. Used adjacent text labels and explicit cells.
* **06:06:08, 06:06:14 and 06:06:33** · Reopened the PDF for credit,
  edition and adjacent questions, then the ODS for alternative filters,
  sums and weighting details. The same hashes recurred. No participant
  data or source files were retained.
* **06:06:49** · Closed the review search. Searched GOV.UK by survey
  and report titles with B9, machine learning, correction, erratum,
  revised, withdrawal and amendment terms. Direct HTTPS to the
  [publication history](https://www.gov.uk/api/content/government/publications/ai-adoption-survey-2026)
  succeeded after a reader failure. It listed first publication on
  29 October 2026, the same public update date, and no withdrawal notice.
  A separate internal update on 18 November has no explanation there.
  No controlling correction surfaced in this search. Later or unlisted
  changes remain possible.
* **06:07:04** · Froze the independent readings and input digests before
  opening the first execution's verification and findings. Both runs used
  GPT-6. Their execution IDs, inspection events and traces differ. The
  earlier run ended at 06:00:20. Agreement adds no evidentiary authority.

Check underlying tool history before reliance. Reopen by 30 March 2027 UTC
and sooner for a correction, withdrawal, new conflicting evidence, changed
edition, bytes, access, permission or scope. No selection or disposition
follows from this review.

Contains public sector information licensed under the
[Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
© Crown copyright 2026. Department for Business, Innovation, Science and
Trade, [AI adoption survey 2026](https://www.gov.uk/government/publications/ai-adoption-survey-2026).
Original review of aggregate tables. No endorsement implied. Third-party
rights, logos and personal information excluded. See [NOTICE](../NOTICE).
