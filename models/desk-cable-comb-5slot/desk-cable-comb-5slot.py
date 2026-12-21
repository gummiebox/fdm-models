from build123d import *

# ==============================================================================
# Desk-Edge 5-Slot Cable Comb (Low-Filament Skeletonized Design)
# Print orientation: flat bottom at Z=0, 100% support-free (<= 45 deg)
# Mounts to desk surface or edge with double-sided VHB tape or 2x M3/#6 screws
# ==============================================================================

num_slots = 5
slot_pitch = 16.0       # Center-to-center spacing between cable slots (mm)
slot_dia = 6.2          # Round cable pocket diameter (fits USB-C, Lightning, power cords)
slot_neck = 4.2         # Tapered retention neck width (holds cables snugly)
end_margin = 10.0       # Solid margin outside outermost slots

W = (num_slots - 1) * slot_pitch + 2 * end_margin  # 84.0 mm
D = 26.0                # Front-to-back depth (mm)
H = 14.0                # Height (mm)
base_t = 3.2            # Bottom mounting floor thickness (mm)
corner_r = 4.0          # Outer vertical corner radius
screw_d = 3.6           # M3 / #6 countersunk mounting hole clearance
csk_d = 6.8             # Countersink top diameter

# Main rounded block
outer_sk = Pos(W / 2, D / 2, 0) * RectangleRounded(W, D, corner_r)
body = extrude(outer_sk, amount=H)

# Cut 5 keyhole cable slots from front (Y=0) into the comb
for i in range(num_slots):
    cx = end_margin + i * slot_pitch
    cy = 13.0  # Center of round cable pocket

    # Round pocket through full height above base_t
    cyl = Pos(cx, cy, base_t) * Cylinder(slot_dia / 2, H - base_t + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    body = body - cyl

    # Front lead-in funnel + retention neck (V-flared entry at Y=0 -> slot_neck -> pocket)
    pts_neck = [
        (cx - slot_neck / 2 - 2.2, -1.0),
        (cx + slot_neck / 2 + 2.2, -1.0),
        (cx + slot_neck / 2, 4.5),
        (cx + slot_neck / 2, cy),
        (cx - slot_neck / 2, cy),
        (cx - slot_neck / 2, 4.5),
    ]
    with BuildSketch(Plane.XY.offset(base_t)) as sk_neck:
        with BuildLine():
            Polyline(*pts_neck, close=True)
        make_face()
    body = body - extrude(sk_neck.sketch, amount=H - base_t + 2.0)

# Filament-saving rear lightening pockets between slots (open at top, thin ribs left)
for i in range(num_slots - 1):
    rx = end_margin + (i + 0.5) * slot_pitch
    ry = 20.5
    pocket_sk = Pos(rx, ry, base_t) * RectangleRounded(10.0, 6.2, 2.5)
    body = body - extrude(pocket_sk, amount=H - base_t + 2.0)

# Twin countersunk mounting holes in the rear flange (between slots 1-2 and 4-5)
for hx in [end_margin + 0.5 * slot_pitch, end_margin + (num_slots - 1.5) * slot_pitch]:
    hy = 20.5
    hole = Pos(hx, hy, -1.0) * Cylinder(screw_d / 2, base_t + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    csk = Pos(hx, hy, base_t) * Cone(csk_d / 2, screw_d / 2, (csk_d - screw_d) / 2, align=(Align.CENTER, Align.CENTER, Align.MAX))
    body = body - hole - csk

# Gentle top chamfer on outer perimeter + bottom anti-elephant-foot chamfer
bot_edges = body.edges().filter_by_position(Axis.Z, -0.05, 0.05)
body = chamfer(bot_edges, 0.6)

top_edges = body.edges().filter_by_position(Axis.Z, H - 0.05, H + 0.05)
try:
    body = fillet(top_edges, 0.8)
except Exception:
    pass

bb = body.bounding_box()
if abs(bb.min.Z) > 1e-4:
    body = Pos(0, 0, -bb.min.Z) * body

result = body
