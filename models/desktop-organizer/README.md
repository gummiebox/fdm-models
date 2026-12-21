# Desktop Organizer

Soft-minimalist desktop organizer combining a cased phone charging stand with concealed rear USB-C cable routing, a tall pen cup, and a concave paperclip scoop tray in one support-free print.

![Desktop Organizer Preview](desktop-organizer_preview.png)

## Files

- [`desktop-organizer.stl`](desktop-organizer.stl) — Print-ready mesh (flat bottom at `Z = 0`)
- [`desktop-organizer.step`](desktop-organizer.step) — Parametric CAD solid
- [`desktop-organizer.py`](desktop-organizer.py) — Parametric `build123d` source
- [`desktop-organizer_preview.png`](desktop-organizer_preview.png) — Multi-view CAD preview

## Dimensions & Features

- **Overall footprint:** `194 × 118 × 108 mm` (W × D × H)
- **Phone stand (left, 96 mm wide):**
  - 22° lean from vertical (68° viewing angle), 19 mm perpendicular cradle depth — sized for an iPhone 18 Pro Max in a protective case
  - Solid 7.5 mm front lip (no front cord notch)
  - Pointed A-frame cutout beneath the backrest to reduce filament while keeping overhangs ≤ 45°
- **Rear USB-C cable routing:**
  - 18 mm wide vertical drop slot behind the front lip feeding into a 45° gabled rear exit tunnel (`Z` peak 23 mm inside the 28 mm base)
- **Pen cup (back-right):** `80 × 56 × 104 mm` soft squircle cavity with 3.6 mm walls and filleted top rim
- **Scoop tray (front-right):** `80 × 41 × 18 mm` deep with a 10 mm floor fillet for easy finger-scooping of paperclips and small items
- **Base finishing:** 1 mm bottom anti-elephant-foot chamfer and rounded 12 mm outer vertical corners

## Recommended Print Settings

Tested/sliced for **Bambu Lab H2D** (OrcaSlicer):

| Setting | Value |
| --- | --- |
| Material | PLA (or PETG) |
| Layer height | 0.20 mm |
| Walls | 2–3 |
| Infill | 15% |
| Supports | **Off** (100% support-free) |
| Orientation | Flat bottom on build plate (`Z = 0`) |
| Estimated print time | ~7h 04m (540 layers at 0.20 mm on H2D) |
