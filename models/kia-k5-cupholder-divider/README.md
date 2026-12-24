# 2025 Kia K5 Center Cupholder Divider (Stanley 40oz)

Parametric, support-free ASA center pinch divider created in **SolidCraft** for the open hourglass center console cupholder well in the 2025 Kia K5 (GT-Line / LXS / EX / GT). Drops straight into the pinched middle waist between the front and rear drink positions to brace a **Stanley 40oz Quencher H2.0** tumbler in front and a second tumbler or cup in back—no screws, clips, or adhesive.

![2025 Kia K5 Center Cupholder Divider Preview](kia-k5-cupholder-divider_preview.png)

## Files

- [`kia-k5-cupholder-divider.sc`](kia-k5-cupholder-divider.sc) — Editable native SolidCraft project (parametric timeline + 12 user parameters)
- [`kia-k5-cupholder-divider.stl`](kia-k5-cupholder-divider.stl) — Print-ready mesh (printed **top-face down** at `Z = 0` for a textured Glacier/PEI OEM top surface, 0% supports)
- [`kia-k5-cupholder-divider.step`](kia-k5-cupholder-divider.step) — Parametric CAD solid
- [`kia-k5-cupholder-divider_preview.png`](kia-k5-cupholder-divider_preview.png) — SolidCraft isometric preview render (shown in print orientation, open underside up)

## Dimensions & Design Highlights

- **Overall footprint:** `62.0 × 84.0 × 65.0 mm` (L × W × H; `22.0 mm` center neck thickness between the two concave cup arcs)
- **Dual concave cradles:** `82.0 mm` front bore sized for a **Stanley 40oz Quencher H2.0** (`79–80 mm` lower base + smooth drop-in clearance) and `80.0 mm` rear bore for a second tumbler/cup — both independently parameterized so you can tighten either side for narrow cans or widen for silicone boots
- **Top-face-down textured print orientation:** Printed upside down with the solid visible top face flat on the BIQU Glacier plate so the exposed console surface gets a uniform fine matte texture matching Kia's interior trim, while the `1.8 mm × 45°` top perimeter chamfer prints cleanly at 45° and acts as a smooth cup lead-in
- **ASA-ready hollow shell + internal `+` cross-brace:** Uniform `3.6 mm` shelled walls open to the hidden underside, stiffened internally by a `2.8 mm` lateral + neck cross-rib for rock-solid resistance against heavy 40oz tumbler side loads with minimal ASA warp and 60%+ less filament
- **Model volume:** `91.8 cm³` (`86.4 g` ASA at 4 walls / 40% gyroid infill, `~3h 20m` on Bambu Lab H2D with `H2D-strong-0.20-ASA` + `H2D-ASA-Glacier`)
- **Print settings:** ASA (`270 °C` nozzle, `100 °C` Glacier bed, 5 mm brim, closed chamber, **supports OFF**)

## Key SolidCraft User Parameters

Open [`kia-k5-cupholder-divider.sc`](kia-k5-cupholder-divider.sc) in SolidCraft to dial in your exact K5 cupholder waist width:

- `wedge_w` (`84 mm`) — Left-to-right width across the K5 cupholder center pinch
- `wing_l` (`62 mm`) — Front-to-back outer flank length
- `neck_t` (`22 mm`) — Center neck thickness between front and rear cup arcs
- `front_cup_dia` (`82 mm`), `rear_cup_dia` (`80 mm`), `height` (`65 mm`)
- `wall` (`3.6 mm`), `rib_t` (`2.8 mm`), `outer_fillet_r` (`3.5 mm`), `tip_fillet_r` (`2 mm`), `top_chamfer` (`1.8 mm`), `bot_chamfer` (`2 mm`)
