"""PEC11R-4220F-S0024 panel dock. CadQuery 2.x, global mm, +Z up.
No exports or GUI on import. Print encoder_stand and ref_knob separately.
"""
import cadquery as cq

CX, CY = 111.0, 23.0
SEAT = 28.0  # front face of encoder case, not the upper face of the panel
CASE_GAP = 13.30  # distance across the two positive anti-rotation stops

def _box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1-x0, y1-y0, z1-z0, cq.Vector(x0, y0, z0))

def _z(r, lo, hi, x=CX, y=CY):
    return cq.Solid.makeCylinder(r, hi-lo, cq.Vector(x, y, lo))

def build():
    """Return independent Shape objects already placed in the assembly frame."""
    s = SEAT
    # Two longitudinal cheeks; open bottom and both cable ends. Feet are outside.
    stand = _box(100, 122, 2, 43, s, s+3)
    for x0, x1, foot0, foot1, hole in ((100,102.5,90,102.5,94),
                                          (119.5,122,119.5,132,128)):
        stand = stand.fuse(_box(x0,x1,2,43,5,s),
                           _box(foot0,foot1,16,28,5,8)).cut(_z(1.7,4,9,hole,22))
    # Short jaws at case corners; central breaks clear rear mounting clips.
    for a,b in ((102.5,CX-CASE_GAP/2),(CX+CASE_GAP/2,119.5)):
        for y in (CY-5.9,CY+3.1):
            stand = stand.fuse(_box(a,b,y,y+2.8,s-2.5,s))
    stand = stand.cut(_z(3.7,s-1,s+4)).cut(_box(99,103,13,30,14,24.5))  # Free3 charging plug relief
    # Two slots in right cheek for a small harness tie, away from foot/tool.
    for y in (6,12):
        stand = stand.cut(_box(119,123,y,y+1.8,11,15))

    case = _box(CX-6.25,CX+6.25,CY-6.7,CY+6.7,s-6.5,s)
    case = case.fuse(_z(3.5,s,s+7))  # smooth representation of M7x0.75
    shaft = _z(3,s+7,s+20).cut(_box(CX+1.5,CX+4,CY-4,CY+4,s+10,s+21))
    # PCB pin/tang keepouts (not manufacturing geometry or solder volumes).
    pins = [_box(CX+x-.4,CX+x+.4,CY+y-.3,CY+y+.3,s-10.2,s-5.9)
            for x,y in ((-2.5,-7.5),(0,-7.5),(2.5,-7.5),(-2.5,7),(2.5,7))]
    tabs = [_box(CX+x-.45,CX+x+.45,CY-1.3,CY+1.3,s-10.2,s-5.9)
            for x in (-6.6,6.6)]

    # Print-ready knob: blind round bore and bottom-loaded captive M3 hex nut.
    # In installed pose D-flat outward normal = +X. Insert nut with flats || XZ.
    k = s+10
    knob = _z(10,k,k+14).cut(_z(3.18,k-.1,k+10.7))
    knob = knob.cut(_box(CX+4.8,CX+7.55,CY-2.88,CY+2.88,k-.1,k+8.23))
    knob = knob.cut(cq.Solid.makeCylinder(1.7,11,cq.Vector(CX,CY,k+5),cq.Vector(1,0,0)))
    washer = _z(6,s+3,s+3.5).cut(_z(3.55,s+2.9,s+3.6))
    nut = (cq.Workplane('XY',origin=(CX,CY,s+3.5)).polygon(6,10/(3**.5/2))
           .extrude(2).val().cut(_z(3.5,s+3.4,s+5.6)))
    return {'encoder_stand':stand.clean(), 'ref_knob':knob.clean(),
            'ref_encoder':cq.Compound.makeCompound([case,shaft]+pins+tabs),
            'ref_panel_nut':nut, 'ref_panel_washer':washer}
