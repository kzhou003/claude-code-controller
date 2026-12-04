from pathlib import Path
import sys, cadquery as cq, json
import core,display_dock,encoder_dock
ROOT=Path(__file__).resolve().parent.parent
COL={'base':(.15,.22,.27),'keyboard_tray':(.40,.54,.56),'tx_clip':(.94,.49,.23),'receiver_tray':(.40,.54,.56),'display_stand':(.39,.51,.55),'encoder_stand':(.39,.51,.55),'ref_knob':(.91,.49,.23),'ref_rx':(.18,.20,.22),'ref_tx':(.18,.20,.22),'ref_free3_body':(.25,.29,.32)}
def colour(n):
 if n in COL:return COL[n]
 if 'key' in n:return (.85,.88,.85)
 if any(q in n for q in ('glass','active','screen','display')):return (.08,.23,.27)
 return (.32,.34,.34)
def make():
 shapes={**core.build(),**display_dock.build(),**encoder_dock.build()}; return {k:(s.val() if isinstance(s,cq.Workplane) else s) for k,s in shapes.items()}
def main():
 shapes=make(); a=cq.Assembly(name='Claude_Desk_Controller'); (ROOT/'parts').mkdir(exist_ok=True); (ROOT/'print').mkdir(exist_ok=True)
 for n,s in shapes.items():
  assert s.isValid(),n
  a.add(s,name=n,color=cq.Color(*colour(n)));cq.exporters.export(s,str(ROOT/'parts'/f'{n}.step'))
  if not n.startswith('ref_') or n=='ref_knob':
   if n in ('ref_knob','encoder_stand'):s=s.rotate((0,0,0),(1,0,0),180)
   b=s.BoundingBox();s.translate((-b.xmin,-b.ymin,-b.zmin)).exportStl(str(ROOT/'print'/f'{n}.stl'),.05,.12)
 (ROOT/'assembly').mkdir(exist_ok=True); a.export(str(ROOT/'assembly'/'controller.xbf'));a.export(str(ROOT/'controller.step'));return a
if __name__=='__main__':main()
