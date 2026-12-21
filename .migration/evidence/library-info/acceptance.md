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

| Capability | Status | Verification | Evidence |
|---|---|---|---|
| `about.page` | `migrated` | Tier A, differential | [Ledger](../../ledger/about.page.yaml), HTTP recordings and tests, verified run and LI-AUDIT3 |

## Human check

**Requested, not passed.** Compare legacy against target side by side:

1. `/about` and `/about/`: the page text and library details.
2. HEAD on both paths: `Content-Length` and absence of a response body.
3. The target modernized `/ui/about/` against the plan's reading-room and Tailwind/daisyUI/htmx decisions (#38 and #50), while checking its library details against legacy.
