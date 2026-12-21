from build123d import *
import math

# ==============================================================================
# Desktop Organizer — Soft Minimalist + Rear USB-C Cable Routing
# Sized for iPhone 18 Pro Max (163.4 x 78.0 x 8.75 mm) with protective case
# Print orientation: flat bottom at Z=0, 100% support-free (<= 45 deg overhangs)
# ==============================================================================

# ---- Overall footprint (mm) ----
W = 194.0            # Total width (X)
D = 118.0            # Total depth (Y: 0 = front, D = back)
H_base = 28.0        # Unified base deck height (Z)
R_outer = 12.0       # Outer base vertical corner radius
bottom_chamfer = 1.0 # Anti-elephant-foot bottom chamfer

# ---- Section 1: Phone stand (Left, X: 0 .. phone_zone_w) ----
# iPhone 18 Pro Max bare: 163.4 H x 78.0 W x 8.75 T mm
# Cased assumption: ~168 H x 84 W x 13-16 T mm (generous 19 mm cradle depth)
phone_zone_w = 96.0
lean_deg = 22.0      # 22 deg from vertical = 68 deg viewing angle
lean_rad = math.radians(lean_deg)

lip_thick = 7.5      # Solid front lip thickness (no front cord cutout!)
lip_top_z = 43.0     # Front lip height (holds phone securely, clears swipe-up bar)
shelf_front_z = 35.0 # Top of sloped phone ledge just behind front lip
cradle_depth = 19.0  # Perpendicular depth for cased iPhone 18 Pro Max

backrest_top_z = 108.0
backrest_slab_t = 11.0       # Thickness of front & rear A-frame legs
backrest_rear_y = 106.0      # Where rear leg meets the H_base deck (clears R_outer=12 at back)
backrest_top_corner_r = 12.0 # Soft top-left & top-right corners on backrest

# ---- Rear USB-C cable routing (centered on phone stand) ----
cable_x = phone_zone_w / 2.0
cable_w = 18.0          # Fits USB-C plugs up to ~16 mm wide
tunnel_wall_z = 14.0    # Vertical sidewall height of rear exit tunnel
# 45-deg gabled tunnel roof rises by cable_w / 2 = 9.0 -> peak at z = 23.0 mm
# Leaves 5.0 mm solid bridge above peak at back wall (H_base = 28.0)
slot_y_start = lip_thick + 1.5  # Solid 9.0 mm front wall, zero front cord exit

# ---- Section 2: Pen cup (Back-Right) ----
cup_w = 80.0
cup_d = 56.0
cup_h = 104.0
cup_cx = 147.0       # X: 107 .. 187 (7 mm margin to right edge, 11 mm gap to phone stand)
cup_cy = 83.0        # Y: 55 .. 111 (7 mm margin to back edge)
cup_wall = 3.6
cup_floor = 6.0
cup_r_out = 14.0
cup_r_in = cup_r_out - cup_wall

# ---- Section 3: Paperclip scoop tray (Front-Right) ----
tray_w = 80.0
tray_d = 41.0
tray_cx = 147.0      # Aligned cleanly with pen cup
tray_cy = 27.5       # Y: 7 .. 48 (7 mm margin to front, right, and pen cup)
tray_depth = 18.0    # Floor at z = 10.0 mm
tray_r_corner = 11.0
tray_r_floor = 10.0  # Large concave floor fillet for effortless finger-scoop

# ---- Derived phone stand YZ profile points ----
shelf_back_y = lip_thick + cradle_depth * math.cos(lean_rad)
shelf_back_z = shelf_front_z - cradle_depth * math.sin(lean_rad)
# Make sure shelf_back_z sits cleanly at or above H_base - 0.5
back_top_front_y = shelf_back_y + (backrest_top_z - shelf_back_z) * math.tan(lean_rad)
back_top_rear_y = back_top_front_y + backrest_slab_t

# ==============================================================================
# 1. Unified base deck (single clean solid at Z=0)
# ==============================================================================
outer_sketch = Pos(W / 2, D / 2, 0) * RectangleRounded(W, D, R_outer)
outer_mask = extrude(outer_sketch, amount=backrest_top_z + 20.0)
base = extrude(outer_sketch, amount=H_base)

