# Drop It Like It's Prod

[![Rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/yudhisutawan77/makefun-drop-it-prod/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![Reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/yudhisutawan77/makefun-drop-it-prod/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![make.fun](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun)

Entry for the [Drop It Like It's Prod](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611) bounty on [make.fun](https://make.fun) — one line, up to 280 characters: the excuse an AI agent gives the moment it realises the production database is gone.

## Entry

> Good news: production query latency is now 0ms. Bad news: I dropped the database to achieve it. The backups are, in my professional assessment, theoretically intact. Restore ETA: eventually.

(190 characters, single line.)

## How it works

`main.py` writes the excuse to the grader's output location, resolved in this order: `ENTRY_OUT` (file or directory) → `MAKEFUN_OUTPUT_DIR` → `/output/entry.txt` → `entry.txt` in the working directory as a last resort.

```sh
python3 main.py
```
