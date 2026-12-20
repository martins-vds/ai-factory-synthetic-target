# Run journal: LI-AUDIT2

Written by `afs-run`, one row per gate run. Raw logs are not committed; the SHA-256 identifies the exact log. Result is the gate tool's own `AFS-RESULT` line.

| UTC | Gate | Exit | Seconds | Command | Log SHA-256 | First highlight | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-20T17:49:31+00:00 | setup-check | 0 | 4.19 | `bash -c 'set +e; failures=0; echo "--- source ---"; test -d .source && git -C .source rev-parse HEAD \|\| failures=1; awk "/^sha:/{print \$2}" .migration/source.lock; if touch .source/.afs-write-probe 2>/dev/null; then echo WRITABLE; rm .source/.afs-write-probe; failures=1; else echo read-only; fi; git check-ignore -q .source && echo ignored \|\| failures=1; echo "--- ancestry ---"; git rev-parse ` | `50bba0c26de78f01` |  |  |
| 2026-12-20T17:49:38+00:00 | setup-details | 0 | 0.04 | `bash -c 'cat .migration/runs/LI-AUDIT2/*-setup-check.log; echo "--- status ---"; git status --short --branch; echo "--- source lock ---"; cat .migration/source.lock; echo "--- input check help ---"; python .migration/harness/tools/check_inputs.py --help'` | `dff456f9cba43ff9` |  |  |
| 2026-12-20T17:49:45+00:00 | ticket-inputs | 0 | 0.79 | `bash -o pipefail -c 'gh issue view 243 --json body -q .body \| python .migration/harness/tools/check_inputs.py --ignore .migration/returns/LI-AUDIT2.afs-auditor.yaml --ignore .migration/evidence/runs/LI-AUDIT2.md --ignore .migration/evidence/acceptance-runs/50640474059-1.json --ignore .migration/runs/acceptance-50640474059-1 --ignore .migration/handoffs/LI-AUDIT2.md'` | `b9a21f62014bff51` |  |  |
| 2026-12-20T17:49:48+00:00 | acceptance-fetch | 0 | 0.48 | `python .migration/harness/tools/afs-acceptance fetch --run-id 50640474059 --attempt 1 --dest .migration/runs/acceptance-50640474059-1` | `d79f6b066c84ff72` |  |  |
| 2026-12-20T17:49:50+00:00 | acceptance-verify | 2 | 0.07 | `python .migration/harness/tools/afs-acceptance verify .migration/runs/acceptance-50640474059-1 --commit 258f530e49d99765f8460e1c6bda08e04f7f2a96 --run-id 50640474059 --attempt 1` | `1d432f27f2d34ce2` |  |  |
| 2026-12-20T17:50:10+00:00 | handoff-metadata | 0 | 0.03 | `bash -c 'git rev-parse HEAD; git status --short --branch; git remote get-url origin'` | `0732ac0266e1db7f` |  |  |
| 2026-12-20T17:50:29+00:00 | validate-handoff | 0 | 3.67 | `python .migration/harness/tools/validate.py .migration` | `510b8428a77b7cff` |  |  |
| 2026-12-20T17:51:11+00:00 | preflight | 1 | 39.47 | `python .migration/harness/tools/afs-preflight --base origin/main` | `e16d7c26b0810df1` | ::error file=.afs-local/venv/lib/python3.13/site-packages/django/contrib/auth/management/commands/changepassword.py::com | check=preflight base=origin/main failed=1 failing=entry-points |
