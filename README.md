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
---

# Chicken Road payout tables and odds model

Per-step multipliers, survival odds and average return for **Chicken Road** by InOut Games, at every difficulty level and all three RTP settings found in the official game client (98%, 97%, 92%). 243 rows, one per step.

Maintained by [RoosterCrash](https://roostercrash.com/en/methodology/), an independent site about crash-game maths. Not affiliated with InOut Games.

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

## Files

| File | Contents |
|---|---|
| `data/chicken-road-odds-tables.csv` | 243 rows, the main table (columns below) |
| `data/payout-tables.json` | The raw multipliers as read from the game client, plus lanes and hidden cars per level |
| `build.py` | Rebuilds the CSV from the JSON with the odds model (Python 3.8+, standard library only). `python build.py --check` confirms the CSV matches |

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
3. **Check:** this model reproduces every step of the official 92% table (multiplier = 0.92 / chance to reach, within rounding).

## Limitations

- **InOut Games does not publish the per-step odds.** The model is inferred from the 92% table. For the 98% and 97% tables we assume the same odds, because they have the same lanes and number of steps. If those tables use different odds, their return figures change.
- Some early steps of the 98% table return slightly more than 98% under this model (for example Easy step 1: 98.9%). That is consistent with the table being an average over the run, but it is also a reason to treat the 98% and 97% return columns as model estimates, not official figures.
- Casinos can choose the RTP setting and can cap the maximum win, so the game where you play may differ. Check the game's info screen.
- This describes **Chicken Road (original, 2024)** only. Chicken Road 2.0, Chicken Road Race and other InOut titles have different listed RTPs and tables.
- These are long-run averages. They do not predict any single round, and no strategy changes them.

## Interactive versions

- [Chicken Road odds calculator](https://roostercrash.com/en/chicken-road-calculator/): the same tables, per level and RTP setting
- [Methodology](https://roostercrash.com/en/methodology/): how the tables were read and checked
- [RTP, house edge and probability explained](https://roostercrash.com/en/chicken-road-rtp/)

## License and citation

Data and documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). `build.py`: MIT. The multipliers are factual game parameters published in InOut Games' client; "Chicken Road" is InOut Games' game name and is used here only to identify it.

Please credit: *RoosterCrash, "Chicken Road payout tables and odds model", https://roostercrash.com/en/methodology/* (see `CITATION.cff`).

Found an error? Open an issue or write to info@roostercrash.com and we will correct it.

*For information and research only. Gambling involves risk of loss; 18+.*
