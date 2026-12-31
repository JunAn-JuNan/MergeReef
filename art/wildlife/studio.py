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

    def walk(self, hips, y, depth, stride, width, colors, paw=INK):
        """Lay in both pairs of legs and the lit back of a walking animal."""
        shade,coat,light=colors
        x=(hips[0]+hips[1])//2
        radius=(hips[1]-hips[0])//2+width+1
        root=y+depth-3
        self.legs(True,hips,root,stride,width,colors,paw)
        self.oval(x,y,radius,depth,shade)
        self.oval(x,y-1,radius,depth-1,coat)
        self.oval(x-1,y-depth//2,radius-3,depth//2,light)
        self.legs(False,hips,root,stride,width,colors,paw)

    def wings(self, x, y, span, colors, far=False):
        """Sweep the tips past the wrist with a small phase delay."""
        dark,mid,light=colors
        lift=(6 if self.idle else span)*sin(self.t)-(6 if self.idle else 0)
        u=x+(6 if far else -8)+round(3*cos(self.t))
        v=y+lift
        if far:
            self.poly(dark,(x-5,y),(u-6,v),(u+11,v),(x+8,y+1))
            self.line(mid,2,(u-5,v),(u+9,v),(x+5,y))
            return
        for j in range(5):
            tip=(u-14+j*4,v*(1-j*.08)+y*j*.08+2*cos(self.t))
            self.poly(dark,(x-6,y+3),tip,(tip[0]+4,tip[1]),(x+7,y))
            self.line(mid,1,tip,(x+j-5,y))
        self.poly(mid,(x+6,y),(u+5,y+lift*.8),(u-12,y+lift*.75),(x-6,y+3))
        self.line(light,2,(u-10,y+lift*.64),(u+3,y+lift*.69),(x+6,y))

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


def render(*actors, compact=False):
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
        if compact:
            # Use an exact, tightly sized palette for new atlases.
            palette=[c for _,c in sorted(sheet.getcolors(256),reverse=True)]
            lookup={c:i for i,c in enumerate(palette)}
            pixels=sheet.get_flattened_data() if hasattr(sheet,'get_flattened_data') else sheet.getdata()
            indexed=Image.frombytes('P',sheet.size,bytes(lookup[c] for c in pixels))
            indexed.putpalette(bytes(v for c in palette for v in c),rawmode='RGBA')
            assert indexed.convert('RGBA').tobytes()==sheet.tobytes()
        else:
            indexed=sheet.convert('P',palette=Image.Palette.ADAPTIVE,colors=256)
        indexed.save(path,optimize=True)
        print(paint.__name__,path.stat().st_size)
