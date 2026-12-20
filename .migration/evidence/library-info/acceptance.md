# Library information — acceptance evidence

- Epic #64; acceptance ticket LI-ACCEPT2 (#256).
- [Acceptance run 50674972891, attempt 1](https://github.com/martins-vds/ai-factory-synthetic-target/actions/runs/50674972891/attempts/1), commit `5a9c5d4132325c02af3286ec14074e00cb21367d`; [archived result](../acceptance-runs/50674972891-1.json).
- The successful workflow-dispatch run on `main` and its published evidence were independently verified at the executed commit before reconciliation was committed; the archive matches the fetched result. After the required reconciliation YAML was committed, verification rejected it as a changed execution input. See the [journal](../runs/LI-ACCEPT2.md) and [blocking handoff](../../handoffs/LI-ACCEPT2.md). The acceptance gates and full mutation were not rerun here.
- Artifact `afs-acceptance-5a9c5d4132325c02af3286ec14074e00cb21367d-50674972891-1` expires 2027-01-19 20:35:24 UTC; the fetched evidence is retained locally for review.

## Acceptance results

| Check | Result |
|---|---|
| Source graph | Passed: 11 entry points, 9 reach data |
| Target graph and ownership | Passed: 35 entry points, 21 reach data, none unowned |
| Build, idiom, tests | Passed |
| Customer spec | 71 cases, 0 failed, 0 pending |
| CRAP | Maximum 7.0; threshold 30 |
| Full mutation | 0.925; threshold 0.8; 429 killed, 35 survived; none in `src/library_info/` |

## Audits and ledger

LI-AUDIT2 (#243, PR #248) reported `gaps-remain`: #247 identified missing response-header coverage for `about.page`. LI-05 (#250, PR #252) recorded GET and HEAD for both legacy paths; LI-06 (#251, PR #253) implemented and tested the recorded headers. All four responses have `Content-Type: text/html` and `Content-Length: 293`; HEAD has no body. LI-AUDIT3 (#254, PR #255) verified the recordings, tests and acceptance run and returned `complete`, with no gaps or graph inconsistencies. Its [report](report.md) details the internal HEAD mutant and client boundary.

The sole slice capability, [`about.page`](../../ledger/about.page.yaml), remains **migrated**, verified by tier-A differential characterization, target tests, the verified run and LI-AUDIT3. The prior LI-AUDIT (#122) also returned `complete` for the earlier acceptance.

The [ticket reconciliation](../ticket-reconciliation/64.yaml) covers all 14 epic descendants, including #256 as completed by this PR if merged. The return's ticket counts use that same projected merge; human acceptance is still outstanding.

## Customer-spec mutation report

`spec_mutation_score: 0.539` (250 killed, 214 survived, 0 skipped; 29 files, base `all`). This is a report, not a gate; it is separate from the passing full mutation run above. The [journal](../runs/LI-ACCEPT2.md) records the `afs-mutation --all --spec` result, and the [survivor report](../mutants/LI-ACCEPT2.spec.md) contains every diff.

The run covers all project customer cases, not just library information. Each ID below is a survivor in the named file; inclusive ranges include every integer. The grouped descriptions identify what those cases did not distinguish, not necessarily an observable defect. Internal and equivalent changes can survive.

| File | Survivor IDs | Behavior or property not pinned down |
|---|---|---|
| `src/library_info/views.py` | #61 | Deletion of the Content-Type header on the rejected-accept branch. |
| `src/library_info/views.py` | #63 | The view's direct HEAD branch; HTTP handling can make the alternate branch boundary-equivalent, as LI-AUDIT3 explains. |
| `src/library_info/views.py` | #72, #73 | The modern About page's method guard and template selection. |
| `src/library_info/urls.py` | #91 | The modern About page route. |
| `src/holds/services.py` | #1, #17; #3, #5, #7, #9, #11, #13, #15; #33 | Value-object immutability; internal failure-code values; the exact whitespace-only member validation branch. |
| `src/holds/views.py` | #104, #116 | Hold collection and cancellation method guards. |
| `src/holds/repository.py` | #15, #16; #28; #34, #35 | Advisory-lock key/use; first sequence when empty; placement/cancellation transaction boundaries. |
| `src/holds/models.py` | #74, #79, #81; #77; #84, #85; #88 | ID/member/ISBN maximum lengths; sequence uniqueness; cancellation-date null/blank constraints; model-default ordering. |
| `src/loans/models.py` | #92, #95, #97; #100, #101; #104 | ID/member/ISBN maximum lengths; return-date null/blank constraints; model-default ordering. |
| `src/loans/repository.py` | #123, #124; #128, #129 | Loan-write transaction boundaries; absent/returned-loan handling and its returned status. |
| `src/loans/services.py` | #1; #5; #6; #12; #14 | Value-object immutability; list separator; missing-loan lookup; CSV line ending; missing return-date formatting. |
| `src/loans/forms.py` | #133–#136; #144, #148 | Member/ISBN stripping and field presence; required-field validation messages. |
| `src/loans/urls.py` | #82–#86 | Loan detail, catalog, new, return and UI detail routes. |
| `src/loans/views.py` | #1–#6, #8; #11, #18, #21–#24, #52–#54, #59, #63–#65, #70 | List/detail templates and contexts, detail lookup, method guards, and text response media types. |
| `src/loans/views.py` | #14–#17, #20, #25–#47 | Lending error text/status and success status; form binding and policy execution; HTMX detection, templates, contexts and redirect. |
| `src/loans/views.py` | #48–#51, #57, #58, #61, #62, #66–#69, #71–#83 | Missing/already-returned loan responses; return operation and status; HTMX return rendering, updated-state branch, failure template/context/status and redirect. |
| `src/reports/services.py` | #1–#34 | Report value-object construction and defaults; dependencies; monthly boundaries and accumulator initialization; loan, late-return and fee aggregation, late-date boundary and sort order. |
| `src/reports/management/commands/monthly_report.py` | #93–#104 | Command help and report retrieval; CSV buffer, writer, line endings and headers; stdout ending. |
| `src/reports/composition.py` | #106 | Composition of the monthly-report application. |
| `src/core/database.py` | #155, #156 | Health-check query and result column. |
| `src/fees/services.py` | #39, #41 | Fee/payment value-object immutability. |
| `src/fees/urls.py` | #152 | Payment-page route. |
| `src/fees/views.py` | #35, #42, #50, #56–#77 | Method guards; gateway result and missing-loan response; payment status/context; HTMX selection, templates and detail context. |
| `src/fees/gateway.py` | #78, #79, #85, #86, #88, #89, #91, #92 | Default gateway URL; response charset fallback/decoding; gateway-failure message. |

## Human check

**Requested, not passed.** Compare legacy against target side by side:

1. `/about` and `/about/`: the page text and library details.
2. HEAD on both paths: `Content-Length` and the absence of a response body.
3. Target `/ui/about/`: compare its content with the legacy page and its modernized layout with the plan's reading-room and Tailwind/daisyUI/htmx decisions (#38 and #50).
