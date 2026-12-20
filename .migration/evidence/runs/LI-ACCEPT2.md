# Run journal: LI-ACCEPT2

Written by `afs-run`, one row per gate run. Raw logs are not committed; the SHA-256 identifies the exact log. Result is the gate tool's own `AFS-RESULT` line.

| UTC | Gate | Exit | Seconds | Command | Log SHA-256 | First highlight | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-20T20:50:33+00:00 | setup-validation | 0 | 4.38 | `python .migration/harness/tools/validate.py .migration` | `00ee6346a1cef635` |  |  |
| 2026-12-20T20:50:33+00:00 | setup-runtime | 0 | 0.07 | `python .migration/harness/tools/check_runtime.py` | `de2e2fcdecc0bb2e` |  |  |
| 2026-12-20T20:50:33+00:00 | setup-probe | 0 | 0.0 | `true` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T20:50:37+00:00 | setup-inputs | 0 | 0.83 | `bash -c 'gh issue view 256 --repo martins-vds/ai-factory-synthetic-target --json body --jq .body \| python .migration/harness/tools/check_inputs.py --ignore .migration/returns/LI-ACCEPT2.afs-program-orchestrator.yaml --ignore .migration/evidence/runs/LI-ACCEPT2.md --ignore .migration/evidence/mutants/LI-ACCEPT2.spec.md'` | `3dd65ddf90892d6b` |  |  |
| 2026-12-20T20:50:44+00:00 | services-check | 0 | 0.32 | `python .migration/harness/tools/afs-services check` | `274667623a156426` |  |  |
| 2026-12-20T20:50:54+00:00 | reconciliation-help | 0 | 0.04 | `python .migration/harness/tools/reconcile_epic.py --help` | `96e62ff5daad64cf` |  |  |
| 2026-12-20T20:51:21+00:00 | reconciliation-generate | 2 | 24.12 | `python .migration/harness/tools/reconcile_epic.py --repo martins-vds/ai-factory-synthetic-target --epic 64` | `8d8d7bca8de9ce34` | ::error title=Reconciliation failed::gh api repos/martins-vds/ai-factory-synthetic-target/pulls/235: gh: Not Found (HTTP |  |
| 2026-12-20T20:51:26+00:00 | reconciliation-pr235 | 1 | 0.69 | `gh api repos/martins-vds/ai-factory-synthetic-target/pulls/235` | `00dd0884535ae280` |  |  |
| 2026-12-20T20:51:26+00:00 | issue-256 | 0 | 0.95 | `gh issue view 256 --repo martins-vds/ai-factory-synthetic-target --json body,title,state,url` | `b61e22640833a049` |  |  |
| 2026-12-20T20:51:31+00:00 | inspect-235 | 0 | 0.77 | `gh issue view 235 --repo martins-vds/ai-factory-synthetic-target --json number,title,state,url` | `ee569e242f21d61b` |  |  |
| 2026-12-20T20:52:08+00:00 | handoff-validation | 0 | 4.15 | `python .migration/harness/tools/validate.py .migration` | `e0c1ff7dddadfbc5` |  |  |
| 2026-12-20T20:52:20+00:00 | preflight | 0 | 8.03 | `python .migration/harness/tools/afs-preflight --base origin/main --skip graph-source,graph-target` | `84973bd6ef55ac4f` | AFS-RESULT check=preflight base=origin/main failed=0 | check=preflight base=origin/main failed=0 |
| 2026-12-20T20:52:43+00:00 | final-validation | 0 | 4.42 | `python .migration/harness/tools/validate.py .migration` | `e0c1ff7dddadfbc5` |  |  |
| 2026-12-20T20:52:51+00:00 | final-preflight | 0 | 8.12 | `python .migration/harness/tools/afs-preflight --base origin/main --skip graph-source,graph-target` | `84973bd6ef55ac4f` | AFS-RESULT check=preflight base=origin/main failed=0 | check=preflight base=origin/main failed=0 |
