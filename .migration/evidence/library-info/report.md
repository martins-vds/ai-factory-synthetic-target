# Slice library-info — acceptance evidence

- Audit: LI-AUDIT2 (#243); slice #64; LL-04 (#65), LI-01 (#219), LI-02 (#229), LI-03 (#230), LI-04 (#240).
- Audited commit: `e9e14c3c62cf0ad4131f06b9f8522986fba2ef1a`; source lock: `96d50b85a9a456d9c0a58f080414b3badb501e59`.
- Acceptance: [run 50662523847, attempt 1](https://github.com/martins-vds/ai-factory-synthetic-target/actions/runs/50662523847); archive: `.migration/evidence/acceptance-runs/50662523847-1.json`.
- Artifact: `afs-acceptance-e9e14c3c62cf0ad4131f06b9f8522986fba2ef1a-50662523847-1`, expires 2027-01-19 19:00:29 UTC. The fetched copy is retained under `.migration/runs/acceptance-50662523847-1/` until review.
- Audit verdict: **gaps-remain**. Operator sign-off is a separate, later decision.

## Run provenance and gates

The checkout HEAD was exactly the run commit. GitHub identified the repository, `main`, `workflow_dispatch`, workflow `.github/workflows/afs-acceptance.yml`, attempt 1, and successful conclusion. `afs-acceptance fetch` and `afs-acceptance verify --commit e9e14c3c62cf0ad4131f06b9f8522986fba2ef1a --run-id 50662523847 --attempt 1` passed in this session. The archived result is an unchanged copy. Run rows are preserved in `.migration/evidence/runs/LI-AUDIT2.md`. Earlier runs were not used as current evidence. No gates or mutation were rerun by this audit.

| Acceptance gate | Result |
|---|---|
| Runtime, installed harness, services, graph freshness | Passed |
| Source graph | Passed: 11 entry points; nine reach data |
| Target graph, ownership enforced | Passed: 35 entry points, 21 reach data, zero unowned |
| Build, idiom, tests | Passed |
| Customer spec | 70 cases, 0 failed, 0 pending |
| CRAP | Maximum 7.0, threshold 30 |
| Full mutation | 0.924, threshold 0.8; 424 killed, 35 survived, 29 files, base `all` |

These are results of the verified Actions run, not new local gate results. Its target graph is for the audited commit; the source graph freshness and source gate also passed in the run.
The required preflight was run with its source and target graph-gate checks skipped to honor the instruction not to rerun gates; the verified run supplies those results.

## Capability coverage and flow

The source domain graph's `View About Page` flow routes `GET /about` to `AboutPage.page`, which reads the classpath `static/about.html`. Inspection of the pinned Java resource and page confirms the graph. The single slice ledger entry, `.migration/ledger/about.page.yaml` (`about.page`), names existing root URL composition, library-info URLs, both views, and legacy, WADL and modern templates. There is no source or target database or external integration in this static flow, so empty `data_paths` are appropriate.

The target route composition maps `/about` and `/about/` to `about`, and `/ui/about/` to `about_page`. The slice owns all seven graph endpoints: GET, HEAD and OPTIONS for both `/about` spellings, and GET `/ui/about/`. The verified target graph lists all seven as not reaching data, with no ownership failures. No graph/code inconsistency was found.

| Boundary | Source observation / expected behavior | Target evidence |
|---|---|---|
| GET `/about`, query and trailing slash; HTML Accept | Tier-A `http.json` and `about-edges.json`: 200, `text/html`, exact static page; query ignored | Eleven About replay cases all passed in the verified spec run; the target HTTP tests compare status, type and exact body. |
| Plain-text-only Accept; POST, PUT, PATCH, DELETE | Recorded 406 or 405 respectively, no content type or body | The verified spec run passed the corresponding replay cases. |
| HEAD and OPTIONS `/about` | Recorded HEAD 200, HTML type and empty body; OPTIONS 200, WADL type and recorded description | Spec and target tests passed those recorded fields. HEAD's unrecorded `Content-Length` is an untested gap, #247, below. |
| GET `/ui/about/` | Approved separate modernized page, not a legacy route | Browser test checks heading, description, hours, 14-day term, mailto contact and Loans link; `about.html` extends the shared base. The verified full test run passed. |

The 11 replay cases cover the HTTP golden and every exchange in `about-edges.json`; `browser.json` separately records the same legacy heading and status. Each `rule:` resolves to one or more of the seven ledger rules. The OPTIONS mask only replaces the host and port inside the generated WADL `resources base` URL, leaving the rest of the response exact; it does not change the recorded golden. Decision map #38 and UI decision #50 require reading-room styling, separate `/ui/` paths and unchanged characterized API answers. The five fix rulings #39–#43 concern other capabilities, not the About page. The plan's spec, masking, implementation, and route-ownership amendments match the checked files.

## Test-first evidence

- LL-04 journal records failing legacy and browser About tests followed by passing focused tests.
- LI-01 journal records tier-A edge recording and a spec run with four failures before target changes; it is the characterization/spec red, not a claim that the new target already passed.
- LI-02 is a narrowly scoped spec-mask correction, not production implementation: its journal records the required passing spec structural check, not a separate red/green test.
- LI-03 journal records four initial spec failures, a focused test collection error, then a genuine focused assertion failure and a passing focused suite; subsequent spec runs show 70 cases and zero failures. The collection error alone is not test-first behavioral evidence.
- LI-04 is route-ownership metadata, not production implementation. Its journal records plan/schema checks but not a local graph gate. Earlier acceptance run 50637317358 recorded the five ownership failures; the current verified run proves the final graph passes.

## Surviving mutant and gap

The full run's `src/library_info/views.py:21 Mutant #63` replaces the HEAD comparison with `XXHEADXX`, causing an accepted HEAD to take the GET rendering path. Django's test client removes the HEAD body, so status, content type and body comparisons cannot distinguish it. However this is **not equivalent at the HTTP header boundary**: `CommonMiddleware` sets `Content-Length` from the response before the client removes the body. The audit's non-gate `inspect-head-headers` probe recorded `HEAD /about` length 0 and `GET /about` length 293; inspecting the middleware and client confirms the mutant's rendered response would instead carry 293. The legacy HEAD golden does not record `Content-Length`, so this audit does not claim either length matches legacy.

| Class | Ledger entry | Follow-up |
|---|---|---|
| untested | `about.page` | #247: characterize source HEAD/GET headers, decide the required boundary, and add coverage and any necessary fix. |

No missing capability, misplaced responsibility, broken flow, or missing integration was found within the checked slice. The header gap prevents a complete coverage verdict despite the passing gates.

## Human check

No operator side-by-side sign-off was performed in this audit. Re-acceptance and human sign-off remain subsequent steps after resolving the gap.
