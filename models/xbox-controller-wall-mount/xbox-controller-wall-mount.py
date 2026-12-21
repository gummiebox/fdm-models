from build123d import *

# ==============================================================================
# Xbox Series X|S Wall-Mount Controller Cradle (Low-Filament Open-Ribbed Design)
# Print orientation: wall-face DOWN at Z=0 -> vertical screw holes, 0 supports!
# Every sloped arm face is <= 38 deg from vertical Z (0.0 mm^2 overhangs)
# ==============================================================================

plate_w = 66.0          # Wall backplate width (X)
plate_h = 76.0          # Wall backplate height (Y: 0 = bottom, plate_h = top)
plate_t = 6.0           # Wall plate thickness (Z)
plate_r = 10.0          # Backplate corner radius

arm_spacing = 46.0      # Center-to-center spacing between left/right cradle arms
arm_w = 10.0            # Width of each arm (X)

screw_d = 4.5           # Clearance for M4 / #8 wood screw
cbore_d = 8.8           # Flat counterbore for screw head (avoids knife-edge countersink)
cbore_depth = 2.6       # Recessed head depth on room-facing side (+Z)

# 1. Wall backplate with filament-saving center window
plate_sk = Pos(plate_w / 2, plate_h / 2, 0.0) * RectangleRounded(plate_w, plate_h, plate_r)
plate = extrude(plate_sk, amount=plate_t)

win_sk = Pos(plate_w / 2, plate_h / 2, -1.0) * RectangleRounded(26.0, 28.0, 6.0)
plate = plate - extrude(win_sk, amount=plate_t + 2.0)

# 2. Twin swept cradle arms (YZ profile extruded along X, all slopes <= 38 deg from Z!)
pts_arm = [
    (8.0, 3.0),
    (28.0, 3.0),
    (28.0, plate_t),
    (20.0, 18.0),
    (20.0, 46.0),
    (32.0, 63.0),
    (23.0, 63.0),
    (11.0, 46.0),
    (11.0, 18.0),
    (8.0, plate_t),
]

with BuildSketch(Plane.YZ) as sk_arm:
    with BuildLine():
        Polyline(*pts_arm, close=True)
    make_face()
    tip_v = sk_arm.vertices().filter_by_position(Axis.Y, 62.5, 63.5)
    fillet(tip_v, radius=2.5)

arm_solid = extrude(sk_arm.sketch, amount=arm_w)

left_x = plate_w / 2 - arm_spacing / 2 - arm_w / 2
right_x = plate_w / 2 + arm_spacing / 2 - arm_w / 2

body = plate + Pos(left_x, 0, 0) * arm_solid + Pos(right_x, 0, 0) * arm_solid

# 3. Twin counterbored wall-mount screw holes (top & bottom on centerline)
for hy in [11.0, plate_h - 11.0]:
    hx = plate_w / 2
    hole = Pos(hx, hy, -1.0) * Cylinder(screw_d / 2, plate_t + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    cbore = Pos(hx, hy, plate_t - cbore_depth) * Cylinder(cbore_d / 2, cbore_depth + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    body = body - hole - cbore

# 4. Gentle bottom anti-elephant-foot chamfer
bot_edges = body.edges().filter_by_position(Axis.Z, -0.05, 0.05)
try:
    body = chamfer(bot_edges, 0.6)
except Exception:
    pass

bb = body.bounding_box()
if abs(bb.min.Z) > 1e-4:
    body = Pos(0, 0, -bb.min.Z) * body

result = body
