---
description: Game Development Full Lifecycle - GDD Core Loop, Game UI/UX, Audio, Save/Load, 60 FPS Engine Architecture, Steam/ASO Store Discovery
---

# 🎮 Game Development Lifecycle

## Pre-conditions
- `project.json.project_type` = `game`
- Target engine identified (Unity / Unreal / Godot / Phaser / PixiJS / Bevy / custom)

## Steps

1. **@speckit.gamedev** — Engine & Project Setup
   - Engine configuration, project hierarchy (`assets/`, `scenes/`, `scripts/`, `config/`, `audio/`), Docker environment for web games or native build CI.

2. **@speckit.gamedev** — Game Design (GDD) & Core Loop Mechanics
   - Define Core Gameplay Loop: `[Action] ➔ [Juice Feedback] ➔ [Reward / XP] ➔ [Upgrade] ➔ [Next Challenge]`.
   - Externalize balancing parameters into data files (`config/*.json` or CSV).

3. **@speckit.gamedev** — Core Architecture & 60 FPS Game Loop
   - Physics fixed timestep (`FixedUpdate`), variable render interpolation.
   - Entity-Component-System (ECS) or component composition, FSM state machines.

4. **@speckit.gamedev** — Game UI/UX & Controller Navigation
   - HUD screen anchoring (diegetic & non-diegetic overlays, floating combat text).
   - Gamepad / Controller first navigation with clear focus states and dynamic glyphs.
   - Screen shake trauma decay, hit-stop freeze frames, and UI particle juice.

5. **@speckit.gamedev** — Audio & Sound Mixer Pipeline
   - Master / Music / SFX / Voice mixer channels, audio pooling, 3D spatial sound.

6. **@speckit.gamedev** — Save/Load & State Persistence
   - Multi-slot versioned serialization, schema migration, Steam Cloud / mobile cloud compatibility.

7. **@speckit.gamedev & @speckit.game-native-js** — Asset Optimization & Performance
   - 60 FPS frame-budget profiling, zero allocation in hot loops (Object Pooling), 2D texture atlas / 3D LODs.

8. **@speckit.gamedev** — Store Discovery & Game GEO
   - Steam Store page (Short Hook, GIF description, Genre tags), Mobile ASO, Game GEO wiki (`llms.txt`), Press Kit.

9. **@speckit.tester** — Playtest & Verification
   - Unit test deterministic calculations (damage, progression) and playtest checklist.

## Success Criteria
- ✅ Game loop consistently maintains frame budget (60 FPS / 16.6ms).
- ✅ Zero gameplay balance hardcoding (100% data-driven config).
- ✅ Controller navigation & multi-resolution HUD work seamlessly on Steam Deck & Ultrawide.
- ✅ Save/Load preserves game state across game sessions with backward compatibility.
- ✅ Store discovery copy & tags optimized for Steam / ASO / AI Search.

