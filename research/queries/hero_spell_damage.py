#!/usr/bin/env python3
"""Damage and disables of the spells of every hero, for one cast, with the cooldown.

The hero files have no single name for damage, so a rule picks the keys. An estimate, not a fact:
no talents, no Scepter or Shard, one target, before magic resistance, no damage from attributes or in percents.

Usage:  uv run python research/queries/hero_spell_damage.py [folder with saved hero files]
Output: research/raw/hero_spells_<patch>.json: hero -> spell -> damage, seconds of a disable, cooldown for each spell level
"""

import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from facts.valve import parse_kv
from tools.mirror import download, require_patch

PATCH = "7.42a"
SKIP_BEHAVIOR = {"PASSIVE", "HIDDEN", "ATTACK"}  # ATTACK: a bonus on hits, not a spell
FLAT = re.compile(
    r"(^|_)damage($|_(max|min|total|base|impact|health|tooltip)$)|^AbilityDamage$|_nuke$"
)
PER_SECOND = re.compile(
    r"damage_per_sec(ond)?$|(^|_)dps$|burn_damage$|damage_per_tick$|tick_damage$"
)
NOT_DAMAGE = re.compile(
    r"pct|percent|bonus|reduc|interval|delay|radius|type|threshold|incoming|outgoing|creep|illusion|"
    r"scepter|shard|attack|amp|stack|duration|limit|building|tower|self|taken|per_|count|resist|special"
)
DURATION = re.compile(
    r"^(AbilityDuration|duration|\w*(burn|damage|debuff|dot|poison|fire)\w*_duration|AbilityChannelTime)$"
)
DISABLE = re.compile(
    r"(stun|hex|voodoo|fear|sleep|taunt|root|silence|cyclone|banish|bash|knockup|pin|ensnare)\w*_?duration|"
    r"^(sheep|hold|disable)\w*duration"
)
# The largest number is not the damage here: a jump without a cooldown.
WRONG = ("monkey_king_tree_dance",)
INTERVAL = re.compile(r"^\w*(tick|damage|burn)\w*(interval|rate)$")

