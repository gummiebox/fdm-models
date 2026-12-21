from build123d import *

# ==============================================================================
# Xbox Series X|S Minimalist Desk Controller Stand (Low-Filament Open Truss)
# Print orientation: flat on base at Z=0, 100% support-free (<= 45 deg)
# Holds Xbox Series X|S / Xbox One controller at an ergonomic display angle
# with full rear clearance for USB-C charging cable
# ==============================================================================

W = 68.0                # Total stand width (X: cradles between inner controller grips)
D = 86.0                # Base depth (Y: 0 = front, D = back)
H = 74.0                # Rear backrest spine height
rib_w = 11.0            # Width of each left/right truss side frame

# YZ side profile of the controller stand (0 = front, D = back)
pts_side = [
    (0.0, 0.0),
    (0.0, 29.0),
    (6.5, 29.0),
    (6.5, 18.0),
    (38.0, 18.0),       # Controller under-body saddle (31.5 mm deep)
    (56.0, H),          # Angled rear spine supporting controller back (~18 deg from vertical)
    (65.0, H),
    (D, 0.0),           # Swept rear stability leg (~16 deg from vertical)
]

with BuildSketch(Plane.YZ) as sk_side:
    with BuildLine():
        Polyline(*pts_side, close=True)
    make_face()
    v_front = sk_side.vertices().filter_by_position(Axis.Y, 28.5, 29.5)
    fillet(v_front, radius=2.5)
    v_top = sk_side.vertices().filter_by_position(Axis.Y, H - 0.5, H + 0.5)
    fillet(v_top, radius=3.5)

# Pointed A-frame truss cutout strictly inside the rear A-frame (preserves full saddle, <= 20 deg!)
pts_cut_rear = [
    (44.5, 6.5),
    (59.5, 51.0),
    (75.5, 6.5),
]
with BuildSketch(Plane.YZ) as sk_cut_rear:
    with BuildLine():
        Polyline(*pts_cut_rear, close=True)
    make_face()
    v_b = sk_cut_rear.vertices().filter_by_position(Axis.Y, 6.0, 7.0)
    fillet(v_b, radius=3.0)

# Front lightening triangle with 42-deg roof (dY=6.5, dZ=7.2 -> 42.1 deg <= 45 deg, 0 overhangs!)
pts_cut_front = [
    (17.0, 6.0),
    (23.5, 13.2),
    (30.0, 6.0),
]
with BuildSketch(Plane.YZ) as sk_cut_front:
    with BuildLine():
        Polyline(*pts_cut_front, close=True)
    make_face()

side_rib = (
    extrude(sk_side.sketch, amount=rib_w)
    - Pos(-1.0, 0, 0) * extrude(sk_cut_rear.sketch, amount=rib_w + 2.0)
    - Pos(-1.0, 0, 0) * extrude(sk_cut_front.sketch, amount=rib_w + 2.0)
)

left_rib = side_rib
right_rib = Pos(W - rib_w, 0.0, 0.0) * side_rib

# Connect the two side ribs with 3 low-filament horizontal tie-bars flat on Z=0 (0 overhangs)
front_bar = Pos(rib_w - 1.0, 0.0, 0.0) * Box(W - 2 * rib_w + 2.0, 11.0, 6.0, align=(Align.MIN, Align.MIN, Align.MIN))
mid_bar = Pos(rib_w - 1.0, 22.0, 0.0) * Box(W - 2 * rib_w + 2.0, 12.0, 6.0, align=(Align.MIN, Align.MIN, Align.MIN))
rear_bar = Pos(rib_w - 1.0, D - 11.0, 0.0) * Box(W - 2 * rib_w + 2.0, 11.0, 6.0, align=(Align.MIN, Align.MIN, Align.MIN))

body = left_rib + right_rib + front_bar + mid_bar + rear_bar

bot_edges = body.edges().filter_by_position(Axis.Z, -0.05, 0.05)
try:
    body = chamfer(bot_edges, 0.6)
except Exception:
    pass

bb = body.bounding_box()
if abs(bb.min.Z) > 1e-4:
    body = Pos(0, 0, -bb.min.Z) * body

result = body
