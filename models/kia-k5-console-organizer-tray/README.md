# 2025 Kia K5 Center Console Armrest Organizer Tray

Parametric, support-free ASA drop-in upper organizer tray created in **SolidCraft** for the deep center console armrest bin of the 2025 Kia K5 (DL3 platform). Features a support-free 45° flared suspension lip, five daily-driver compartments (sunglasses, wallet/phone, twin small-item pockets, and rear card/coin bay), a 45°-walled front USB-C cable pass-through notch, and a rear finger-lift scoop.

![2025 Kia K5 Center Console Armrest Organizer Tray Preview](kia-k5-console-organizer-tray_preview.png)

## Files

- [`kia-k5-console-organizer-tray.sc`](kia-k5-console-organizer-tray.sc) — Editable native SolidCraft project (parametric timeline + 20 user parameters)
- [`kia-k5-console-organizer-tray.stl`](kia-k5-console-organizer-tray.stl) — Print-ready mesh (flat bottom at `Z = 0`, 0% supports)
- [`kia-k5-console-organizer-tray.step`](kia-k5-console-organizer-tray.step) — Parametric CAD solid
- [`kia-k5-console-organizer-tray_preview.png`](kia-k5-console-organizer-tray_preview.png) — SolidCraft isometric preview render

## Dimensions & Design Highlights

- **Overall rim footprint:** `251.0 × 163.0 × 48.0 mm` (L × W × H; lower drop-in body is `240.0 × 152.0 mm` — parameterized starting dims estimated from aftermarket 2021–2026 Kia K5 DL3 trays; verify your console bin inner opening and adjust `tray_l`, `tray_w`, and `lip_w` in SolidCraft before printing)
- **Support-free hanging lip:** `5.5 mm` outward 45° lofted flare (`Z = 39.0 → 44.5 mm`) topped by a `3.5 mm` vertical rim band — rests cleanly on the console ledge while printing upright with **0% supports**
- **5-zone compartment layout:**
  - Front full-width bay (`80 × 146 mm`) for sunglasses or a small pouch
  - Center-right wide bay (`94 × 79 mm`) for phone, wallet, or garage remote
  - Center-left twin small pockets (`~46 × 63 mm` each) for lip balm, AirPods, mints, or hair clips
  - Rear full-width bay (`56 × 146 mm`) for loyalty/parking cards, pens, or coins
- **Cable & lift cutouts:** 45°-walled front USB-C cable pass-through notch (`12 mm` bottom width × `16 mm` deep) and rear finger-lift scoop (`24 mm` bottom width × `8 mm` deep)
- **ASA anti-warp design:** `14 mm` outer corner radius (`19.5 mm` on rim), `3.5 mm × 45°` bottom chamfer, uniform `3.0 mm` outer walls and `3.2 mm` floor stiffened across the full span by 4 full-depth internal divider ribs (`2.6 mm`)
- **Model volume:** `276.6 cm³` (`239.4 g` ASA at 4 walls / 40% gyroid infill, `~8h 22m` on Bambu Lab H2D with `H2D-strong-0.20-ASA` + `H2D-ASA-Glacier`; lighter/faster at 15–20% infill)
- **Print settings:** ASA (`270 °C` nozzle, `100 °C` Glacier bed, 5 mm brim, closed chamber, **supports OFF**)

## Key SolidCraft User Parameters

Open [`kia-k5-console-organizer-tray.sc`](kia-k5-console-organizer-tray.sc) in SolidCraft to dial in your exact armrest bin measurements:

- `tray_l` (`240 mm`), `tray_w` (`152 mm`), `tray_h` (`48 mm`), `corner_r` (`14 mm`)
- `lip_w` (`5.5 mm`), `lip_h` (`3.5 mm`), `wall` (`3 mm`), `floor_t` (`3.2 mm`)
- `div_t` (`2.6 mm`), `div_drop` (`8 mm`), `front_bay_l` (`80 mm`), `rear_bay_l` (`56 mm`), `split_y` (`-8 mm`)
- `bot_chamfer` (`3.5 mm`), `rim_chamfer` (`1 mm`), `inner_chamfer` (`1.5 mm`), `cable_w` (`12 mm`), `cable_d` (`16 mm`), `lift_w` (`24 mm`), `lift_d` (`8 mm`)
