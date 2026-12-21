from build123d import *

# ==============================================================================
# Xbox Series X Horizontal Low-Profile Cooling Feet (Pair — Low-Filament Truss)
# Sized for Xbox Series X horizontal footprint (151 mm depth + 1.5 mm clearance)
# Print orientation: flat on side (Z=0) -> 100% support-free, maximum layer strength
# ==============================================================================

console_depth = 151.0   # Official Xbox Series X width/depth (mm)
clearance = 1.6         # Slip-fit clearance (0.8 mm per side)
inner_span = console_depth + clearance  # 152.6 mm

lip_t = 6.0             # Outer retention lip thickness
lip_h = 14.0            # Retention lip height above console resting ledge
lift_h = 18.0           # Airflow lift height under the console
foot_w = 24.0           # Width of each foot (extrusion height Z when printed on side)
total_len = inner_span + 2 * lip_t  # 164.6 mm
total_h = lift_h + lip_h            # 32.0 mm

# Build a single foot lying flat on its side in XY (X = length, Y = height, Z = foot_w)
# so the truss cutouts are vertical through-holes (0.0 mm^2 overhangs!)
pts_foot = [
    (0.0, 0.0),
    (total_len, 0.0),
    (total_len, total_h),
    (total_len - lip_t, total_h),
    (total_len - lip_t, lift_h),
    (lip_t, lift_h),
    (lip_t, total_h),
    (0.0, total_h),
]

with BuildSketch(Plane.XY) as sk_foot:
    with BuildLine():
        Polyline(*pts_foot, close=True)
    make_face()
    # Soften outer corners
    top_v = sk_foot.vertices().filter_by_position(Axis.Y, total_h - 0.5, total_h + 0.5)
    fillet(top_v, radius=2.2)
    bot_v = sk_foot.vertices().filter_by_position(Axis.Y, -0.5, 0.5)
    fillet(bot_v, radius=2.5)

foot = extrude(sk_foot.sketch, amount=foot_w)

# Filament-saving Warren truss cutouts along the 18 mm lift beam (leaves 3.5 mm top/bottom rails & ribs)
rail_t = 3.8
cut_y_bot = rail_t
cut_y_top = lift_h - rail_t  # 14.2 mm -> 10.4 mm tall cutouts
num_bays = 6
bay_span = inner_span - 8.0
bay_w = bay_span / num_bays
x0 = lip_t + 4.0

for i in range(num_bays):
    bx = x0 + (i + 0.5) * bay_w
    # Rounded capsule/slot cutout per bay
    slot_sk = Pos(bx, lift_h / 2.0, -1.0) * RectangleRounded(bay_w - 4.5, cut_y_top - cut_y_bot, 3.0)
    foot = foot - extrude(slot_sk, amount=foot_w + 2.0)

# Gentle chamfer on bottom (Z=0) and top (Z=foot_w) outer edges for clean bed adhesion & touch
bot_edges = foot.edges().filter_by_position(Axis.Z, -0.05, 0.05)
try:
    foot = chamfer(bot_edges, 0.6)
except Exception:
    pass
top_edges = foot.edges().filter_by_position(Axis.Z, foot_w - 0.05, foot_w + 0.05)
try:
    foot = chamfer(top_edges, 0.6)
except Exception:
    pass

# Place a matched pair side-by-side on the build plate (12 mm gap between feet)
foot2 = Pos(0.0, total_h + 12.0, 0.0) * foot
result = Compound(children=[foot, foot2])
