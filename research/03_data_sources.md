# External data sources

**Status:** every endpoint below was requested live on 2026-08-01. Status codes and
response shapes are what came back, not what the docs claim.

## Ranked

| # | Source | Gives | Effort | Verdict |
|---|---|---|---|---|
| 0 | `dota2.com/datafeed/*` | items and heroes with **`is_percentage` per value** | one `curl` per item | **The most valuable source found.** See [04_game_files.md](04_game_files.md). |
| 1 | `dotabuff/d2vpkr` raw mirror | all Valve `scripts/npc/*` files, updated ~3h | one `curl` | **Use. Zero risk, first-party data.** |
| 1b | OpenDota `/explorer` | arbitrary SQL over 2.2M pro player-matches with full purchase logs | one `curl`, no key | **Use. Fixes ~5 of the 13 settings outright.** |
| 2 | datdota `api/items/averages` | per-item purchase-time distribution + pro win rate, per patch | one `curl` + a UA header | **Use, with the guard and the confound warning below.** |
| 3 | Spectral `stats.spectral.gg/lrg2/api` | q1/median/q3 purchase time, `winrate`, and **`wo_wr`** (win rate *without* the item) on Immortal pubs | one `curl` | Best metric design published anywhere, but only 40 curated rows. Spot-check, not a dataset. |
| 4 | STRATZ GraphQL | claims per-hero item timings and win rates | account + token + schema introspection | Unverified — every STRATZ URL returned 403 to automated fetches. Escalate only if per-hero data is needed. |
| 5 | Valve Web API | raw matches; you aggregate | Steam key + weeks of work | Skip. `GetGameItems` is **removed** (404), confirming the `items.txt` approach is correct. |
| 6 | Liquipedia | item/ability prose | already wired up, 30 s/request | Keep as-is. No stats, cannot serve either goal. |
| — | Dotabuff | would be ideal | — | **Off-limits.** Their `robots.txt` names `ClaudeBot` and `Disallow: /`, plus a `Content-Signal: ai-train=no` rights reservation. Do not scrape. |
| — | Dota2ProTracker, GosuAI, immortaldraft, Windrun | — | — | Dead ends: Cloudflare-walled, timed out, affiliate shop, or Ability-Draft-only. |
| — | Kaggle / HuggingFace dumps | — | — | Skip. The canonical one is 2016 / patch 6.87. A 2016 dataset cannot price a 2026 item. |

## 1. Valve game files — `dotabuff/d2vpkr`

Verified: last push 2026-08-01T00:40Z, ~3-hour commit cadence, not archived.

```
https://raw.githubusercontent.com/dotabuff/d2vpkr/master/dota/scripts/npc/npc_heroes.txt
https://raw.githubusercontent.com/dotabuff/d2vpkr/master/dota/scripts/npc/npc_popular_items.txt
```

Both fetched, HTTP 200, no auth, no rate limit. `npc_heroes.txt` = 919,434 bytes,
126 hero blocks. See [findings/hero_constants.md](findings/hero_constants.md) for what
was already derived from it.

Also present in the same directory: `npc_abilities.txt`, `npc_units.txt`,
`neutral_items.txt`, `npc_ability_ids.txt`, `bot_builds.txt`, and `items.txt` itself
(byte-identical size to `data/items_7.41e.txt`) — meaning **patch ingestion could be
automated instead of manual file drops.**

`npc_popular_items.txt` is Valve's own per-hero item relevance list. Binary flags, no
win rates, but first-party and license-free. It is the natural input for weighting a
melee-only stat by *who actually buys the item* rather than by the global hero split.

`SteamDatabase/GameTracking-Dota2` is an equally live alternative (last push
2026-08-01T00:35Z) tracking a larger set including localization files.

## 2. datdota

```
https://api.datdota.com/api/items/averages?patch=7.41
```

Host matters: `www.datdota.com/api/...` redirects and `api.datdota.com/items/...`
(no `/api`) is Cloudflare-403. A bare `curl` with no User-Agent also gets 403 —
**send a descriptive UA with contact info** and it returns 200.

Response shape:

