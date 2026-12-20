# Run journal: LI-ACCEPT2

Written by `afs-run`, one row per gate run. Raw logs are not committed; the SHA-256 identifies the exact log. Result is the gate tool's own `AFS-RESULT` line.

| UTC | Gate | Exit | Seconds | Command | Log SHA-256 | First highlight | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-20T22:44:49+00:00 | setup-history | 0 | 0.0 | `git rev-parse --is-shallow-repository` | `2ed27c1421e6928d` |  |  |
| 2026-12-20T22:44:53+00:00 | setup-probe | 0 | 0.0 | `true` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T22:44:53+00:00 | setup-runtime | 0 | 0.09 | `python .migration/harness/tools/check_runtime.py` | `de2e2fcdecc0bb2e` |  |  |
| 2026-12-20T22:44:57+00:00 | setup-validation | 0 | 4.17 | `python .migration/harness/tools/validate.py .migration` | `00ee6346a1cef635` |  |  |
| 2026-12-20T22:45:01+00:00 | setup-inputs | 0 | 0.02 | `python .migration/harness/tools/check_inputs.py --ignore .migration/evidence/library-info/acceptance.md --ignore .migration/evidence/ticket-reconciliation/64.yaml --ignore .migration/evidence/mutants/LI-ACCEPT2.spec.md --ignore .migration/returns/LI-ACCEPT2.afs-program-orchestrator.yaml --ignore .migration/evidence/runs/LI-ACCEPT2.md` | `25c12029ec5a0d5d` |  |  |
| 2026-12-20T22:45:12+00:00 | ticket-inputs | 0 | 0.73 | `bash -c 'gh issue view 256 --repo martins-vds/ai-factory-synthetic-target --json body --jq .body \| python .migration/harness/tools/check_inputs.py'` | `3dd65ddf90892d6b` |  |  |
| 2026-12-20T22:45:12+00:00 | acceptance-run-inspection | 0 | 1.01 | `gh run view 50674972891 --repo martins-vds/ai-factory-synthetic-target --attempt 1 --json databaseId,headSha,conclusion,status,workflowName,event,url,createdAt` | `6b66d7e0527c354e` |  |  |
| 2026-12-20T22:45:22+00:00 | acceptance-fetch | 0 | 0.53 | `python .migration/harness/tools/afs-acceptance fetch --run-id 50674972891 --attempt 1 --dest .migration/runs/acceptance-50674972891-1` | `55bf7e2c045cad9f` |  |  |
| 2026-12-20T22:45:25+00:00 | inspect-issue | 0 | 0.76 | `gh issue view 256 --repo martins-vds/ai-factory-synthetic-target --json title,body,state,url` | `b61e22640833a049` |  |  |
| 2026-12-20T22:45:28+00:00 | acceptance-verify | 0 | 0.18 | `python .migration/harness/tools/afs-acceptance verify .migration/runs/acceptance-50674972891-1 --commit 5a9c5d4132325c02af3286ec14074e00cb21367d --run-id 50674972891 --attempt 1` | `3b06cef748a25a27` |  | gate=acceptance-evidence status=verified commit=5a9c5d4132325c02af3286ec14074e00cb21367d run_id=50674972891 attempt=1 |
| 2026-12-20T22:45:36+00:00 | acceptance-archive-compare | 0 | 0.0 | `cmp .migration/runs/acceptance-50674972891-1/result.json .migration/evidence/acceptance-runs/50674972891-1.json` | `e3b0c44298fc1c14` |  |  |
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
| 2026-12-20T22:45:40+00:00 | acceptance-journal-copy | 0 | 0.02 | `python -c 'from pathlib import Path; s=Path(".migration/runs/acceptance-50674972891-1/journals/LI-ACCEPT2.md").read_text().splitlines(keepends=True); p=Path(".migration/evidence/runs/LI-ACCEPT2.md"); p.write_text(p.read_text()+"".join(s[6:]))'` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T22:45:47+00:00 | inspect-pr | 0 | 0.78 | `gh pr list --repo martins-vds/ai-factory-synthetic-target --head local/LI-ACCEPT2 --state all --json number,state,url` | `04b05d2d32957ccd` |  |  |
| 2026-12-20T22:45:54+00:00 | inspect-prior-attempts | 0 | 0.79 | `gh pr list --repo martins-vds/ai-factory-synthetic-target --head local/LI-ACCEPT2 --state all --json number,title,body` | `755f0029e983605c` | [{"body":"Refs #256. Acceptance is blocked pending matching run evidence. See [handoff](.migration/handoffs/LI-ACCEPT2.m |  |
| 2026-12-20T22:45:59+00:00 | inspect-previous-blocker | 0 | 0.77 | `gh pr view 261 --repo martins-vds/ai-factory-synthetic-target --json headRefOid,title,body` | `e0f9e6d48eaebba6` |  |  |
| 2026-12-20T22:46:04+00:00 | inspect-descendants | 0 | 1.21 | `gh api 'repos/martins-vds/ai-factory-synthetic-target/issues/64/sub_issues?per_page=100' --jq '.[] \| [.number,.state,.title] \| @tsv'` | `0be3025ca39a40fa` |  |  |
| 2026-12-20T22:48:14+00:00 | reconciliation | 1 | 182.18 | `python .migration/harness/tools/reconcile_epic.py --repo martins-vds/ai-factory-synthetic-target --epic 64` | `29ed3bcdc22ac0e0` |  | gate=reconcile-epic epic=64 issues=14 needs_review=4 |
| 2026-12-20T22:49:07+00:00 | reconciliation-review | 1 | 33.48 | `python .migration/harness/tools/ticket_guard.py --repo martins-vds/ai-factory-synthetic-target --reconcile-epic 64` | `7b040b7fcb7ebbcf` | ::error::#219: missing explicit disposition | gate=ticket-reconciliation epic=64 verdict=fail tickets=14 failures=9 |
| 2026-12-20T22:50:41+00:00 | mutation-process | 0 | 0.01 | `ps -eo pid,ppid,etime,args` | `a9028482bff07636` |  |  |
