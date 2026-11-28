# The World in One Day — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/reonakisaragi4-bot/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/reonakisaragi4-bot/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A program for the make.fun bounty
[Sum up 27 November's world news in one image](https://make.fun/bounty/news-image-20261127).
It draws one 1024×1024 poster summing up Friday 27 November 2026 in 30
stories, and writes it to `/output/entry.png`.

## The day, in 30 stories

The three biggest stories lead the poster: Wall Street's best week in more
than a year (Dow 50,774.94 +1.18%, S&P 7,297.49 +1.60%, Nasdaq 24,129.50
+2.31% in the short Black Friday session); Pakistan and Turkey pledging
support for Saudi Arabia under the Mecca defence pact, with Turkey ratifying
it; and Russia's overnight barrage of 155 drones, 110 of them downed.

The other 27 cover New Zealand's deadlocked parliament (coalition 65 of 130,
one short of a majority), the US disabling a second ship breaching the Iran
naval blockade, the Thanksgiving storm cleanup, Brent crude near $98, the
Karachi building-collapse toll rising to 8, Kenya cult leader Paul Mackenzie
found guilty of 123 deaths, Canada's Supreme Court upholding Quebec's Bill 21,
a cyber incident at the UK pensions department, the UN hunger warning for 16
hotspots, Uganda's first mRNA Ebola vaccine trial, the end of Spain's election
campaign, Mexico's complaint over a DEA tip line, the death of Pizza Hut
co-founder Dan Carney, LA schools blocking Google AI features, nine Ukrainian
children returned via Melania Trump's mediation, Zelenskyy's warning of a new
mass strike, the Steelers' 27–5 win over the Broncos, college football Friday
(Texas 16–6 Texas A&M, Utah 52–28 West Virginia, Florida 26–10 Florida
State), Black Friday record spending, the breach of the US Air Force's Cloud
One platform, France falling into technical recession, Germany's 2027 budget,
Iraq seeking a higher OPEC quota, measles deaths at a historic low, a cargo
ship sinking off Cuba, eight dead on a migrant boat off the Canary Islands,
and the Duterte trial opening in The Hague on Monday 30 November.

## How it runs

`main.ts` is the entrypoint (Node 22). It runs `draw_poster.py` (Python 3,
Pillow, standard fonts only), which draws the poster deterministically:
two runs produce byte-identical PNG output. No network is used. The program
writes only to `$MAKEFUN_OUTPUT_DIR`, never into its own directory.

## Files

- `main.ts` — entrypoint
- `draw_poster.py` — draws the poster
- `entry.png` — the rendered poster
- `LICENSE` — MIT
- `.makefun/owner.json` — ownership proof for @rkstore89 (no GitHub login linked)