```json
{"valveId":116,"name":"item_black_king_bar","localizedName":"Black King Bar",
 "purchases":9915,"fastest":794.73,"slowest":6065.53,
 "mean":1701.54,"stdDev":462.07,"wins":5276,"winrate":0.5321}
```

Times are game-clock seconds.

**The join is clean: all 173 of our items matched on `name` → our item id, zero misses.**
(19 datdota rows are items we exclude — consumables, wards, recipes.)

### Guard against silent fallback

An unrecognised `patch` value **silently returns all-time data instead of erroring**.
`patch=7.41` → 192 rows / 1,432,914 purchases. `patch=7.41e` → 232 rows / 52,000,000
purchases, identical to no filter at all. Only major labels (`7.40`, `7.41`) are
recognised.

```python
assert len(rows) < 200 and sum(r['purchases'] for r in rows) < 5e6
```

Without that assertion a validation run would quietly compare against a decade of
matches across dozens of patches and look plausible.

### Licensing

datdota's wiki states the API is **for non-commercial use only**; commercial use
requires contacting the author. A GitHub-Pages site is fine. **Attribute datdota** and
cache the response rather than re-fetching. Their `/terms` page is 403 to automated
fetches — read it in a browser before relying on it.

### Population

Professional matches only. That is a small, unrepresentative, heavily drafted
population. See [findings/validation_signal.md](findings/validation_signal.md) for what
that does to the numbers.

## 2b. OpenDota — `/explorer` is the whole story

Verified live: `GET /api/metadata` → `freeCallLimit 3000/day`, `freeRateLimit 60/min`,
no key needed. Quota is per-IP. An API key removes the limits but **has no free
allowance — billing starts at call #1** at $0.0001/call, so a key is a waste of money
here.

**`/explorer` runs arbitrary read-only SQL against their PostgreSQL.** Verified:

```bash
curl --get https://api.opendota.com/api/explorer \
  --data-urlencode "sql=select count(*) n from matches"
# → {"rowCount":1,"rows":[{"n":251142}]}
```

15,000 ms statement timeout, connection pool of 2, one rate unit per call.
`GET /schema` lists 39 tables / 313 columns. The one that matters:

**`player_matches`** — 2,511,412 rows, 2,226,805 with `purchase_log`. Columns include
`purchase_log json[]` (every purchase with a timestamp), `gold_t` / `xp_t` / `lh_t`
arrays (per-minute curves), `level`, `net_worth`, `item_uses`, `lane_role`, `hero_id`.

### It is 100% professional matches

```sql
select case when leagueid>0 then 'pro' else 'pub' end, count(*) from matches
-- → pro: 251142,  pub: 0
```

Zero public matches, every year 2021–2026. Patch 7.41 holds 7,101 matches. **Label any
output derived from this as pro play**, and note that patch granularity is major-version
only (7.41, not 7.41e).

### What it grounds

Empirical purchase minute and hero level per item, derived from `purchase_log` joined
against `xp_t` and `/constants/xp_level`, patch 7.41, 3.27M purchase events:

| Item | n | avg buy minute | level at buy |
|---|---|---|---|
| Power Treads | 23,932 | 7.9 | 6 |
| Radiance | 2,910 | 16.1 | 11 |
| Manta Style | 6,064 | 21.1 | 14 |
| Blink Dagger | 29,270 | 22.1 | 13 |
| Black King Bar | 17,829 | 28.3 | 18 |
| Butterfly | 3,018 | 30.4 | 20 |
| Heart of Tarrasque | 1,208 | 31.7 | 21 |
| Octarine Core | 2,938 | 35.2 | 21 |
| Divine Rapier | 501 | 54.3 | 28 |

Average match duration 7.41 = **36.1 min** (median 33.7). Average final level 20.5.

This is the missing piece for every `expected_*` constant: they all claim to describe a
hero "at the timing of the item being priced", and that timing is now measurable
per item rather than asserted once globally.

**`cooldown_efficiency` becomes a measurement, not a guess:** `item_uses` (casts in a
match) ÷ (match duration ÷ item cooldown) gives real usage per item. That is the #1
entry in [02_ungrounded_inputs.md](02_ungrounded_inputs.md), currently one number
standing in for 39 different ability-usage patterns.

