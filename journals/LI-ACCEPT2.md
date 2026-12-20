# Run journal: LI-ACCEPT2

Written by `afs-run`, one row per gate run. Raw logs are not committed; the SHA-256 identifies the exact log. Result is the gate tool's own `AFS-RESULT` line.

| UTC | Gate | Exit | Seconds | Command | Log SHA-256 | First highlight | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-20T18:51:37+00:00 | runtime | 0 | 0.11 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/check_runtime.py` | `77b96d1bfd7ea795` |  |  |
| 2026-12-20T18:51:37+00:00 | harness-integrity | 0 | 0.07 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/check_installed.py` | `9f93137932bb7dfb` |  |  |
| 2026-12-20T18:51:38+00:00 | services | 0 | 0.14 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/afs-services check` | `274667623a156426` |  |  |
| 2026-12-20T18:51:38+00:00 | graph-freshness | 0 | 0.07 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/check_graph_fresh.py --require source,target` | `eb1037d228519a60` |  |  |
| 2026-12-20T18:51:38+00:00 | graph-source | 0 | 0.17 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/graph_gate.py --side source --require-graph` | `a9487981d5092c93` |  | gate=graph side=source verdict=pass failures=0 entry_points=11 reaching_data=9 enriched_edges=125 |
| 2026-12-20T18:51:38+00:00 | graph-target | 0 | 0.22 | `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python /home/runner/work/ai-factory-synthetic-target/ai-factory-synthetic-target/.migration/harness/tools/graph_gate.py --side target --require-graph --enforce-ownership` | `f9442e7680520482` |  | gate=graph side=target verdict=pass failures=0 entry_points=35 reaching_data=21 enriched_edges=326 |
| 2026-12-20T18:51:39+00:00 | build-0 | 0 | 0.05 | `bash -c 'python -m compileall -q src'` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T18:51:39+00:00 | build-1 | 0 | 0.75 | `bash -c 'python manage.py check'` | `1e3e63f221bde888` |  |  |
| 2026-12-20T18:51:39+00:00 | idiom-0 | 0 | 0.01 | `bash -c 'ruff check src config manage.py tests'` | `82b3e6a6c090a576` |  |  |
| 2026-12-20T18:51:40+00:00 | idiom-1 | 0 | 0.01 | `bash -c 'ruff format --check src config manage.py tests'` | `60b1abe1dfdcd741` |  |  |
| 2026-12-20T18:51:40+00:00 | idiom-2 | 0 | 0.09 | `bash -c 'python .migration/harness/tools/check_layers.py'` | `d970c18c2dcfe59c` |  | gate=layering contracts=3 violations=0 known=1 |
| 2026-12-20T18:51:40+00:00 | idiom-3 | 0 | 0.18 | `bash -c 'python .migration/harness/tools/check_ui.py'` | `b9ae03306fe277bb` |  | gate=ui scope="templates changed since origin/main" templates=0 findings=0 |
| 2026-12-20T18:51:58+00:00 | tests-0 | 0 | 17.97 | `bash -c 'pytest -q'` | `712aea829f9e179c` |  |  |
| 2026-12-20T18:52:02+00:00 | spec-0 | 0 | 3.44 | `bash -c 'python .migration/harness/tools/afs-spec run'` | `68d5e85a3f1ee8b7` | AFS-RESULT gate=spec cases=70 failed=0 pending=0 | gate=spec cases=70 failed=0 pending=0 |
| 2026-12-20T18:52:20+00:00 | crap-0 | 0 | 17.95 | `bash -c 'pytest -q --cov=src --cov-report=lcov:.migration/runs/crap.lcov'` | `3b0005cf1a465221` |  |  |
| 2026-12-20T18:52:20+00:00 | crap-1 | 0 | 0.08 | `bash -c 'lizard --csv src > .migration/runs/lizard.csv'` | `e3b0c44298fc1c14` |  |  |
| 2026-12-20T18:52:20+00:00 | crap-2 | 0 | 0.07 | `bash -c 'python .migration/harness/tools/crap.py .migration/runs/lizard.csv --lcov .migration/runs/crap.lcov --max 30'` | `96ab4eef7d7c791a` |  | gate=crap max=7.0 threshold=30 over=0 methods=72 |
| 2026-12-20T19:00:28+00:00 | mutation_full-0 | 0 | 488.44 | `bash -c 'python .migration/harness/tools/afs-mutation --all'` | `1fbdb3cf3acfc2ec` |  | gate=mutation score=0.924 threshold=0.8 killed=424 survived=35 files=29 base=all |
