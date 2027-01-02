"""Rebuild the red panda's eight-frame sleeping loop with Pillow."""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'wildlife'))
from studio import CREAM, H, INK, W, Frame, save_layer


def sleeping(f):
    dark,coat,rust,ginger,gold='382239','623044','bd3c24','f6702d','ffad53'
    # The ribs lift first. The head follows by one pixel as the brush gives way.
    breath=(0,1,2,2,1,0,0,0)[f.i]
    lift=(0,0,0,1,1,1,0,0)[f.i]
    twitch=(0,0,0,0,0,0,2,1)[f.i]
    f.oval(23,36,17,13,dark)
    f.oval(23,34-breath,16,13,rust)
    f.oval(24,32-breath,15,11,ginger)
    f.line(gold,2,(11,27-breath),(16,23-breath),(21,22-breath),(27,22-breath))
    f.line(rust,2,(15,34),(18,31-breath),(22,31-breath))

    # Relaxed ears and a cream ruff, with the muzzle tucked into the fur.
    h=30-lift
    x=41
    for s in (-1,1):
        u=x+10*s
        tip=u+4*s-(twitch if s<0 else 0)
        v=h-14+(twitch if s<0 else 0)
        f.poly(CREAM,(u-5*s,h-9),(tip-3*s,v),(tip,v),(u+5*s,h-9),(u+4*s,h-3),(u,h))
        f.poly(coat,(u-3*s,h-8),(tip-s,v+3),(u+3*s,h-6),(u,h-3))
        f.line('ed8370',2,(u,h-8),(u+s,h-6))
    f.oval(x,h,15,12,rust)
    f.oval(x,h-2,14,10,ginger)
    f.line(gold,1,(x-7,h-10),(x-3,h-11),(x+4,h-11))
    for s in (-1,1):
        u=x+1+6*s
        f.poly(CREAM,(u,h-1),(x+13*s,h-5),(x+16*s,h+2),(x+14*s,h+2),
               (x+15*s,h+5),(x+9*s,h+9),(x+3*s,h+9))
        f.line(rust,2,(u,h-1),(u+s,h+3),(u+3*s,h+6))
        f.oval(u-s,h-5,2,1,CREAM)
        f.box(u+4*s-1,h+3,3,2,'ff947a')
        f.line(INK,2,(u-3,h),(u-1,h+1),(u+1,h+1),(u+3,h))
    u=x+2
    f.oval(u,h+6,7,5,CREAM)
    f.oval(u,h+3,2,1,INK)
    f.dot(u-1,h+2,'9f6d65')
    f.line(coat,1,(u-3,h+6),(u-2,h+7),(u,h+6),(u+2,h+7),(u+3,h+6))

    # Wrap the brush in front of the tucked feet. Keep its lower edge planted.
    brush=[]
    for i in range(50):
        t=i/49
        u=10+i*.93
        v=45-11*max(0,1-3*t)**2-4*t**4
        r=6-round(2*t**6)
        brush.append((u,v,r,i//8%2))
        f.oval(u,v,r,r,rust)
    for u,v,r,light in brush:
        f.oval(u,v-1,r-1,r-1,'ffcc72' if light else 'df5428')
    f.oval(55,40,4,3,'ffdf8d')
    # A dark paw draped over the nearest ring.
    f.poly(coat,(19,36),(22,34),(26,34),(30,38),(30,42),(24,42))
    f.oval(27,41,4,3,dark)
    f.line('92505a',1,(21,36),(25,36),(27,37))
    f.line('92505a',1,(26,42),(27,43))
    f.line('92505a',1,(29,41),(30,42))


if __name__ == '__main__':
    sheet = Image.new('RGBA', (8 * W, H))
    for i in range(8):
        frame = Frame(i, idle=True)
        sleeping(frame)
        tile = frame.finish()
        assert tile.getbbox()[3] == 53
        sheet.paste(tile, (i * W, 0))
    save_layer(sheet, Path(__file__).with_suffix('.png'))
