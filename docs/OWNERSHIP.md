# Module ownership — active CLOSE46 contract

The MASTER CLOSE46 architecture supersedes the earlier allocation of strategy and paper execution to Grid and Terminan. The four logical module identities remain unchanged. No capability advertisement or source installation grants runtime, trading or deployment authority.

| Area | Sole owner | Boundary |
|---|---|---|
| Market acquisition, storage, delivery and market-state custody | Grid (`market_data`) | Data only, no strategy/ML execution |
| Mathematics, market-on-sphere mapping, strategies, backtesting, ML, scientific memory, financial/paper execution and result sealing | Math (`math`) | Sole strategy executor; use the protected UNI admission/receipt route |
| User interface, Three.js, visualization, companion and controls | Terminan (`terminan`) | Presentation/control only; no competing executor, ledger or market-state owner |
| Infrastructure, single installer, scheduler, orchestration, authoritative resource allocation | UNI (`unified_system`) | No invented grant; original attempts, UNKNOWN holds and authenticated terminal receipts preserved |

The repository identity map and capability inventory are defined in `unified_system/module_catalog.py`. The catalog is not authorization. Historical data readers and UI APIs are not implicitly current or verified; actual owner adapters must be qualified. Math SDK pure-kernel use is distinct from Math's protected execution and scientific/financial subsystems.

## Historical implementation custody

The exact previous ownership document is retained in Git at [Codex baseline 8903b2ec](https://github.com/YehorBabenko88/unified-system/blob/8903b2eca4a5f4cfef2bd7dd8856e83a5737a50d/docs/OWNERSHIP.md), blob `28d2aca2bcf38c706e3901289cda34bd458c3584`. Its descriptions of Grid backtesting, Terminan paper engine, companion interfaces, archived donors and duplicate cleanup are historical migration inputs, not the current architecture or verified parity. Inventory the complete original paths, callers, tests, schemas and data; transfer functionality to the appropriate owner before retiring legacy routes. Existing data-only collection must continue; no new competing scheduler, registry, controller, journal, ledger or installer.

Strattester and Meta_analyse remain donor repositories pending donor-free installation, complete branch/function disposition and verified independent backups. Native service, transaction, runtime, financial/scientific acceptance and final main approval are unresolved. Do not remove branches or repositories until explicit MASTER approval. Tester and ETH Tester are out of scope.

RELEASE HOLD; RETIRE_APPROVED=0.