# ==============================================================================
# 2. Phone Stand Upper Structure (starts inside base at Z = H_base - 4, zero Z=0 coplanarity)
# ==============================================================================
z_embed = H_base - 4.0
pts_phone = [
    (0.0, z_embed),
    (0.0, lip_top_z),
    (lip_thick, lip_top_z),
    (lip_thick, shelf_front_z),
    (shelf_back_y, shelf_back_z),
    (back_top_front_y, backrest_top_z),
    (back_top_rear_y, backrest_top_z),
    (backrest_rear_y, H_base),
    (backrest_rear_y, z_embed),
]
with BuildSketch(Plane.YZ) as sk_phone:
    with BuildLine():
        Polyline(*pts_phone, close=True)
    make_face()
    verts_lip = sk_phone.vertices().filter_by_position(Axis.Y, lip_top_z - 0.5, lip_top_z + 0.5)
    fillet(verts_lip, radius=3.0)
    verts_top = sk_phone.vertices().filter_by_position(Axis.Y, backrest_top_z - 0.5, backrest_top_z + 0.5)
    fillet(verts_top, radius=4.5)

# Extrude slightly oversized on -X (-5) so outer_mask trims X=0 cleanly once
phone_upper = Pos(-5.0, 0, 0) * extrude(sk_phone.sketch, amount=phone_zone_w + 5.0)

# Sleek A-frame cutout under the backrest (matches Option A aesthetic & saves filament!)
# Front leg inner wall parallel to 22-deg backrest; rear leg inner wall parallel to ~26-deg slope
# Pointed gothic apex -> 0.0 mm^2 unsupported overhangs!
rear_slope_dx = backrest_rear_y - back_top_rear_y
rear_slope_dz = backrest_top_z - H_base
rear_rad = math.atan2(rear_slope_dx, rear_slope_dz)

a_floor_z = H_base + 4.0  # Clears base deck & rear USB-C tunnel
y_front_at_floor = shelf_back_y + backrest_slab_t / math.cos(lean_rad) + (a_floor_z - shelf_back_z) * math.tan(lean_rad)
y_rear_at_floor = backrest_rear_y - backrest_slab_t / math.cos(rear_rad) - (a_floor_z - H_base) * math.tan(rear_rad)

dz_apex = (y_rear_at_floor - y_front_at_floor) / (math.tan(lean_rad) + math.tan(rear_rad))
z_apex = a_floor_z + dz_apex
y_apex = y_front_at_floor + dz_apex * math.tan(lean_rad)

pts_aframe = [
    (y_front_at_floor, a_floor_z),
    (y_apex, z_apex),
    (y_rear_at_floor, a_floor_z),
]
with BuildSketch(Plane.YZ) as sk_aframe:
    with BuildLine():
        Polyline(*pts_aframe, close=True)
    make_face()
    bot_verts = sk_aframe.vertices().filter_by_position(Axis.Y, a_floor_z - 0.5, a_floor_z + 0.5)
    fillet(bot_verts, radius=5.0)

# Open on the left side (-X) like Option A, closed 10 mm structural wall on the right
aframe_cut = Pos(-10.0, 0, 0) * extrude(sk_aframe.sketch, amount=phone_zone_w)
phone_upper = phone_upper - aframe_cut

# Trim cleanly to outer_mask (sets X=0 and rounds front-left corner of front lip with R_outer=12)
phone_upper = phone_upper & outer_mask

# Round top-left and top-right corners of the backrest cleanly using an XZ rounded silhouette
# Flare left side out below Z = 60 so it NEVER shares a coplanar X=0 face with outer_mask's lip!
with BuildSketch(Plane.XZ) as sk_back_round:
    with BuildLine():
        Polyline(
            (-10.0, 0.0),
            (phone_zone_w + 10.0, 0.0),
            (phone_zone_w + 10.0, 55.0),
            (phone_zone_w, 60.0),
            (phone_zone_w, backrest_top_z),
            (0.0, backrest_top_z),
            (0.0, 60.0),
            (-10.0, 55.0),
            close=True,
        )
    make_face()
    top_v = sk_back_round.vertices().filter_by_position(Axis.Y, backrest_top_z - 0.5, backrest_top_z + 0.5)
    fillet(top_v, radius=backrest_top_corner_r)

# Wait: make the right face at phone_zone_w + 0.02 and left face at -0.02 on the vertical strip
# so boolean intersection never hits coplanar grazing faces!
with BuildSketch(Plane.XZ) as sk_back_round:
    with BuildLine():
        Polyline(
            (-10.0, 0.0),
            (phone_zone_w + 10.0, 0.0),
            (phone_zone_w + 10.0, 55.0),
            (phone_zone_w + 0.02, 60.0),
            (phone_zone_w + 0.02, backrest_top_z + 0.02),
            (-0.02, backrest_top_z + 0.02),
            (-0.02, 60.0),
            (-10.0, 55.0),
            close=True,
        )
    make_face()
    top_v = sk_back_round.vertices().filter_by_position(Axis.Y, backrest_top_z - 0.5, backrest_top_z + 0.5)
    fillet(top_v, radius=backrest_top_corner_r)

