"""Drawing tools for the eight-frame savanna and wetland sleep sheets."""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'wildlife'))
from studio import CREAM, H, INK, W, Frame, save_layer


class Nap(Frame):
    def __init__(self, index):
        super().__init__(index * 2, idle=True)
        # The rib cage rises first. Head and loose feathers follow a beat later.
        self.rise = (0, 1, 2, 2, 1, 1, 0, 0)[index]
        self.lift = (0, 0, 0, 1, 1, 1, 0, 0)[index]
        self.flick = (0, 0, 0, 0, 0, 1, 2, 0)[index]

    def lid(self, x, y, radius=3, patch=None, ink=INK):
        if patch:
            self.oval(x, y, radius+1, 3, patch)
        self.line(ink, 2, (x-radius,y-1), (x-radius+2,y),
                  (x+radius-2,y), (x+radius,y-1))

    def ripple(self, x=32, span=23):
        # No travelling wake. Two pairs of highlights widen in place.
        def glints(draw):
            for sign in (-1, 1):
                u=x+sign*(span+self.lift)
                draw.line((u-4,41,u+4,41), '#81edf2')
                draw.line((u-2,41,u+1,41), '#f2fff4')
                v=x+sign*(span//2+self.rise)
                draw.line((v-6,43,v+6,43), '#81edf2')
                draw.line((v-3,43,v+2,43), '#f2fff4')
        self.overlays.append(glints)

    def perch(self, y, feet, leaf=False):
        self.line('652f38',4,(8,y+4),(22,y),(46,y),(56,y-2))
        self.line('ba7443',2,(8,y+3),(22,y-1),(46,y-1),(56,y-3))
        self.line('efab62',1,(12,y+2),(21,y-1),(36,y-1))
        self.line('652f38',2,(46,y-1),(50,y-6),(50,y-8))
        if leaf:
            self.poly('319251',(49,y-7),(54,y-11),(60,y-11),(58,y-6),(54,y-5))
            self.line('adf66c',1,(51,y-7),(57,y-10))
        for x in feet:
            self.line('bb5036',3,(x,y-6),(x,y-2),(x-2,y))
            for i in (-1,2):
                self.line('ffa643',2,(x+i,y-3),(x+i-1,y-2),(x+i-1,y))


def sheets(animals, bottom=None):
    for paint in animals:
        sheet=Image.new('RGBA',(8*W,H))
        seen=set()
        for index in range(8):
            frame=Nap(index)
            paint(frame)
            image=frame.finish()
            if bottom is not None:
                assert image.getbbox()[3]==bottom+1, (paint.__name__,index,image.getbbox())
            seen.add(image.tobytes())
            sheet.paste(image,(index*W,0))
        assert len(seen)>=4, paint.__name__
        path=Path(__file__).with_name(paint.__name__+'.png')
        save_layer(sheet,path)
        print(paint.__name__,len(seen),path.stat().st_size)
