---
license: cc-by-4.0
language:
- en
pretty_name: Chicken Road payout tables and odds model
size_categories:
- n<1K
task_categories:
- tabular-classification
tags:
- gambling
- probability
- expected-value
- house-edge
- rtp
- crash-games
configs:
- config_name: default
  data_files: data/chicken-road-odds-tables.csv
- config_name: chicken-road-2-family
  data_files: data/chicken-road-2-odds-tables.csv
---

# Chicken Road payout tables and odds model

Per-step multipliers, survival odds and average return for **Chicken Road** by InOut Games, at every difficulty level and all three RTP settings found in the official game client (98%, 97%, 92%). 243 rows, one per step.

**New in version 2 (2026-12-13):** the **Chicken Road 2.0 family** table. The official demos of Chicken Road 2.0, Chicken Road Race, Chicken Road 2.0 Bonus, Chicken Road Vegas, Chicken Road Gold and Chicken vs Zombies all contain the same payout tables (95.5%, 97%, 98%). 285 rows in `data/chicken-road-2-odds-tables.csv`. Chicken Road Bonus uses the original Chicken Road tables.

Maintained by [RoosterCrash](https://roostercrash.com/en/methodology/), a site about crash-game maths. Not affiliated with InOut Games. Some pages of the site carry casino affiliate links.

## Chance to win at least 2x, 5x or 10x

The first step that pays at least that much, and the chance to get there (98% table):

| You want at least | Easy | Medium | Hard | Hardcore |
|---|---|---|---|---|
| 2x | 48.0% (step 13, 2.04x) | 42.1% (step 6, 2.33x) | 38.3% (step 4, 2.56x) | 35.0% (step 2, 2.80x) |
| 5x | 16.0% (step 21, 6.13x) | 15.8% (step 11, 6.20x) | 16.1% (step 7, 5.49x) | 10.8% (step 4, 9.08x) |
| 10x | 4.0% (step 24, 19.44x) | 7.2% (step 14, 11.74x) | 8.2% (step 9, 10.56x) | 5.7% (step 5, 15.21x) |
| 100x | not possible | 0.43% (step 20, 182.51x) | 0.47% (step 15, 172.42x) | 0.59% (step 8, 140.24x) |

Easy gives the best chance to double: about 48 in 100 tries get to 2.04x.

## Key findings

- **The 98% RTP is an average, not what every cash-out point pays.** With the 98% table, cashing out after the final step returns about **77.8%** of the amount wagered, at every level. The 97% table gives 77.0%.
- **The 92% table models cleanly.** Every multiplier in it equals 0.92 divided by the chance of reaching that step, so every step returns 92%.
- **At the final step the 92% table pays more than the 98% table**: Easy 23x vs 19.44x, Hardcore 3,007,259.20x vs 2,542,251.93x. The widely quoted "over 3,000,000x" top win comes from the 92% table.
- **The top Hardcore step is reached in about 1 in 3.27 million rounds** (15 lanes passed with 10 hidden cars among 25).

| Level | Hidden cars | Steps | Last-step multiplier (98% table) | Chance to reach it | Return if you cash out there |
|---|---|---|---|---|---|
| Easy | 1 | 24 | 19.44x | 4% | 77.8% |
| Medium | 3 | 22 | 1,788.80x | 0.0435% | 77.8% |
| Hard | 5 | 20 | 41,321.43x | 0.00188% | 77.8% |
| Hardcore | 10 | 15 | 2,542,251.93x | 0.0000306% | 77.8% |

## Chicken Road 2.0 family (version 2)

- **Six games, one table.** The demo clients of the six games listed above hold byte-identical tables; the demos run the 95.5% setting.
- **More steps than the original:** Easy 30, Medium 25, Hard 22, Hardcore 18. Top multipliers at 95.5%: 23.24x, 2,457x, 62,162.09x and 3,608,855.25x.
- **Inferred odds model:** Easy hides 1 hazard among 31 lanes, Medium 3 among 28, Hard 5 among 27, Hardcore 9 among 27. With it, every step returns about the RTP setting until near the end of each level. At 98% and 97% the last five steps drop by exactly 1 point per step. At 95.5% the return drops about 3 points per step over the last five steps on Hard and Hardcore, six on Medium and seven on Easy (and the first Easy steps run up to 2 points above 95.5%, because the multipliers start at 1.01x). The last step returns 93% (98% table) and 75-77% (95.5% table).
- **InOut does not publish these odds.** The lane counts are our inference: they are the only counts that fit, and the regular drop over the last steps suggests this is how the table was built, but treat them as a model.

| Level | Lanes / hazards (inferred) | Steps | Last-step multiplier (95.5%) | Chance to reach it | Return there (95.5%) |
|---|---|---|---|---|---|
| Easy | 31 / 1 | 30 | 23.24x | 1 in 31 | 75.0% |
| Medium | 28 / 3 | 25 | 2,457x | 1 in 3,276 | 75.0% |
| Hard | 27 / 5 | 22 | 62,162.09x | 1 in 80,730 | 77.0% |
| Hardcore | 27 / 9 | 18 | 3,608,855.25x | 1 in 4,686,825 | 77.0% |

## Files

| File | Contents |
|---|---|
| `data/chicken-road-odds-tables.csv` | 243 rows, the main table (columns below) |
| `data/payout-tables.json` | The raw multipliers as read from the game client, plus lanes and hidden cars per level |
| `data/chicken-road-2-odds-tables.csv` | 285 rows, Chicken Road 2.0 family. Same columns plus `lanes` and `hazards`; `crash_chance_on_step_pct` is named `loss_chance_on_step_pct` |
| `data/chicken-road-2-payout-tables.json` | Raw Chicken Road 2.0 family multipliers (read 2026-12-13), games, and the inferred lanes and hazards |
| `build.py` | Rebuilds both CSVs from the JSON files with the odds models (Python 3.8+, standard library only). `python build.py --check` confirms they match |

### Columns

| Column | Meaning |
|---|---|
| `level` | easy, medium, hard, hardcore |
| `rtp_table` | The RTP setting the table belongs to: 98%, 97% or 92%. The casino chooses the setting |
| `step` | Lanes crossed so far (1 = first lane) |
| `multiplier` | Payout multiplier shown after that step, from the official game client |
| `chance_to_reach_pct` | Chance of getting past every lane up to this step, in % |
| `crash_chance_on_step_pct` | Chance of being hit on this step, given all earlier steps were safe, in % |
| `return_if_cash_out_here_pct` | `multiplier x chance_to_reach`: average return per 100 wagered if you always cash out after this step |

## Method

1. **Multipliers** were read on 2026-10-26 from InOut Games' official Chicken Road demo client (opened from inout.games > Demo Play). The client contains payout tables for three RTP settings; the demo itself runs at 98%.
2. **Odds model:** each level hides *k* cars among 25 lanes (Easy 1, Medium 3, Hard 5, Hardcore 10). The chance of getting past the first *n* lanes is `C(25 - n, k) / C(25, k)`; the chance of being hit on step *n* is `k / (25 - n + 1)`.
3. **Check:** this model reproduces every step of the official 92% table (multiplier = 0.92 / chance to reach, rounded down to two decimals: 81 of 81 match).

## Limitations

- **InOut Games does not publish the per-step odds.** The model is inferred from the 92% table. For the 98% and 97% tables we assume the same odds, because they have the same lanes and number of steps. If those tables use different odds, their return figures change.
- Some early steps of the 98% table return slightly more than 98% under this model (for example Easy step 1: 98.9%). That is consistent with the table being an average over the run, but it is also a reason to treat the 98% and 97% return columns as model estimates, not official figures.
- Casinos can choose the RTP setting and can cap the maximum win, so the game where you play may differ. Check the game's info screen.
- The main table describes **Chicken Road (original, 2024)**; the version 2 file covers the Chicken Road 2.0 family. Other InOut titles (Chicken Royal, Chicken Banana, Chicken Shoot, Chicken Coin) had no payout table in their demo code and are not covered.
- These are long-run averages. They do not predict any single round, and no strategy changes them.

## Interactive versions

- [Goal calculator and strategy tester](https://roostercrash.com/en/crash-simulator/): chance to reach a balance goal in crash games
- [Chicken Road odds calculator](https://roostercrash.com/en/chicken-road-calculator/): the same tables, per level and RTP setting, for both families
- [Chicken Road 2.0 payout table and odds](https://roostercrash.com/en/chicken-road-2/)
- [Methodology](https://roostercrash.com/en/methodology/): how the tables were read and checked
- [RTP, house edge and probability explained](https://roostercrash.com/en/chicken-road-rtp/)
- [Crash goal calculator](https://github.com/roostercrash/crash-goal-calculator) (Python): the exact chance to grow a balance to a goal in crash games

## License and citation

Data and documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). `build.py`: MIT. The multipliers are factual game parameters published in InOut Games' client; "Chicken Road" is InOut Games' game name and is used here only to identify it.

Please credit: *RoosterCrash, "Chicken Road payout tables and odds model", https://roostercrash.com/en/methodology/* (see `CITATION.cff`).

Found an error? Open an issue or write to info@roostercrash.com and we will correct it.

*For information and research only. Gambling involves risk of loss; 18+.*
