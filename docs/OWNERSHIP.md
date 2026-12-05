# Module ownership

State after the 2026-12-05 consolidation. Six repositories became four:
`strattester` was absorbed into Grid (`strattester/`) and `meta_analyse` into
Terminan (`meta/`), both with full Git history. The two donor repositories
carry `RETIRED.md` and are to be archived.

## One owner per area

| Area | Owner (repository / path) | Others may |
|---|---|---|
| Bybit public market data: discovery, live trades, history backfill, archives, storage (PostgreSQL) | **Grid** `grid/` | read through Grid's `/market/v1` API only |
| Strategy backtest, research engine, strategies, experiment results | **Grid** `strattester/` | submit experiments, read results |
| Pure numerical kernels (levels, POC/profile, order flow, walls, statistics, time series) | **Math** `python/` (`unified-math-kernels`) | import the package; no copies |
| Paper trading engine and ledger | **Terminan** `terminan/paper*.py` | call it; Meta already does |
| User interface (web terminal, MetaScalp companion desktop) | **Terminan** `terminan/`, `meta/` | — |
| Installer, Windows services, supervisor, updates, notifications | **Unified System** | — |

Rules: a module computes only in its area. Math has no I/O (its SDK test
rejects exchange, database and trading imports). Terminan and Meta do not
collect market data of their own once Grid serves it.

## How modules talk

Modules do not open each other's databases or import each other's code,
with one exception: everyone imports the Math package (pure functions, no I/O).

| Consumer | Provider | Interface |
|---|---|---|
| Terminan web terminal | Grid | HTTP `GET /market/v1/{instruments,candles,footprint,nodes,research}`, header `x-grid-token`; configured by `TERMINAN_GRID_URL`, `TERMINAN_GRID_TOKEN` |
| Grid (`/market/v1/research`) | Strattester store inside Grid | read-only SQLite at `GRID_STRATTESTER_RESULTS_DB` (same repository) |
| Grid, Terminan, Meta | Math | Python package `unified-math-kernels`, pinned by commit |
| Meta (`meta/`) | Terminan paper engine | Python import inside the same repository |

Candles above 1m are rolled up by Grid from stored 1m candles. A candle is
`complete` once its bucket is closed in the stored data. The POC of a
rolled-up candle comes from the summed footprint through Math. Terminan
computes untouched H1/H4/D1 levels with Math on closed candles only.

Retired repositories are referenced nowhere on `main`: CI that needed the
old Meta sources checks out the same commit from Terminan.

## Duplicates removed on 2026-12-05

- `grid/nonlinear_research.py`, `stochastic_research.py`, `timeseries_research.py`
  were function-for-function copies of Math's `history_*` kernels. They have been
  removed, and Grid now installs `unified-math-kernels` and imports from it.
- `meta_analyse.level_sync` had copies of `PREFIX`, `signature`, `owned_id`
  and `parse_rows`. It now imports them from `terminan.metascalp_levels`.

## Remaining overlaps (independent implementations, not copies)

A scan for structurally identical functions across all modules finds no
further copies. The rows below are separate implementations of the same
capability. Removing them means porting consumers onto the owner's API, one
item at a time, with tests.

| Capability | Owner | Other implementations to retire |
|---|---|---|
| Bybit REST/WS client, instrument discovery | `grid/bybit.py` | `strattester/strattester/marketdata/bybit_client.py`, `discovery.py`, `instruments.py`; `meta/src/meta_analyse/exchange.py`, `collector.py`, `market_collector.py` |
| History download / archives / backfill | `grid/market_backfill.py`, `grid/archive_download.py` | `strattester/.../marketdata/sync_engine.py`, `sqlite_store.py`, `sharded_store.py`; `meta/.../backfill.py`, `history*.py`, `bybit_archive_*.py`, `trade_archive*.py` |
| Order book reconstruction | `grid/orderbook.py` | `meta/.../orderbook.py`, `orderbook_stream.py` |
| Market data storage | Grid PostgreSQL | `meta/.../storage.py`, `market_store.py`, `raw_store.py` (own `meta_analyse` schema) |
| Wall / footprint / POC metrics | Math kernels | `grid/wall_tracker.py` (persistence tracking) and `meta/.../wall_tracker.py` (vanish warnings) compute different things. Keep both but move their arithmetic onto Math. `grid/poc_lifecycle.py` |
| Paper simulation | `terminan/paper.py` | `grid/book_tape_paper.py` |
| Service runtime, Windows install, Telegram control | Unified System | `grid/installer/`, `grid/telegram_bot.py`, `grid/update_manager.py`; `strattester/strattester/{runtime,deploy,telegram,remote}`, `strattester/install.ps1`, `strattester/service/`; `meta/install.ps1`, `meta/commissioning/` |

Unified System's `main` contains only this documentation for now. Its
implementation exists only on unmerged agent branches, which are preserved in
`archive/agents-20261205` or still open. Until it lands, Grid and Strattester
keep their own installers.

## Branch archive

Branches with no commits in the last 7 days were preserved as parents of a
single commit on `archive/agents-20261205` in each repository (see
`ARCHIVED_BRANCHES.tsv` there). Restore one with
`git push origin <sha>:refs/heads/<branch>`.
