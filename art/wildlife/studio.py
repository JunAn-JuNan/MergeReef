"""Original pixel sprites for MergeWild. Paint atlas rows for travel and rest.

Run each habitat's .py file with Pillow to rebuild its PNG files. No font or
external image is used. All actors face right. The foot contact line is y=51.
"""
from functools import lru_cache
from math import cos, pi, sin, tau
from pathlib import Path

from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageFilter

W, H, FRAMES, FOOT = 64, 56, 16, 51
INK = '241c37'
CREAM = 'fff4ce'


@lru_cache(None)
def rgb(color):
    return ImageColor.getrgb('#' + color)


class Frame:
    def __init__(self, index, idle):
        self.im = Image.new('RGBA', (W,H))
        self.d = ImageDraw.Draw(self.im)
        self.overlays = []
        self.i = index
        self.idle = idle
        self.t = index / FRAMES * tau
        self.breathe = round(sin(self.t))
        self.blink = idle and index == 9
        self.bob = self.breathe if idle else round(-1.14*cos(self.t*2))
        self.nod = round(2*sin(self.t)) if idle else round(cos(self.t-.6))
        self.ear = (3 if idle and index in (3,4) else 0) + self.breathe
        self.hop = 0 if idle else max(0,sin(self.t-.66))

    def oval(self, x,y,rx,ry,color):
        self.d.ellipse((round(x-rx),round(y-ry),round(x+rx),round(y+ry)), rgb(color))

    def box(self, x,y,w,h,color):
        x,y=round(x),round(y)
        self.d.rectangle((x,y,x+w-1,y+h-1),rgb(color))

    def dot(self, x,y,color):
        self.d.point((round(x),round(y)),rgb(color))

    def line(self, color, width, *p):
        self.d.line([(round(x),round(y)) for x,y in p],rgb(color),width,joint='curve')

    def poly(self, color,*p):
        self.d.polygon([(round(x),round(y)) for x,y in p],rgb(color))

    def eye(self,x,y,small=False,rim=None):
        w,h=(3,4) if small else (4,6)
        if self.blink:
            self.box(x-1,y,w+1,1,INK)
            self.dot(x+w-1,y-1,INK)
            return
        if rim:
            self.oval(x,y,w*.8,h*.7,rim)
        self.box(x-1,y-h//2+1,w,h-2,INK)
        self.box(x,y-h//2,w-2,h,INK)
        self.dot(x,y-h//2+1,'ffffff')
        if not small:
            self.dot(x+1,y+2,'76586a')
            self.dot(x+1,y-2,'fff9e5')

    def legs(self, back, hips, root, stride, width, colors, hoof=INK, feline=False):
        """Opposed feet with a planted stance and a shorter swinging phase.

        Body bob never changes ground height. The lifted heel trails a bent
        front knee, and the hind hock bends in the opposite direction.
        """
        a,b,c = colors
        for j,x in enumerate(hips):
            phase = (self.i/FRAMES + (.5 if back else 0) + .30*j) % 1
            air = max(0,-sin(tau*phase))
            off = (1-4*phase) if phase<.5 else -cos((phase-.5)*tau)
            if self.idle:
                off,air = (-.43 if back else .24),0
            u = round(x + stride*off)
            y = FOOT-round(air*stride*.7)
            kx = (x+u)*.5 + (1 if j else -1)*(1+air*3)
            ky = root+(y-root)*.57
            tone = a if back else b
            self.line(tone,width,(x,root),(kx,ky),(u,y-1))
            self.oval(kx,ky,width*.38,width*.37,tone)
            self.oval(x,root,width*.66,width*.88,tone)
            if not back:
                self.line(c,1,(x+width//2,root),(kx+width//2-1,ky),(u+width//2-1,y-1))
            self.box(u-width//2,y-1,width+1,2,hoof if not feline or not back else a)

    def finish(self):
        # Dilate each silhouette by one native pixel. Preserve interior cuts.
        mask = self.im.getchannel('A')
        stroke = mask.filter(ImageFilter.MaxFilter(3))
        if stroke.getbbox() is None:
            raise ValueError('empty frame')
        x,y,u,v=stroke.getbbox()
        if x<=0 or u>=W or y<=0 or v>=H:
            raise ValueError('clipped frame '+str((self.i,self.idle,(x,y,u,v))))
        frame = Image.new('RGBA',self.im.size)
        frame.paste(rgb(INK),mask=ImageChops.subtract(stroke,mask))
        frame.alpha_composite(self.im)
        for paint in self.overlays:
            paint(ImageDraw.Draw(frame))
        return frame


def render(*actors):
    for paint in actors:
        sheet=Image.new('RGBA',(W*FRAMES,H*2))
        for row in range(2):
            seen=set()
            for i in range(FRAMES):
                f=Frame(i,bool(row))
                paint(f)
                try:
                    frame=f.finish()
                except ValueError as error:
                    raise ValueError(paint.__name__) from error
                seen.add(frame.tobytes())
                sheet.paste(frame,(i*W,row*H))
            if len(seen) < (4 if row else 8):
                raise ValueError('insufficient motion in '+paint.__name__)
        path=Path(__file__).with_name(paint.__name__+'.png')
        # Lossless indexed color keeps README images small.
        assert len(sheet.getcolors(257))<=256
        sheet.convert('P',palette=Image.Palette.ADAPTIVE,colors=256).save(path,optimize=True)
        print(paint.__name__,path.stat().st_size)
