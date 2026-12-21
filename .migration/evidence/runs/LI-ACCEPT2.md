# Run journal: LI-ACCEPT2

Written by `afs-run`, one row per gate run. Raw logs are not committed; the SHA-256 identifies the exact log. Result is the gate tool's own `AFS-RESULT` line.

| UTC | Gate | Exit | Seconds | Command | Log SHA-256 | First highlight | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-21T00:07:26+00:00 | setup-history | 0 | 0.03 | `bash -c 'git rev-parse --is-shallow-repository && git status --short --branch && git rev-parse HEAD'` | `048365dab99b6420` |  |  |
| 2026-12-21T00:07:27+00:00 | setup-runtime | 0 | 0.11 | `python .migration/harness/tools/check_runtime.py` | `de2e2fcdecc0bb2e` |  |  |
| 2026-12-21T00:07:27+00:00 | setup-tools | 0 | 0.84 | `bash -c 'rtk --version && gh issue view 256 --repo martins-vds/ai-factory-synthetic-target --json body --jq .body \| python .migration/harness/tools/check_inputs.py'` | `090ea626d971652f` |  |  |
| 2026-12-21T00:07:31+00:00 | setup-state | 0 | 4.31 | `python .migration/harness/tools/validate.py .migration` | `00ee6346a1cef635` |  |  |
| 2026-12-21T00:07:37+00:00 | inspect-tools | 0 | 1.12 | `bash -c 'python .migration/harness/tools/afs-mutation --help; python .migration/harness/tools/reconcile_epic.py --help; gh run view 50674972891 --repo martins-vds/ai-factory-synthetic-target --json databaseId,attempt,headSha,conclusion,status,workflowName,event,url'` | `70eefcaedafc7b01` | command**, fail-fast, without coverage collection or the pytest cache. --tests picks the tests: |  |
| 2026-12-21T00:07:45+00:00 | setup-services | 0 | 0.27 | `python .migration/harness/tools/afs-services check` | `274667623a156426` |  |  |
| 2026-12-21T00:07:46+00:00 | acceptance-metadata | 0 | 1.07 | `gh run view 50674972891 --repo martins-vds/ai-factory-synthetic-target --json databaseId,attempt,headSha,conclusion,status,workflowName,event,url --jq '{databaseId,attempt,headSha,conclusion,status,workflowName,event,url}'` | `4969dda36ca95d2d` |  |  |
| 2026-12-21T00:07:55+00:00 | inspect-issue | 0 | 0.88 | `gh issue view 256 --repo martins-vds/ai-factory-synthetic-target --json title,body,state,url` | `b61e22640833a049` |  |  |
| 2026-12-21T00:07:56+00:00 | run-provenance | 0 | 1.12 | `bash -c 'gh run view 50674972891 --repo martins-vds/ai-factory-synthetic-target --json workflowName,headBranch,headSha,conclusion,attempt --jq "{workflowName,headBranch,headSha,conclusion,attempt}"; git log -1 --format=%s; git status --short'` | `a83e8ce1c545821e` |  |  |
| 2026-12-21T00:10:02+00:00 | running-processes | 0 | 0.01 | `bash -c 'ps -eo pid,stat,etime,args \| grep -E "[a]fs-mutation --all --spec\|[r]econcile_epic.py --repo"'` | `f96e8443f91f6d1a` |  |  |
| 2026-12-21T00:10:02+00:00 | inspect-preflight | 0 | 0.03 | `python .migration/harness/tools/afs-preflight --help` | `e5db3ad0451e0be5` | is 1 when any failed. The PR gates themselves (build, tests, mutation…) are 'afs-gates'. |  |
| 2026-12-21T00:10:02+00:00 | acceptance-fetch | 0 | 0.52 | `python .migration/harness/tools/afs-acceptance fetch --run-id 50674972891 --attempt 1 --dest .migration/runs/acceptance-50674972891-1` | `55bf7e2c045cad9f` |  |  |
| 2026-12-21T00:10:07+00:00 | acceptance-verify | 2 | 0.17 | `python .migration/harness/tools/afs-acceptance verify .migration/runs/acceptance-50674972891-1 --commit 5a9c5d4132325c02af3286ec14074e00cb21367d --run-id 50674972891 --attempt 1` | `1d432f27f2d34ce2` |  |  |
| 2026-12-21T00:10:12+00:00 | inspect-execution-inputs | 0 | 0.01 | `bash -c 'git diff --name-status 5a9c5d4132325c02af3286ec14074e00cb21367d HEAD; git merge-base --is-ancestor 5a9c5d4132325c02af3286ec14074e00cb21367d HEAD; echo ancestry_exit=$?'` | `34a7f7186c223405` |  |  |
| 2026-12-21T00:10:30+00:00 | workspace-check | 0 | 0.01 | `bash -c 'git rev-parse --git-dir --git-common-dir --show-superproject-working-tree; git branch --show-current'` | `48d36ddd4b98936a` |  |  |
| 2026-12-21T00:10:30+00:00 | compare-verifiers | 0 | 0.01 | `bash -c 'git diff 5a9c5d4132325c02af3286ec14074e00cb21367d HEAD -- .migration/harness/tools/afs-acceptance; git ls-tree -r --name-only 5a9c5d4132325c02af3286ec14074e00cb21367d .migration/evidence/ticket-reconciliation/64.yaml'` | `1eb9172933a9d19d` | class EvidenceError(Exception): |  |
| 2026-12-21T00:11:02+00:00 | inspect-worktree | 0 | 0.03 | `git status --short --branch` | `6ec442a4749a81b1` |  |  |
| 2026-12-21T00:11:07+00:00 | handoff-validation | 0 | 4.49 | `python .migration/harness/tools/validate.py .migration` | `e0c1ff7dddadfbc5` |  |  |
| 2026-12-21T00:11:10+00:00 | handoff-preflight | 0 | 8.22 | `python .migration/harness/tools/afs-preflight --skip graph-source,graph-target` | `30c0722c313810ec` | AFS-RESULT check=preflight base=origin/main failed=0 | check=preflight base=origin/main failed=0 |