STAY = 5.0  # seconds a hero stays in an area or near the caster, a guess
Get = Callable[[str], float]
# Damage that the names of the keys do not show: many hits, ticks, areas. One target.
HAND: dict[str, Callable[[Get], float]] = {
    "abaddon_death_coil": lambda k: k("damage_heal"),
    "abaddon_aphotic_shield": lambda k: k("damage_absorb"),
    "abyssal_underlord_firestorm": lambda k: k("wave_damage") * STAY / k("wave_interval"),
    "abyssal_underlord_pit_of_malice": lambda k: 2 * k("pit_damage"),
    "alchemist_acid_spray": lambda k: k("damage") * STAY,
    "ancient_apparition_ice_vortex": lambda k: k("damage_per_second") * 4,  # until the next one
    "ancient_apparition_ice_blast": lambda k: k("AbilityDamage") + 12 * k("damage_per_second"),
    "axe_battle_hunger": lambda k: k("damage_per_second") * 5,  # until the next one
    "bane_enfeeble": lambda k: k("enfeeble_tick_damage") * 7,  # until the next one
    "bane_fiends_grip": lambda k: k("fiend_grip_damage") * k("AbilityChannelTime"),
    "batrider_firefly": lambda k: k("damage_per_second") * STAY,
    "bex_shriek": lambda k: k("damage_per_second_tooltip") * k("AbilityDuration"),
    "bex_howling_mass": lambda k: k("damage_per_second") * STAY,
    "bounty_hunter_shuriken_toss": lambda k: k("bonus_damage"),
    "bristleback_quill_spray": lambda k: k("quill_base_damage") + 2 * k("quill_stack_damage"),
    "centaur_stampede": lambda k: 0.0,
    "crystal_maiden_freezing_field": lambda k: k("damage") * STAY,  # about one explosion a second
    "dark_seer_ion_shell": lambda k: k("damage_per_second") * STAY,
    "dark_willow_bramble_maze": lambda k: k("damage_per_tick") * 5,
    "dark_willow_bedlam": lambda k: k("attack_damage") * k("roaming_duration") / 0.25 / 2,
    "dawnbreaker_fire_wreath": lambda k: 3 * k("swipe_damage"),
    "dazzle_shadow_wave": lambda k: k("damage"),
    "dazzle_poison_touch": lambda k: k("damage") * k("duration"),
    "death_prophet_exorcism": lambda k: k("average_damage") * 2 * k("AbilityDuration"),
    "disruptor_thunder_strike": lambda k: k("strike_damage") * 4,
    "disruptor_static_storm": lambda k: k("damage_max") / 2 * STAY,
    "doom_bringer_scorched_earth": lambda k: k("damage_per_second") * STAY,
    "doom_bringer_doom": lambda k: k("damage") * k("duration"),
    "dragon_knight_elder_dragon_form": lambda k: 0.0,  # it needs attacks
    "ember_spirit_flame_guard": lambda k: k("damage_per_second") * STAY,
    "enigma_malefice": lambda k: k("damage") * k("stun_instances"),
    "enigma_midnight_pulse": lambda k: k("base_damage") * STAY * 2,
    "enigma_black_hole": lambda k: k("damage") * k("duration"),
    "gyrocopter_rocket_barrage": lambda k: k("rocket_damage") * 15,  # half of the rockets
    "huskar_life_break": lambda k: 0.0,
    "jakiro_macropyre": lambda k: k("damage") * STAY,
    "juggernaut_blade_fury": lambda k: k("blade_fury_damage") * k("duration"),
    "largo_frogstomp": lambda k: k("damage_per_stomp") * STAY,
    "legion_commander_duel": lambda k: 0.0,
    "leshrac_diabolic_edict": lambda k: k("damage") * k("num_explosions") / 2,
    "lich_frost_shield": lambda k: k("damage") * STAY,
    "life_stealer_infest": lambda k: k("damage"),
    "night_stalker_crippling_fear": lambda k: k("dps") * STAY,
    "obsidian_destroyer_astral_imprisonment": lambda k: k("damage"),
    "obsidian_destroyer_objurgation": lambda k: 0.0,
    "omniknight_purification": lambda k: k("heal"),
    "phoenix_sun_ray": lambda k: k("base_damage") * STAY,
    "phoenix_supernova": lambda k: k("damage_per_sec") * STAY,
    "primal_beast_trample": lambda k: k("base_damage") * STAY,
    "primal_beast_pulverize": lambda k: k("damage") * 3,
    "pudge_dismember": lambda k: k("dismember_damage") * k("AbilityChannelTime"),
    "queenofpain_shadow_strike": lambda k: k("strike_damage") + k("duration_damage"),
    "rattletrap_battery_assault": lambda k: k("damage") * STAY / k("interval"),
    "razor_eye_of_the_storm": lambda k: k("damage") * STAY / k("strike_interval"),
    "ringmaster_impalement": lambda k: k("damage_impact"),
    "sandking_sand_storm": lambda k: k("sand_storm_damage") * STAY,
    "sandking_epicenter": lambda k: k("epicenter_damage") * STAY,
    "silencer_curse_of_the_silent": lambda k: k("application_damage") + k("damage") * k("duration"),
    "skeleton_king_hellfire_blast": lambda k: k("damage") + 2 * k("blast_dot_damage"),
    "skeleton_king_bone_guard": lambda k: 0.0,
    "snapfire_mortimer_kisses": lambda k: k("damage_per_impact") * 4,
    "snapfire_lil_shredder": lambda k: 6 * k("damage"),
    "sniper_shrapnel": lambda k: k("shrapnel_damage") * STAY,
    "tinker_march_of_the_machines": lambda k: k("damage") * 4,
    "treant_overgrowth": lambda k: k("damage") * k("duration"),
    "treant_natures_grasp": lambda k: k("damage_per_second") * STAY,
    "tusk_ice_shards": lambda k: k("shard_damage"),
    "venomancer_noxious_plague": lambda k: k("impact_damage"),
    "viper_nethertoxin": lambda k: k("min_damage") * STAY,
    "viper_viper_strike": lambda k: k("damage") * k("duration"),
    "visage_soul_assumption": lambda k: k("soul_base_damage") + 4 * k("soul_charge_damage"),
    "void_spirit_dissimilate": lambda k: k("AbilityDamage"),
    "warlock_shadow_word": lambda k: k("damage") * k("duration"),
    "witch_doctor_death_ward": lambda k: k("damage") * k("AbilityChannelTime") / 0.22 / 2,
    "witch_doctor_maledict": lambda k: k("AbilityDamage") * k("AbilityDuration") / 2,
    "invoker_cold_snap": lambda k: k("freeze_damage") * 4,
    "invoker_tornado": lambda k: k("base_damage") + k("wex_damage"),
    "invoker_chaos_meteor": lambda k: k("main_damage") * 3 + k("burn_dps") * k("burn_duration"),
    "invoker_sun_strike": lambda k: k("damage"),
    "invoker_ice_wall": lambda k: k("damage_per_second") * STAY,
    "invoker_deafening_blast": lambda k: k("damage"),
}
# Seconds of a disable under another name than DISABLE knows.
HAND_DISABLE = {
    "alchemist_unstable_concoction": "max_stun",
    "axe_berserkers_call": "duration",
    "bane_nightmare": "AbilityDuration",
    "bane_fiends_grip": "AbilityChannelTime",
    "beastmaster_primal_roar": "duration",
    "batrider_flaming_lasso": "duration",
    "chaos_knight_chaos_bolt": "stun_max",
    "crystal_maiden_frostbite": "duration",
    "disruptor_static_storm": "duration",
    "doom_bringer_doom": "duration",
    "ember_spirit_searing_chains": "duration",
    "enigma_black_hole": "duration",
    "faceless_void_chronosphere": "duration",
    "furion_sprout": "duration",
    "grimstroke_ink_creature": "latch_duration",
    "legion_commander_duel": "duration",
    "lion_impale": "duration",
    "lion_voodoo": "duration",
    "lone_druid_entangle": "entangle_duration",
    "mirana_arrow": "arrow_max_stun",
    "morphling_adaptive_strike_agi": "stun_max",
    "naga_siren_ensnare": "duration",
    "naga_siren_song_of_the_siren": "duration",
    "night_stalker_crippling_fear": "duration_day",
    "nyx_assassin_impale": "duration",
    "oracle_fortunes_end": "maximum_purge_duration",
    "pudge_dismember": "AbilityChannelTime",
    "rattletrap_hookshot": "duration",
    "shadow_shaman_voodoo": "duration",
    "shadow_shaman_shackles": "AbilityChannelTime",
    "silencer_global_silence": "AbilityDuration",
    "skywrath_mage_ancient_seal": "seal_duration",
    "death_prophet_silence": "AbilityDuration",
    "tidehunter_ravage": "duration",
    "tiny_toss": "duration",
    "treant_overgrowth": "duration",
    "vengefulspirit_magic_missile": "magic_missile_stun",
    "void_spirit_aether_remnant": "pull_duration",
    "winter_wyvern_winters_curse": "duration",
    "witch_doctor_paralyzing_cask": "hero_duration",
    "invoker_tornado": "lift_duration",
}


