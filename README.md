CATALYST PROTOCOL: ELEMENTAL CONVERGENCE - Game Guide
------------------------------------------------------

1. MAIN CONTROLS:
- W / A / S / D  → Move Player (Left, Right, Up, Down)
- Mouse (Left Click) → Switch element (Fire, Nature, Electric, Water)
- Mouse Aim → Set shooting direction (includes a sniper line to help aim)
- ESC → Pause / Resume Game
- R → Restart on Game Over
- SPACE → Start game

------------------------------------------------------

2. ELEMENT SYSTEM:
- Fire
- Water
- Electric
- Nature

Each element counters another:
- Fire > Nature
- Nature > Electric
- Electric > Water
- Water > Fire

Elemental damage multipliers:
- Counter → 2x damage
- Equal → 1x damage
- Weak → 0.5x damage

------------------------------------------------------

3. REACTION SYSTEM:
Hitting the right elemental counter triggers a special effect:
- Fire + Nature → Burning
- Nature + Electric → Overgrowth
- Electric + Water → Electro-Charged
- Water + Fire → Vaporize

------------------------------------------------------

4. UPGRADE SYSTEM:
Every time you level up, you can pick 1 upgrade out of 15 available power-ups. Each one can be upgraded up to level 3.

Upgrade categories:
A. Combat Buffs:
- Rapid Protocol - Increases player attack speed (ATK SPD).
- Elemental Exploit - Increases counter-element damage.
- Multi-Core Output - Increases the number of projectiles/bullets.
- Toxic Field - Creates a yellow area around the player that damages enemies.
- Overcharged Rounds - Increases bullet size.

B. Core Enhancements:
- Reinforced Core - Increases player max HP.
- Kinetic Dampener - Reduces incoming damage from enemies.
- Mobility Boost - Increases player movement speed (SPD).
- Data Assimilation - Increases EXP gain.
- Auto-Repair System - Adds HP regeneration.

C. Field Anomalies:
- Vital Surge - Light green orb that heals the player when picked up.
- Barrier Pulse - Light blue orb that grants temporary immunity.
- Area Detonation - Orange orb that triggers an explosion area, damaging enemies for a short time.
- Cryo Lock - White-blue orb that briefly freezes all enemies.
- Overdrive Catalyst - Pink orb that doubles player damage (2x) for a short time.

------------------------------------------------------

5. ENEMY PASSIVES:
Each enemy has its own element and unique ability:
- Fire → Smaller size, lower HP, fairly fast movement SPD. (Passive: Enters "Rage Mode" at low HP -> dashes quickly toward the player)
- Water → Larger size, fairly high HP, relatively slow movement SPD. (Passive: Leaves bubbles around the map that damage the player on contact)
- Electric → Normal size, normal HP, slightly fast movement SPD. (Passive: Fires projectiles at the player)
- Nature → Larger size, very high HP, very slow movement SPD. (Passive: Splits into 2 smaller "baby" Nature enemies upon death)
Enemies get stronger as the player's level increases.

------------------------------------------------------

6. SCORE SYSTEM:
- Defeating enemies → earn score.
- Score gain increases at higher levels.
- High score is saved to highscore.txt.
- High score is calculated after Game Over (when player HP = 0).

------------------------------------------------------

7. LEVEL SYSTEM:
- Every level up lets you choose an upgrade.
- Max level is reached once you've collected all upgrades (level 45–46).
- If you survive until max level, the game switches to "Survival Mode", where enemies enter "Overclock" mode.
- During "Overclock" mode, the score multiplier increases, but EXP gain stops.

------------------------------------------------------

There are still plenty of improvements I'd like to add, like animations, effects, and sound.
Since the code is already over 1,000 lines, I'm putting those on hold for now, since the list of ideas is pretty much endless. Might add them in the next version (1.1).
Hope you enjoy the game, and sorry if there are any bugs or rough edges. Thanks for reading this far!
Made By: Frazier
Version 1.0
(Make sure to install the pygame module first if it's not available yet)
