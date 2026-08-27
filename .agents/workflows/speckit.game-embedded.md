---
description: Embedded Game Lifecycle - Unity WebGL / Godot WASM Bridge, COOP/COEP Headers, Shell UI, Preload Streaming & Platform SDKs
---

# 🕹️ Embedded Web Game Lifecycle

## Pre-conditions
- `project.json.project_type` = `game_embedded` (or `game` with embedded target)
- Engine export ready or pipeline defined (Unity WebGL / Godot 4 HTML5 / PlayCanvas / Iframe)

## Steps

1. **@speckit.game-embedded** — Engine Export & Server Infrastructure Setup
   - Configure Nginx / Docker / Vite headers: `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Embedder-Policy: require-corp` for `SharedArrayBuffer` support.
   - Configure Brotli (`.br`) / Gzip (`.gz`) static pre-compression and WASM MIME types.

2. **@speckit.game-embedded** — 2-Way Game Bridge Architecture
   - Define TypeScript interfaces for actions and events.
   - Implement Host ➔ Game dispatcher (`SendMessage` / `JavaScriptBridge.eval` / `postMessage`).
   - Implement Game ➔ Host event listeners (C# `.jslib` / Godot JS window callbacks).

3. **@speckit.game-embedded & @speckit.frontend** — Web Shell & Responsive Container
   - Aspect ratio locking container (`16:9`, `4:3`, `9:16`).
   - Fullscreen API toggles & Mobile screen orientation detection/prompts.
   - Canvas focus & keyboard event isolation.

4. **@speckit.game-embedded** — Loading Screen & Cache Strategy
   - Progress bar tracking WASM fetch, data package download, and engine instantiation.
   - Service Worker / IndexedDB cache for offline play and instant repeat loads.

5. **@speckit.game-embedded** — Platform SDK & Monetization Hooks
   - Telegram Mini Apps (`@twa-dev/sdk`) / Discord Activities SDK integration.
   - Rewarded video ad / interstitial lifecycle (audio/loop pausing & resumption).

6. **@speckit.tester** — Bridge Verification & Cross-Browser Test
   - Test bridge event roundtrip latency and payload data integrity.
   - Verify Safari iOS, Chrome Android, and Desktop Firefox compatibility.

## Success Criteria
- ✅ 2-Way Bridge communicates seamlessly with zero data serialization errors.
- ✅ SharedArrayBuffer functions without security header violations.
- ✅ Loading progress smoothly reaches 100% with no black screen pauses.
- ✅ Game shell scales responsively across mobile portrait/landscape and desktop.
