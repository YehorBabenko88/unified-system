# Module ownership

State after the 2026-12-05 consolidation. Six repositories became four.
`strattester` and `meta_analyse` are dissolved, not kept as subtrees:

- Strattester → Grid `grid/backtest/` (engine, research, strategies, job
  worker). Backtests read Grid's own PostgreSQL history; Strattester's Bybit
  downloader and SQLite market store are gone. Derivatives datasets it used
  (mark/index/premium price, open interest, funding, long/short ratio) are
  collected by `grid/derivatives_backfill.py`.
- Meta Analyse → Terminan `terminan/companion/` (MetaScalp desktop
  companion). It reads market data only from Grid (REST and the
  `/market/v1/live` relay); its Bybit collectors, PostgreSQL storage,
  archives and Windows commissioning are gone.

The donor repositories still exist on GitHub; deleting them is the owner's
decision and has not been done. Every branch head of each donor, plus its
issues, pull requests and comments, is preserved in
`archive/strattester-repo-20261205` (Grid) and
`archive/meta_analyse-repo-20261205` (Terminan).

## One owner per area

| Area | Owner (repository / path) | Others may |
|---|---|---|
| Bybit public market data: discovery, live trades and order book, history backfill, derivatives, archives, storage (PostgreSQL) | **Grid** `grid/` | read through Grid's `/market/v1` API only |
| Strategy backtest, research engine, strategies, experiment results | **Grid** `grid/backtest/` | enqueue jobs (`python -m grid.backtest enqueue`), read results via `/market/v1/research` |
| Pure numerical kernels (levels, POC/profile, order flow, walls, statistics, time series) | **Math** `python/` (`unified-math-kernels`) | import the package; no copies |
| Paper trading engine and ledger | **Terminan** `terminan/paper*.py` | call it; the companion does |
| User interface (web terminal, MetaScalp companion desktop) | **Terminan** `terminan/`, `terminan/companion/` | — |
| Installer, Windows services, supervisor, updates, notifications | **Unified System** | — |

Rules: a module computes only in its area. Math has no I/O (its SDK test
rejects exchange, database and trading imports). Terminan and its companion do not
collect market data of their own: Grid serves it.

## How modules talk

Modules do not open each other's databases or import each other's code,
with one exception: everyone imports the Math package (pure functions, no I/O).

| Consumer | Provider | Interface |
|---|---|---|
| Terminan web terminal | Grid | HTTP `GET /market/v1/{instruments,candles,footprint,nodes,research}`, header `x-grid-token`; configured by `TERMINAN_GRID_URL`, `TERMINAN_GRID_TOKEN` |
| Terminan companion | Grid | the same API plus `/market/v1/overview`, `/footprint?start_ms&end_ms`, `/derivatives` and the WebSocket `/market/v1/live?symbols=` (trades, validated order book, explicit `gap` events) |
| Grid (`/market/v1/research`) | `grid/backtest` results inside Grid | read-only SQLite at `$GRID_BACKTEST_ROOT/results/research_results.sqlite3` (same repository) |
| Grid, Terminan | Math | Python package `unified-math-kernels`, pinned by commit |
| Terminan companion | Terminan paper engine, level rules | Python import inside the same repository |

Candles above 1m are rolled up by Grid from stored 1m candles. A candle is
`complete` once its bucket is closed in the stored data. The POC of a
rolled-up candle comes from the summed footprint through Math. Terminan
computes untouched H1/H4/D1 levels with Math on closed candles only.

Retired repositories are referenced nowhere on `main`: the paper parity
check that needs the original Meta source checks out a pinned historical
Terminan commit.

## Duplicates removed on 2026-12-05

- `grid/nonlinear_research.py`, `stochastic_research.py`, `timeseries_research.py`
  were function-for-function copies of Math's `history_*` kernels. They have been
  removed, and Grid now installs `unified-math-kernels` and imports from it.
- `meta_analyse.level_sync` had copies of `PREFIX`, `signature`, `owned_id`
  and `parse_rows`, and `level_publish` a copy of the publication gate. The
  companion now imports them from `terminan.metascalp_levels`.
- Meta's own `PaperEngine` copy is gone; the companion uses `terminan.paper`.
- Strattester's and Meta's Bybit clients, downloaders, archives, history
  stores and order-book collectors are gone; both read Grid instead.

## Remaining overlaps (independent implementations, not copies)

A scan for structurally identical functions across all modules finds no
further copies. The rows below are separate implementations of the same
capability. Removing them means porting consumers onto the owner's API, one
item at a time, with tests.

| Capability | Owner | Other implementations to retire |
|---|---|---|
| Wall / footprint / POC metrics | Math kernels | `grid/wall_tracker.py` (persistence tracking) and `terminan/companion/wall_tracker.py` (vanish warnings) compute different things. Keep both but move their arithmetic onto Math. `grid/poc_lifecycle.py` |
| Paper simulation | `terminan/paper.py` | `grid/book_tape_paper.py` |
| Service runtime, Windows install, Telegram control | Unified System | `grid/installer/`, `grid/telegram_bot.py`, `grid/update_manager.py` |

Unified System contains the restored experimental infrastructure source baseline.
The protocol ID `market_data` identifies Grid; it does not name a fifth owner.
Native installation and operational migration remain unqualified. Grid keeps its
installer until Unified's native install/update/recovery gates pass.

## Branch archive

Branches with no commits in the last 7 days were preserved as parents of a
single commit on `archive/agents-20261205` in each repository (see
`ARCHIVED_BRANCHES.tsv` there). Restore one with
`git push origin <sha>:refs/heads/<branch>`.
