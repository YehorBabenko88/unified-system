# Infrastructure source baseline

The accepted ownership model is [OWNERSHIP.md](OWNERSHIP.md). Four repositories own distinct responsibilities:

| Protocol identity | Repository | Responsibility |
|---|---|---|
| `market_data` | `YehorBabenko88/bybit-cluster-grid` | Grid acquisition, persistence, backtesting and research |
| `math` | `YehorBabenko88/math` | Pure numerical kernels and numerical analytics |
| `terminan` | `YehorBabenko88/Terminan` | Terminal, companion and paper simulation |
| `unified_system` | `YehorBabenko88/unified-system` | Installer, services, supervisor and update orchestration |

`market_data` remains the logical protocol ID for Grid, not a separate repository. Repository identity is centralized in `unified_system.module_catalog.OWNER_REPOSITORIES`. The capability catalog uses one owner per capability. Strattester and Meta Analyse are historical donors, not active services.

This consolidation restores the most recent review source as an experimental infrastructure baseline. It does not attest unfinished cross-repository adapters. In particular, historical `market_data` SDK / `market_math` cohorts and Terminan-produced research receipts are retained for audit and compatibility regression, not used as the current Grid research API. Historical source workflows are inert snapshots under `docs/ci/legacy-workflows`; current source CI imports no donor repository. An adapter must be verified against current owner APIs before it enters a protected runtime configuration.

The command `python -m unified_system --config runtime.json` validates prepare mode without starting processes. Actual runtime, native installation and service control continue to require their existing external admission, source identity, credentials and receipts. Hashes or CI cannot self-authorize those actions.

The standalone wheel includes infrastructure Python APIs and catalogs. Source-bound release builders, SQL assets and historical cross-repository qualifiers require the source checkout. Native install/update/recovery, retained-handle deletion and physical acceptance remain NOT_RUN for this consolidation; production release is NO_GO.

All original branch heads are preserved by the three `archive/20261209/*` tags and the branch-to-SHA manifest in `docs/archive/2026-12-09/branches.csv`. Old proposals can be restored by SHA without reintroducing them as active branches or silently merging incompatible implementations.
