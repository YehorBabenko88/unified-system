# Historical workflow definitions

These exact workflow definitions were recovered from review/r41-uni-absorption (`ffcc4e6571153692eb005132b9ea1384168a6cca`). They are retained for inventory regression and audit. They are outside `.github/workflows` and do not run on push or PR. Several target retired source cohorts and are not qualification of the current application.

The current source pipeline is `.github/workflows/source.yml`: complete Root unittest discovery, standalone async Consul tests, Python packaging and installed-CLI smoke checks on Linux and Windows. Cross-repository replay, physical Windows install/update/recovery and service admission remain separate release obligations. The unchanged historical obligation inventory is `docs/migration/retired-six-owner/role-inventory.json`.

To reproduce a historical workflow, use its exact archived source revision in an isolated checkout; moving this snapshot back into Actions does not update its source pins or grant deployment approval.

The explicit nested-test inventory is `docs/ci/test-scope.json`: 28 self-contained test files run in addition to default Root discovery; 17 files requiring external SDK/source cohorts or explicit stands are retained as NOT_RUN. New unclassified files fail inventory validation.
