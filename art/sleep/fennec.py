"""Rebuild the fennec's eight-frame sleeping loop with Pillow."""
import sys
from math import sin
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'wildlife'))
from studio import CREAM, FRAMES, H, INK, W, Frame, save_layer


def sleeping_fennec(f):
    a,b,c,d='b65339','ec8340','ffb851','ffdc80'
    # The brush lies behind the haunch. Only the free tip lifts off the sand.
    t=37+round(sin(f.t-1.1))
    f.poly(a,(24,43),(15,39),(9,t-2),(3,t-2),(5,45),(11,50),(25,50))
    f.poly(c,(24,44),(16,38),(8,t-3),(3,t-2),(7,45),(12,48),(21,49))
    f.poly(CREAM,(14,47),(8,46),(5,43),(3,t-2),(9,t-3),(15,40),(12,40),(16,45),(12,44))
    f.poly('593047',(3,t-3),(8,t-3),(10,t-1),(6,t+3))

    # The ribs rise as the belly and tucked hind foot stay on the ground.
    y=35+f.breathe
    f.oval(30,44,14,7,b)
    f.oval(30,y+6,13,6,c)
    f.line(d,2,(20,y+2),(25,y),(34,y),(40,y+2))
    f.oval(24,46,8,5,a)
    f.oval(24,45,8,5,c)
    f.line(b,2,(27,42),(30,44),(31,48),(28,48))
    f.oval(30,49,5,2,CREAM)
    f.oval(36,46,5,5,b)
    # Both front paws form a cushion for the chin.
    f.oval(54,49,6,2,a)
    f.oval(55,49,5,2,d)
    f.line(a,6,(34,48),(50,48))
    f.line(c,4,(34,49),(43,49))
    f.oval(47,49,7,2,CREAM)
    f.line(b,1,(50,50),(50,51))
    f.line(b,1,(57,50),(57,51))

    # A twitch travels from the near ear to the far one.
    h=39+round(.58*sin(f.t-.4))
    near=2 if f.i==4 else 0
    far=1 if f.i==6 else 0
    f.poly(b,(45,h-6),(53+far,h-20),(56+far,h-20),(55,h-5),(50,h))
    f.poly('ac474c',(49,h-5),(54+far,h-17),(53,h-5))
    f.oval(45,h,11,9,c)
    f.poly(c,(35,h-3),(27-near,h-17),(28-near,h-20),(33-near,h-19),(43,h-8),(42,h+1))
    f.poly('de6460',(36,h-4),(29-near,h-17),(33-near,h-16),(41,h-6))
    f.line('ffb992',2,(36,h-6),(32-near,h-14),(39,h-7))
    f.poly(d,(40,h-6),(46,h-9),(50,h-7),(45,h-6),(43,h-3))
    f.poly(CREAM,(33,h+1),(40,h+3),(45,h+5),(52,h+2),(58,h+2),(56,h+6),
           (50,h+8),(40,h+8),(36,h+6),(32,h+5),(35,h+5))
    f.line(a,1,(39,h+8),(48,h+9),(53,h+8))
    f.line(INK,2,(43,h),(46,h+1),(49,h+1),(50,h))
    f.box(55,h+1,4,3,INK)
    f.line(a,1,(56,h+4),(54,h+6),(51,h+5))
    f.line('fb8054',2,(41,h+4),(44,h+4))
    f.box(46,h-4,3,1,CREAM)


if __name__ == '__main__':
    count = 8
    sheet = Image.new('RGBA', (count * W, H))
    for i in range(count):
        frame = Frame(i * FRAMES // count, idle=True)
        sleeping_fennec(frame)
        sheet.paste(frame.finish(), (i * W, 0))
    save_layer(sheet, Path(__file__).with_suffix('.png'))
