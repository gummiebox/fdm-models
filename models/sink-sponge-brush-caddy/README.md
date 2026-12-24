# Self-Draining Kitchen Sink Sponge & Brush Caddy

Parametric, support-free countertop sink caddy created in **SolidCraft**. Features a continuous 5° sloped drain floor feeding an extended front over-sink spout, raised anti-soggy drainage ribs in both compartments, a 45°-peaked drainage tunnel under the divider so the tall brush bay drains into the same spout, a 45° beveled front finger-grab opening, and 45°-peaked side ventilation slots for rapid air drying.

![Self-Draining Kitchen Sink Sponge & Brush Caddy Preview](sink-sponge-brush-caddy_preview.png)

## Files

- [`sink-sponge-brush-caddy.sc`](sink-sponge-brush-caddy.sc) — Editable native SolidCraft project (parametric timeline + user parameters)
- [`sink-sponge-brush-caddy.stl`](sink-sponge-brush-caddy.stl) — Print-ready mesh (flat bottom at `Z = 0`, 0% overhangs)
- [`sink-sponge-brush-caddy.step`](sink-sponge-brush-caddy.step) — Parametric CAD solid
- [`sink-sponge-brush-caddy_preview.png`](sink-sponge-brush-caddy_preview.png) — SolidCraft isometric preview render

## Dimensions & Design Highlights

- **Overall footprint:** `162.6 × 122.0 × 76.0 mm` (W × D × H, including 22 mm front drain spout)
- **Sponge bay (left):** `105 × 93.6 mm` interior, `44 mm` wall height, 5 stadium-rounded drainage ribs (`17.5 mm` top height)
- **Tall brush bay (right):** `48 × 93.6 mm` interior, `76 mm` wall height, 2 drainage ribs + 45°-peaked bottom drain tunnel to the main spout
- **Drainage:** Continuous `5°` sloped internal floor (`14.9 mm` rear → `4.5 mm` spout tip), unobstructed front collector gutter, tapered spout rails
- **Model volume:** `275.4 cm³` (`~229.5 g` PETG at 4 walls / 40% gyroid infill, ~5h 23m on Bambu Lab H2D; lighter at 15–20% infill)
- **Print settings:** PETG (water/soap resistant) or ASA (hot-water / sunny windowsill heat resistance), `0.20 mm` layer height, 3–4 walls, 15–40% gyroid infill, **supports OFF**

## Key SolidCraft User Parameters

Open [`sink-sponge-brush-caddy.sc`](sink-sponge-brush-caddy.sc) in SolidCraft to tweak any driving parameter cleanly:

- `sponge_bay_w` (`105 mm`), `brush_bay_w` (`48 mm`), `caddy_depth` (`100 mm`)
- `sponge_wall_h` (`44 mm`), `brush_wall_h` (`76 mm`), `wall_t` (`3.2 mm`)
- `spout_len` (`22 mm`), `spout_w` (`38 mm`), `floor_front_z` (`4.5 mm`), `drain_angle` (`5 deg`)
- `rib_w` (`3.0 mm`), `rib_top_z` (`17.5 mm`), `sponge_ribs` (`5`), `vent_count` (`3`), `corner_r` (`8 mm`)
