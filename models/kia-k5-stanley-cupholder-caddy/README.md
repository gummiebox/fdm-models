# 2025 Kia K5 Stanley 40oz Cupholder Insert & Mini Caddy

Parametric, support-free ASA car interior insert created in **SolidCraft** for the oversized semi-square center console cupholder well in the 2025 Kia K5 (including GT-Line). Cradles a **Stanley 40oz Quencher H2.0** tumbler low and rattle-free while turning the leftover console length into a divided two-pocket mini caddy for lip balm, hand sanitizer, key fob, or hair ties.

![2025 Kia K5 Stanley 40oz Cupholder Insert & Mini Caddy Preview](kia-k5-stanley-cupholder-caddy_preview.png)

## Files

- [`kia-k5-stanley-cupholder-caddy.sc`](kia-k5-stanley-cupholder-caddy.sc) — Editable native SolidCraft project (parametric timeline + 15 user parameters)
- [`kia-k5-stanley-cupholder-caddy.stl`](kia-k5-stanley-cupholder-caddy.stl) — Print-ready mesh (flat bottom at `Z = 0`, 0% supports)
- [`kia-k5-stanley-cupholder-caddy.step`](kia-k5-stanley-cupholder-caddy.step) — Parametric CAD solid
- [`kia-k5-stanley-cupholder-caddy_preview.png`](kia-k5-stanley-cupholder-caddy_preview.png) — SolidCraft isometric preview render

## Dimensions & Design Highlights

- **Overall footprint:** `132.0 × 96.0 × 70.0 mm` (L × W × H; parameterized starting dims for the 2025 K5 oversized cupholder cavity — measure your console opening and dial in `outer_l`, `outer_w`, `outer_r`, and `height` before a full ASA print, or slice the bottom 8 mm as a quick fit-check ring)
- **Stanley 40oz Quencher H2.0 well:** `82.0 mm` bore (`79–80 mm` documented lower barrel + smooth drop-in clearance; bump to `84.5 mm` if using a silicone boot), `66.4 mm` internal depth (keeps the center of gravity low and stays 10 mm below the Stanley's ~80 mm flare point), plus a `3.0 mm × 45°` top lead-in funnel chamfer
- **Divided mini caddy:** `38.8 × 88.8 mm` rounded pocket split into two `~39 × 43 mm` compartments by a recessed `2.8 mm` divider (`14 mm` below rim) with a 45°-walled rear finger-grab scoop
- **ASA-ready geometry:** `3.6 mm` perimeter walls and floor, generous `16 mm` outer corner radius to resist warp, `4.5 mm × 45°` bottom perimeter chamfer to clear OEM cupholder bottom fillets and prevent elephant's foot, sealed solid floor to catch spills/condensation
- **Model volume:** `299.8 cm³` (`197.8 g` ASA at 4 walls / 40% gyroid infill, `~9h 0m` on Bambu Lab H2D with `H2D-strong-0.20-ASA` + `H2D-ASA-Glacier`; lighter/faster at 15–20% infill)
- **Print settings:** ASA (`270 °C` nozzle, `100 °C` Glacier bed, 5 mm brim, closed chamber, **supports OFF**)

## Key SolidCraft User Parameters

Open [`kia-k5-stanley-cupholder-caddy.sc`](kia-k5-stanley-cupholder-caddy.sc) in SolidCraft to tailor the fit cleanly:

- `outer_l` (`132 mm`), `outer_w` (`96 mm`), `outer_r` (`16 mm`), `height` (`70 mm`)
- `stanley_dia` (`82 mm`), `wall` (`3.6 mm`), `floor_t` (`3.6 mm`), `mid_wall` (`4 mm`)
- `div_t` (`2.8 mm`), `div_drop` (`14 mm`)
- `bot_chamfer` (`4.5 mm`), `lead_chamfer` (`3 mm`), `rim_chamfer` (`1.2 mm`), `scoop_bot_w` (`18 mm`), `scoop_d` (`11 mm`)
