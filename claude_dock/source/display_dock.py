"""Waveshare ESP32-C6-Touch-AMOLED-2.16, enclosed version; global mm.
Only display_stand is printable.  See display_notes.txt before fitting.
"""
from math import sin, cos, radians
import cadquery as cq

ANGLE = 55.0
CASE_W, CASE_H, CASE_DEPTH = 46.0, 46.0, 22.50
CX, Y0, Z0 = 46.0, 60.0, 17.0  # midpoint of the lower REAR case edge
PAD = 0.8  # installed thickness of separately applied soft pads
_S, _C = sin(radians(ANGLE)), cos(radians(ANGLE))


def _pose(solid):
    # Local axes: X across, Y uphill on screen, Z out toward viewer.
    return solid.rotate((0, 0, 0), (1, 0, 0), ANGLE).translate((CX, Y0, Z0))


def _yz(s, n):
    return Y0 + _C*s - _S*n, Z0 + _S*s + _C*n


def _block(x0, x1, s0, s1, n0, n1):
    return _pose(cq.Solid.makeBox(x1-x0, s1-s0, n1-n0, cq.Vector(x0, s0, n0)))


def build():
    base = (cq.Workplane('XY').box(56, 40, 4).edges('|Z').fillet(4)
            .val().translate((CX, 64, 7)))  # underside z=5
    body = base
    for side in (-1, 1):
        x = side * 12.5
        # One foot-to-back web per shelf. Its front edge is relieved from the
        # rear surface except for the separate, outboard pad lands.
        outline = [(52, 8), (84, 8), _yz(34, -4.5), _yz(34, -3.2),
                   _yz(-1.5, -3.2), _yz(-1.5, 6.0)]
        web = (cq.Workplane('YZ', origin=(CX+x-2.5, 0, 0)).polyline(outline)
               .close().extrude(5).val())
        body = body.fuse(web)
        body = body.fuse(_block(x-2.5, x+2.5, -4.2, -PAD, -4.2, 18))
        # Cantilevered rear lands are near the outer case rim, not the PCB.
        land_x = side * 20.0
        for s0 in (13.5, 28.0):
            lo, hi = sorted((x, land_x))
            body = body.fuse(_block(lo-1.8, hi+1.8, s0, s0+5, -4.4, -3.3))
            body = body.fuse(_block(land_x-1.8, land_x+1.8,
                                    s0, s0+5, -3.6, -PAD))
    for x in (26, 66):
        body = body.cut(cq.Solid.makeCylinder(1.7, 6, cq.Vector(x, 63, 4)))
    # Single purchased envelope; no invented glass thickness or mounting holes.
    case = (cq.Workplane('XY').box(CASE_W, CASE_H, CASE_DEPTH,
                                    centered=(True, False, False))
            .edges('|Z').fillet(5.8).val())
    return {'display_stand': body.clean(), 'ref_display_case_envelope': _pose(case)}
