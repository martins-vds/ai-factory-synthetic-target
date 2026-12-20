# Run journal: LI-ACCEPT2

Written by `afs-run`, one row per gate run. Raw logs are not committed; the SHA-256 identifies the exact log. Result is the gate tool's own `AFS-RESULT` line.

| UTC | Gate | Exit | Seconds | Command | Log SHA-256 | First highlight | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-20T22:08:51+00:00 | setup-history | 0 | 0.0 | `git rev-parse --is-shallow-repository` | `2ed27c1421e6928d` |  |  |
| 2026-12-20T22:08:55+00:00 | setup-state | 0 | 4.2 | `python .migration/harness/tools/validate.py .migration` | `00ee6346a1cef635` |  |  |
| 2026-12-20T22:08:55+00:00 | setup-runtime | 0 | 0.06 | `python .migration/harness/tools/check_runtime.py` | `de2e2fcdecc0bb2e` |  |  |
| 2026-12-20T22:08:55+00:00 | setup-probe | 0 | 0.0 | `true` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T22:09:05+00:00 | setup-inputs | 0 | 0.83 | `bash -o pipefail -c 'gh issue view 256 --repo martins-vds/ai-factory-synthetic-target --json body --jq .body \| python .migration/harness/tools/check_inputs.py --ignore .migration/returns/LI-ACCEPT2.afs-program-orchestrator.yaml --ignore .migration/evidence/runs/LI-ACCEPT2.md --ignore .migration/evidence/mutants/LI-ACCEPT2.spec.md'` | `3dd65ddf90892d6b` |  |  |
| 2026-12-20T22:09:11+00:00 | inspect-context | 0 | 1.2 | `bash -c 'git status --short --branch; git rev-parse HEAD; gh run view 50674972891 --repo martins-vds/ai-factory-synthetic-target --attempt 1 --json databaseId,attempt,headSha,conclusion,status,workflowName,event,url; python .migration/harness/tools/afs-mutation --help; python .migration/harness/tools/reconcile_epic.py --help'` | `6ba776f8c23d2067` | command**, fail-fast, without coverage collection or the pytest cache. --tests picks the tests: |  |
| 2026-12-20T22:13:39+00:00 | inspect-ticket | 0 | 0.75 | `gh issue view 256 --repo martins-vds/ai-factory-synthetic-target --json number,title,body,state` | `00189b91a1fe854e` |  |  |
| 2026-12-20T22:13:50+00:00 | inspect-running | 0 | 0.01 | `bash -c 'ps -eo pid,etime,stat,args \| grep -E "[a]fs-mutation\|[r]econcile_epic\|[m]utmut\|[p]ytest" \| head -25'` | `a0742d154fe4aa8d` |  |  |
| 2026-12-20T22:13:53+00:00 | inspect-execution-inputs | 0 | 0.0 | `git diff --name-only 5a9c5d4132325c02af3286ec14074e00cb21367d HEAD` | `69f36438df2bbaaf` |  |  |
| 2026-12-20T22:13:58+00:00 | acceptance-fetch | 0 | 0.66 | `python .migration/harness/tools/afs-acceptance fetch --run-id 50674972891 --attempt 1 --dest .migration/runs/acceptance-50674972891-1` | `55bf7e2c045cad9f` |  |  |
| 2026-12-20T22:13:58+00:00 | acceptance-verify | 2 | 0.06 | `python .migration/harness/tools/afs-acceptance verify .migration/runs/acceptance-50674972891-1 --commit 5a9c5d4132325c02af3286ec14074e00cb21367d --run-id 50674972891 --attempt 1` | `836c0a88a607b53f` |  |  |
| 2026-12-20T22:14:33+00:00 | handoff-validate | 0 | 4.58 | `python .migration/harness/tools/validate.py .migration` | `e0c1ff7dddadfbc5` |  |  |
| 2026-12-20T22:14:41+00:00 | handoff-preflight | 0 | 8.09 | `python .migration/harness/tools/afs-preflight --base origin/main --skip graph-source,graph-target` | `01be3162dcb2466d` | AFS-RESULT check=preflight base=origin/main failed=0 | check=preflight base=origin/main failed=0 |
| 2026-12-20T22:15:15+00:00 | final-validate | 0 | 4.27 | `python .migration/harness/tools/validate.py .migration` | `e0c1ff7dddadfbc5` |  |  |
| 2026-12-20T22:15:23+00:00 | final-preflight | 0 | 8.02 | `python .migration/harness/tools/afs-preflight --base origin/main --skip graph-source,graph-target` | `01be3162dcb2466d` | AFS-RESULT check=preflight base=origin/main failed=0 | check=preflight base=origin/main failed=0 |
