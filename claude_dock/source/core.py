import cadquery as cq
from math import sin,cos,pi
V=cq.Vector
def rb(x,y,z,w,d,h,r=0):
 q=cq.Workplane('XY').box(w,d,h,centered=(False,False,False))
 if r:q=q.edges('|Z').fillet(r)
 return q.val().translate((x,y,z))
def cyl(x,y,z,r,h):return cq.Solid.makeCylinder(r,h,V(x,y,z))
def union(*s):
 a=s[0]
 for b in s[1:]:a=a.fuse(b)
 return a.clean()
mounts={'keyboard_tray':[(15,20),(75,20)],'tx_clip':[(-23,14),(-23,32)],'receiver_tray':[(109,60),(125,79)],'display_stand':[(26,63),(66,63)],'encoder_stand':[(94,22),(128,22)]}
def pilot(s,n):
 for x,y in mounts[n]:s=s.cut(cyl(x,y,4.9,1.25,5.95))
 return s.clean()
def build():
 o={}; b=rb(-31,0,0,166,100,5,7)
 for pts in mounts.values():
  for x,y in pts:b=b.cut(cyl(x,y,-.1,1.7,5.2)).cut(cyl(x,y,-.1,3.15,2.65))
 # Rear service openings allow lines to pass downward or hook a tie; cables can also exit horizontally.
 for x in (4,85):b=b.cut(rb(x,83,-.1,6,12,5.2,2.8))
 o['base']=b.clean(); x,y=3,8; w,d=73.914,26.67; clr=.75
 # Shift the pocket left for cable clearance; retain deck mounting datums.
 t=rb(x-3.5,4.5,5,81,34,6.4,3)
 for xx in (x-clr-2.1,x+w+clr):
  for yy in (y+1,y+d-6):t=union(t,rb(xx,yy,11.4,2.1,5,4,.75))
 for yy in (y-clr-2.1,y+d+clr):
  for xx in (x+4,x+w-17):t=union(t,rb(xx,yy,11.4,13,2.1,4,.75))
 o['keyboard_tray']=pilot(t,'keyboard_tray');o['ref_free3_body']=rb(x,y,11.4,w,d,16,3)
 for i in range(3):o[f'ref_key{i+1}']=rb(x+5+22*i,y+3.8,27.4,20,19,13.972,2.5)
 # Receiver only supported at corners; end centre stays accessible. Orientation long axis to rear.
 x,y=100.5,48;w,d=29.61,46.5;o['ref_rx']=rb(x,y,11.4,w,d,19.32,3)
 t=rb(97,44.5,5,36.8,53.4,6.4,3)
 for xx in (x-2.8,x+w+.7):
  for yy in (y+2,y+d-8):t=union(t,rb(xx,yy,11.4,2.1,6,6,.8))
 for yy in (y-2.8,y+d+.7):
  for xx in (x+1,x+w-6):t=union(t,rb(xx,yy,11.4,5,2.1,4,.75))
 o['receiver_tray']=pilot(t,'receiver_tray');
 t=union(rb(-29,7,5,22,34,6.4,3),rb(-26,20.5,11.4,16,1.8,19,.65));o['tx_clip']=pilot(t,'tx_clip');o['ref_tx']=rb(-30,22.3,12,26.55,15.96,26.06,2.5);return o
