# Run journal: LI-SIGNOFF

Written by `afs-run`, one row per gate run. Raw logs are not committed; the SHA-256 identifies the exact log. Result is the gate tool's own `AFS-RESULT` line.

| UTC | Gate | Exit | Seconds | Command | Log SHA-256 | First highlight | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-21T03:58:23+00:00 | setup-probe | 0 | 0.0 | `true` | `e3b0c44298fc1c14` |  |  |
| 2026-12-21T03:59:31+00:00 | build-0 | 0 | 0.04 | `bash -c 'python -m compileall -q src'` | `e3b0c44298fc1c14` |  |  |
| 2026-12-21T03:59:32+00:00 | build-1 | 0 | 0.71 | `bash -c 'python manage.py check'` | `1e3e63f221bde888` |  |  |
| 2026-12-21T03:59:32+00:00 | idiom-0 | 0 | 0.03 | `bash -c 'ruff check src config manage.py tests'` | `82b3e6a6c090a576` |  |  |
| 2026-12-21T03:59:32+00:00 | idiom-1 | 0 | 0.02 | `bash -c 'ruff format --check src config manage.py tests'` | `60b1abe1dfdcd741` |  |  |
| 2026-12-21T03:59:32+00:00 | idiom-2 | 0 | 0.21 | `bash -c 'python .migration/harness/tools/check_layers.py'` | `d970c18c2dcfe59c` |  | gate=layering contracts=3 violations=0 known=1 |
| 2026-12-21T03:59:33+00:00 | idiom-3 | 0 | 0.83 | `bash -c 'python .migration/harness/tools/check_ui.py'` | `b9ae03306fe277bb` |  | gate=ui scope="templates changed since origin/main" templates=0 findings=0 |
| 2026-12-21T03:59:48+00:00 | tests-0 | 0 | 15.03 | `bash -c 'pytest -q'` | `abe1f6b6f11eeedf` |  |  |
| 2026-12-21T03:59:51+00:00 | spec-0 | 0 | 2.64 | `bash -c 'python .migration/harness/tools/afs-spec run'` | `8e1f8cc75de290fb` | AFS-RESULT gate=spec cases=71 failed=0 pending=0 | gate=spec cases=71 failed=0 pending=0 |
| 2026-12-21T04:00:06+00:00 | crap-0 | 0 | 15.59 | `bash -c 'pytest -q --cov=src --cov-report=lcov:.migration/runs/crap.lcov'` | `53fae42a69c6d99a` |  |  |
| 2026-12-21T04:00:07+00:00 | crap-1 | 0 | 0.12 | `bash -c 'lizard --csv src > .migration/runs/lizard.csv'` | `e3b0c44298fc1c14` |  |  |
| 2026-12-21T04:00:07+00:00 | crap-2 | 0 | 0.02 | `bash -c 'python .migration/harness/tools/crap.py .migration/runs/lizard.csv --lcov .migration/runs/crap.lcov --max 30'` | `ed3f0f4a2a6fb3c6` |  | gate=crap max=7.0 threshold=30 over=0 methods=72 |
| 2026-12-21T04:00:07+00:00 | mutation_changed-0 | 0 | 0.06 | `bash -c 'python .migration/harness/tools/afs-mutation'` | `36603172da4a0d74` |  | gate=mutation score=n/a reason=no-mutable-code-changed base=origin/main |
| 2026-12-21T04:00:07+00:00 | test-health | 0 | 0.05 | `/home/vinima/actions-runner/_work/_temp/afs-work/martins-vds__ai-factory-synthetic-target/LI-SIGNOFF-20261221T035752/.afs-local/venv/bin/python /home/vinima/actions-runner/_work/_temp/afs-work/martins-vds__ai-factory-synthetic-target/LI-SIGNOFF-20261221T035752/.migration/harness/tools/afs-test-health --check` | `db7e26dbd19ce98d` |  | gate=test-health-check files=0 findings=0 mode=block base=origin/main |
