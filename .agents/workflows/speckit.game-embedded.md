---
description: Embedded Game Lifecycle - Unity WebGL / Godot WASM bridge and responsive shell
---

# Embedded Game Lifecycle

## Preconditions
- Confirm the engine export, target browsers, and `game_embedded` project type.
- Identify cross-origin, compression, asset-cache, input, audio, and platform constraints.

## Steps
1. Configure COOP/COEP, WASM MIME types, and Brotli/Gzip assets.
2. Define typed host-to-game and game-to-host events with lifecycle failures.
3. Build responsive shell, loading progress, fullscreen, orientation, and focus isolation.
4. Verify bridge round trips, cache behavior, mobile input, and cross-browser support in Docker.

## Completion Gate
Evidence shows valid headers, bridge payload integrity, responsive loading, and no console errors.
