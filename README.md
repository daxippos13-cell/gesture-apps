# Gesture Apps

Real-time hand-gesture web apps that run **entirely in your browser**. No server, no uploads — the webcam feed and the AI model both stay on your device.

**Live site:** `**https://daxippos13-cell.github.io/gesture-apps/**`

## Apps

### 🟣 Cursed Technique (`jjk.html`)
A *Jujutsu Kaisen* hand-sign trainer. Hand signs trigger domain expansions rendered as a Three.js particle field that morphs between shapes.

| Hand sign | Technique |
|---|---|
| ✌️ index + middle | **Infinite Void** (領域展開 無量空処) |
| ☝️ index up | **Reverse Cursed Technique: Red** (術式反転「赫」) |
| ✊ fist / pinch | **Hollow Purple** (虚式「茈」) |
| 🙏 hands clasped | **Malevolent Shrine** (伏魔御厨子) |
| — no hand | Neutral |

Keys **1–5** force a state. On touch devices, **tap the background** to cycle.

### 🐱 Cat Memes (`cats.html`)
Gestures map to real cat meme images: fist, shush, middle finger, shaka, peace, palm, thumbs up, rock on.

## Tech

- **[MediaPipe Tasks Vision](https://developers.google.com/mediapipe)** — 21-point hand landmark detection (WASM, GPU with CPU fallback)
- **[Three.js](https://threejs.org/)** r128 — GPU particle system with additive blending
- Vanilla HTML/CSS/JS, no build step
- All dependencies vendored in `vendor/` and `models/` so the site works offline

Gesture recognition uses **joint-angle geometry** (bend angle at each knuckle) rather than fingertip distances, which makes it rotation-invariant — signs are recognised regardless of how the hand is tilted.

## Mobile

Responsive down to 360px, with a reduced particle count (3,200 vs 9,000) and lower pixel ratio on phones to keep the framerate smooth. Includes a front/back camera flip button and tap-to-cycle controls.

- **iPhone:** use Safari
- **Android:** use Chrome

> Camera access requires **HTTPS**, which GitHub Pages provides automatically.

## Run locally

```bash
python3 serve.py     # then open http://localhost:8090/
```

`localhost` counts as a secure context, so the camera works without HTTPS.

## Privacy

No analytics, no network calls at runtime, no data collection. The model files are served from this repo, and video frames never leave the browser.
