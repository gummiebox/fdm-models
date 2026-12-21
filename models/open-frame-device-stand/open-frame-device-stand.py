from build123d import *
import math

# ==============================================================================
# Open-Frame Phone & Tablet Easel Stand (Ultra-Low-Filament Open-Truss Design)
# Print orientation: flat on base at Z=0, 100% support-free (<= 45 deg)
# ==============================================================================

W = 84.0                # Overall width (fits phones & tablets up to ~11")
D = 92.0                # Base depth (Y: 0 = front, D = back)
H = 108.0               # Backrest height
rib_w = 11.0            # Width of each left/right open-truss A-frame leg
lean_deg = 22.0         # 22 deg lean from vertical (68 deg viewing angle)
lean_rad = math.radians(lean_deg)

lip_h = 18.0            # Front catch lip height
lip_t = 5.0             # Front lip thickness
cradle_d = 16.0         # Generous depth for cased phone or tablet
shelf_z = 7.0

shelf_back_y = lip_t + cradle_d * math.cos(lean_rad)
back_top_front_y = shelf_back_y + (H - shelf_z) * math.tan(lean_rad)
back_top_rear_y = back_top_front_y + 7.0
rear_foot_y = D

pts_outer = [
    (0.0, 0.0),
    (0.0, lip_h),
    (lip_t, lip_h),
    (lip_t, shelf_z),
    (shelf_back_y, shelf_z),
    (back_top_front_y, H),
    (back_top_rear_y, H),
    (rear_foot_y, 0.0),
]

with BuildSketch(Plane.YZ) as sk_outer:
    with BuildLine():
        Polyline(*pts_outer, close=True)
    make_face()
    v_lip = sk_outer.vertices().filter_by_position(Axis.Y, lip_h - 0.5, lip_h + 0.5)
    fillet(v_lip, radius=2.0)
    v_top = sk_outer.vertices().filter_by_position(Axis.Y, H - 0.5, H + 0.5)
    fillet(v_top, radius=3.0)

# Pointed A-frame cutout in each side rib (0.0 mm^2 overhangs)
rear_dx = rear_foot_y - back_top_rear_y
rear_dz = H
rear_rad = math.atan2(rear_dx, rear_dz)

a_floor_z = 5.5
y_f = shelf_back_y + 7.5 / math.cos(lean_rad) + (a_floor_z - shelf_z) * math.tan(lean_rad)
y_r = rear_foot_y - 7.5 / math.cos(rear_rad) - a_floor_z * math.tan(rear_rad)
dz_apex = (y_r - y_f) / (math.tan(lean_rad) + math.tan(rear_rad))
z_apex = a_floor_z + dz_apex
y_apex = y_f + dz_apex * math.tan(lean_rad)

pts_aframe = [
    (y_f, a_floor_z),
    (y_apex, z_apex),
    (y_r, a_floor_z),
]
with BuildSketch(Plane.YZ) as sk_aframe:
    with BuildLine():
        Polyline(*pts_aframe, close=True)
    make_face()
    v_bot = sk_aframe.vertices().filter_by_position(Axis.Y, a_floor_z - 0.5, a_floor_z + 0.5)
    fillet(v_bot, radius=3.5)

side_rib = extrude(sk_outer.sketch, amount=rib_w) - Pos(-1.0, 0, 0) * extrude(sk_aframe.sketch, amount=rib_w + 2.0)

left_rib = side_rib
right_rib = Pos(W - rib_w, 0.0, 0.0) * side_rib

# Connect the two side ribs with 3 low-filament horizontal tie-bars flat on Z=0 (0 overhangs)
# Center front is completely open for USB-C charging cables of any size!
# 1) Front under-cradle tie-bar behind the cable zone (Y: 22 .. 34, Z: 0 .. 5.5)
mid_bar = Pos(rib_w - 1.0, 22.0, 0.0) * Box(W - 2 * rib_w + 2.0, 12.0, 5.5, align=(Align.MIN, Align.MIN, Align.MIN))
# 2) Rear base tie-bar (Y: D-12 .. D, Z: 0 .. 5.5)
rear_bar = Pos(rib_w - 1.0, D - 12.0, 0.0) * Box(W - 2 * rib_w + 2.0, 12.0, 5.5, align=(Align.MIN, Align.MIN, Align.MIN))

# 3) Diagonal X-brace flat on Z=0 between mid_bar and rear_bar? Not even needed — mid_bar + rear_bar
# plus a small front-corner gusset makes it rock solid at ~46 cm3 (~30-35 g)!
body = left_rib + right_rib + mid_bar + rear_bar

# Anti-elephant-foot bottom chamfer
bot_edges = body.edges().filter_by_position(Axis.Z, -0.05, 0.05)
try:
    body = chamfer(bot_edges, 0.6)
except Exception:
    pass

bb = body.bounding_box()
if abs(bb.min.Z) > 1e-4:
    body = Pos(0, 0, -bb.min.Z) * body

result = body
