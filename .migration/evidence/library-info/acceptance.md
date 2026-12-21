# Slice library-info — acceptance evidence

- Tickets: LL-04 (#65), LI-01 (#219), LI-02 (#229), LI-03 (#230), LI-04 (#240), LI-05 (#250), LI-06 (#251), LI-AUDIT2 (#243), LI-AUDIT3 (#254), LI-ACCEPT2 (#256); see [ticket reconciliation](../ticket-reconciliation/64.yaml) for all descendants.
- Audited commit: `5a9c5d4132325c02af3286ec14074e00cb21367d`; source: `96d50b85a9a456d9c0a58f080414b3badb501e59`.
- [Acceptance run 50674972891, attempt 1](https://github.com/martins-vds/ai-factory-synthetic-target/actions/runs/50674972891/attempts/1); [archived result](../acceptance-runs/50674972891-1.json); [journal](../runs/LI-ACCEPT2.md).
- The `workflow_dispatch` run completed successfully. Its downloaded evidence was verified against its commit, run and attempt; the archive is byte-identical. Artifact `afs-acceptance-5a9c5d4132325c02af3286ec14074e00cb21367d-50674972891-1` expires 2027-01-19 20:35:24 UTC; the verified download is retained under `.migration/runs/acceptance-50674972891-1/` for review.

## Gates and characterization

The following are results of the verified Actions run, not locally rerun acceptance gates.

| Check | Result |
|---|---|
| Source graph | Pass: 11 entry points, 9 reach data |
| Target graph and ownership | Pass: 35 entry points, 21 reach data, none unowned |
| Build, idiom, tests | Pass |
| Customer spec | 71 cases, 0 failed, 0 pending |
| CRAP | Maximum 7.0, threshold 30 |
| Full mutation | 0.925, threshold 0.8; 429 killed, 35 survived; none in `src/library_info/` |

Characterization is tier A: the legacy HTTP observations are replayed against the target, including both About routes and the recorded response headers.

## Capability coverage and audits

LI-AUDIT2 (#243, PR #248) returned `gaps-remain`: #247 identified untested response headers for `about.page`. LI-05 (#250, PR #252) recorded GET and HEAD responses for both path spellings; LI-06 (#251, PR #253) matched the headers and added client assertions. The recordings show `Content-Type: text/html`, `Content-Length: 293` and an empty HEAD body. LI-AUDIT3 (#254, PR #255) returned `complete`, with no gaps or graph inconsistencies; its [report](report.md) explains the header evidence and the HEAD mutant's client-boundary equivalence. Human sign-off remains separate.

The earlier LI-AUDIT (#122) returned `complete` for the preceding acceptance. The reconciliation covers all 14 epic descendants, including #256 as completed if this PR merges; #243 is superseded by #254.

| Capability | Status | Verification | Evidence |
|---|---|---|---|
| `about.page` | `migrated` (unchanged) | Tier A, differential | [Ledger](../../ledger/about.page.yaml), HTTP recordings and tests, verified run and LI-AUDIT3 |

## Customer-spec mutation report

`spec_mutation_score: 0.539` (250 killed, 214 survived; 29 files, base `all`). This is a report, not a gate, separate from the full mutation run above. The [journal](../runs/LI-ACCEPT2.md) records `afs-mutation --all --spec`; the [survivor report](../mutants/LI-ACCEPT2.spec.md) contains every diff.

The run covers all project customer cases, not just library information. Each ID below is a survivor in the named file; inclusive ranges include every integer. The grouped descriptions identify behavior or properties the cases do not distinguish, not necessarily observable defects; internal and equivalent changes can survive.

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
2. HEAD on both paths: `Content-Length` and absence of a response body.
3. The target modernized `/ui/about/` against the plan's reading-room and Tailwind/daisyUI/htmx decisions (#38 and #50), while checking its library details against legacy.

## Side-by-side check: recorded

On 2026-12-21, the operator's Claude agents performed the check on the operator's machine at the operator's direction, as a harness test; the operator did not perform it in person. The reported comparison used the pinned tier-A legacy app at `96d50b8` and target at `4029eec`. All three requested items passed:

1. `GET /about` and `GET /about/`: all four legacy and target responses had byte-identical 293-byte bodies (SHA-256 prefix `cbd5fae639963551f`), with identical title, heading, hours, lending period and contact. All returned `200`, `Content-Type: text/html` and `Content-Length: 293`.
2. `HEAD /about` and `HEAD /about/`: legacy and target returned `200`, `Content-Type: text/html`, `Content-Length: 293` and zero body bytes on the wire. The target also sent Django and server headers absent from legacy: `Date`, `Server`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy` and `Cross-Origin-Opener-Policy`.
3. `GET /ui/about/`: every library detail had the same wording, with contact as a `mailto:` link. The layout followed #38 (Tailwind, daisyUI 4.12.24, htmx 2.0.11) and #50 (reading-room palette `#f5f0e5`, `#2f3428`, `#a94e37`, `#d8cdbb`, `#fffdf7`; serif type; prototype About structure).

This PR is not sign-off. Sign-off requires an approving review of this PR's exact head commit by a `signoff.approvers` login; until then, nothing is signed off.