def values(raw: Any) -> list[float]:
    text = raw.get("value", "") if isinstance(raw, dict) else raw
    try:
        return [float(x) for x in str(text).split()]
    except ValueError:
        return []


def pick(found: dict[str, list[float]]) -> tuple[str, list[float]] | None:
    """The key with the largest number: min and max, or total and part, are the same damage."""
    return max(found.items(), key=lambda pair: max(pair[1])) if found else None


def at(row: list[float], level: int) -> float:
    return row[min(level, len(row)) - 1]


def level_value(numbers: dict[str, list[float]], level: int, key: str) -> float:
    return at(numbers[key], level)


def spell(name: str, block: dict[str, Any], levels: int) -> dict[str, Any] | None:
    keys = {
        **{k: v for k, v in block.items() if k.startswith("Ability")},
        **block.get("AbilityValues", {}),
    }
    numbers = {k: row for k, v in keys.items() if (row := values(v)) and max(row) > 0}
    cooldown = numbers.get("AbilityCooldown") or numbers.get("AbilityChargeRestoreTime")
    if "AbilityChargeRestoreTime" in numbers:
        cooldown = numbers["AbilityChargeRestoreTime"]
    if not cooldown:
        return None
    flow = pick(
        {
            k: r
            for k, r in numbers.items()
            if PER_SECOND.search(k) and not re.search("pct|bonus|creep|build", k)
        }
    )
    flat = pick({k: r for k, r in numbers.items() if FLAT.search(k) and not NOT_DAMAGE.search(k)})
    lasts = pick({k: r for k, r in numbers.items() if DURATION.match(k)})
    every = pick({k: r for k, r in numbers.items() if INTERVAL.match(k)})
    damage, used = [0.0] * levels, []
    if flow and lasts:
        ticks = every[1] if every and "tick" in flow[0] else [1.0]
        damage = [at(flow[1], n) * at(lasts[1], n) / at(ticks, n) for n in range(1, levels + 1)]
        used += [flow[0], lasts[0]]
    if flat and not (flow and flat[0] == flow[0]):
        damage = [d + at(flat[1], n) for n, d in enumerate(damage, 1)]
        used.append(flat[0])
    if name in HAND:
        ranks = range(1, levels + 1)
        damage = [HAND[name](partial(level_value, numbers, n)) for n in ranks]
        used = ["by hand"]
    hold = pick({k: r for k, r in numbers.items() if DISABLE.search(k) and "self" not in k})
    if name in HAND_DISABLE:
        hold = (HAND_DISABLE[name], numbers[HAND_DISABLE[name]])
    if not used and not hold:
        return None
    disable = {"disable": [at(hold[1], n) for n in range(1, levels + 1)]} if hold else {}
    used += [hold[0]] if hold else []
    return {
        "damage": damage,
        **disable,
        "cooldown": [at(cooldown, n) for n in range(1, levels + 1)],
        "keys": used,
    }


