# Which number belongs to the survey question?

**Provisional research.** The [UK study](survey-counts-02.md) asks how
to read a table about obtaining software. Which businesses were counted
when the researchers asked how they adopted machine learning? The first
step is to choose both the right question and the right row. One row counts
interviews. The next expresses a weighted base. The survey-wide sample
answers a different question.

| Reading | Reported value | Exact claim | Research review |
| --- | ---: | --- | --- |
| All quantitative interviews achieved | 3,503 | [Survey sample](../sces/records/claim/uk-ai-2026-interviews--1.json) | [Checks](../sces/records/verification/uk-ai-2026-interviews-research--1.json) |
| B9/1, machine learning, unweighted base | 230 | [Interview count](../sces/records/claim/uk-ai-2026-b9-raw--1.json) | [Checks](../sces/records/verification/uk-ai-2026-b9-raw-research--1.json) |
| B9/1, machine learning, displayed weighted base | 200 | [Weighted total](../sces/records/claim/uk-ai-2026-b9-weighted--1.json) | [Checks](../sces/records/verification/uk-ai-2026-b9-weighted-research--1.json) |

The first number covers the [survey lead](../registry/candidates/ee6ecc2d1000475391fd8f158fd0a700.json).
The other two share [one question lead](../registry/candidates/aa5a335e5456433aa686188afd6a50b3.json).
They describe the base across possible routes such as building or purchasing.
None counts the businesses choosing one route. A difference between bases
here supplies no count of missing answers. No population estimate, ranking,
operational premise, qualified comparison or peer identity follows.

## Read the sources together

The Department for Business, Innovation, Science and Trade published the
[2026 study](https://www.gov.uk/government/publications/ai-adoption-survey-2026)
on 29 October 2026. The [report](../sces/records/source/uk-adoption-2026-report--1.json)
credits the DSIT commission to BMG Research on page 10. The survey uses
telephone interviews with businesses. See pages 16–17 for dates, technology
knowledge screening, sector boundaries, business size and weighting.
Appendix B describes a pilot already included in the final survey.
The recruitment target, calls, follow-up work and site visits must stay
separate from achieved quantitative interviews.

* **Find the sample.** Compare the achieved total in Table 7 with the
  unweighted size and sector margins and the completed count in Table 8.
  In the [data tables](../sces/records/source/uk-adoption-2026-tables--1.json)
  see the `Tables` sheet, Table 1, row 7. Row 8 has the same grand total
  but different size counts. A matching total alone cannot identify weights.
* **Find the filter.** Figure 6 on page 28 asks about adoption routes for
  technologies in use. Follow the machine learning row to Table 43, B9/1,
  rows 945–952, in the workbook. Read the technology filter before the
  total column. This question explicitly distinguishes development or
  adaptation from purchasing an existing solution. That makes it a closer
  fit to our software question than general tool sentiment, future plans or
  a list of model names.
* **Test the labels.** Cells C951 through F951 add to B951. The displayed
  values in C952 through F952 sum to 201. B952 and the corresponding
  summary cell B933 display 200. Rounding might explain this difference.
  Its cause is unresolved. Keep the reported total at its displayed
  precision and withhold any exact reconstruction of weights.
* **Change one condition.** Figure 7 separates the earlier wave from
  2026. Figure 18 on page 46 asks about importance and gives a different
  machine learning base. These are different questions or periods. We do
  not infer why the later question's base differs. A respondent may also
  use several technologies. Do not sum rows as disjoint groups.

## Discovery and access log

All times are UTC on 31 December 2026. Research execution
`01a2caa8-41f0-7d70-97f7-b72747eee5b1` retained
[inspection receipts](../sces/artifacts/survey-counts-02/research.jsonl).
One publisher study underlies both attachments. They do not provide
independent corroboration. Reopen both at the registered locations,
hash the complete files before parsing and compare the exact locators.
Check the original tool events. No source files or individual data are
included here.

### First frame · on hold

The [first brief](survey-counts-01.md) concerns a different study.
Its [analysis pool](../registry/candidates/a0262a4da34f4e1a9d0b4742b9304c75.json)
and [question](../registry/candidates/bdcb7775e9c2498bade5366beba34cd2.json)
remain open. No findings from this survey enter the table above.

* **05:53:52–05:54:02** · Opened the 2024 Stack Overflow Developer Survey,
  [methodology](https://survey.stackoverflow.co/2024/methodology) and
  [AI page](https://survey.stackoverflow.co/2024/ai). The text reader
  could not distinguish tab interactions reliably.
* **05:54:06–05:54:46** · Searched the survey, blog and Meta sites for
  corrected counts, chart errors, survey launch and results. Examined the
  [discussion](https://meta.stackoverflow.com/questions/430298/the-2024-developer-survey)
  including the staff comment of 31 July 2024 on answer 431108. Check
  the extent of chart corrections before use. Direct answer and revision
  links failed in the reader. The main thread rendered.
* **05:54:34–05:54:53** · Checked the footer, [ODbL](https://opendatacommons.org/licenses/odbl/1-0/),
  [policies](https://policies.stackoverflow.co/) and [service terms](https://policies.stackoverflow.co/services/stackoverflow-ai-terms-of-use/).
  Scope and permissions for this use remain unresolved. Closed discovery
  at **05:54:53**. No survey values, source content or claim records
  retained for this frame. Resolve permitted use before further inspection.

### Second frame · UK business survey

* **05:55:40–05:55:57** · Searched GOV.UK for DSIT business AI adoption
  reports, question bases, software and corrections in 2025 and 2026.
  Selected the second wave. The 2025 report falls outside this question.
  Matched the publication page, PDF, publisher, edition and methods. The
  agency named as commissioner differs from the publisher on page 116.
* **05:56:02–05:56:23** · Screenshot requests yielded no usable page image.
  Read the PDF text for Figures 6 and 7, methods, cover and rights. The
  unweighted label and machine learning count were adjacent in the text.
  No reconstruction of values from bar lengths or colors was used.
* **05:56:28–05:57:01** · Checked Appendix B, pilot inclusion, targets,
  weighting and the different question in Figure 18. Searched GOV.UK for
  corrections, errors and errata with the survey and report titles, B9,
  the achieved count and machine learning. Checked the publication page and
  [executive summary](https://www.gov.uk/government/publications/ai-adoption-survey-2026/ai-adoption-survey-report-2026-executive-summary).
  No controlling correction for these bases surfaced. This search cannot
  exclude later changes. The web reader could not open the ODS workbook
  or the licence directly.
* **05:57:38 and 05:58:05** · After an initial local DNS failure, two
  authorized in-memory HTTPS reads returned the same 768,550-byte ODS.
  The first read located Table 43. The second checked the total, size
  columns, unweighted and weighted labels, Table 42 and Table 1 via
  `content.xml` with repeated rows and columns accounted for.
* **05:58:42** · Verified the 889,889-byte PDF in memory over HTTPS.
  Checked page-specific text with pypdf against the earlier reading.
* **05:58:58** · Inspected the National Archives licence via HTTPS for
  attribution and exceptions. Closed discovery. Recheck within three months
  and at each trigger in the records. Separate review and decisions are
  required before any use beyond provisional study.

## Attribution

Contains public sector information licensed under the
[Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
© Crown copyright 2026. Source — Department for Business, Innovation,
Science and Trade, [AI adoption survey 2026](https://www.gov.uk/government/publications/ai-adoption-survey-2026).
This analysis identifies the scope of selected aggregate cells and checks
their labels. No endorsement implied. Upstream terms and third-party
exclusions remain in effect. See [NOTICE](../NOTICE).
