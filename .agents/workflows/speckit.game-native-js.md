---
description: Native JS/TS Web Game Lifecycle - Phaser 3 / PixiJS / Three.js, 60 FPS Fixed Loop, Object Pooling, Data Balancing & Hybrid DOM HUD
---

# 🚀 Native JS/TS Web Game Lifecycle

## Pre-conditions
- `project.json.project_type` = `game_native_js` (or `game` with native JS target)
- Engine/Library chosen (Phaser 3 / PixiJS / Three.js / Babylon.js / Kaplay)

## Steps

1. **@speckit.game-native-js** — Engine & Fixed Loop Initialization
   - Setup Vite + TypeScript game runtime environment.
   - Implement decoupled `FixedUpdate(fixedDelta)` physics and interpolated `requestAnimationFrame` render loop with delta-time clamping.

2. **@speckit.game-native-js** — Object Pooling & Zero-Allocation Hot Loops
   - Pre-allocate memory pools for bullets, enemies, particles, and floating text.
   - Texture Atlas / SpriteSheet loading to minimize WebGL draw calls.

3. **@speckit.game-native-js** — Data-Driven Game Mechanics & Balancing
   - Externalize all stats (HP, damage, cooldowns, loot tables) into `src/config/balance/*.json`.
   - Implement type-safe balance schemas.

4. **@speckit.game-native-js & @speckit.uiux** — Hybrid Canvas + DOM HUD Architecture
   - Canvas/WebGL dedicated to game world rendering.
   - HTML/TailwindCSS DOM overlay for crisp vector HUD, inventory, dialogue, and scoreboards.
   - Multi-resolution scaling (Fit / Envelop) for mobile and desktop.

5. **@speckit.game-native-js** — Web Audio & Unified Multi-Input
   - Multi-bus Web Audio manager (Master, BGM, SFX, UI) with user-interaction resume handler.
   - Input abstraction layer covering Keyboard, Mouse, Virtual Touch D-pad, and Gamepad API.

6. **@speckit.event-realtime & @speckit.game-native-js** — Multiplayer Networking (If applicable)
   - Real-time client prediction, entity interpolation, and server state sync via Colyseus / WebSockets.

7. **@speckit.tester** — Performance Budget Profiling & Playtest
   - Verify steady 60 FPS under heavy combat/particle stress without GC pauses.
   - Test balance calculation deterministic formulas.

## Success Criteria
- ✅ 60 FPS maintained steadily (< 16.6ms / frame) with zero memory leaks or GC spikes.
- ✅ 100% data-driven parameters with no hardcoded combat stats.
- ✅ Hybrid DOM HUD crisp and readable across all viewport sizes.
- ✅ Instant game start (< 2s first load).
