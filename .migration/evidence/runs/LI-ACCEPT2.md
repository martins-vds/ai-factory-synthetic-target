# Run journal: LI-ACCEPT2

Written by `afs-run`, one row per gate run. Raw logs are not committed; the SHA-256 identifies the exact log. Result is the gate tool's own `AFS-RESULT` line.

| UTC | Gate | Exit | Seconds | Command | Log SHA-256 | First highlight | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-20T23:13:11+00:00 | setup-history | 0 | 0.0 | `git rev-parse --is-shallow-repository` | `2ed27c1421e6928d` |  |  |
| 2026-12-20T23:13:15+00:00 | setup-state | 0 | 4.04 | `python .migration/harness/tools/validate.py .migration` | `00ee6346a1cef635` |  |  |
| 2026-12-20T23:13:15+00:00 | setup-runtime | 0 | 0.06 | `python .migration/harness/tools/check_runtime.py` | `de2e2fcdecc0bb2e` |  |  |
| 2026-12-20T23:13:15+00:00 | setup-rtk | 0 | 0.0 | `rtk --version` | `c372b35e6522ba85` |  |  |
| 2026-12-20T23:13:15+00:00 | setup-probe | 0 | 0.0 | `true` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T23:13:19+00:00 | setup-inputs | 0 | 0.94 | `bash -o pipefail -c 'gh issue view 256 --repo martins-vds/ai-factory-synthetic-target --json body --jq .body \| python .migration/harness/tools/check_inputs.py'` | `3dd65ddf90892d6b` |  |  |
| 2026-12-20T23:15:38+00:00 | acceptance-fetch | 0 | 0.51 | `python .migration/harness/tools/afs-acceptance fetch --run-id 50674972891 --attempt 1 --dest .migration/runs/acceptance-50674972891-1` | `55bf7e2c045cad9f` |  |  |
| 2026-12-20T23:15:38+00:00 | ticket-context | 0 | 0.74 | `gh issue view 256 --repo martins-vds/ai-factory-synthetic-target --json body,title,state,url` | `b61e22640833a049` |  |  |
| 2026-12-20T23:15:47+00:00 | acceptance-archive-match | 0 | 0.0 | `cmp .migration/evidence/acceptance-runs/50674972891-1.json .migration/runs/acceptance-50674972891-1/result.json` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T23:15:47+00:00 | acceptance-verify | 0 | 0.2 | `python .migration/harness/tools/afs-acceptance verify .migration/runs/acceptance-50674972891-1 --commit 5a9c5d4132325c02af3286ec14074e00cb21367d --run-id 50674972891 --attempt 1` | `022fd3e84547a235` |  | gate=acceptance-evidence status=verified commit=5a9c5d4132325c02af3286ec14074e00cb21367d run_id=50674972891 attempt=1 |
| 2026-12-20T23:15:59+00:00 | descendants | 0 | 0.83 | `gh api graphql -f 'query=query { repository(owner: "martins-vds", name: "ai-factory-synthetic-target") { issue(number: 64) { subIssues(first: 100) { nodes { number title state } } } } }'` | `17016205770dd62b` |  |  |
| 2026-12-20T23:16:09+00:00 | acceptance-run-jobs | 0 | 2.04 | `gh run view 50674972891 --repo martins-vds/ai-factory-synthetic-target --attempt 1 --json jobs,workflowName,event,headBranch,headSha,conclusion` | `84be10395811a4a3` | {"conclusion":"success","event":"workflow_dispatch","headBranch":"main","headSha":"5a9c5d4132325c02af3286ec14074e00cb213 |  |
| 2026-12-20T23:16:29+00:00 | issue-247 | 0 | 0.78 | `gh issue view 247 --repo martins-vds/ai-factory-synthetic-target --json state,stateReason,title,url` | `72a1eed2a9dfb5dc` |  |  |
| 2026-12-20T23:16:30+00:00 | reconcile-generate | 1 | 180.12 | `python .migration/harness/tools/reconcile_epic.py --repo martins-vds/ai-factory-synthetic-target --epic 64` | `29ed3bcdc22ac0e0` |  | gate=reconcile-epic epic=64 issues=14 needs_review=4 |
| 2026-12-20T23:16:44+00:00 | issue-evidence | 0 | 2.44 | `bash -c 'for i in 104 219 243; do gh issue view "$i" --repo martins-vds/ai-factory-synthetic-target --json number,title,state,stateReason,body; done'` | `2528fd555a495d4b` | {"body":"**Ticket:** 'LI-01'. **Role:** 'afs-characterizer'. **Base branch:** 'main'. Slice: 'library-info' (plan '.migr |  |
| 2026-12-20T23:16:54+00:00 | pr-landings | 0 | 5.51 | `bash -c 'for i in 105 115 224 227 232 248 255; do gh pr view "$i" --repo martins-vds/ai-factory-synthetic-target --json number,state,mergedAt,mergeCommit,baseRefName,headRefName; done'` | `79500751a07f89a5` |  |  |
| 2026-12-20T23:17:01+00:00 | pr-227-evidence | 0 | 0.88 | `gh pr view 227 --repo martins-vds/ai-factory-synthetic-target --json body,mergeCommit,commits` | `2b5df09050883823` |  |  |
| 2026-12-20T20:26:04+00:00 | runtime | 0 | 0.11 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/check_runtime.py` | `77b96d1bfd7ea795` |  |  |
| 2026-12-20T20:26:04+00:00 | harness-integrity | 0 | 0.08 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/check_installed.py` | `9f93137932bb7dfb` |  |  |
| 2026-12-20T20:26:04+00:00 | services | 0 | 0.15 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/afs-services check` | `274667623a156426` |  |  |
| 2026-12-20T20:26:05+00:00 | graph-freshness | 0 | 0.08 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/check_graph_fresh.py --require source,target` | `01ce2a625cbeb5bf` |  |  |
| 2026-12-20T20:26:05+00:00 | graph-source | 0 | 0.17 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/graph_gate.py --side source --require-graph` | `a9487981d5092c93` |  | gate=graph side=source verdict=pass failures=0 entry_points=11 reaching_data=9 enriched_edges=125 |
| 2026-12-20T20:26:05+00:00 | graph-target | 0 | 0.26 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/graph_gate.py --side target --require-graph --enforce-ownership` | `c2de7050b2fef03b` |  | gate=graph side=target verdict=pass failures=0 entry_points=35 reaching_data=21 enriched_edges=321 |
| 2026-12-20T20:26:05+00:00 | build-0 | 0 | 0.06 | `bash -c 'python -m compileall -q src'` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T20:26:06+00:00 | build-1 | 0 | 0.65 | `bash -c 'python manage.py check'` | `1e3e63f221bde888` |  |  |
| 2026-12-20T20:26:06+00:00 | idiom-0 | 0 | 0.01 | `bash -c 'ruff check src config manage.py tests'` | `82b3e6a6c090a576` |  |  |
| 2026-12-20T20:26:06+00:00 | idiom-1 | 0 | 0.01 | `bash -c 'ruff format --check src config manage.py tests'` | `60b1abe1dfdcd741` |  |  |
| 2026-12-20T20:26:06+00:00 | idiom-2 | 0 | 0.11 | `bash -c 'python .migration/harness/tools/check_layers.py'` | `d970c18c2dcfe59c` |  | gate=layering contracts=3 violations=0 known=1 |
| 2026-12-20T20:26:07+00:00 | idiom-3 | 0 | 0.23 | `bash -c 'python .migration/harness/tools/check_ui.py'` | `b9ae03306fe277bb` |  | gate=ui scope="templates changed since origin/main" templates=0 findings=0 |
| 2026-12-20T20:26:25+00:00 | tests-0 | 0 | 17.93 | `bash -c 'pytest -q'` | `277a58ab07ab5300` |  |  |
| 2026-12-20T20:26:29+00:00 | spec-0 | 0 | 3.78 | `bash -c 'python .migration/harness/tools/afs-spec run'` | `8e1f8cc75de290fb` | AFS-RESULT gate=spec cases=71 failed=0 pending=0 | gate=spec cases=71 failed=0 pending=0 |
| 2026-12-20T20:26:48+00:00 | crap-0 | 0 | 19.1 | `bash -c 'pytest -q --cov=src --cov-report=lcov:.migration/runs/crap.lcov'` | `e164228479c7d86d` |  |  |
| 2026-12-20T20:26:48+00:00 | crap-1 | 0 | 0.1 | `bash -c 'lizard --csv src > .migration/runs/lizard.csv'` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T20:26:48+00:00 | crap-2 | 0 | 0.06 | `bash -c 'python .migration/harness/tools/crap.py .migration/runs/lizard.csv --lcov .migration/runs/crap.lcov --max 30'` | `e14179222a8b1bee` |  | gate=crap max=7.0 threshold=30 over=0 methods=72 |
| 2026-12-20T20:35:24+00:00 | mutation_full-0 | 0 | 515.35 | `bash -c 'python .migration/harness/tools/afs-mutation --all'` | `cd6f4013b5a36635` |  | gate=mutation score=0.925 threshold=0.8 killed=429 survived=35 files=29 base=all |
| 2026-12-20T23:17:14+00:00 | acceptance-journal-import | 0 | 0.0 | `bash -c 'grep "^\| 20" .migration/runs/acceptance-50674972891-1/journals/LI-ACCEPT2.md >> .migration/evidence/runs/LI-ACCEPT2.md'` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T23:17:45+00:00 | reconciliation-reviewed | 0 | 20.81 | `python -c 'import sys,yaml; sys.path.insert(0,".migration/harness/tools"); import ticket_guard as t; d=yaml.safe_load(open(".migration/evidence/ticket-reconciliation/64.yaml")); repo="martins-vds/ai-factory-synthetic-target"; items=[x for x in d["issues"] if x["number"] in (104,219)]; results={x["number"]:t.completed_evidence_problems(repo,x["number"],x) for x in items}; print(results); sys.exit(a` | `5544d78320abdbb9` |  |  |
| 2026-12-20T23:17:55+00:00 | wip-validation | 0 | 5.0 | `python .migration/harness/tools/validate.py .migration` | `aa3daa806711a797` |  |  |
