# The Living Stratum — Kalimpong 3D Atlas 🏔️

## What we built
Imagine a model of the Kalimpong mountains made of dark glowing metal instead of dirt and grass — like the whole town was recast in bronze and obsidian. The rivers glow orange like lava under glass, the forests sparkle green like fireflies breathing, old-time mule caravans walk glowing trails toward Tibet when you turn a time knob back to 1900, and real-looking fog crawls up out of the valley when you turn up the rain. It all runs in one web page — no internet, no installs, no libraries.

## How I use it manually
```bash
open ~/claude_workspace/kalimpong-living-stratum/index.html
```
→ Opens the atlas in your browser. You start on the valley floor looking UP at the glowing ridge (Deolo on the left, Durpin monastery on the right).

- **Drag the mouse** → orbit the mountain.
- **Scroll wheel** → fly closer or further.
- **Slide τ back to 1900** → modern lights fade to flickering lanterns, the monastery vanishes (it wasn't built until 1976), and mule caravans light up the wool road to Jelep La.
- **Slide Rain up past 60** → violet-core rain falls, fog thickens, and steep slopes start throbbing ember-red (that's the landslide warning language).

## New powers (v2) 🆕
- **Real mountain**: the terrain is now the *actual* Kalimpong elevation (satellite-measured, baked right into the file — valley at 93 m to peaks at 2,177 m). No internet needed to see it.
- **Live weather** ☁️: tick "Live weather" and the page asks a free weather service what's happening in Kalimpong *right now* — real rain, humidity, and wind drive the fog and storm. Refreshes every 10 minutes. If you're offline it says so and the sliders stay manual.
- **Core sample** 🔪: tick "Core sample" and drag its slider — a giant invisible knife slices the mountain and you see the striped rock layers inside, with a glowing bronze rim where the cut meets the surface.

## What runs automatically
Nothing runs in the background — it's a single static HTML file. Everything animates by itself once the page is open: the forests breathe on a 26-second cycle, the monastery pulses light up its own bones every 4.5 seconds, the river flows, the fog crawls. The "Dawn cycle" button plays a 20-second show where fog swells and burns off on its own.

| Command / Control | What It Does | When I Use It |
|---|---|---|
| `open index.html` | Launches the atlas | Any time |
| Stratum I checkbox | Bronze metal look ↔ plain gray survey terrain | To compare art vs. plain map |
| Stratum II checkbox | Green breathing forest glow on/off | To see bare structure |
| Stratum III + τ slider | Time travel 1865–2026 | To watch the Silk Road era |
| Stratum IV + Rain/Fog | Weather engine on/off | Monsoon drama / landslide view |
| Reset view | Back to the valley-floor look-up shot | When you get lost orbiting |
| Core sample + slider | Slices the mountain, shows rock layers | Geology show-and-tell |
| Live weather | Real Kalimpong rain/fog/wind, auto-refresh 10 min | Monsoon season 🌧️ |
| `python3.11 build_dem.py` | Re-downloads real elevation, rebakes `dem.b64` | Only if terrain data needs refreshing |

## A typical session
Open the file. Watch the ridge burn bronze against the void for a second. Click "Dawn cycle" and watch fog pour out of the Teesta gorge and swallow the town, glowing orange where it crosses the river. Then drag τ back to 1920: the town goes sepia, lanterns flicker, and strings of caravan lights march northeast off the edge of the world toward Jelep La. Slide back to 2026 and the monastery reignites on Durpin Dara.

---
*Grown-up note: implementation of the "Living Stratum" blueprint (2026-07-03). v2 (2026-07-04) replaced procedural terrain with real SRTM-derived elevation (AWS terrarium tiles → 256² 16-bit heightmap embedded as base64, `build_dem.py` rebakes), added live Open-Meteo weather (8 s timeout, graceful offline), and the core-sample cross-section with procedural gneiss banding. Landmark wireframes sit at true coordinates (Durpin monastery 27.0472°N 88.4635°E, Morgan House 27.0498°N 88.4713°E). Procedural terrain remains as automatic fallback if the DEM block is missing. Remaining blueprint stages: SVO/SDF pipeline, drone hero zones. Raw WebGL2, zero runtime dependencies, one file.*
