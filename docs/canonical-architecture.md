# Infrastructure source baseline

The accepted ownership model is [OWNERSHIP.md](OWNERSHIP.md). Four repositories own distinct responsibilities:

| Protocol identity | Repository | Responsibility |
|---|---|---|
| `market_data` | `YehorBabenko88/bybit-cluster-grid` | Market data acquisition, storage, delivery and sole market-state custody |
| `math` | `YehorBabenko88/math` | Mathematics, market mapping, strategy execution, backtesting, ML, scientific memory and financial/paper execution |
| `terminan` | `YehorBabenko88/Terminan` | Terminal and companion UI, visualization and controls |
| `unified_system` | `YehorBabenko88/unified-system` | Installer, services, supervisor and update orchestration |

`market_data` remains the logical protocol ID for Grid, not a separate repository. Repository identity is centralized in `unified_system.module_catalog.OWNER_REPOSITORIES`. The capability catalog uses one owner per capability. Strattester and Meta Analyse are historical donors, not active services.

This consolidation restores the most recent review source as an experimental infrastructure baseline. It does not attest unfinished cross-repository adapters. In particular, historical `market_data` SDK / `market_math` cohorts and Terminan-produced research receipts are retained for audit and compatibility regression, not used as current execution authority. Historical source workflows are inert snapshots under `docs/ci/legacy-workflows`; current source CI imports no donor repository. An adapter must be verified against current owner APIs before it enters a protected runtime configuration.

The command `python -m unified_system --config runtime.json` validates prepare mode without starting processes. Actual runtime, native installation and service control continue to require their existing external admission, source identity, credentials and receipts. Hashes or CI cannot self-authorize those actions.

The standalone wheel includes infrastructure Python APIs and catalogs. Source-bound release builders, SQL assets and historical cross-repository qualifiers require the source checkout. Native install/update/recovery, retained-handle deletion and physical acceptance remain NOT_RUN for this consolidation; production release is NO_GO.

The historical branch-to-SHA manifest in `docs/archive/2026-12-09/branches.csv` records claimed archival custody. Actual per-ref disposition and independent offline restoration are separate mandatory gates. No archive claim authorizes deletion, source equivalence or activation.
