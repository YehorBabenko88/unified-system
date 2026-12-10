# Unified System

Experimental infrastructure for Grid, Math and Terminan: release contracts, installation planning, supervisor lifecycle, owned-process recovery and source admission.

| Owner | Responsibility |
|---|---|
| Grid (`bybit-cluster-grid`) | Market data acquisition, storage and delivery; sole market-state owner |
| Math | Mathematics, market mapping, strategies, backtesting, ML, scientific memory and financial/paper execution |
| Terminan | User interface, companion, visualization and controls |
| Unified System | Installer, services, supervisor and updates |

See [ownership](docs/OWNERSHIP.md) and [source architecture and qualification limits](docs/canonical-architecture.md). The internal protocol ID `market_data` refers to Grid.

## Develop and verify

Python 3.11 or newer and Git are required. From the source checkout:

```console
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install --only-binary=:all: --require-hashes -r docs/ci/requirements-source.lock
python scripts/source_checks.py
python scripts/source_checks.py --local
python scripts/source_checks.py --protocol
```

The launcher uses an isolated interpreter, an explicit dependency path and a fresh import-cache prefix. It removes inherited Git configuration overrides only from test children. It preserves failures and does not change host Git settings or disable certificate checks. Platform skips and local TLS interference remain visible in test output.

## Build and use

```console
python -m pip install --require-hashes -r docs/ci/requirements-build.lock
python -m build --no-isolation
python -m pip install --no-deps dist/unified_system_infra-0.1.0-py3-none-any.whl
unified-system --help
python -m unified_system --config C:\path\runtime.json
```

The default command validates a pinned `unified.runtime.config.v2` configuration in prepare mode and starts no processes. Configuration examples and validation cases are in `tests/test_runtime_cli.py`; paths and file hashes must refer to the caller's own reviewed source. The removed `--demo` command is unsupported. Source-bound builders and native installation tooling require the full checkout.

## Qualification

The current Actions pipeline tests the Root source and builds Python artifacts on Linux and Windows. Historical cross-repository workflows are preserved under [legacy workflow definitions](docs/ci/legacy-workflows/README.md), outside automatic Actions. Their original source pins are not the current integration contract.

**Production release: NO_GO.** Native installation, service activation, cross-repository operational integration, update/recovery and physical acceptance need separate qualification. Source publication does not grant trading, service, database or deployment authority. Existing user data and services are preserved.

## Branch history

During CLOSE46 the existing `codex/main-consolidation-20261209` ref is the sole consolidation candidate, not an approved release. The [historical branch manifest](docs/archive/2026-12-09/branches.csv) records old preservation claims, not verified offline restoration or functional disposition. Retain all refs until MASTER approves exact main, independent restored backups and cleanup. No competing implementation branch.

The explicit nested-test inventory is `docs/ci/test-scope.json`: 28 self-contained test files run in addition to default Root discovery; 17 files requiring external SDK/source cohorts or explicit stands are retained as NOT_RUN. New unclassified files fail inventory validation.
