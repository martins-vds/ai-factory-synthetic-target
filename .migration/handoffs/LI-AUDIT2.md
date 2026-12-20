## Handoff — afs-auditor · 2026-12-20T17:50:00Z
**State:** blocked  ·  **Branch / PR:** local/LI-AUDIT2  ·  **Last commit:** 3c5f1d6d9e7d5aff6058f94131c0d6a740aadf2e

### Done
- Setup checks passed; source HEAD and lock both `96d50b85a9a456d9c0a58f080414b3badb501e59`. Ticket input check found six paths, all present. See `.migration/evidence/runs/LI-AUDIT2.md`.
- Acceptance fetch succeeded: branch `afs/acceptance/50640474059-1` at `eb7c0381335f742cf4a3d9e261d58eeb3aa158d9`, downloaded to `.migration/runs/acceptance-50640474059-1`.
- Acceptance verification failed. In accordance with the ticket, the audit stopped before archiving the result or reviewing the slice.

### Remaining
- [ ] Resolve the execution-input mismatch and repeat setup and acceptance verification in a fresh session.
- [ ] After successful verification, archive the unchanged result and perform the requested independent audit, report and return.

### Decisions made
- None.

### Blockers / questions
- Verification reports that the artifact execution inputs do not match this checkout. The ticket explicitly requires stopping on a verification failure; the cause has not been diagnosed.
- Required preflight also failed `entry-points`: the local `.afs-local/venv` Django dependencies were reported as 51 newly unowned entries. This audit cannot change harness or other out-of-scope files.

### Failing commands
- `python .migration/harness/tools/afs-acceptance verify .migration/runs/acceptance-50640474059-1 --commit 258f530e49d99765f8460e1c6bda08e04f7f2a96 --run-id 50640474059 --attempt 1` → exit 2: `afs-acceptance: artifact execution inputs do not match this checkout`; `.migration/runs/LI-AUDIT2/20261220T174950635396Z-acceptance-verify.log:1`.
- `python .migration/harness/tools/afs-preflight --base origin/main` → exit 1, `failing=entry-points`; `.migration/runs/LI-AUDIT2/20261220T175031821607Z-preflight.log:86-141`.

### Next step for the next session
Identify and resolve the artifact/checkout execution-input mismatch without substituting an unverified acceptance result, then restart setup and verify the fetched run.
