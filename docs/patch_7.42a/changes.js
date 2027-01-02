var PATCH_CHANGES = {
 "previous": "7.41e",
 "current": "7.42a",
 "items": [
  {
   "id": "item_overwhelming_blink",
   "name": "Overwhelming Blink",
   "cost_before": 6800,
   "cost_after": 6800,
   "published": 84.06,
   "before": 112.4,
   "after": 105.75,
   "by_model": 28.34,
   "by_item": -3.7,
   "by_price": -2.94,
   "by_valve": -6.64,
   "melee": -6.64,
   "ranged": -6.64,
   "why_model": [
    "An effect in an area reaches an average group of 1.5 heroes, as every aura does. It was one hero.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "The damage counts all intellect or all strength of the hero, not only what the item gives.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "movement_slow 50 -> 35",
    "attack_slow 50 -> 70",
    "duration 6 -> 4.5"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_swift_blink",
   "name": "Swift Blink",
   "cost_before": 6800,
   "cost_after": 6800,
   "published": 87.25,
   "before": 72.56,
   "after": 72.56,
   "by_model": -14.7,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "A percent of speed, of attack speed or of maximum health. The published page counted it as plain units."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_arcane_blink",
   "name": "Arcane Blink",
   "cost_before": 6800,
   "cost_after": 6800,
   "published": 148.9,
   "before": 135.05,
   "after": 135.51,
   "by_model": -13.85,
   "by_item": 0.0,
   "by_price": 0.46,
   "by_valve": 0.46,
   "melee": 0.46,
   "ranged": 0.46,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_blades_of_attack",
   "name": "Blades of Attack",
   "cost_before": 450,
   "cost_after": 450,
   "published": 100.0,
   "before": 133.33,
   "after": 133.33,
   "by_model": 33.33,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_broadsword",
   "name": "Broadsword",
   "cost_before": 1000,
   "cost_after": 1000,
   "published": 75.0,
   "before": 100.0,
   "after": 100.0,
   "by_model": 25.0,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_chainmail",
   "name": "Chainmail",
   "cost_before": 500,
   "cost_after": 500,
   "published": 100.0,
   "before": 108.57,
   "after": 108.57,
   "by_model": 8.57,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_splintmail",
   "name": "Splintmail",
   "cost_before": 950,
   "cost_after": 950,
   "published": 92.11,
   "before": 100.0,
   "after": 100.0,
   "by_model": 7.89,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_claymore",
   "name": "Claymore",
   "cost_before": 1350,
   "cost_after": 1350,
   "published": 74.07,
   "before": 98.77,
   "after": 98.77,
   "by_model": 24.69,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_helm_of_iron_will",
   "name": "Helm of Iron Will",
   "cost_before": 975,
   "cost_after": 975,
   "published": 108.72,
   "before": 119.5,
   "after": 119.5,
   "by_model": 10.78,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_mithril_hammer",
   "name": "Mithril Hammer",
   "cost_before": 1600,
   "cost_after": 1600,
   "published": 75.0,
   "before": 100.0,
   "after": 100.0,
   "by_model": 25.0,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_platemail",
   "name": "Platemail",
   "cost_before": 1400,
   "cost_after": 1400,
   "published": 89.29,
   "before": 96.94,
   "after": 96.94,
   "by_model": 7.65,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_faerie_fire",
   "name": "Faerie Fire",
   "cost_before": 65,
   "cost_after": 65,
   "published": 153.85,
   "before": 205.13,
   "after": 205.13,
   "by_model": 51.28,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_infused_raindrop",
   "name": "Infused Raindrops",
   "cost_before": 225,
   "cost_after": 225,
   "published": 88.89,
   "before": 142.22,
   "after": 106.67,
   "by_model": 53.33,
   "by_item": -35.56,
   "by_price": 0.0,
   "by_valve": -35.56,
   "melee": -35.56,
   "ranged": -35.56,
   "why_model": [
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask."
   ],
   "why_item": [
    "mana_regen 0.8 -> 0.6"
   ],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_ring_of_protection",
   "name": "Ring of Protection",
   "cost_before": 175,
   "cost_after": 175,
   "published": 142.86,
   "before": 155.1,
   "after": 155.1,
   "by_model": 12.24,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_gauntlets",
   "name": "Gauntlets of Strength",
   "cost_before": 140,
   "cost_after": 140,
   "published": 214.29,
   "before": 273.63,
   "after": 256.49,
   "by_model": 59.35,
   "by_item": 0.0,
   "by_price": -17.14,
   "by_valve": -17.14,
   "melee": -17.14,
   "ranged": -17.14,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_slippers",
   "name": "Slippers of Agility",
   "cost_before": 140,
   "cost_after": 140,
   "published": 214.29,
   "before": 159.19,
   "after": 159.19,
   "by_model": -55.09,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_mantle",
   "name": "Mantle of Intelligence",
   "cost_before": 140,
   "cost_after": 140,
   "published": 214.29,
   "before": 186.47,
   "after": 189.15,
   "by_model": -27.81,
   "by_item": 0.0,
   "by_price": 2.68,
   "by_valve": 2.68,
   "melee": 2.68,
   "ranged": 2.68,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_branches",
   "name": "Iron Branch",
   "cost_before": 55,
   "cost_after": 55,
   "published": 181.82,
   "before": 525.46,
   "after": 513.19,
   "by_model": 343.65,
   "by_item": 0.0,
   "by_price": -12.27,
   "by_valve": -12.27,
   "melee": -12.27,
   "ranged": -12.27,
   "why_model": [
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_belt_of_strength",
   "name": "Belt of Strength",
   "cost_before": 450,
   "cost_after": 450,
   "published": 133.33,
   "before": 170.26,
   "after": 159.59,
   "by_model": 36.93,
   "by_item": 0.0,
   "by_price": -10.67,
   "by_valve": -10.67,
   "melee": -10.67,
   "ranged": -10.67,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_boots_of_elves",
   "name": "Band of Elvenskin",
   "cost_before": 450,
   "cost_after": 450,
   "published": 133.33,
   "before": 99.05,
   "after": 99.05,
   "by_model": -34.28,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_robe",
   "name": "Robe of the Magi",
   "cost_before": 450,
   "cost_after": 450,
   "published": 133.33,
   "before": 116.03,
   "after": 117.69,
   "by_model": -17.31,
   "by_item": 0.0,
   "by_price": 1.67,
   "by_valve": 1.67,
   "melee": 1.67,
   "ranged": 1.67,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_circlet",
   "name": "Circlet",
   "cost_before": 155,
   "cost_after": 155,
   "published": 129.03,
   "before": 372.91,
   "after": 364.2,
   "by_model": 243.88,
   "by_item": 0.0,
   "by_price": -8.71,
   "by_valve": -8.71,
   "melee": -8.71,
   "ranged": -8.71,
   "why_model": [
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_crown",
   "name": "Crown",
   "cost_before": 450,
   "cost_after": 450,
   "published": 88.89,
   "before": 256.89,
   "after": 250.89,
   "by_model": 168.0,
   "by_item": 0.0,
   "by_price": -6.0,
   "by_valve": -6.0,
   "melee": -6.0,
   "ranged": -6.0,
   "why_model": [
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_diadem",
   "name": "Diadem",
   "cost_before": 1000,
   "cost_after": 1000,
   "published": 60.0,
   "before": 173.4,
   "after": 169.35,
   "by_model": 113.4,
   "by_item": 0.0,
   "by_price": -4.05,
   "by_valve": -4.05,
   "melee": -4.05,
   "ranged": -4.05,
   "why_model": [
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_ogre_axe",
   "name": "Ogre Axe",
   "cost_before": 1000,
   "cost_after": 1000,
   "published": 100.0,
   "before": 127.7,
   "after": 119.7,
   "by_model": 27.7,
   "by_item": 0.0,
   "by_price": -8.0,
   "by_valve": -8.0,
   "melee": -8.0,
   "ranged": -8.0,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_blade_of_alacrity",
   "name": "Blade of Alacrity",
   "cost_before": 1000,
   "cost_after": 1000,
   "published": 100.0,
   "before": 74.29,
   "after": 74.29,
   "by_model": -25.71,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_staff_of_wizardry",
   "name": "Staff of Wizardry",
   "cost_before": 1000,
   "cost_after": 1000,
   "published": 100.0,
   "before": 87.02,
   "after": 88.27,
   "by_model": -12.98,
   "by_item": 0.0,
   "by_price": 1.25,
   "by_valve": 1.25,
   "melee": 1.25,
   "ranged": 1.25,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_ultimate_orb",
   "name": "Ultimate Orb",
   "cost_before": 2800,
   "cost_after": 2800,
   "published": 53.57,
   "before": 154.82,
   "after": 151.21,
   "by_model": 101.25,
   "by_item": 0.0,
   "by_price": -3.62,
   "by_valve": -3.62,
   "melee": -3.62,
   "ranged": -3.62,
   "why_model": [
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_gloves",
   "name": "Gloves of Haste",
   "cost_before": 450,
   "cost_after": 450,
   "published": 100.0,
   "before": 126.98,
   "after": 126.98,
   "by_model": 26.98,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_blitz_knuckles",
   "name": "Blitz Knuckles",
   "cost_before": 1000,
   "cost_after": 1000,
   "published": 78.75,
   "before": 100.0,
   "after": 100.0,
   "by_model": 21.25,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_ring_of_regen",
   "name": "Ring of Regen",
   "cost_before": 175,
   "cost_after": 175,
   "published": 100.0,
   "before": 111.11,
   "after": 111.11,
   "by_model": 11.11,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_sobi_mask",
   "name": "Sage's Mask",
   "cost_before": 175,
   "cost_after": 175,
   "published": 100.0,
   "before": 160.0,
   "after": 160.0,
   "by_model": 60.0,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_magic_stick",
   "name": "Magic Stick",
   "cost_before": 200,
   "cost_after": 200,
   "published": 195.09,
   "before": 173.61,
   "after": 173.61,
   "by_model": -21.48,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "One use in 240 seconds for both items, as in matches, and every use as a full store of charges. It was a guess of charges per second.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_magic_wand",
   "name": "Magic Wand",
   "cost_before": 460,
   "cost_after": 460,
   "published": 150.04,
   "before": 339.45,
   "after": 335.05,
   "by_model": 189.41,
   "by_item": 0.0,
   "by_price": -4.4,
   "by_valve": -4.4,
   "melee": -4.4,
   "ranged": -4.4,
   "why_model": [
    "One use in 240 seconds for both items, as in matches, and every use as a full store of charges. It was a guess of charges per second.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_ghost",
   "name": "Ghost Scepter",
   "cost_before": 1500,
   "cost_after": 1500,
   "published": 119.7,
   "before": 108.88,
   "after": 106.63,
   "by_model": -10.82,
   "by_item": 0.0,
   "by_price": -2.25,
   "by_valve": -2.25,
   "melee": -2.25,
   "ranged": -2.25,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "The ghost form is full evasion for its share of the time, minus a disarm of the owner. It was the whole price of Ghost Scepter."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_enchanted_mango",
   "name": "Enchanted Mango",
   "cost_before": 65,
   "cost_after": 65,
   "published": 86.15,
   "before": 95.73,
   "after": 95.73,
   "by_model": 9.57,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_phase_boots",
   "name": "Phase Boots",
   "cost_before": 1450,
   "cost_after": 1450,
   "published": 130.99,
   "before": 151.64,
   "after": 151.96,
   "by_model": 20.66,
   "by_item": 0.31,
   "by_price": 0.0,
   "by_valve": 0.31,
   "melee": -9.96,
   "ranged": 9.96,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "The active speed is a percent, the published page counted it as plain units."
   ],
   "why_item": [
    "bonus_movement_speed_ranged - -> 45",
    "bonus_movement_speed_melee - -> 55",
    "bonus_damage - -> 15",
    "bonus_movement_speed 50 -> -",
    "bonus_damage_melee 18 -> -",
    "bonus_damage_range 12 -> -"
   ],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_demon_edge",
   "name": "Demon Edge",
   "cost_before": 2200,
   "cost_after": 2200,
   "published": 90.91,
   "before": 121.21,
   "after": 121.21,
   "by_model": 30.3,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_eagle",
   "name": "Eaglesong",
   "cost_before": 2800,
   "cost_after": 2800,
   "published": 89.29,
   "before": 66.33,
   "after": 66.33,
   "by_model": -22.96,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_reaver",
   "name": "Reaver",
   "cost_before": 2800,
   "cost_after": 2800,
   "published": 89.29,
   "before": 114.01,
   "after": 106.87,
   "by_model": 24.73,
   "by_item": 0.0,
   "by_price": -7.14,
   "by_valve": -7.14,
   "melee": -7.14,
   "ranged": -7.14,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_relic",
   "name": "Sacred Relic",
   "cost_before": 3400,
   "cost_after": 3400,
   "published": 80.88,
   "before": 107.84,
   "after": 107.84,
   "by_model": 26.96,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_hyperstone",
   "name": "Hyperstone",
   "cost_before": 2000,
   "cost_after": 2000,
   "published": 67.5,
   "before": 85.71,
   "after": 85.71,
   "by_model": 18.21,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_ring_of_health",
   "name": "Ring of Health",
   "cost_before": 700,
   "cost_after": 700,
   "published": 90.0,
   "before": 100.0,
   "after": 100.0,
   "by_model": 10.0,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_ring_of_tarrasque",
   "name": "Ring of Tarrasque",
   "cost_before": 1700,
   "cost_after": 1700,
   "published": 98.82,
   "before": 109.8,
   "after": 109.8,
   "by_model": 10.98,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_void_stone",
   "name": "Void Stone",
   "cost_before": 700,
   "cost_after": 700,
   "published": 62.5,
   "before": 100.0,
   "after": 100.0,
   "by_model": 37.5,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_tiara_of_selemene",
   "name": "Tiara of Selemene",
   "cost_before": 1700,
   "cost_after": 1700,
   "published": 88.24,
   "before": 141.18,
   "after": 117.65,
   "by_model": 52.94,
   "by_item": -23.53,
   "by_price": 0.0,
   "by_valve": -23.53,
   "melee": -23.53,
   "ranged": -23.53,
   "why_model": [
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask."
   ],
   "why_item": [
    "bonus_mana_regen 6 -> 5"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_mystic_staff",
   "name": "Mystic Staff",
   "cost_before": 2800,
   "cost_after": 2800,
   "published": 89.29,
   "before": 77.7,
   "after": 78.81,
   "by_model": -11.59,
   "by_item": 0.0,
   "by_price": 1.12,
   "by_valve": 1.12,
   "melee": 1.12,
   "ranged": 1.12,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_power_treads",
   "name": "Power Treads",
   "cost_before": 1400,
   "cost_after": 1400,
   "published": 151.29,
   "before": 189.68,
   "after": 187.29,
   "by_model": 38.39,
   "by_item": 0.0,
   "by_price": -2.39,
   "by_valve": -2.39,
   "melee": -4.04,
   "ranged": -0.84,
   "why_model": [
    "The owner picks the primary attribute of the hero. It was strength for every hero.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "primary_attribute flat 138.74 -> 135.40 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_phylactery",
   "name": "Phylactery",
   "cost_before": 2600,
   "cost_after": 2600,
   "published": 113.0,
   "before": 195.41,
   "after": 192.69,
   "by_model": 82.41,
   "by_item": -1.16,
   "by_price": -1.56,
   "by_valve": -2.72,
   "melee": -2.72,
   "ranged": -2.72,
   "why_model": [
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "The damage or the healing of a use is divided by its cooldown. It was counted once in full.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "AbilityCooldown 9 -> 8",
    "slow 30 -> 40",
    "bonus_spell_damage 150 -> 130",
    "slow_duration 3 -> 2",
    "haste - -> 0",
    "haste_duration - -> 0",
    "bonus_heal - -> 0"
   ],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_hand_of_midas",
   "name": "Hand of Midas",
   "cost_before": 2200,
   "cost_after": 2200,
   "published": 162.12,
   "before": 134.73,
   "after": 134.73,
   "by_model": -27.4,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "The usual gold of the creep is lost, 50. The charge at the start is one more use. The model counted neither. The charges work for 1400 seconds, as in matches, not 1500.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_oblivion_staff",
   "name": "Oblivion Staff",
   "cost_before": 1625,
   "cost_after": 1625,
   "published": 129.23,
   "before": 145.86,
   "after": 146.63,
   "by_model": 16.63,
   "by_item": 0.0,
   "by_price": 0.77,
   "by_valve": 0.77,
   "melee": 0.77,
   "ranged": 0.77,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_witch_blade",
   "name": "Witch Blade",
   "cost_before": 2775,
   "cost_after": 2775,
   "published": 128.53,
   "before": 203.52,
   "after": 204.06,
   "by_model": 74.99,
   "by_item": 0.0,
   "by_price": 0.54,
   "by_valve": 0.54,
   "melee": 0.54,
   "ranged": 0.54,
   "why_model": [
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "The damage counts all intellect or all strength of the hero, not only what the item gives.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_pers",
   "name": "Perseverance",
   "cost_before": 1400,
   "cost_after": 1400,
   "published": 95.18,
   "before": 125.4,
   "after": 125.4,
   "by_model": 30.22,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_bracer",
   "name": "Bracer",
   "cost_before": 505,
   "cost_after": 505,
   "published": 238.61,
   "before": 253.02,
   "after": 245.6,
   "by_model": 14.41,
   "by_item": 0.0,
   "by_price": -7.43,
   "by_valve": -7.43,
   "melee": -7.43,
   "ranged": -7.43,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)",
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_wraith_band",
   "name": "Wraith Band",
   "cost_before": 505,
   "cost_after": 505,
   "published": 248.27,
   "before": 239.57,
   "after": 259.52,
   "by_model": -8.7,
   "by_item": 22.63,
   "by_price": -2.67,
   "by_valve": 19.96,
   "melee": 19.96,
   "ranged": 19.96,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "bonus_attack_speed 6 -> 10"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)",
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_null_talisman",
   "name": "Null Talisman",
   "cost_before": 505,
   "cost_after": 505,
   "published": 242.55,
   "before": 255.13,
   "after": 281.45,
   "by_model": 12.58,
   "by_item": 28.25,
   "by_price": -1.93,
   "by_valve": 26.32,
   "melee": 27.16,
   "ranged": 25.53,
   "why_model": [
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "bonus_mana - -> 60",
    "bonus_max_mana_percentage 3 -> -"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)",
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_mekansm",
   "name": "Mekansm",
   "cost_before": 1775,
   "cost_after": 1775,
   "published": 109.15,
   "before": 103.96,
   "after": 103.96,
   "by_model": -5.2,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail."
   ],
   "why_item": [
    "add_nostack_debuff - -> 1"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_vladmir",
   "name": "Vladmir's Offering",
   "cost_before": 2200,
   "cost_after": 2200,
   "published": 239.2,
   "before": 230.22,
   "after": 227.14,
   "by_model": -8.98,
   "by_item": -3.08,
   "by_price": 0.0,
   "by_valve": -3.08,
   "melee": -3.08,
   "ranged": -3.08,
   "why_model": [
    "The aura adds a percent of the main attack damage: the base and the attributes. The flat damage of items was counted too.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "armor 1 -> 2",
    "armor_aura 2 -> 1",
    "lifesteal_self 0 -> -",
    "damage_self 0 -> -"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_buckler",
   "name": "Buckler",
   "cost_before": 425,
   "cost_after": 425,
   "published": 117.65,
   "before": 127.73,
   "after": 111.76,
   "by_model": 10.08,
   "by_item": -15.97,
   "by_price": 0.0,
   "by_valve": -15.97,
   "melee": -15.97,
   "ranged": -15.97,
   "why_model": [
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail."
   ],
   "why_item": [
    "armor 1 -> 2",
    "bonus_aoe_armor 2 -> 1"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_ring_of_basilius",
   "name": "Ring of Basilius",
   "cost_before": 425,
   "cost_after": 425,
   "published": 102.94,
   "before": 164.71,
   "after": 164.71,
   "by_model": 61.76,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_holy_locket",
   "name": "Holy Locket",
   "cost_before": 2250,
   "cost_after": 2250,
   "published": 86.22,
   "before": 132.14,
   "after": 130.04,
   "by_model": 45.91,
   "by_item": 0.0,
   "by_price": -2.1,
   "by_valve": -2.1,
   "melee": -2.1,
   "ranged": -2.1,
   "why_model": [
    "A charge comes every few seconds, health and mana are priced as regeneration. The page counted a share of one full stack, and mana as health. The healing of the owner is measured: 5.5 a second, the guess was 20.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_pipe",
   "name": "Pipe of Insight",
   "cost_before": 3725,
   "cost_after": 3725,
   "published": 118.39,
   "before": 104.38,
   "after": 104.98,
   "by_model": -14.01,
   "by_item": 0.59,
   "by_price": 0.0,
   "by_valve": 0.59,
   "melee": 0.59,
   "ranged": 0.59,
   "why_model": [
    "A point of barrier costs as the part of the damage that it stops: attacks, spells or all of it, measured in matches. It was a guess of half a point of health for every barrier.",
    "An effect in an area reaches an average group of 1.5 heroes, as every aura does. It was one hero.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "The barrier works for its duration after a cast. The published page counted it as permanent."
   ],
   "why_item": [
    "AbilityCooldown 60 -> 50"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_urn_of_shadows",
   "name": "Urn of Shadows",
   "cost_before": 825,
   "cost_after": 875,
   "published": 116.85,
   "before": 180.09,
   "after": 168.25,
   "by_model": 63.24,
   "by_item": -10.29,
   "by_price": -1.54,
   "by_valve": -11.83,
   "melee": -11.83,
   "ranged": -11.84,
   "why_model": [
    "In matches the charges go more often to enemies: 0.4 for allies. It was half.",
    "Measured in matches: a charge is spent on 6 to 10 percent of the cooldowns. The old 0.3 was a guess.",
    "The damage or the healing of a use is divided by its cooldown. It was counted once in full.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "cost 825 -> 875"
   ],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_headdress",
   "name": "Headdress",
   "cost_before": 425,
   "cost_after": 425,
   "published": 115.29,
   "before": 128.1,
   "after": 128.1,
   "by_model": 12.81,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_sheepstick",
   "name": "Scythe of Vyse",
   "cost_before": 5200,
   "cost_after": 5200,
   "published": 122.64,
   "before": 139.84,
   "after": 140.56,
   "by_model": 17.2,
   "by_item": 0.0,
   "by_price": 0.72,
   "by_valve": 0.72,
   "melee": 0.72,
   "ranged": 0.72,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_orchid",
   "name": "Orchid Malevolence",
   "cost_before": 3275,
   "cost_after": 3275,
   "published": 153.49,
   "before": 169.25,
   "after": 169.71,
   "by_model": 15.76,
   "by_item": 0.0,
   "by_price": 0.46,
   "by_valve": 0.46,
   "melee": 0.46,
   "ranged": 0.46,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "bonus_health_regen 0 -> -"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_bloodthorn",
   "name": "Bloodthorn",
   "cost_before": 6400,
   "cost_after": 6250,
   "published": 141.86,
   "before": 179.43,
   "after": 158.63,
   "by_model": 37.56,
   "by_item": -21.29,
   "by_price": 0.5,
   "by_valve": -20.79,
   "melee": -20.96,
   "ranged": -20.64,
   "why_model": [
    "Priced as one percent of the spell damage of an average hero. It was the price of spell lifesteal.",
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Pierce reads passive_proc_damage, and the bonus damage under Soul Rend counts in both patches. The published page took one for the other.",
    "The debuff on spell damage comes with every attack. The published page tied it to the cooldown of Soul Rend."
   ],
   "why_item": [
    "cost 6400 -> 6250",
    "proc_damage_creeps 25 -> 20",
    "bonus_health_regen 0 -> -",
    "passive_proc_damage 60 -> -",
    "proc_chance 40 -> -"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_echo_sabre",
   "name": "Echo Sabre",
   "cost_before": 2700,
   "cost_after": 2700,
   "published": 143.49,
   "before": 168.13,
   "after": 163.68,
   "by_model": 24.64,
   "by_item": 0.0,
   "by_price": -4.44,
   "by_valve": -4.44,
   "melee": -4.44,
   "ranged": -4.44,
   "why_model": [
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "Echo Strike is for melee heroes only, the attack speed of Hurricane Pike for ranged ones, illusions of ranged heroes deal less damage. Every hero got the better number.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Echo Strike is one more attack per cooldown, in attack speed. It was a guess of 20 attack speed.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "A share of the cooldowns that players use stands on every cast of a player, and never on what starts by itself.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_cyclone",
   "name": "Eul's Scepter of Divinity",
   "cost_before": 2600,
   "cost_after": 2600,
   "published": 87.09,
   "before": 108.64,
   "after": 109.12,
   "by_model": 21.55,
   "by_item": 0.0,
   "by_price": 0.48,
   "by_valve": 0.48,
   "melee": 0.48,
   "ranged": 0.48,
   "why_model": [
    "The damage at the end of the cyclone has a price. It had none.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_wind_waker",
   "name": "Wind Waker",
   "cost_before": 6800,
   "cost_after": 6800,
   "published": 74.15,
   "before": 84.68,
   "after": 84.51,
   "by_model": 10.53,
   "by_item": -0.82,
   "by_price": 0.64,
   "by_valve": -0.17,
   "melee": -0.17,
   "ranged": -0.17,
   "why_model": [
    "The damage at the end of the cyclone has a price. It had none.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "bonus_movement_speed 30 -> 25"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_aether_lens",
   "name": "Aether Lens",
   "cost_before": 2275,
   "cost_after": 2100,
   "published": 100.0,
   "before": 86.15,
   "after": 93.33,
   "by_model": -13.85,
   "by_item": 7.18,
   "by_price": 0.0,
   "by_valve": 7.18,
   "melee": 7.18,
   "ranged": 7.18,
   "why_model": [
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Cast range has no price now. It was the rest of Aether Lens, so any edit of that item moved it."
   ],
   "why_item": [
    "cost 2275 -> 2100",
    "cast_range_bonus 225 -> 200"
   ],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_force_staff",
   "name": "Force Staff",
   "cost_before": 2200,
   "cost_after": 2200,
   "published": 128.41,
   "before": 122.51,
   "after": 123.08,
   "by_model": -5.9,
   "by_item": 0.0,
   "by_price": 0.57,
   "by_valve": 0.57,
   "melee": 0.57,
   "ranged": 0.57,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_hurricane_pike",
   "name": "Hurricane Pike",
   "cost_before": 4450,
   "cost_after": 4550,
   "published": 165.6,
   "before": 152.51,
   "after": 146.93,
   "by_model": -13.09,
   "by_item": -3.35,
   "by_price": -2.23,
   "by_valve": -5.58,
   "melee": -5.5,
   "ranged": -5.65,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Echo Strike is for melee heroes only, the attack speed of Hurricane Pike for ranged ones, illusions of ranged heroes deal less damage. Every hero got the better number.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "cost 4450 -> 4550"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)",
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_dagon",
   "name": "Dagon",
   "cost_before": 3000,
   "cost_after": 3000,
   "published": 91.61,
   "before": 136.11,
   "after": 134.76,
   "by_model": 44.5,
   "by_item": 0.0,
   "by_price": -1.35,
   "by_valve": -1.35,
   "melee": -1.35,
   "ranged": -1.35,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Cast range has no price now. It was the rest of Aether Lens, so any edit of that item moved it."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_dagon_2",
   "name": "Dagon 2",
   "cost_before": 4100,
   "cost_after": 4100,
   "published": 75.09,
   "before": 113.83,
   "after": 112.67,
   "by_model": 38.74,
   "by_item": 0.0,
   "by_price": -1.15,
   "by_valve": -1.15,
   "melee": -1.15,
   "ranged": -1.15,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Cast range has no price now. It was the rest of Aether Lens, so any edit of that item moved it."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_dagon_3",
   "name": "Dagon 3",
   "cost_before": 5200,
   "cost_after": 5200,
   "published": 65.65,
   "before": 101.93,
   "after": 100.89,
   "by_model": 36.28,
   "by_item": 0.0,
   "by_price": -1.04,
   "by_valve": -1.04,
   "melee": -1.04,
   "ranged": -1.04,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Cast range has no price now. It was the rest of Aether Lens, so any edit of that item moved it."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_dagon_4",
   "name": "Dagon 4",
   "cost_before": 6300,
   "cost_after": 6300,
   "published": 59.63,
   "before": 95.37,
   "after": 94.4,
   "by_model": 35.74,
   "by_item": 0.0,
   "by_price": -0.96,
   "by_valve": -0.96,
   "melee": -0.96,
   "ranged": -0.96,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Cast range has no price now. It was the rest of Aether Lens, so any edit of that item moved it."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_dagon_5",
   "name": "Dagon 5",
   "cost_before": 7400,
   "cost_after": 7400,
   "published": 55.57,
   "before": 92.38,
   "after": 91.47,
   "by_model": 36.81,
   "by_item": 0.0,
   "by_price": -0.91,
   "by_valve": -0.91,
   "melee": -0.91,
   "ranged": -0.91,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Cast range has no price now. It was the rest of Aether Lens, so any edit of that item moved it."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_ultimate_scepter",
   "name": "Aghanim's Scepter",
   "cost_before": 4200,
   "cost_after": 4200,
   "published": 98.81,
   "before": 98.81,
   "after": 97.2,
   "by_model": 0.0,
   "by_item": 0.0,
   "by_price": -1.61,
   "by_valve": -1.61,
   "melee": -1.61,
   "ranged": -1.61,
   "why_model": [],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_refresher",
   "name": "Refresher Orb",
   "cost_before": 5000,
   "cost_after": 5000,
   "published": 74.2,
   "before": 99.56,
   "after": 99.56,
   "by_model": 25.36,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_assault",
   "name": "Assault Cuirass",
   "cost_before": 5125,
   "cost_after": 5125,
   "published": 93.9,
   "before": 108.01,
   "after": 108.01,
   "by_model": 14.11,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced as armor. It was the whole Blight Stone."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_heart",
   "name": "Heart of Tarrasque",
   "cost_before": 5200,
   "cost_after": 5300,
   "published": 115.96,
   "before": 230.18,
   "after": 219.8,
   "by_model": 114.22,
   "by_item": -4.34,
   "by_price": -6.04,
   "by_valve": -10.38,
   "melee": -10.76,
   "ranged": -10.03,
   "why_model": [
    "30 percent of the health of the owner. It was one number of health for every owner.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "A percent of speed, of attack speed or of maximum health. The published page counted it as plain units."
   ],
   "why_item": [
    "cost 5200 -> 5300"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_black_king_bar",
   "name": "Black King Bar",
   "cost_before": 4050,
   "cost_after": 4050,
   "published": 105.18,
   "before": 118.25,
   "after": 116.28,
   "by_model": 13.07,
   "by_item": 0.0,
   "by_price": -1.98,
   "by_valve": -1.98,
   "melee": -1.98,
   "ranged": -1.98,
   "why_model": [
    "The duration of the second use, 8 s. It was the first and longest one, in matches the mean is 7.7 s.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_shivas_guard",
   "name": "Shiva's Guard",
   "cost_before": 4500,
   "cost_after": 4500,
   "published": 157.4,
   "before": 142.28,
   "after": 132.27,
   "by_model": -15.12,
   "by_item": -10.01,
   "by_price": 0.0,
   "by_valve": -10.01,
   "melee": -10.01,
   "ranged": -10.01,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "A share of the cooldowns that players use stands on every cast of a player, and never on what starts by itself.",
    "The damage or the healing of a use is divided by its cooldown. It was counted once in full.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "bonus_aoe 75 -> 60",
    "blast_damage 260 -> 225",
    "blast_movement_speed -40 -> -30",
    "blast_radius 825 -> 840"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_bloodstone",
   "name": "Bloodstone",
   "cost_before": 4700,
   "cost_after": 4700,
   "published": 143.4,
   "before": 143.94,
   "after": 142.95,
   "by_model": 0.54,
   "by_item": -1.39,
   "by_price": 0.4,
   "by_valve": -0.99,
   "melee": -0.99,
   "ranged": -0.99,
   "why_model": [
    "Priced as one percent of the spell damage of an average hero. It was the price of spell lifesteal.",
    "An effect in an area reaches an average group of 1.5 heroes, as every aura does. It was one hero.",
    "Bloodpact is priced as spell lifesteal for its time, as the active lifesteal of Satanic. It had no price.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "AbilityCooldown 35 -> 30",
    "spell_lifesteal_while_active 60 -> 70",
    "aura_spell_vulnerability 10 -> 8"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_sphere",
   "name": "Linken's Sphere",
   "cost_before": 4800,
   "cost_after": 4800,
   "published": 81.12,
   "before": 152.82,
   "after": 156.45,
   "by_model": 71.69,
   "by_item": 6.02,
   "by_price": -2.39,
   "by_valve": 3.63,
   "melee": 3.62,
   "ranged": 3.64,
   "why_model": [
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "The barrier belongs to an item upgrade that is not in the game."
   ],
   "why_item": [
    "bonus_all_stats 16 -> 17"
   ],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_lotus_orb",
   "name": "Lotus Orb",
   "cost_before": 3850,
   "cost_after": 3850,
   "published": 116.27,
   "before": 123.85,
   "after": 123.85,
   "by_model": 7.58,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Echo Shell has no price now, as the block of Linken's Sphere. It was a share of a full disable, a guess for this item.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_meteor_hammer",
   "name": "Meteor Hammer",
   "cost_before": 2850,
   "cost_after": 2750,
   "published": 165.57,
   "before": 171.96,
   "after": 164.63,
   "by_model": 6.38,
   "by_item": -6.59,
   "by_price": -0.75,
   "by_valve": -7.33,
   "melee": -6.24,
   "ranged": -8.36,
   "why_model": [
    "Priced as one percent of the spell damage of an average hero. It was the price of spell lifesteal.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "A share of the cooldowns that players use stands on every cast of a player, and never on what starts by itself.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "cost 2850 -> 2750",
    "bonus_intellect 24 -> 22",
    "spell_amp 10 -> 6",
    "mana_regen_multiplier 25 -> 20",
    "burn_dps_units 50 -> 60",
    "burn_slow 20 -> 15",
    "building_damage_pct - -> 75",
    "impact_damage_units 130 -> 150",
    "burn_dps_buildings 50 -> -",
    "impact_damage_buildings 90 -> -"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)",
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_nullifier",
   "name": "Nullifier",
   "cost_before": 4350,
   "cost_after": 4350,
   "published": 114.94,
   "before": 147.55,
   "after": 147.55,
   "by_model": 32.61,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "The slow of Nullify is priced as any slow. It had no price.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "knockback_reduction - -> 60",
    "slow_interval_duration 0.5 -> -"
   ],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_aeon_disk",
   "name": "Aeon Disk",
   "cost_before": 3000,
   "cost_after": 3000,
   "published": 65.93,
   "before": 67.1,
   "after": 67.1,
   "by_model": 1.18,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Status resistance makes disables shorter too, not only slows. It cost as slow resistance.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "A share of the cooldowns that players use stands on every cast of a player, and never on what starts by itself.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Priced by the speed that it gives back under a slow. It was the rest of Sange and jumped from 13 to 7 gold between the patches."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_kaya",
   "name": "Kaya",
   "cost_before": 2100,
   "cost_after": 2000,
   "published": 106.35,
   "before": 102.42,
   "after": 101.15,
   "by_model": -3.93,
   "by_item": -2.27,
   "by_price": 1.0,
   "by_valve": -1.27,
   "melee": -2.02,
   "ranged": -0.56,
   "why_model": [
    "Priced as one percent of the spell damage of an average hero. It was the price of spell lifesteal.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "cost 2100 -> 2000",
    "spell_amp 10 -> 6"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_spirit_vessel",
   "name": "Spirit Vessel",
   "cost_before": 2725,
   "cost_after": 2725,
   "published": 116.09,
   "before": 159.71,
   "after": 157.23,
   "by_model": 43.62,
   "by_item": 0.0,
   "by_price": -2.48,
   "by_valve": -2.48,
   "melee": -2.48,
   "ranged": -2.48,
   "why_model": [
    "In matches the charges go more often to enemies: 0.4 for allies. It was half.",
    "Measured in matches: a charge is spent on 6 to 10 percent of the cooldowns. The old 0.3 was a guess.",
    "The heal reduction needs a charge that goes to an enemy, as the damage does. It was counted on every cooldown.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "The damage or the healing of a use is divided by its cooldown. It was counted once in full.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_essence_distiller",
   "name": "Essence Distiller",
   "cost_before": 1775,
   "cost_after": 1775,
   "published": 128.42,
   "before": 177.32,
   "after": 170.54,
   "by_model": 48.89,
   "by_item": -5.63,
   "by_price": -1.14,
   "by_valve": -6.77,
   "melee": -6.77,
   "ranged": -6.77,
   "why_model": [
    "In matches the charges go more often to enemies: 0.4 for allies. It was half.",
    "Measured in matches: a charge is spent on 6 to 10 percent of the cooldowns. The old 0.3 was a guess.",
    "The damage or the healing of a use is divided by its cooldown. It was counted once in full.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "AbilityCastRange 1000 -> 850",
    "mana_regen 1.75 -> 1.5"
   ],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_vanguard",
   "name": "Vanguard",
   "cost_before": 1700,
   "cost_after": 1700,
   "published": 126.52,
   "before": 122.0,
   "after": 122.0,
   "by_model": -4.52,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "The passive block works with a chance. The published page counted it as certain."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_crimson_guard",
   "name": "Crimson Guard",
   "cost_before": 3725,
   "cost_after": 3725,
   "published": 126.88,
   "before": 121.33,
   "after": 116.09,
   "by_model": -5.55,
   "by_item": -5.24,
   "by_price": 0.0,
   "by_valve": -5.24,
   "melee": -5.24,
   "ranged": -5.24,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "The block of Guard grows by the health of the caster. It was the health of an enemy.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "A share of the cooldowns that players use stands on every cast of a player, and never on what starts by itself.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "The passive block works with a chance. The published page counted it as certain."
   ],
   "why_item": [
    "bonus_health_regen 12 -> 9",
    "bonus_armor 6 -> 5",
    "add_nostack_debuff - -> 1",
    "aura_radius - -> 1200",
    "bonus_aoe_armor - -> 2"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_blade_mail",
   "name": "Blade Mail",
   "cost_before": 2400,
   "cost_after": 2350,
   "published": 123.48,
   "before": 142.94,
   "after": 145.98,
   "by_model": 19.46,
   "by_item": 3.04,
   "by_price": 0.0,
   "by_valve": 3.04,
   "melee": 3.04,
   "ranged": 3.04,
   "why_model": [
    "The active part returns spell damage too, it is priced by the spell damage of an average enemy. Only the damage of attacks had a price.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "cost 2400 -> 2350"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_consecrated_wraps",
   "name": "Consecrated Wraps",
   "cost_before": 2600,
   "cost_after": 2600,
   "published": 112.2,
   "before": 162.31,
   "after": 161.01,
   "by_model": 50.11,
   "by_item": 0.0,
   "by_price": -1.3,
   "by_valve": -1.3,
   "melee": -1.3,
   "ranged": -1.3,
   "why_model": [
    "A point of barrier costs as the part of the damage that it stops: attacks, spells or all of it, measured in matches. It was a guess of half a point of health for every barrier.",
    "The speed of Hallowed is always on. A guess of 0.85 of the time stood for the pauses after damage.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "damage_must_be_player_owned_or_roshan - -> 1"
   ],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_crellas_crozier",
   "name": "Crella's Crozier",
   "cost_before": 4800,
   "cost_after": 4800,
   "published": 125.91,
   "before": 129.47,
   "after": 128.63,
   "by_model": 3.56,
   "by_item": 0.0,
   "by_price": -0.84,
   "by_valve": -0.84,
   "melee": -0.84,
   "ranged": -0.84,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "The ghost form is full evasion for its share of the time, minus a disarm of the owner. It was the whole price of Ghost Scepter."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_rapier",
   "name": "Divine Rapier",
   "cost_before": 5600,
   "cost_after": 5600,
   "published": 110.57,
   "before": 316.67,
   "after": 316.67,
   "by_model": 206.1,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Only the attack mode counts: most owners never switch to the spell mode in matches. It was half of the time.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_monkey_king_bar",
   "name": "Monkey King Bar",
   "cost_before": 5000,
   "cost_after": 5000,
   "published": 128.5,
   "before": 169.9,
   "after": 176.57,
   "by_model": 41.4,
   "by_item": 6.67,
   "by_price": 0.0,
   "by_valve": 6.67,
   "melee": 6.67,
   "ranged": 6.67,
   "why_model": [
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "bonus_damage 50 -> 55",
    "bonus_chance_damage_illu - -> 30",
    "melee_attack_range 50 -> -"
   ],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_radiance",
   "name": "Radiance",
   "cost_before": 4700,
   "cost_after": 4700,
   "published": 123.76,
   "before": 262.87,
   "after": 262.87,
   "by_model": 139.11,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Burn is priced as damage per second without a share of the game: the price of damage already counts the time out of a fight.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_butterfly",
   "name": "Butterfly",
   "cost_before": 5450,
   "cost_after": 5000,
   "published": 146.48,
   "before": 159.08,
   "after": 153.72,
   "by_model": 12.6,
   "by_item": -5.37,
   "by_price": 0.0,
   "by_valve": -5.37,
   "melee": -5.2,
   "ranged": -5.53,
   "why_model": [
    "The attack speed of 7.41e is a percent. It was read as plain units.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "cost 5450 -> 5000",
    "bonus_evasion 35 -> 30",
    "bonus_attack_speed - -> 30",
    "bonus_attack_speed_pct 20 -> -"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_greater_crit",
   "name": "Daedalus",
   "cost_before": 5100,
   "cost_after": 5200,
   "published": 159.8,
   "before": 253.23,
   "after": 248.36,
   "by_model": 93.43,
   "by_item": -4.87,
   "by_price": 0.0,
   "by_valve": -4.87,
   "melee": -4.9,
   "ranged": -4.84,
   "why_model": [
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "cost 5100 -> 5200"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_basher",
   "name": "Skull Basher",
   "cost_before": 2875,
   "cost_after": 2875,
   "published": 132.0,
   "before": 185.69,
   "after": 182.91,
   "by_model": 53.69,
   "by_item": 0.0,
   "by_price": -2.78,
   "by_valve": -2.78,
   "melee": -2.78,
   "ranged": -2.78,
   "why_model": [
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "The bash is a share of the time: attacks per second, the chance and the cooldown of the bash. The page took the chance alone, for the stun and for its damage. The stun counts only while the owner attacks: 0.4 of a fight, between the two items in matches.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_bfury",
   "name": "Battle Fury",
   "cost_before": 3900,
   "cost_after": 3900,
   "published": 108.65,
   "before": 180.84,
   "after": 180.84,
   "by_model": 72.18,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Attacks that also hit enemies near the target have a price: the average group of 1.5 heroes minus the main target. They had none.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "AbilityCooldown 4 -> 3"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_manta",
   "name": "Manta Style",
   "cost_before": 4650,
   "cost_after": 4550,
   "published": 158.67,
   "before": 127.43,
   "after": 124.24,
   "by_model": -31.24,
   "by_item": -1.71,
   "by_price": -1.48,
   "by_valve": -3.19,
   "melee": -2.0,
   "ranged": -4.3,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Echo Strike is for melee heroes only, the attack speed of Hurricane Pike for ranged ones, illusions of ranged heroes deal less damage. Every hero got the better number.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "A share of the cooldowns that players use stands on every cast of a player, and never on what starts by itself.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "A percent of speed, of attack speed or of maximum health. The published page counted it as plain units."
   ],
   "why_item": [
    "cost 4650 -> 4550",
    "bonus_movement_speed 10 -> 6",
    "illusion_effectiveness - -> 35",
    "images_do_damage_percent_ranged -72 -> -75",
    "tooltip_damage_outgoing_ranged 28 -> 25"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)",
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_lesser_crit",
   "name": "Crystalys",
   "cost_before": 2000,
   "cost_after": 2000,
   "published": 170.0,
   "before": 231.72,
   "after": 231.72,
   "by_model": 61.72,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_dragon_lance",
   "name": "Dragon Lance",
   "cost_before": 1900,
   "cost_after": 2000,
   "published": 131.58,
   "before": 125.86,
   "after": 115.57,
   "by_model": -5.72,
   "by_item": -6.29,
   "by_price": -4.0,
   "by_valve": -10.29,
   "melee": -10.75,
   "ranged": -9.87,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "cost 1900 -> 2000",
    "base_attack_range_melee 0 -> 25"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_armlet",
   "name": "Armlet of Mordiggian",
   "cost_before": 2500,
   "cost_after": 2500,
   "published": 79.5,
   "before": 113.63,
   "after": 109.63,
   "by_model": 34.13,
   "by_item": 0.0,
   "by_price": -4.0,
   "by_valve": -4.0,
   "melee": -4.0,
   "ranged": -4.0,
   "why_model": [
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_invis_sword",
   "name": "Shadow Blade",
   "cost_before": 3250,
   "cost_after": 3250,
   "published": 103.76,
   "before": 125.57,
   "after": 123.96,
   "by_model": 21.81,
   "by_item": -1.6,
   "by_price": 0.0,
   "by_valve": -1.6,
   "melee": -1.6,
   "ranged": -1.6,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "windwalk_movement_speed 20 -> 16"
   ],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_silver_edge",
   "name": "Silver Edge",
   "cost_before": 5700,
   "cost_after": 5700,
   "published": 100.8,
   "before": 132.8,
   "after": 131.04,
   "by_model": 32.0,
   "by_item": -1.76,
   "by_price": 0.0,
   "by_valve": -1.76,
   "melee": -1.76,
   "ranged": -1.76,
   "why_model": [
    "The cap on the speed of the target is priced as a slow. It had no price.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "AbilityCooldown 22 -> 23",
    "windwalk_movement_speed 22 -> 18"
   ],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_sange_and_yasha",
   "name": "Sange and Yasha",
   "cost_before": 4200,
   "cost_after": 4000,
   "published": 124.16,
   "before": 121.76,
   "after": 124.63,
   "by_model": -2.4,
   "by_item": 6.07,
   "by_price": -3.2,
   "by_valve": 2.87,
   "melee": 3.36,
   "ranged": 2.41,
   "why_model": [
    "Status resistance makes disables shorter too, not only slows. It cost as slow resistance.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Priced by the speed that it gives back under a slow. It was the rest of Sange and jumped from 13 to 7 gold between the patches.",
    "A hero gets the melee speed or the ranged speed. The published page counted both in full."
   ],
   "why_item": [
    "cost 4200 -> 4000",
    "movement_speed_percent_bonus_melee 12 -> 10",
    "movement_speed_percent_bonus 12 -> 10",
    "hp_regen_amp 16 -> 20"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_kaya_and_sange",
   "name": "Kaya and Sange",
   "cost_before": 4200,
   "cost_after": 4000,
   "published": 123.81,
   "before": 137.58,
   "after": 138.81,
   "by_model": 13.77,
   "by_item": 3.93,
   "by_price": -2.7,
   "by_valve": 1.23,
   "melee": 1.43,
   "ranged": 1.04,
   "why_model": [
    "Priced as one percent of the spell damage of an average hero. It was the price of spell lifesteal.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Priced by the speed that it gives back under a slow. It was the rest of Sange and jumped from 13 to 7 gold between the patches."
   ],
   "why_item": [
    "cost 4200 -> 4000",
    "mana_regen_multiplier 30 -> 25",
    "spell_amp 12 -> 10",
    "hp_regen_amp 16 -> 20"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)",
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_yasha_and_kaya",
   "name": "Yasha and Kaya",
   "cost_before": 4200,
   "cost_after": 4000,
   "published": 123.81,
   "before": 112.3,
   "after": 111.9,
   "by_model": -11.51,
   "by_item": -0.9,
   "by_price": 0.5,
   "by_valve": -0.4,
   "melee": -0.57,
   "ranged": -0.25,
   "why_model": [
    "Priced as one percent of the spell damage of an average hero. It was the price of spell lifesteal.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "A hero gets the melee speed or the ranged speed. The published page counted both in full."
   ],
   "why_item": [
    "cost 4200 -> 4000",
    "mana_regen_multiplier 30 -> 25",
    "movement_speed_percent_bonus_melee 12 -> 10",
    "movement_speed_percent_bonus 12 -> 10",
    "spell_amp 12 -> 10"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_satanic",
   "name": "Satanic",
   "cost_before": 5050,
   "cost_after": 5050,
   "published": 120.11,
   "before": 134.54,
   "after": 125.63,
   "by_model": 14.42,
   "by_item": -4.95,
   "by_price": -3.96,
   "by_valve": -8.91,
   "melee": -8.91,
   "ranged": -8.91,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "lifesteal_percent 30 -> 25"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_mjollnir",
   "name": "Mjollnir",
   "cost_before": 5500,
   "cost_after": 5500,
   "published": 93.39,
   "before": 158.87,
   "after": 158.87,
   "by_model": 65.49,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "The lightning is priced as attack damage that hits a group. It was the rest of Maelstrom."
   ],
   "why_item": [
    "static_duration 15 -> 12"
   ],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_skadi",
   "name": "Eye of Skadi",
   "cost_before": 5900,
   "cost_after": 5900,
   "published": 106.5,
   "before": 198.45,
   "after": 178.13,
   "by_model": 91.96,
   "by_item": -16.66,
   "by_price": -3.66,
   "by_valve": -20.33,
   "melee": -20.3,
   "ranged": -20.35,
   "why_model": [
    "A slow that differs for melee and ranged targets counts the real share of such heroes, as every owner does. It was half and half.",
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "A percent of speed, of attack speed or of maximum health. The published page counted it as plain units."
   ],
   "why_item": [
    "bonus_all_stats 35 -> 32",
    "cold_slow_melee -25 -> -20",
    "cold_slow_ranged -50 -> -40"
   ],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_sange",
   "name": "Sange",
   "cost_before": 2100,
   "cost_after": 2000,
   "published": 100.0,
   "before": 111.3,
   "after": 113.93,
   "by_model": 11.3,
   "by_item": 9.03,
   "by_price": -6.4,
   "by_valve": 2.63,
   "melee": 3.57,
   "ranged": 1.74,
   "why_model": [
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Priced by the speed that it gives back under a slow. It was the rest of Sange and jumped from 13 to 7 gold between the patches."
   ],
   "why_item": [
    "cost 2100 -> 2000",
    "hp_regen_amp 12 -> 16"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_helm_of_the_dominator",
   "name": "Helm of the Dominator",
   "cost_before": 2550,
   "cost_after": 2550,
   "published": 85.88,
   "before": 136.54,
   "after": 134.95,
   "by_model": 50.65,
   "by_item": 0.0,
   "by_price": -1.59,
   "by_valve": -1.59,
   "melee": -1.59,
   "ranged": -1.59,
   "why_model": [
    "One point gives all three attributes, so it costs their sum. It was their average.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "all_stats flat 289.01 -> 282.26 (health_per_str 22 -> 20; magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_maelstrom",
   "name": "Maelstrom",
   "cost_before": 2950,
   "cost_after": 2950,
   "published": 100.0,
   "before": 173.93,
   "after": 173.93,
   "by_model": 73.93,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "The lightning is priced as attack damage that hits a group. It was the rest of Maelstrom."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_gungir",
   "name": "Gleipnir",
   "cost_before": 4650,
   "cost_after": 4650,
   "published": 129.78,
   "before": 116.72,
   "after": 125.29,
   "by_model": -13.06,
   "by_item": 8.04,
   "by_price": 0.54,
   "by_valve": 8.57,
   "melee": 5.53,
   "ranged": 11.44,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "AbilityCooldown 18 -> 17",
    "bonus_intellect 12 -> 20",
    "bonus_aoe 75 -> 60",
    "radius 325 -> 340"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_desolator",
   "name": "Desolator",
   "cost_before": 3500,
   "cost_after": 3500,
   "published": 125.71,
   "before": 145.17,
   "after": 145.17,
   "by_model": 19.46,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "The souls are counted from the kills in matches: 0.3 of the maximum. It was half.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Priced as armor. It was the whole Blight Stone."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_yasha",
   "name": "Yasha",
   "cost_before": 2100,
   "cost_after": 2000,
   "published": 111.57,
   "before": 95.26,
   "after": 92.36,
   "by_model": -16.31,
   "by_item": -2.9,
   "by_price": 0.0,
   "by_valve": -2.9,
   "melee": -2.9,
   "ranged": -2.9,
   "why_model": [
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "cost 2100 -> 2000",
    "movement_speed_percent_bonus 10 -> 6"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_mask_of_madness",
   "name": "Mask of Madness",
   "cost_before": 1900,
   "cost_after": 1800,
   "published": 98.6,
   "before": 75.47,
   "after": 71.47,
   "by_model": -23.13,
   "by_item": -4.01,
   "by_price": 0.0,
   "by_valve": -4.01,
   "melee": -3.93,
   "ranged": -4.08,
   "why_model": [
    "The silence of the owner costs as any silence, as the disarm of the owner of Ghost Scepter does. It was half, a guess for this item.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Priced by the speed that it gives back under a slow. It was the rest of Sange and jumped from 13 to 7 gold between the patches."
   ],
   "why_item": [
    "cost 1900 -> 1800",
    "bonus_damage 20 -> 15",
    "bonus_attack_speed - -> 10",
    "lifesteal_percent 24 -> 22"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_diffusal_blade",
   "name": "Diffusal Blade",
   "cost_before": 2500,
   "cost_after": 2500,
   "published": 210.98,
   "before": 195.86,
   "after": 196.36,
   "by_model": -15.12,
   "by_item": 0.0,
   "by_price": 0.5,
   "by_valve": 0.5,
   "melee": 0.5,
   "ranged": 0.5,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A fading effect is the mean of its steps from the data. Slow resistance of Disperser works only after a cast.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "A share of the cooldowns that players use stands on every cast of a player, and never on what starts by itself.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "The ability slows and does not root. The published page counted a root that left the game."
   ],
   "why_item": [
    "feedback_mana_burn_illusion_melee 0 -> -",
    "feedback_mana_burn_illusion_ranged 0 -> -"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_disperser",
   "name": "Disperser",
   "cost_before": 6100,
   "cost_after": 6100,
   "published": 137.74,
   "before": 115.15,
   "after": 115.35,
   "by_model": -22.59,
   "by_item": 0.0,
   "by_price": 0.2,
   "by_valve": 0.2,
   "melee": 0.2,
   "ranged": 0.2,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A fading effect is the mean of its steps from the data. Slow resistance of Disperser works only after a cast.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "A share of the cooldowns that players use stands on every cast of a player, and never on what starts by itself.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Priced by the speed that it gives back under a slow. It was the rest of Sange and jumped from 13 to 7 gold between the patches.",
    "A percent of speed, of attack speed or of maximum health. The published page counted it as plain units."
   ],
   "why_item": [
    "feedback_mana_burn_illusion_melee 0 -> -",
    "feedback_mana_burn_illusion_ranged 0 -> -"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_ethereal_blade",
   "name": "Ethereal Blade",
   "cost_before": 5200,
   "cost_after": 5200,
   "published": 138.46,
   "before": 154.08,
   "after": 158.54,
   "by_model": 15.62,
   "by_item": 7.71,
   "by_price": -3.25,
   "by_valve": 4.47,
   "melee": 4.45,
   "ranged": 4.48,
   "why_model": [
    "A cast on an enemy has a price: damage from all attributes of the hero, a slow, a disarm and less magic resistance. It had none.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "AbilityCooldown 22 -> 20",
    "bonus_agility 24 -> 25",
    "bonus_strength 24 -> 25",
    "bonus_intellect 24 -> 25"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)",
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_soul_ring",
   "name": "Soul Ring",
   "cost_before": 805,
   "cost_after": 805,
   "published": 134.63,
   "before": 144.54,
   "after": 138.58,
   "by_model": 9.91,
   "by_item": 0.0,
   "by_price": -5.96,
   "by_valve": -5.96,
   "melee": -5.96,
   "ranged": -5.96,
   "why_model": [
    "The lost health costs its full price: it does not come back. The discount for temporary mana halved it too.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_arcane_boots",
   "name": "Arcane Boots",
   "cost_before": 1500,
   "cost_after": 1500,
   "published": 140.3,
   "before": 161.21,
   "after": 175.7,
   "by_model": 20.91,
   "by_item": 14.49,
   "by_price": 0.0,
   "by_valve": 14.49,
   "melee": 14.49,
   "ranged": 14.49,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask."
   ],
   "why_item": [
    "AbilityCooldown 55 -> 50",
    "bonus_movement 45 -> 50",
    "bonus_mana 125 -> 150"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_octarine_core",
   "name": "Octarine Core",
   "cost_before": 4900,
   "cost_after": 5100,
   "published": 100.0,
   "before": 147.74,
   "after": 135.68,
   "by_model": 47.74,
   "by_item": -12.07,
   "by_price": 0.0,
   "by_valve": -12.07,
   "melee": -12.07,
   "ranged": -12.07,
   "why_model": [
    "Priced as one percent of the spell damage of an average hero. It was the price of spell lifesteal.",
    "One percent more spells gives more disables too, not only more damage. It was equal to spell amp.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Priced as spell amp. It was the rest of Octarine Core, so an edit of any other stat of that item moved it."
   ],
   "why_item": [
    "cost 4900 -> 5100",
    "bonus_cooldown 25 -> 20",
    "bonus_health_regen 0 -> -"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_orb_of_venom",
   "name": "Orb of Venom",
   "cost_before": 350,
   "cost_after": 350,
   "published": 41.14,
   "before": 82.82,
   "after": 82.82,
   "by_model": 41.67,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "The damage or the healing of a use is divided by its cooldown. It was counted once in full.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_blight_stone",
   "name": "Orb of Blight",
   "cost_before": 300,
   "cost_after": 300,
   "published": 100.0,
   "before": 90.48,
   "after": 90.48,
   "by_model": -9.52,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced as armor. It was the whole Blight Stone."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_orb_of_corrosion",
   "name": "Orb of Corrosion",
   "cost_before": 1050,
   "cost_after": 880,
   "published": 165.59,
   "before": 97.56,
   "after": 116.4,
   "by_model": -68.03,
   "by_item": 18.85,
   "by_price": 0.0,
   "by_valve": 18.85,
   "melee": 18.85,
   "ranged": 18.84,
   "why_model": [
    "A slow that differs for melee and ranged targets counts the real share of such heroes, as every owner does. It was half and half.",
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Priced as armor. It was the whole Blight Stone."
   ],
   "why_item": [
    "cost 1050 -> 880"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_orb_of_frost",
   "name": "Orb of Frost",
   "cost_before": 300,
   "cost_after": 300,
   "published": 198.43,
   "before": 82.09,
   "after": 82.09,
   "by_model": -116.33,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "A slow that differs for melee and ranged targets counts the real share of such heroes, as every owner does. It was half and half.",
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_falcon_blade",
   "name": "Falcon Blade",
   "cost_before": 1125,
   "cost_after": 1125,
   "published": 173.33,
   "before": 218.07,
   "after": 218.07,
   "by_model": 44.74,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_mage_slayer",
   "name": "Mage Slayer",
   "cost_before": 3100,
   "cost_after": 3100,
   "published": 177.8,
   "before": 215.58,
   "after": 215.58,
   "by_model": 37.79,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Priced as one percent of the spell damage of an average hero. It was the price of spell lifesteal.",
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "Damage that attacks renew all the time is priced per second and never stops in a fight. The page did not count the poison of Hydra's Breath, and took the burn of Mage Slayer for attack damage.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_ancient_janggo",
   "name": "Drum of Endurance",
   "cost_before": 1625,
   "cost_after": 1625,
   "published": 109.06,
   "before": 123.37,
   "after": 119.43,
   "by_model": 14.31,
   "by_item": 0.0,
   "by_price": -3.94,
   "by_valve": -3.94,
   "melee": -3.94,
   "ranged": -3.94,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_boots_of_bearing",
   "name": "Boots of Bearing",
   "cost_before": 4225,
   "cost_after": 4225,
   "published": 123.25,
   "before": 134.38,
   "after": 132.87,
   "by_model": 11.13,
   "by_item": 0.0,
   "by_price": -1.51,
   "by_valve": -1.51,
   "melee": -1.51,
   "ranged": -1.51,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_solar_crest",
   "name": "Solar Crest",
   "cost_before": 2575,
   "cost_after": 2575,
   "published": 136.9,
   "before": 132.98,
   "after": 132.98,
   "by_model": -3.92,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "A point of barrier costs as the part of the damage that it stops: attacks, spells or all of it, measured in matches. It was a guess of half a point of health for every barrier.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "A percent of speed, of attack speed or of maximum health. The published page counted it as plain units."
   ],
   "why_item": [
    "self_efficacy - -> 50"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_pavise",
   "name": "Pavise",
   "cost_before": 1350,
   "cost_after": 1250,
   "published": 133.26,
   "before": 128.03,
   "after": 138.27,
   "by_model": -5.23,
   "by_item": 10.24,
   "by_price": 0.0,
   "by_valve": 10.24,
   "melee": 10.24,
   "ranged": 10.24,
   "why_model": [
    "A point of barrier costs as the part of the damage that it stops: attacks, spells or all of it, measured in matches. It was a guess of half a point of health for every barrier.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail."
   ],
   "why_item": [
    "cost 1350 -> 1250"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_veil_of_discord",
   "name": "Veil of Discord",
   "cost_before": 1700,
   "cost_after": 1700,
   "published": 171.37,
   "before": 154.55,
   "after": 152.03,
   "by_model": -16.82,
   "by_item": -3.26,
   "by_price": 0.74,
   "by_valve": -2.53,
   "melee": -2.53,
   "ranged": -2.53,
   "why_model": [
    "Priced as one percent of the spell damage of an average hero. It was the price of spell lifesteal.",
    "An effect in an area reaches an average group of 1.5 heroes, as every aura does. It was one hero.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A share of the cooldowns that players use stands on every cast of a player, and never on what starts by itself.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "spell_amp 10 -> 8"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_devastator",
   "name": "Parasma",
   "cost_before": 5975,
   "cost_after": 5975,
   "published": 130.51,
   "before": 182.18,
   "after": 190.47,
   "by_model": 51.67,
   "by_item": 7.46,
   "by_price": 0.84,
   "by_valve": 8.3,
   "melee": 7.35,
   "ranged": 9.19,
   "why_model": [
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "The damage counts all intellect or all strength of the hero, not only what the item gives.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "int_damage_multiplier 0.75 -> 0.85",
    "active_mres_reduction 20 -> 15",
    "reduction_duration - -> 4",
    "building_effectiveness_pct - -> 40"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_guardian_greaves",
   "name": "Guardian Greaves",
   "cost_before": 4450,
   "cost_after": 4350,
   "published": 121.02,
   "before": 129.74,
   "after": 134.0,
   "by_model": 8.72,
   "by_item": 4.26,
   "by_price": 0.0,
   "by_valve": 4.26,
   "melee": 4.26,
   "ranged": 4.26,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail."
   ],
   "why_item": [
    "cost 4450 -> 4350",
    "bonus_movement 50 -> 55",
    "add_nostack_debuff - -> 1",
    "aura_health_regen_bonus 14.5 -> -",
    "aura_bonus_threshold 25 -> -"
   ],
   "why_price": [],
   "part_without_price": true
  },
  {
   "id": "item_rod_of_atos",
   "name": "Rod of Atos",
   "cost_before": 2250,
   "cost_after": 2250,
   "published": 123.17,
   "before": 102.87,
   "after": 115.31,
   "by_model": -20.3,
   "by_item": 11.6,
   "by_price": 0.83,
   "by_valve": 12.44,
   "melee": 10.08,
   "ranged": 14.65,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "bonus_intellect 12 -> 15"
   ],
   "why_price": [
    "intellect flat 87.02 -> 88.27 (magic_resistance_pct_per_int 0.1 -> 0.125)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_abyssal_blade",
   "name": "Abyssal Blade",
   "cost_before": 6250,
   "cost_after": 6150,
   "published": 118.13,
   "before": 151.83,
   "after": 159.33,
   "by_model": 33.7,
   "by_item": 11.4,
   "by_price": -3.9,
   "by_valve": 7.5,
   "melee": 7.41,
   "ranged": 7.58,
   "why_model": [
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "The bash is a share of the time: attacks per second, the chance and the cooldown of the bash. The page took the chance alone, for the stun and for its damage. The stun counts only while the owner attacks: 0.4 of a fight, between the two items in matches.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Priced by the speed that it gives back under a slow. It was the rest of Sange and jumped from 13 to 7 gold between the patches."
   ],
   "why_item": [
    "cost 6250 -> 6150",
    "AbilityCastRange 150 -> 175",
    "bonus_agility - -> 15",
    "base_attack_range_melee - -> 25",
    "slow_resistance 30 -> -",
    "hp_regen_amp 16 -> -"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_heavens_halberd",
   "name": "Heaven's Halberd",
   "cost_before": 3400,
   "cost_after": 2400,
   "published": 134.21,
   "before": 141.56,
   "after": 129.25,
   "by_model": 7.35,
   "by_item": -8.32,
   "by_price": -4.0,
   "by_valve": -12.32,
   "melee": -3.69,
   "ranged": -20.42,
   "why_model": [
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item.",
    "A disable costs what the enemy does not do in this time: damage, movement, its own disables. Seconds are divided by the cooldown, as for a buff. It was one guess for a second by the root of the cooldown.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [
    "cost 3400 -> 2400",
    "AbilityManaCost 25 -> 50",
    "AbilityCastRange 750 -> 500",
    "bonus_strength - -> 12",
    "bonus_armor 9 -> 4.5",
    "bonus_health_regen 6.5 -> 4.5",
    "disarm_range 3.5 -> 3",
    "disarm_melee 3.5 -> 3",
    "bonus_evasion 25 -> -"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": false
  },
  {
   "id": "item_tranquil_boots",
   "name": "Tranquil Boots",
   "cost_before": 900,
   "cost_after": 900,
   "published": 169.07,
   "before": 185.8,
   "after": 203.09,
   "by_model": 16.73,
   "by_item": 17.28,
   "by_price": 0.0,
   "by_valve": 17.28,
   "melee": 17.28,
   "ranged": 17.28,
   "why_model": [
    "The speed of whole and of broken boots both come from the data. A guess of 0.75 of the full speed stood for them.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen."
   ],
   "why_item": [
    "broken_health_regen - -> 2"
   ],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_glimmer_cape",
   "name": "Glimmer Cape",
   "cost_before": 2150,
   "cost_after": 2150,
   "published": 99.68,
   "before": 95.8,
   "after": 95.8,
   "by_model": -3.88,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "A point of barrier costs as the part of the damage that it stops: attacks, spells or all of it, measured in matches. It was a guess of half a point of health for every barrier.",
    "Measured in matches: how much of its cooldowns an item is used, in the whole match for speed and mana, in team fights for the rest. It was one guess of 0.75 for every item."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_harpoon",
   "name": "Harpoon",
   "cost_before": 4700,
   "cost_after": 4700,
   "published": 179.43,
   "before": 191.53,
   "after": 193.65,
   "by_model": 12.1,
   "by_item": 7.23,
   "by_price": -5.11,
   "by_valve": 2.12,
   "melee": 7.73,
   "ranged": -3.14,
   "why_model": [
    "A slow, less healing and other states that hits hold work only while the owner attacks: 0.4 of a fight. They were there all the time.",
    "Echo Strike is for melee heroes only, the attack speed of Hurricane Pike for ranged ones, illusions of ranged heroes deal less damage. Every hero got the better number.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Echo Strike is one more attack per cooldown, in attack speed. It was a guess of 20 attack speed.",
    "Measured: the mean base speed of all heroes plus Boots of Speed.",
    "A share of the cooldowns that players use stands on every cast of a player, and never on what starts by itself.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Void Stone, the clean item nearest to 1000 gold. It was Sobi Mask.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "Draw Forth is priced by the distance that it removes. The published page read push_length, which the game does not use here."
   ],
   "why_item": [
    "bonus_strength 25 -> 30",
    "bonus_agility 10 -> 15",
    "base_attack_range_melee - -> 25",
    "bonus_mana_regen 2 -> 2.5",
    "bonus_intellect 10 -> -"
   ],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": true
  },
  {
   "id": "item_specialists_array",
   "name": "Specialist's Array",
   "cost_before": 2550,
   "cost_after": 2550,
   "published": 98.04,
   "before": 135.94,
   "after": 135.94,
   "by_model": 37.9,
   "by_item": 0.0,
   "by_price": 0.0,
   "by_valve": 0.0,
   "melee": 0.0,
   "ranged": 0.0,
   "why_model": [
    "Attacks that also hit enemies near the target have a price: the average group of 1.5 heroes minus the main target. They had none.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component."
   ],
   "why_item": [],
   "why_price": [],
   "part_without_price": false
  },
  {
   "id": "item_hydras_breath",
   "name": "Hydra's Breath",
   "cost_before": 5900,
   "cost_after": 5900,
   "published": 97.46,
   "before": 167.59,
   "after": 165.56,
   "by_model": 70.14,
   "by_item": 0.0,
   "by_price": -2.03,
   "by_valve": -2.03,
   "melee": -2.03,
   "ranged": -2.03,
   "why_model": [
    "Attacks that also hit enemies near the target have a price: the average group of 1.5 heroes minus the main target. They had none.",
    "Every hero of the game counts once, with its own attack type: 62 melee and 66 ranged. The page took half and half.",
    "Damage that attacks renew all the time is priced per second and never stops in a fight. The page did not count the poison of Hydra's Breath, and took the burn of Mage Slayer for attack damage.",
    "Measured at the level when the item is bought: the hero files, the usual items of a hero in matches and the stats of the item. They were guesses, one for all items.",
    "Damage and healing are priced per second: amount by the cooldown, at the price of attack damage per second and of regeneration. One point cost as one point of health before.",
    "Priced as the sum of what one point gives, mean of all heroes. They were Ogre Axe, Blade of Alacrity and Staff of Wizardry, 100 gold each.",
    "Priced by Ring of Health, the clean item nearest to 1000 gold. It was Ring of Regen.",
    "Priced by Splintmail, the clean item nearest to 1000 gold. It was Chainmail.",
    "Priced by Blitz Knuckles, the clean item nearest to 1000 gold. It was Gloves of Haste.",
    "Priced by Broadsword, the clean item nearest to 1000 gold. It was Blades of Attack, a cheap component.",
    "A percent of speed, of attack speed or of maximum health. The published page counted it as plain units."
   ],
   "why_item": [],
   "why_price": [
    "strength flat 127.70 -> 119.70 (health_per_str 22 -> 20)"
   ],
   "part_without_price": true
  }
 ],
 "not_moved": [
  {
   "id": "item_blink",
   "name": "Blink Dagger"
  },
  {
   "id": "item_wind_lace",
   "name": "Wind Lace"
  },
  {
   "id": "item_moon_shard",
   "name": "Moon Shard"
  },
  {
   "id": "item_lifesteal",
   "name": "Morbid Mask"
  },
  {
   "id": "item_voodoo_mask",
   "name": "Voodoo Mask"
  },
  {
   "id": "item_boots",
   "name": "Boots of Speed"
  },
  {
   "id": "item_shawl",
   "name": "Shawl"
  },
  {
   "id": "item_cloak",
   "name": "Cloak"
  },
  {
   "id": "item_talisman_of_evasion",
   "name": "Talisman of Evasion"
  },
  {
   "id": "item_blood_grenade",
   "name": "Blood Grenade"
  },
  {
   "id": "item_travel_boots",
   "name": "Boots of Travel"
  },
  {
   "id": "item_travel_boots_2",
   "name": "Boots of Travel 2"
  },
  {
   "id": "item_energy_booster",
   "name": "Energy Booster"
  },
  {
   "id": "item_point_booster",
   "name": "Point Booster"
  },
  {
   "id": "item_vitality_booster",
   "name": "Vitality Booster"
  },
  {
   "id": "item_fluffy_hat",
   "name": "Fluffy Hat"
  },
  {
   "id": "item_wizard_hat",
   "name": "Wizard Hat"
  },
  {
   "id": "item_soul_booster",
   "name": "Soul Booster"
  },
  {
   "id": "item_shadow_amulet",
   "name": "Shadow Amulet"
  },
  {
   "id": "item_chasm_stone",
   "name": "Chasm Stone"
  }
 ],
 "new": [
  {
   "id": "item_quarterstaff",
   "name": "Quarterstaff",
   "percent": 105.82
  },
  {
   "id": "item_bloodslinger",
   "name": "Bloodslinger",
   "percent": 180.13
  },
  {
   "id": "item_caduceus",
   "name": "Caduceus",
   "percent": 246.75
  },
  {
   "id": "item_ristuls_devotion",
   "name": "Ristul's Devotion",
   "percent": 197.86
  },
  {
   "id": "item_starforge",
   "name": "Starforge",
   "percent": 171.98
  },
  {
   "id": "item_skypiercer",
   "name": "Skypiercer",
   "percent": 148.11
  },
  {
   "id": "item_berserkers_sabatons",
   "name": "Sabatons of Mordiggian",
   "percent": 109.47
  }
 ],
 "gone": [
  {
   "id": "item_javelin",
   "name": "Javelin"
  },
  {
   "id": "item_angels_demise",
   "name": "Khanda"
  },
  {
   "id": "item_helm_of_the_overlord",
   "name": "Helm of the Overlord"
  },
  {
   "id": "item_revenants_brooch",
   "name": "Revenant's Brooch"
  }
 ],
 "incomparable": []
};