def hero_spells(hero: dict[str, Any]) -> dict[str, Any]:
    own = [hero.get(f"Ability{i}") for i in range(1, 26)]
    out = {}
    for name, block in hero.get("AbilityDefinitions", {}).items():
        behavior = block.get("AbilityBehavior", "") if isinstance(block, dict) else "HIDDEN"
        words = {w.strip().removeprefix("DOTA_ABILITY_BEHAVIOR_") for w in behavior.split("|")}
        # Invoker makes hidden spells from orbs.
        if name.startswith("invoker_") and name in HAND:
            words.discard("HIDDEN")
        if name not in own or name in WRONG or words & SKIP_BEHAVIOR:
            continue
        if block.get("IsGrantedByScepter") == "1" or block.get("IsGrantedByShard") == "1":
            continue
        ultimate = "ULTIMATE" in block.get("AbilityType", "")
        found = spell(name, block, 3 if ultimate else 4)
        out[name] = {"ultimate": ultimate, **(found or {"damage": None})}
    return out


def read_files(folder: Path | None) -> list[str]:
    if folder:
        return [p.read_text("utf-8-sig") for p in sorted(folder.glob("npc_dota_hero_*.txt"))]
    require_patch(PATCH, "master")
    index = download("scripts/npc/npc_heroes.txt", "master").decode("utf-8-sig")
    paths = re.findall(r'^#base\s+"([^"]+)"', index, re.MULTILINE)
    with ThreadPoolExecutor(8) as pool:
        return [
            raw.decode("utf-8-sig")
            for raw in pool.map(lambda p: download(f"scripts/npc/{p}", "master"), paths)
        ]


def main() -> None:
    texts = read_files(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
    known = json.loads((ROOT / f"data/heroes_{PATCH}.json").read_text("utf-8"))
    heroes = {}
    for text in texts:
        for name, block in parse_kv(text)[0]["DOTAHeroes"].items():
            short = name.removeprefix("npc_dota_hero_")
            if short in known and isinstance(block, dict):
                heroes[short] = hero_spells(block)
    if missing := set(known) - set(heroes):
        raise SystemExit(f"no file for {sorted(missing)}")
    out = ROOT / "research/raw" / f"hero_spells_{PATCH}.json"
    rows = [f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in sorted(heroes.items())]
    out.write_text("{\n" + ",\n".join(rows) + "\n}\n", encoding="utf-8")
    print(f"{len(heroes)} heroes -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
