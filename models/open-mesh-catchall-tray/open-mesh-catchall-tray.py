from build123d import *

# ==============================================================================
# Open-Mesh Stackable Catch-All Tray (Low-Filament Diamond-Truss Design)
# Print orientation: flat bottom at Z=0, 100% support-free (45-deg diamonds)
# ==============================================================================

W = 140.0               # Outer width (X)
D = 96.0                # Outer depth (Y)
H = 26.0                # Total height (Z)
wall_t = 2.8            # Strong 2.8 mm wall (passes thin-wall check cleanly)
floor_t = 2.2           # Clean 2.2 mm floor
corner_r = 10.0         # Outer vertical corner radius
stack_step_h = 2.4      # Bottom inset lip height for clean stacking
stack_inset = 2.6       # Inset per side so upper tray nests into lower tray

# 1. Lower stacking foot + 45-deg self-supporting outward flare
foot_sk = Pos(W / 2, D / 2, 0) * RectangleRounded(W - 2 * stack_inset, D - 2 * stack_inset, corner_r - stack_inset)
foot = extrude(foot_sk, amount=stack_step_h + 1.0)

main_sk = Pos(W / 2, D / 2, stack_step_h) * RectangleRounded(W, D, corner_r)
main_outer = extrude(main_sk, amount=H - stack_step_h)
flare_edges = main_outer.edges().filter_by_position(Axis.Z, stack_step_h - 0.1, stack_step_h + 0.1)
main_outer = chamfer(flare_edges, stack_inset - 0.05)

outer = foot + main_outer

# 2. Inner cavity (smooth rounded floor for easy scooping)
in_sk = Pos(W / 2, D / 2, floor_t) * RectangleRounded(W - 2 * wall_t, D - 2 * wall_t, corner_r - wall_t)
cavity = extrude(in_sk, amount=H - floor_t + 5.0)
cav_bot_edges = cavity.edges().filter_by_position(Axis.Z, floor_t - 0.1, floor_t + 0.1)
cavity = fillet(cav_bot_edges, 2.8)

body = outer - cavity

# 3. 45-deg Diamond-Truss cutouts in front/back and left/right walls (0 overhangs)
dia_r = 6.0
dia_z = 14.5

num_x = 6
pitch_x = 17.5
start_x = W / 2 - (num_x - 1) * pitch_x / 2
for i in range(num_x):
    cx = start_x + i * pitch_x
    pts_d = [
        (cx, dia_z - dia_r),
        (cx + dia_r, dia_z),
        (cx, dia_z + dia_r),
        (cx - dia_r, dia_z),
    ]
    with BuildSketch(Plane.XZ.offset(5.0)) as sk_d:
        with BuildLine():
            Polyline(*pts_d, close=True)
        make_face()
    body = body - extrude(sk_d.sketch, amount=-(D + 10.0))

num_y = 4
pitch_y = 17.5
start_y = D / 2 - (num_y - 1) * pitch_y / 2
for i in range(num_y):
    cy = start_y + i * pitch_y
    pts_dy = [
        (cy, dia_z - dia_r),
        (cy + dia_r, dia_z),
        (cy, dia_z + dia_r),
        (cy - dia_r, dia_z),
    ]
    with BuildSketch(Plane.YZ.offset(-5.0)) as sk_dy:
        with BuildLine():
            Polyline(*pts_dy, close=True)
        make_face()
    body = body - extrude(sk_dy.sketch, amount=W + 10.0)

# 4. Gentle top chamfer (0.5 mm leaves 1.8 mm flat rim) & bottom anti-elephant-foot chamfer
top_edges = body.edges().filter_by_position(Axis.Z, H - 0.1, H + 0.1)
try:
    body = chamfer(top_edges, 0.5)
except Exception:
    pass

bot_edges = body.edges().filter_by_position(Axis.Z, -0.05, 0.05)
try:
    body = chamfer(bot_edges, 0.5)
except Exception:
    pass

bb = body.bounding_box()
if abs(bb.min.Z) > 1e-4:
    body = Pos(0, 0, -bb.min.Z) * body

result = body
