# Команды для локального терминала (2026-12-21)

Состояние после r106. В каждом модуле один `main`:

| Модуль | main | Что влито в r106 |
|---|---|---|
| UNI (unified-system) | `b5f892bd` | YehorBabenko88/unified-system#195 (документ kit) |
| Grid (bybit-cluster-grid) | `212afc37` | YehorBabenko88/bybit-cluster-grid#318 (math-sdk 0.1.2) |
| Terminan | `49d56f98` | YehorBabenko88/Terminan#144 (пины CI → mains) |
| Math | `4b488ceb` | YehorBabenko88/math#182 (версия 0.1.2) |

Удаление веток и теги прокси облака не пропускает (HTTP 403). Это нужно сделать у себя.

## 1. Теги-архивы UNI и удаление старых веток (один раз)

Каждый скрипт проверяет, что архивная ветка не изменилась и что каждый удаляемый tip
есть в архиве. Ветку, которая сдвинулась, он пропускает. Запускать из клона нужного
репозитория (`git` и права на запись).

```bash
git clone https://github.com/YehorBabenko88/unified-system.git && cd unified-system
bash ~/create-uni-archive-tags-20261218.sh
bash ~/delete-old-uni-branches-20261218.sh
cd ..
```

```bash
git clone https://github.com/YehorBabenko88/bybit-cluster-grid.git && cd bybit-cluster-grid
bash ~/delete-old-grid-branches-20261218.sh
cd ..
```

```bash
git clone https://github.com/YehorBabenko88/Terminan.git && cd Terminan
bash ~/delete-old-terminan-branches-20261218.sh
cd ..
```

```bash
git clone https://github.com/YehorBabenko88/math.git && cd math
bash ~/delete-old-math-branches-20261218.sh
cd ..
```

Then delete the work branches that are already merged (needs `gh`, checks each against main):

```bash
bash ~/delete-merged-claude-branches-20261221.sh
```

After that only these remain:
- `main` and `claude/archive-*-branches-20261218` in each module;
- in UNI, `claude/uni-qual-r103-e`;
- in Math, two in-flight branches (`review/math-x-r82-provider`, `math-g/r85-provider-dto-vectors`);
- in Math, 91 `math-universe/*` branches. They are only in the archive (OWNER_REVIEW group), and the script deletes them too.

## 2. Проверка всей системы на реальном компьютере (публичные данные Bybit)

Linux или macOS, обычный пользователь (не root), нужны `git`, `python3.13` и бинарники PostgreSQL 16+.
The script clones the four mains, builds the Math and Terminan wheels and runs every stage:
- install, PostgreSQL, Grid, synthetic data;
- public Bybit data (`--collect-public-data`, no keys, no orders);
- Math service, Terminan, logs.

It leaves the services up for 10 minutes so you can open Terminan in a browser.

```bash
bash ~/local-real-machine-smoke-20261221.sh /usr/lib/postgresql/16/bin
```

Then remove everything:

```bash
python3.13 ~/smoke-20261221/unified-system/scripts/real_machine_smoke.py uninstall --root ~/smoke-20261221/run
```

Windows (PowerShell): the same arguments, see `docs/REAL_MACHINE_TEST_KIT.md` in unified-system.
In the cloud this script passed every stage without `--collect-public-data`, because this sandbox cannot reach `api.bybit.com`.
Attach `~/smoke-20261221/run/logs/summary.json` to the issue.

## 3. Только на физическом Windows (по желанию)

The C3 stopped-service and ADMINIT native acceptance gates stay BLOCKED until they run on a physical Windows machine. A hosted runner cannot pass them. That work belongs to the owners and is not needed for the system to run.