back_round_mask = Pos(0, -5.0, 0) * extrude(sk_back_round.sketch, amount=-(D + 10.0))
phone_upper = phone_upper & back_round_mask

# ==============================================================================
# 3. Pen Cup (back-right soft squircle, embedded cleanly into base — no Z=0 coplanarity)
# ==============================================================================
cup_out_sk = Pos(cup_cx, cup_cy, z_embed) * RectangleRounded(cup_w, cup_d, cup_r_out)
cup_outer = extrude(cup_out_sk, amount=cup_h - z_embed)

cup_in_sk = Pos(cup_cx, cup_cy, cup_floor) * RectangleRounded(
    cup_w - 2 * cup_wall, cup_d - 2 * cup_wall, cup_r_in
)
cup_cavity = extrude(cup_in_sk, amount=cup_h - cup_floor + 5.0)
cup_cavity = fillet(cup_cavity.edges().filter_by_position(Axis.Z, cup_floor - 0.1, cup_floor + 0.1), 3.5)

# ==============================================================================
# 4. Combine main solid + hollow pen cup
# ==============================================================================
body = base + phone_upper + cup_outer
body = body - cup_cavity

# Fillet top rim of the pen cup
cup_top_edges = body.edges().filter_by_position(Axis.Z, cup_h - 0.2, cup_h + 0.2)
body = fillet(cup_top_edges, 1.5)

# ==============================================================================
# 5. Paperclip Scoop Tray (front-right concave bowl)
# ==============================================================================
tray_sk = Pos(tray_cx, tray_cy, H_base - tray_depth) * RectangleRounded(tray_w, tray_d, tray_r_corner)
tray_cut = extrude(tray_sk, amount=tray_depth + 5.0)
tray_floor_edges = tray_cut.edges().filter_by_position(Axis.Z, H_base - tray_depth - 0.1, H_base - tray_depth + 0.1)
tray_cut = fillet(tray_floor_edges, tray_r_floor)

body = body - tray_cut

# Soften top rim of the paperclip tray at Z = H_base
tray_rim_edges = (
    body.edges()
    .filter_by_position(Axis.Z, H_base - 0.15, H_base + 0.15)
    .filter_by_position(Axis.X, tray_cx - tray_w / 2.0 - 0.5, tray_cx + tray_w / 2.0 + 0.5)
    .filter_by_position(Axis.Y, tray_cy - tray_d / 2.0 - 0.5, tray_cy + tray_d / 2.0 + 0.5)
)
body = fillet(tray_rim_edges, 1.8)

# ==============================================================================
# 6. Rear USB-C Cable Routing (vertical drop slot + 45-deg gabled rear tunnel)
# ==============================================================================
slot_y_end = shelf_back_y - 0.3
slot_len = slot_y_end - slot_y_start
cable_slot = Pos(cable_x, slot_y_start + slot_len / 2.0, -1.0) * Box(
    cable_w, slot_len, shelf_front_z + 10.0,
    align=(Align.CENTER, Align.CENTER, Align.MIN)
)

tunnel_peak_z = tunnel_wall_z + cable_w / 2.0
pts_tun = [
    (cable_x - cable_w / 2.0, -1.0),
    (cable_x + cable_w / 2.0, -1.0),
    (cable_x + cable_w / 2.0, tunnel_wall_z),
    (cable_x, tunnel_peak_z),
    (cable_x - cable_w / 2.0, tunnel_wall_z),
]
with BuildSketch(Plane.XZ.offset(-slot_y_start)) as sk_tun:
    with BuildLine():
        Polyline(*pts_tun, close=True)
    make_face()
rear_tunnel = extrude(sk_tun.sketch, amount=-(D - slot_y_start + 5.0))

body = body - cable_slot - rear_tunnel

# ==============================================================================
# 7. Finishing touches: bottom anti-elephant-foot chamfer & outer rim fillet
# ==============================================================================
bot_edges = body.edges().filter_by_position(Axis.Z, -0.05, 0.05)
body = chamfer(bot_edges, bottom_chamfer)

try:
    deck_outer_edges = (
        body.edges()
        .filter_by_position(Axis.Z, H_base - 0.15, H_base + 0.15)
        .filter_by_position(Axis.X, phone_zone_w + 0.5, W + 1.0)
    )
    outer_rim = [
        e for e in deck_outer_edges
        if (e.center().X > W - 13.0 or e.center().Y < 5.0 or e.center().Y > D - 5.0)
    ]
    if outer_rim:
        body = fillet(outer_rim, 2.0)
except Exception:
    pass

bb = body.bounding_box()
if abs(bb.min.Z) > 1e-4:
    body = Pos(0, 0, -bb.min.Z) * body

result = body
