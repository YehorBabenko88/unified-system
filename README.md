# Unified System

Contract-first, fail-closed orchestration for independent Grid, Terminan and Math modules (Strattester now lives in Grid as `grid/backtest`, Meta Analyse in Terminan as `terminan/companion`).

**Status: experimental, offline-only.** No deployment, real trading, G1, service/ACL/DB mutation or physical acceptance is authorized.

Run `python -m unittest discover -s tests -v` and `python -m unified_system.cli --demo` with Python 3.11+; standard library only.

Modules remain independently installable. The supervisor never imports module internals. See `docs/ARCHITECTURE.md`.