`/constants/heroes` and `/heroStats` give the same base-stat table as `npc_heroes.txt`
plus `pub_pick` / `pub_win` per hero, enabling pick-weighted averages. Independently
computed base move speed: mean **299.8**, median 300, pub-pick-weighted 298.5 — matching
the 299.6 derived from the game files. Two independent sources agree.

### What it cannot ground

- **`aura_avg_targets = 1.5`.** No positional time-series exists anywhere. `lane_pos` is
  a coarse laning-phase histogram. This number is unobtainable and stays a judgement.
- **`expected_enemy_hp = 3000`.** HP is not stored at any timestamp, only `max_hero_hit`.
- **`expected_attack_damage`, `expected_move_speed` as *effective in-combat* values.**
  Only base stats and cumulative damage are stored. Reconstructing them from base plus
  item attributes is circular — it derives the pricing model's input from item prices.

Licensing: `odota/core` and `dotaconstants` are MIT. No data license, no ToS, no
attribution requirement. Republishing derived aggregates is fine; the constraint is the
rate limit, not the licence.

**No bulk dump exists.** Confirmed by the co-founder in `odota/core#2879` (2025): the old
torrents are unseeded and dead.

Two endpoints not worth the trouble: `/scenarios/itemTimings` is far too sparse (median
**2 games** per row, only 2 of 7 advertised time buckets populated), and there is no
global item win-rate or pick-rate endpoint at all — that has to be computed in
`/explorer`.

## 3. Spectral

Undocumented but open, no key:

```
https://stats.spectral.gg/lrg2/api/?mod=list&cat=ranked_patches
https://stats.spectral.gg/lrg2/api/?league=imm_ranked_741d&mod=items
```

The 7.41d Immortal report covers **844,451 pub matches** — a far better population than
pro games for "is this item actually good in normal play".

Per-item record:

```json
{"purchases":"28915","wins":"19672","min_time":"257","max_time":"4444",
 "avg_time":"1133","q1":668,"median":931,"q3":1487,"std_dev":606.7,
 "winrate":0.6803,"prate":0.0301,"early_wr":0.6036,"late_wr":0.8356,"wo_wr":0.4944}
```

`wo_wr` is the win rate of that context **without** the item. `winrate − wo_wr` is a
crude treatment effect — the only published Dota metric that attempts a counterfactual,
and it addresses head-on the selection bias that makes raw win rate useless.
`early_wr` / `late_wr` split by purchase timing.

**Limitation:** `mod=items` returns only top-10 / bottom-10 slices (40 rows total).
Pagination parameters were probed and ignored. Treat as a 40-point spot-check. Getting
the full table would mean reverse-engineering their frontend or asking the authors —
the full `wo_wr` column across 200 items would be the best validation signal available
anywhere, so the ask is worth making.

## 4. STRATZ — unverified

Every STRATZ property returned 403 to automated requests, including a direct GraphQL
POST (Cloudflare interstitial). Schema, rate limits, and terms could not be confirmed.
Reported second-hand: Bearer JWT after Steam login, no anonymous tier, free tier around
10k calls/day, 100 matches per request, higher tiers gated behind referral traffic.

**Do not plan around STRATZ until someone introspects the schema with a real token and
reads the terms in a browser.** datdota already supplies most of the same signal with
none of the friction.

## 5. Valve Web API — mostly dead for this purpose

Probed live. `IEconDOTA2_570/GetGameItems` → **404, method removed.** So did
`GetItemIconPath`, `GetLeagueListing`, `GetScheduledLeagueGames`. Match endpoints
(`GetMatchHistory`, `GetMatchDetails`, `GetMatchHistoryBySequenceNum`) are alive but
require a Steam key.

Building an aggregation pipeline over these to compute item win rates ourselves is weeks
of work to reproduce one datdota GET. Not worth it.

Noted defect (unverified, from issue trackers): since 7.36 `GetMatchDetails` has
intermittently returned empty results, which broke ingestion for OpenDota and STRATZ
alike.
