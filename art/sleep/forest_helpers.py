"""Shared pixel drawing tools for the desert and rainforest sleeping poses."""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'wildlife'))
from studio import CREAM, H, INK, W, Frame, save_layer


class Nap(Frame):
    def __init__(self, i):
        super().__init__(i * 2, idle=True)
        # Body leads head by a beat. Let the exhale linger before an ear flick.
        self.rise = (0, 1, 2, 2, 1, 0, 0, 0)[i]
        self.nod = (0, 0, 1, 1, 1, 1, 0, 0)[i]
        self.flick = (0, 0, 0, 0, 0, 0, 2, 1)[i]

    def lid(self, x, y, r=3, color=INK):
        self.line(color, 1, (x-r,y-1), (x-r+1,y), (x+r-1,y), (x+r,y-1))
        if r >= 3:
            self.box(x-r+2,y+1,r*2-3,1,color)
            self.dot(x-r,y,color)
            self.dot(x+r,y,color)

    def perch(self, y=42, dry=False):
        """Draw a fork, leaving the whole top edge clear for claws."""
        light, dark = ('e3a35e','88493d') if dry else ('bd7948','663945')
        self.line(dark,4,(6,y+1),(17,y+2),(45,y+2),(58,y))
        self.line(light,1,(6,y),(17,y+1),(45,y+1),(57,y-1))
        self.line(dark,2,(13,y+1),(10,y-3),(5,y-5))
        self.line(light,1,(21,y+3),(27,y+3))
        if not dry:
            self.poly('477840',(11,y-2),(7,y-3),(3,y-12),(10,y-8))
            self.line('bcdd53',1,(6,y-9),(10,y-4))
            self.poly('7cb533',(52,y),(54,y-5),(60,y-7),(58,y-2))
            self.line('e1ec69',1,(53,y-1),(57,y-5))

    def toes(self, x, y=42):
        for u in (x-1,x+1):
            self.line('f4a737',2,(x,y-5),(u,y-1),(u,y+1))
            self.dot(u,y+2,INK)

    def folded_wing(self, y, dark, coat, edge):
        # Rounded shoulder and three overlapping primaries pointing to the tail.
        self.oval(28,y,10,7,dark)
        for j in range(3):
            self.poly(dark,(31,y-6+j*3),(14-j*2,y+4+j*3),
                      (19,y+5+j*2),(32,y+1+j*2))
            self.line(edge,1,(15+j*3,y+6+j),(26+j*2,y-2+j*2))
        self.oval(28,y-2,9,5,coat)
        self.line(edge,2,(22,y-4),(27,y-6),(32,y-5))


def render(*actors, perched=()):
    for paint in (*actors, *perched):
        sheet = Image.new('RGBA', (W*8,H))
        frames = set()
        for i in range(8):
            f = Nap(i)
            paint(f)
            tile = f.finish()
            if paint not in perched:
                assert tile.getbbox()[3] == 53, (paint.__name__,i,tile.getbbox())
            sheet.paste(tile, (i*W,0))
            frames.add(tile.tobytes())
        assert len(frames) >= 4, (paint.__name__,len(frames))
        save_layer(sheet, Path(__file__).with_name(paint.__name__+'.png'))
