# Slice library-info — acceptance evidence

- Audit LI-AUDIT3 (#254), epic #64; LL-04 (#65), LI-01 (#219), LI-02 (#229), LI-03 (#230), LI-04 (#240), LI-05 (#250), LI-06 (#251).
- Audited target `5a9c5d4132325c02af3286ec14074e00cb21367d`; pinned source `96d50b85a9a456d9c0a58f080414b3badb501e59`.
- Verdict: **complete** for this audit. The #247 header coverage gap is closed; closing the issue and operator sign-off are separate actions.
- [Acceptance run 50674972891, attempt 1](https://github.com/martins-vds/ai-factory-synthetic-target/actions/runs/50674972891/attempts/1); unchanged [result archive](../acceptance-runs/50674972891-1.json); [audit journal](../runs/LI-AUDIT3.md).
- Artifact `afs-acceptance-5a9c5d4132325c02af3286ec14074e00cb21367d-50674972891-1` expires 2027-01-19 20:35:24 UTC; the git-fetched copy remains in `.migration/runs/acceptance-50674972891-1/` for review.

## Run provenance and gates

GitHub identifies the successful completed run as `workflow_dispatch` on `main`, commit above, workflow `.github/workflows/afs-acceptance.yml`, attempt 1. This audit fetched the published git ref and ran `afs-acceptance verify` with that exact commit, run and attempt: verified. The archive is byte-identical to the fetched result; acceptance journal rows were appended unchanged to this audit's journal. The checkout matched the run commit. No acceptance gate or mutation run was restarted by this audit.

| Acceptance gate | Verified Actions result |
|---|---|
| Runtime, harness integrity, services, graph freshness | Passed |
| Source graph | Passed: 11 entry points, 9 reach data |
| Target graph and ownership | Passed: 35 entry points, 21 reach data, 0 unowned |
| Build, idiom, tests | Passed |
| Customer spec | 71 cases, 0 failed, 0 pending |
| CRAP | Maximum 7.0; threshold 30 |
| Full mutation | 0.925; threshold 0.8; 429 killed, 35 survived, 29 files, base `all`; no survivors in `src/library_info/` |

These are the verified run's results, not local reruns. The run's target graph was built for the audited commit; its source graph freshness and source gate also passed. Preflight excludes its source and target graph-gate checks to respect the instruction not to rerun gates.

## #247: recordings, headers and mutant

The diff from LI-AUDIT2's `e9e14c3c62cf0ad4131f06b9f8522986fba2ef1a` adds four separately named exchanges to `about-edges.json`, without changing any existing exchange. LI-05's `about-headers-record` journal row records the tier-A source capture; `exercise_about_headers` requests GET and HEAD for each path, and the append routine rejects existing names. All four observations are 200, `Content-Type: text/html`, `Content-Length: 293`; GET has the 293-byte page and HEAD has an empty body. `Connection: close` was recorded but is hop-by-hop and not asserted. The four spec cases independently assert the same type and length, status and exact body from those recordings. They leave the previous recordings intact, although the spec now replays the new equivalent exchanges instead of the original GET, trailing-slash GET and HEAD entries.

`src/library_info/views.py` renders the legacy template for GET and, for HEAD, sets the length of that encoded representation while returning an empty response. `config.urls` and `src.library_info.urls` route both spellings to that view. The client tests in `tests/library_info/test_about_page.py` compare status, type, body and both headers against each of the four recordings; all passed in the verified full test and spec runs. This fixes the previously observed HEAD length 0 at the characterized boundary.

The direct-view `test_about_head_view_returns_no_body_before_http_protocol_handling` fails if the HEAD comparison is changed to `XXHEADXX`: the GET branch returns nonempty content before protocol handling. LI-06's first changed mutation run had one survivor; after the direct-view test, `mutation-confirm` recorded 27 killed, 0 survived, and the full acceptance run also has no library-info survivors. The direct test is sound for the *internal* invariant that the view itself returns no body, but it does not demonstrate a remaining client-visible difference. With the fix, the mutant's GET branch returns the same 293-byte representation; `CommonMiddleware` sets its length to 293 before Django's test client removes HEAD content. Thus, for the characterized requests and headers, mutant and fixed code give the same status, type, length and empty body at the client boundary. This is a reasoned boundary equivalence, not a claim that the direct-view test is an HTTP-level kill. Framework handling was independently inspected in this audit (`inspect-http-boundary` journal row). The new client header assertions, rather than that internal invariant, close #247.

## Capability coverage and flow

The source domain graph's `View About Page` flow routes GET `/about` to `AboutPage.page`, which reads the classpath `static/about.html`; inspection of the pinned Java resource and page confirms it. The sole ledger entry, `about.page`, names existing URL composition, views, and legacy, WADL and modern templates. The source and target static flows have no database or external integration; empty slice `data_paths` are appropriate.

The slice owns all seven entry points in `.migration/slices/library-info.yaml`: GET, HEAD and OPTIONS for `/about` and `/about/`, and GET `/ui/about/`. Both legacy paths resolve to the same view. The verified target graph lists all seven as not reaching data and reports zero unowned entries. The slash OPTIONS path is not a separate replay case; its route reaches the same OPTIONS handler as the replayed non-slash path. No graph/code inconsistency was found.

| Boundary | Source / expected behavior | Target and evidence |
|---|---|---|
| GET, query and trailing slash; HTML Accept | Tier-A HTTP and edge recordings: 200, HTML, exact static page; query ignored | Replay cases and HTTP tests pass in the verified run; template matches the pinned source page. |
| Plain-text-only Accept; POST, PUT, PATCH, DELETE | Recorded 406 or 405, no content type or body | Corresponding replay cases passed. |
| HEAD, both spellings | Recorded 200, HTML, length 293, empty body | Four-header-case replay and client tests passed; the view calculates the encoded GET length. |
| OPTIONS | Recorded WADL response | Replay and target test passed; mask replaces only the run-generated host and port in the WADL base URL. |
| GET `/ui/about/` | Approved separate modernized page, not a legacy route | Browser test covers heading, description, hours, 14-day term, mailto and Loans link; verified full tests passed. |

The 12 About spec cases resolve their `rule:` references to the ledger's eight rules. Decision map #38 requires separate `/ui/` paths and unchanged characterized API answers; #50 selects reading-room styling. Approved fix rulings #39–#43 concern loans, payment interruption, repeated returns, persistence and export, not this static page. No applicable divergence is hidden in the About spec.

## Test-first evidence

- LI-05's journal records source capture and a passing structural spec check, then a 71-case spec run with two failures before the implementation fix. Its PR-gates spec likewise failed; this was a red characterization/spec, not a passing implementation. Recorder lint had pre-existing failures, recorded in that journal.
- LI-06 records an initial zero-case invocation, which is not evidence; the correctly selected slice spec then failed two of 12 cases. Its focused edge test recorded red then green, followed by 12 passing cases. The direct-view test was added after the initial green: its passing row and subsequent changed-mutation result establish the kill, not a separately documented red test run.
- LL-04 records failing then passing legacy and browser tests. LI-01 recorded four spec failures. LI-02 was a spec mask correction with a passing structural check. LI-03 recorded four initial spec failures, a collection error, then an assertion failure and passing focused tests and spec. LI-04 changed ownership metadata; the verified acceptance graph proves its final ownership.

No missing capability, misplaced responsibility, broken flow, missing integration or untested characterized path was found in the audited slice. No operator side-by-side sign-off was performed; that remains a later acceptance step under ADR-0031.
