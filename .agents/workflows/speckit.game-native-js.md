---
description: Native JS/TS Web Game Lifecycle - fixed loop, pooling, HUD, input, and profiling
---

# Native JS/TS Web Game Lifecycle

## Preconditions
- Confirm the engine, target browsers, frame budget, and `game_native_js` project type.
- Identify simulation, rendering, asset, input, audio, and multiplayer boundaries.

## Steps
1. Establish a clamped fixed-step simulation and interpolated render loop.
2. Pool hot-path entities, use atlases, and externalize typed balance data.
3. Compose canvas rendering with accessible DOM HUD and unified input.
4. Profile frame time, memory, input, audio, and responsive behavior in Docker.

## Completion Gate
Evidence shows stable frame budget, deterministic mechanics, readable HUD, and no memory leaks.
