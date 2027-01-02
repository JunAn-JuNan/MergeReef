"""Resting motions for the aquatic residents. Run with Python + Pillow.

Each 20 x 14 source cell occupies 3 x 3 pixels, starting at (2, 7) inside
the 64 x 56 frame. Articulated parts and small habitat details are drawn
on the native canvas. The viewer supplies the patrol and surface position.
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from layers import save_layer

W, H, COUNT = 64, 56, 8
REEF = 'mandarin idol dolphin blueberry tangerine sunbeam bubble'.split()
WRECK = 'parrotfish lobster sailfish poppy saw luna pearl'.split()
DEEP = 'nautilus vampire barreleye dumbo midnight orchid ribbon'.split()
POND = 'goldfish tadpole medaka koi mochi silk prawn'.split()
ICE = 'narwhal beluga seaangel ice tux orion mint'.split()
RUINS = 'oarfish cuttlefish seadragon pistachio pumpkin ember bamboo'.split()
INK, PEARL, FOAM = '#16284b', '#fffbd5', '#acf7ff'


def blank():
    return Image.new('RGBA', (W, H))


class Nap:
    def __init__(self, item, index):
        self.i = index
        self.id = item['id']
        # Ease in, hold, release. Delayed parts follow the torso.
        self.b = (0, 1, 2, 2, 1, 0, 0, 0)[index]
        self.s = (0, 1, 2, 1, 0, -1, -2, -1)[index]
        self.d = (-2, -1, 0, 1, 2, 1, 0, -1)[index]
        self.p = [None] + item['colors']
        self.back, self.body, self.front = blank(), blank(), blank()
        self.bg = ImageDraw.Draw(self.back)
        self.pen = ImageDraw.Draw(self.body)
        self.fg = ImageDraw.Draw(self.front)
        for y, row in enumerate(item['pixels']):
            for x, key in enumerate(row):
                if key != '.':
                    self.pen.rectangle((2+3*x, 7+3*y, 4+3*x, 9+3*y), self.p[int(key)])
        self.angle = self.dx = self.dy = 0

    def part(self, box, size, angle=0, dx=0, dy=0):
        """Fold a fin around its base. Box bounds are exclusive source cells."""
        a,b,c,d = box
        box = (2+3*a, 7+3*b, 2+3*c, 7+3*d)
        part = self.body.crop(box)
        self.body.paste((0,0,0,0), box)
        part = part.resize(size, Image.Resampling.NEAREST)
        if angle:
            part = part.rotate(angle, expand=True)
        self.body.alpha_composite(part, (box[0]+dx, box[1]+dy))

    def shade(self, factor):
        # Shift only the coloured surfaces, leaving dark outlines crisp.
        for y in range(H):
            for x in range(W):
                r,g,b,a = self.body.getpixel((x,y))
                if a and max(r,g,b) > 110:
                    self.body.putpixel((x,y), (int(r*factor),int(g*factor),int(b*factor),a))

    def eyes(self, centers, fill, radius=4, blush=True):
        # A curved mark reads as a resting expression at icon scale.
        for x, y in centers:
            self.pen.rectangle((x-radius,y-3,x+radius,y+2), self.p[fill])
            self.pen.line([(x-radius,y-1),(x-2,y+1),(x+2,y+1),(x+radius,y-1)],
                          self.p[7], 2)
            if blush:
                self.pen.rectangle((x-3,y+3,x,y+4), '#ff958b')

    def eye(self, x=52, y=27, fill=2, radius=4, blush=True):
        self.eyes([(x,y)], fill, radius, blush)

    def join_corners(self):
        # Diagonal steps can lose contact during nearest-neighbour rotation.
        mask = self.body.getchannel('A').load()
        for y in range(1,H-1):
            for x in range(1,W-1):
                if (not mask[x,y] and (mask[x-1,y] or mask[x+1,y])
                        and (mask[x,y-1] or mask[x,y+1])):
                    self.pen.point((x,y),self.p[1])

    def gill(self, x, y, shade=4):
        self.pen.line([(x,y-3),(x-1-self.b,y),(x,y+3)],self.p[shade],2)

    def fin(self, x, y, base=4, light=3, reach=7):
        # The pectoral fin trails back along the side, then briefly fans open.
        end = x-reach
        self.pen.polygon([(x,y-1),(end,y+1),(end+2,y+4+self.b),(x-1,y+3)],
                         self.p[base])
        self.pen.line([(x-2,y+1),(end+2,y+2+self.b//2)], self.p[light], 1)

    def bubbles(self, x, y):
        for delay, r in [(0,2),(2,1)]:
            t = self.i-delay
            if 0 <= t < 5:
                a,b = x+t//2, y-3*t
                if b-r >= 2:
                    self.fg.ellipse((a-r,b-r,a+r,b+r),outline=FOAM)
                    self.fg.point((a-1,b-1),'#ffffff')

    def sand(self, y=42):
        base = self.bg
        base.ellipse((7,y-3,56,y+4),'#ab745b')
        base.ellipse((8,y-4,55,y+2),'#f2ba77')
        base.line([(13,y+1),(27,y+1)],'#ffeaac',2)
        for x,v in [(4,y-1),(9,y+4),(35,y+3),(49,y+5),(56,y+2)]:
            base.rectangle((x,v,x+2,v+1),'#ffdc8e')

    def weed(self, x, y, high=16, sway=0, front=False):
        pen = self.fg if front else self.bg
        for side in (-1,1):
            tip = x+side*6+sway
            pen.polygon([(x,y),(tip-2*side,y-high//2),(tip,y-high),
                         (tip+2*side,y-high//2),(x+side,y)], '#177f75')
            pen.line([(x,y-1),(tip,y-high//2),(tip,y-high+2)], '#82d85a', 2)

    def coral(self, x, y):
        for path in [[(x,y),(x-2,y-13),(x,y-19)],
                     [(x-1,y-7),(x+5,y-10),(x+5,y-14)],
                     [(x-2,y-11),(x-6,y-13),(x-6,y-17)]]:
            self.bg.line(path, '#a34573', 6, joint='curve')
            self.bg.line(path, '#ff8384', 3)
            u,v = path[-1]
            self.bg.rectangle((u-1,v,u+1,v+1),'#ffdb95')

    def ripple(self, y):
        for x,w in [(4,12),(23,10),(40,14)]:
            x += self.s
            self.bg.line([(x,y),(x+w,y)],FOAM,2)
            self.bg.line([(x+3,y+3),(x+w+2,y+3)],'#54bded')

    def finish(self):
        # Fit the tilted pose without changing scale between consecutive frames.
        body = self.body.rotate(self.angle, expand=True) if self.angle else self.body
        x = (W-body.width)//2+self.dx
        y = (H-body.height)//2+self.dy
        bounds = body.getbbox()
        a,b,c,d = bounds
        assert c-a <= W-2 and d-b <= H-2, (self.id, self.i, bounds)
        x = min(max(x,1-a),W-1-c)
        y = min(max(y,1-b),H-1-d)
        self.back.alpha_composite(body,(x,y))
        self.back.alpha_composite(self.front)
        a,b,c,d = self.back.getbbox()
        assert a > 0 and b > 0 and c < W and d < H, (self.id,self.i,(a,b,c,d))
        return self.back


def reef(n):
    s,d,b,p = n.s,n.d,n.b,n.p
    if n.id == 'mandarin':
        n.coral(10,49)
        n.shade(.91)
        n.part((0,4,4,11),(10,15),dx=3,dy=3+d)
        n.part((4,1,13,5),(27,7),dy=6)
        n.part((6,10,15,13),(27,6))
        n.eye(50,27,5)
        n.gill(41,27)
        n.fin(36,31)
        n.dy, n.angle = 4, -5+s
    elif n.id == 'idol':
        n.coral(10,33)
        n.part((1,4,5,11),(12,19),dy=1+d//2)
        n.part((2,0,13,4),(32,9),dy=3)
        n.pen.rectangle((47,25,52,30),p[5])
        n.eye(47,27,5,3)
        n.fin(39,31,4,6)
        n.join_corners()
        n.angle, n.dx = 66+s, 2
        n.dy = -b
    elif n.id == 'dolphin':
        n.eye(47,27,2)
        n.part((0,4,5,11),(14,17),dx=2,dy=2+d)
        n.part((9,10,14,13),(15,7),dx=-2,dy=-1+b)
        n.angle, n.dy = 3+s, -b
        n.bubbles(43,14)
    elif n.id == 'blueberry':
        n.eye(51,27)
        n.part((0,3,5,11),(14,16),dx=2,dy=4+d)
        n.part((8,11,15,13),(21,4))
        n.fin(44,30,4,3,9)
        n.dy, n.angle = 1-b, -3+s
    elif n.id == 'tangerine':
        n.part((0,4,5,11),(13,13),dx=2,dy=4)
        n.part((6,10,15,13),(27,6))
        n.eye(51,27)
        n.angle,n.dx,n.dy = 4+s, d, 2
        # Front and rear tentacles sway out of phase.
        for j,x in enumerate([7,14,20,26,34,41]):
            y = [25,19,28,36,37,40][j]
            pen = n.bg if j in (1,3) else n.fg
            u = x+(s if j%2 else d)
            path = [(x+3,46),(x-1,(46+y)//2),(u,y)]
            pen.line(path,'#72295c',7)
            pen.line(path,'#dd59a2',4)
            pen.ellipse((u-2,y-2,u+2,y+2),'#ff99b9')
            pen.point((u-1,y-1),PEARL)
    elif n.id == 'sunbeam':
        n.part((0,4,4,11),(12,17),dy=2+d)
        n.part((5,0,15,3),(30,5),dy=4)
        n.eye(50,27,5)
        n.gill(43,27)
        n.angle = -26+s
        n.coral(14,48)
    elif n.id == 'bubble':
        n.sand(43)
        n.part((0,5,4,10),(11,13),dx=2,dy=1+d)
        n.body.paste((0,0,0,0),(3,37,60,54))
        n.part((3,8,18,11),(45,9+b))
        belly = [(15,33),(18,37+b),(28,40+b),(40,40+b),(49,37+b),(54,32)]
        n.pen.polygon(belly,p[5])
        n.pen.line(belly,p[1],2)
        n.eye(48,24,3)
        n.gill(42,24)
        n.angle, n.dy = -5, -b


def wreck(n):
    s,d,b,p = n.s,n.d,n.b,n.p
    if n.id == 'parrotfish':
        # A translucent mucus cocoon. The glints stay on the outside.
        n.bg.ellipse((2,8-b,61,48+b), '#56c9cd44', '#9feced', 2)
        n.shade(.90)
        n.part((0,3,5,11),(11,14),dx=6,dy=4+d)
        n.part((6,1,14,4),(24,5),dy=4)
        n.eye(47,27,2)
        n.gill(39,28)
        n.fin(35,30,4,5)
        n.fg.arc((4,10-b,59,46+b),203,241,PEARL,2)
        n.fg.arc((4,10-b,59,46+b),27,65,FOAM,2)
    elif n.id == 'lobster':
        n.sand(44)
        # Both claws tuck under the chin, feelers curl forward over them.
        n.part((0,1,6,7),(15,14),dx=6,dy=9)
        n.part((14,3,20,8),(15,14),dx=-3,dy=4)
        n.body.paste((0,0,0,0),(20,7,56,19))
        n.pen.line([(29,18),(37,18)],p[1],3)
        n.part((5,11,13,14),(24,6),dy=-1)
        for side in (-1,1):
            x = 31+5*side
            path = [(x,25),(x+3*side,17),(x+13*side,13+d),(x+20*side,16+s)]
            n.pen.line(path,p[1],3,joint='curve')
            n.pen.line(path,p[5],1)
            n.pen.ellipse((x-5,22,x+5,31),p[3])
        n.eyes([(26,26),(37,26)],3,3,False)
        n.dy = 2
    elif n.id == 'sailfish':
        # Lower the sail against the back, preserving its blue leading edge.
        n.part((4,0,12,5),(24,6+b),dy=9-b)
        n.part((0,4,4,11),(12,19),dx=1,dy=1+d)
        n.eye(40,28,2,4,False)
        n.fin(37,30,4,3)
        n.dy,n.angle = -b, 1+s
    elif n.id == 'poppy':
        n.part((4,0,15,3),(33,7+b),dy=2-b)
        n.part((4,9,14,13),(30,10-d))
        n.eye(46,25,5,4,False)
        n.gill(36,26)
        n.join_corners()
        n.angle,n.dy = -6+s, d
    elif n.id == 'saw':
        n.sand(45)
        n.part((0,2,5,11),(15,22),dx=1,dy=2+d)
        n.part((8,10,14,13),(18,5),dx=-1+s//2)
        n.eye(50,30,2)
        n.pen.rectangle((38,31,40,33),p[5])
        for x in (34,38,42):
            n.pen.line([(x,25),(x-1-b//2,29),(x,31)],p[4],1+b//2)
        n.angle,n.dy = -2, 4
    elif n.id == 'luna':
        n.part((8,0,13,3),(15,7+d),dy=2-d)
        n.part((9,11,14,14),(15,7-s))
        n.eye(47,27)
        n.fin(39,30,4,3)
        n.angle,n.dy = 13+s, 1-b
    elif n.id == 'pearl':
        n.sand(42)
        n.part((0,5,7,9),(21,9),dy=d)
        n.part((8,0,14,4),(18,6),dy=6)
        n.eye(44,27,2,4,False)
        n.pen.ellipse((34,24,37+b,27),p[4])
        n.body.paste((0,0,0,0),(2,38,62,55))
        n.angle,n.dy = -3, 3
        # The ray buries the lower disc, leaving a spiracle open to the water.
        n.fg.polygon([(6,35),(16,36),(23,33),(34,32),(45,35),(54,34),
                      (59,39),(48,43),(26,44),(16,42)], '#e6ae68')
        n.fg.line([(13,36),(23,33),(34,32),(45,35),(53,34)],'#ffdf94',2)
        for x,y in [(18,39),(28,36),(40,38),(49,39)]:
            n.fg.rectangle((x,y,x+2,y+1),'#bd815f')


def deep(n):
    s,d,b,p = n.s,n.d,n.b,n.p
    if n.id == 'nautilus':
        n.body.paste((0,0,0,0),(2,37,62,54))
        # Only the ends of the tentacles protrude under the hood.
        for j in range(4):
            x = 33+j*5
            tip = 39+((j+b)%3)
            n.pen.line([(x,34),(x+1,tip),(x+4,tip-1)],p[1],4)
            n.pen.line([(x,34),(x+1,tip-1),(x+3,tip-1)],p[6],2)
        n.eye(46,32,3,3,False)
        n.pen.line([(42,31),(44,33),(48,33),(50,31)],p[1],2)
        n.angle,n.dy = -6+s, d
    elif n.id == 'vampire':
        n.body.paste((0,0,0,0),(0,34,64,55))
        for side in (-1,1):
            u = 32+side*(14-b)
            n.pen.polygon([(31,31),(u,27),(u+5*side,19),(u+8*side,23),
                           (u+6*side,36),(u,41),(31,44)],p[1])
            n.pen.polygon([(32,33),(u,30),(u+5*side,23),(u+4*side,35),
                           (u,39),(32,42)],p[2])
            n.pen.line([(u+5*side,25),(u+1*side,34),(32,41)],p[3],2)
            n.pen.ellipse((u-1,32,u+1,34),p[8] if b else p[4])
        n.eyes([(25,24),(41,24)],2)
        n.dy = d
    elif n.id == 'barreleye':
        for x in (37,46):
            n.pen.ellipse((x-4,19,x+3,26),p[5])
            n.pen.ellipse((x-2+d,19,x+1+d,23),p[7])
            n.pen.point((x+d,20),PEARL)
        n.part((0,4,6,10),(18,15),dy=1+s)
        n.fin(34,33)
        n.angle,n.dy = 15+s, -b
    elif n.id == 'dumbo':
        n.body.paste((0,0,0,0),(0,34,64,55))
        for side in (-1,1):
            x = 32+side*13
            # Replace the raised fins with a pair of drooping ears.
            edge = 17 if side < 0 else 47
            n.body.paste((0,0,0,0),(min(edge,edge+15*side),8,max(edge,edge+15*side),25))
            tip = x+10*side
            path = [(x,18),(x+6*side,18+b),(tip,23+b),(tip,27+b)]
            n.pen.line(path,p[1],9,joint='curve')
            n.pen.line(path,p[2],5,joint='curve')
            n.pen.line([(x,17),(x+5*side,18+b),(tip,22+b)],p[3],2)
        for j in range(4):
            x = 18+9*j
            y = 40+(s if j in (0,3) else b)
            n.pen.ellipse((x-2,31,x+7,y),p[1])
            n.pen.ellipse((x,32,x+5,y-2),p[4])
            n.pen.line([(x,32),(x+2,36),(x+4,35)],p[2],3)
        n.eyes([(29,25),(41,25)],2,3)
        n.dy = d
    elif n.id == 'midnight':
        n.part((1,4,6,11),(10,16),dx=5,dy=3+d)
        n.eye(43,28,6)
        n.gill(33,27)
        # Keep the lure warm as its light fades with each breath.
        n.body.paste((0,0,0,0),(24,5,62,16))
        n.body.paste((0,0,0,0),(45,16,62,19))
        lure = [(30,18),(35,11),(46,11),(50,14)]
        n.pen.line(lure,p[1],4,joint='curve')
        n.pen.line(lure[:2],p[3],2)
        n.pen.ellipse((46,10,54,18),p[1])
        n.pen.ellipse((47,11,53,17),p[8] if b else '#f1ac66')
        n.pen.ellipse((49-b//2,13-b//2,51+b//2,15+b//2),p[5])
        n.join_corners()
        n.angle,n.dy = 49+s, d
    elif n.id == 'orchid':
        n.body.paste((0,0,0,0),(0,34,64,55))
        n.eyes([(26,25),(41,25)],2,3)
        n.part((2,0,18,9),(48-2*b,24+b),dx=b,dy=3-b)
        # A bell pulse travels down the free trailing tentacles.
        for j in range(5):
            x = 14+9*j
            path = [(x,33),(x+s,39),(x+d,43),(x-s,46+j%2*4)]
            n.pen.line(path,p[1],4)
            n.pen.line(path,p[6],2)
        n.dy = -b
    elif n.id == 'ribbon':
        # The tail remains hidden behind the rim of the den.
        n.body.paste((0,0,0,0),(0,1,35,55))
        n.bg.ellipse((6,27,42,49),'#363260')
        n.bg.arc((7,27,42,49),172,311,'#726daa',3)
        n.bg.ellipse((11,30,35,47),INK)
        n.pen.line([(16,39),(22,32),(30,33),(36,36)],p[1],11)
        n.pen.line([(16,39),(22,32),(27,33),(33,36)],p[2],7)
        n.pen.line([(16,38),(22,30),(31,31)],p[3],2)
        n.eye(51,27)
        n.gill(45,30)
        n.pen.line([(51,32),(55,32+d//2)],p[1],2)
        n.fg.line([(8,42),(15,46),(26,46),(32,44)],'#726daa',5)
        n.fg.line([(7,40),(16,44),(25,44)],'#a2a6d2',2)
        n.dy,n.angle = -b, 6+s


def pond(n):
    s,d,b,p = n.s,n.d,n.b,n.p
    if n.id == 'goldfish':
        # A lily pad shelters a fantail with both lobes turned in.
        n.bg.ellipse((9,4,49,11),'#186966')
        n.bg.ellipse((9,3,49,9),'#63bc4d')
        n.bg.line([(25,6),(12,7)],'#bfeb6a',2)
        n.part((0,2,7,11),(17,18),dx=5,dy=4+d)
        n.part((9,0,15,3),(18,6),dy=3)
        n.eye(52,24)
        n.fin(39,32)
        n.pen.line([(22,26),(26,26)],p[2],4)
        n.bubbles(58,21)
        n.dy = 3-b
    elif n.id == 'tadpole':
        n.weed(39,47,14,s)
        n.body.paste((0,0,0,0),(0,2,29,52))
        # A little hook at the tip follows the muscles along the tail.
        path = [(32,31),(26,35),(18,35),(13,31),(13+s,25),(17+d,23)]
        n.pen.line(path,p[1],9,joint='curve')
        n.pen.line(path,p[6],5,joint='curve')
        n.pen.line(path[:4],p[3],2)
        n.eyes([(44,25),(56,25)],2,3)
        n.gill(36,26,3)
        n.dy = 5
    elif n.id == 'medaka':
        n.shade(.92)
        n.weed(14,45,28,d)
        n.weed(28,47,15,s)
        n.part((1,3,6,11),(13,14),dx=3,dy=5+d)
        n.part((9,2,16,5),(21,5),dy=4)
        n.eye(50,27)
        n.fin(43,29,4,3,5)
        n.angle, n.dy = 6+s, 1-b
    elif n.id == 'koi':
        n.sand(44)
        n.part((0,2,6,11),(16,19),dx=3,dy=4+d//2)
        n.part((6,1,13,4),(21,5),dy=4)
        n.eye(51,27,2)
        n.gill(43,27)
        n.fin(37,32)
        n.dy, n.angle = 2-b, -5+s
    elif n.id == 'mochi':
        n.sand(44)
        n.body.paste((0,0,0,0),(0,7,20,40))
        n.body.paste((0,0,0,0),(2,5,62,16))
        n.pen.line([(25,17),(50,17)],p[1],3)
        # Curled tail, soft toes and feathery gill stalks.
        path = [(23,31),(16,31),(10,28),(9,23),(11,20),(15+d,20)]
        n.pen.line(path,p[1],9,joint='curve')
        n.pen.line(path,p[2],5,joint='curve')
        n.pen.line(path[2:],p[8],2)
        for side in (-1,1):
            x = 39+side*10
            n.body.paste((0,0,0,0),(x-6,6,x+5,17))
            for j in range(3):
                u = x+side*(j*3-1)+(d if j%2 else s)
                v = 10+4*j+b
                stem = [(x,22),(x+side*j,18),(u,v)]
                n.pen.line(stem,p[1],5)
                n.pen.line(stem,p[8],2)
                n.pen.line([(u,v+2),(u+side*3,v)],p[8],2)
            n.pen.line([(x,39),(x+side*3,43),(x+side*6,43)],p[1],5)
            n.pen.line([(x,39),(x+side*3,42),(x+side*6,42)],p[2],3)
        n.eyes([(35,27),(47,27)],3,3)
        n.pen.line([(39,32),(41,33),(43,32)],p[1],1)
    elif n.id == 'silk':
        # Split the upper and lower tail lobes so the veil can sag.
        n.part((0,0,8,6),(23,12),dx=2,dy=7+s)
        n.part((0,6,8,12),(23,17),dx=3,dy=1+d)
        n.pen.line([(20,25),(25,28)],p[2],4)
        n.part((8,0,15,3),(21,6),dy=3)
        n.eye(51,24,8)
        n.fin(43,29,4,6)
        n.bubbles(58,20)
        n.bg.ellipse((10,5,54,11),'#206d64')
        n.bg.line([(14,7),(38,5),(51,7)],'#80cb65',3)
        n.dy,n.angle = 2, 10+s
    elif n.id == 'prawn':
        n.weed(13,45,21,s)
        n.weed(23,45,16,d)
        n.body.paste((0,0,0,0),(2,7,62,16))
        n.part((0,7,4,13),(10,12),dx=3,dy=2+d)
        n.pen.line([(10,33),(14,31)],p[2],4)
        n.eye(50,27,2,3)
        for j in range(2):
            path = [(46,20),(53,18+j*3),(59,21+j*3),(60-j*3,30+2*j+d)]
            n.pen.line(path,p[1],3)
            n.pen.line(path,p[6],1)
        n.dy, n.angle = 4, -5+s


def ice(n):
    s,d,b,p = n.s,n.d,n.b,n.p
    if n.id == 'narwhal':
        n.eye(46,30)
        n.part((0,4,5,11),(15,18),dy=2+d)
        n.part((8,11,15,13),(21,4),dx=-2)
        n.pen.line([(33,36),(31,39),(25,39)],p[4],4)
        n.ripple(19)
        n.dy,n.angle = 1-b, 4+s
    elif n.id == 'beluga':
        n.eye(46,27)
        n.part((0,4,5,11),(15,17),dy=2+d)
        n.part((8,10,15,13),(21,6),dx=-3)
        n.pen.line([(29,34),(35,39),(43,36)],p[5],3)
        n.pen.line([(31,39),(43,39),(50,34)],p[1],2)
        n.bubbles(41,11)
        n.ripple(15)
        n.dy,n.angle = 3-b, -5+s*2
    elif n.id == 'seaangel':
        # The wing tips trail the midline on a slow recovery stroke.
        n.body.paste((0,0,0,0),(1,17,23,42))
        n.body.paste((0,0,0,0),(41,17,63,42))
        for side in (-1,1):
            u = 32+side*9
            tip = u+side*(5+b)
            shape = [(u-side,22),(tip,25),(tip+side,31),(tip-side,39),
                     (u-2*side,34),(u-3*side,28)]
            n.pen.polygon(shape,p[1])
            n.pen.line([(u,24),(tip-2*side,29),(tip-2*side,35)],p[2],4)
            n.pen.line([(u,25),(tip-2*side,29)],p[3],2)
        n.part((6,0,14,3),(20,6),dx=2,dy=3)
        n.dy,n.angle = d,s
    elif n.id == 'ice':
        n.eyes([(41,22),(50,22)],3,3)
        n.part((0,5,6,12),(15,17),dx=4,dy=3+d)
        n.pen.line([(14,32),(21,33)],p[2],5)
        n.part((7,10,14,13),(21,5),dx=1)
        n.pen.line([(15,37),(23,39),(32,39)],p[4],3)
        n.pen.line([(42,33),(34,30),(29,32)],p[1],6)
        n.pen.line([(42,33),(34,30),(29,32)],p[4],3)
        n.ripple(21)
        n.dy,n.angle = 1-b, 14+s
    elif n.id == 'tux':
        n.bg.polygon([(12,43),(49,43),(55,48),(45,52),(18,52),(8,48)], '#468ec5')
        n.bg.ellipse((8,40,55,49),'#acdeef')
        n.bg.ellipse((11,40,53,46),'#efffff')
        n.part((3,6,7,10),(7,12),dx=5)
        n.part((5,12,16,14),(24,6),dx=3)
        n.eye(41,21,5,3)
        n.part((6,0,20,7),(42,21),angle=-3*b,dx=-b+d//2,dy=b)
        n.pen.rectangle((24,26,36,31),p[5])
        n.pen.line([(20,27),(22,34)],p[2],3)
        n.pen.line([(18,26),(17+s,35),(21,37)],p[1],4)
        n.pen.line([(18,27),(17+s,34)],p[3],2)
        n.dy = -3
    elif n.id == 'orion':
        n.eye(50,30,2,4,False)
        n.pen.line([(46,29),(48,31),(52,31),(54,29)],p[5],2)
        n.part((0,3,5,11),(15,21),dy=1+d)
        n.part((9,11,14,13),(15,5),dx=-2,dy=-1+b)

        n.dy,n.angle = -b, 2+s
    elif n.id == 'mint':
        n.body.paste((0,0,0,0),(31,0,59,19))
        n.pen.line([(32,20),(37,18),(42,18),(48,20)],p[1],3)
        n.eye(51,30)
        n.part((0,3,6,10),(17,15),dx=3,dy=3+d)
        n.fin(40,38,4,3)
        n.ripple(16)
        n.angle,n.dy = 32+s*2, 2-b
        # Let the blowhole break the surface before the mist appears.
        if 3 <= n.i <= 6:
            for j in (-1,1):
                t = n.i-3
                n.fg.line([(39,13-t),(39+j*(3+t),10-2*t)],FOAM,2)
                n.fg.rectangle((38+j*(5+t),9-2*t,40+j*(5+t),10-2*t),PEARL)


def ruins(n):
    s,d,b,p = n.s,n.d,n.b,n.p
    if n.id == 'oarfish':
        # Repose the long body vertically, with a wave in the dorsal fringe.
        n.part((0,0,20,14),(49,33),dx=6,dy=5)
        n.eye(49,27,2,3)
        for k in range(4):
            x = 12+k*6
            y = 33-k*4+(s if k%2 else d)//2
            n.pen.line([(x,y),(x+2,y-3),(x+5,y-4)],p[5],2)
        n.angle,n.dy = 55+s, -b
    elif n.id == 'cuttlefish':
        n.sand(43)
        n.shade(1-b*.065)
        n.body.paste((0,0,0,0),(47,31,63,53))
        n.part((2,0,16,4),(42,9),dy=3)
        n.part((2,9,16,12),(42,6))
        for j in range(3):
            x = 46+4*j
            y = 35+(d if j==1 else b)
            n.pen.line([(x,29),(x+2,y),(x-1,y+2)],p[1],5)
            n.pen.line([(x,29),(x+2,y),(x-1,y+1)],p[3],2)
        for x in (19,27,35):
            n.pen.ellipse((x,23,x+3,26),p[3 if b else 4])
        n.eye(50,26,2)
        n.dy = 4
    elif n.id == 'seadragon':
        # A leafy seadragon drifts alongside the fronds. Unlike a seahorse,
        # its tail cannot grasp the stem.
        n.bg.polygon([(9,48),(4+s,38),(6+s,22),(10+s,36),(11,48)],'#195562')
        n.bg.line([(10,48),(7+s,37),(6+s,26)],'#35877c',2)
        # A loose curl, with the leaf at the tip following the current.
        n.body.paste((0,0,0,0),(17,31,50,50))
        tail = [(21,29),(22,35),(28,40),(36,40+s),(40,37+s)]
        n.pen.line(tail,p[1],9,joint='curve')
        n.pen.line(tail,p[2],5,joint='curve')
        n.pen.line(tail[1:4],p[3],3,joint='curve')
        n.pen.polygon([(36,40+s),(37,35+s),(41,33+s),(47,33+s),
                       (45,39+s),(42,41+s),(38,41+s)],p[1])
        n.pen.polygon([(39,39+s),(39,36+s),(44,35+s),(42,38+s)],p[5])
        n.part((3,0,10,3),(21,8),dy=1+b)
        n.eye(39,19,3,3,False)
        n.join_corners()
        n.angle,n.dy = -6+s, d
    elif n.id == 'pistachio':
        n.sand(42)
        n.part((0,6,4,10),(9,11),dx=4,dy=s)
        n.part((13,4,20,10),(18,18),dx=-2+b,dy=-b)
        n.part((2,9,15,13),(35,7),dx=2+d//2)
        n.eye(49+b,27-b,2)
        n.pen.line([(40,31-b),(38,34),(30,36)],p[2],3)
        n.pen.line([(39,34-b),(47,35-b),(52,33-b)],p[1],2)
        n.dy = 2
    elif n.id == 'pumpkin':
        n.sand(42)
        # A large claw occludes the shell entrance while the legs tuck in.
        n.part((0,6,7,11),(13,12),dx=10,dy=1)
        n.part((14,6,20,11),(15,13),dx=-6,dy=2)
        n.part((4,11,16,14),(30,5),dx=2)
        n.part((10,5,16,9),(16,11),dx=-2,dy=b)
        n.pen.polygon([(8,23),(21,20),(32,20),(37,25),(34,32),(18,32),(10,29)],p[1])
        n.pen.polygon([(10,22),(22,21),(31,22),(32,25),(27,28),(17,28),(10,26)],p[8])
        n.pen.line([(11,29),(17,32),(21,32)],p[3],3)
        n.pen.line([(32,24),(36,24),(40,26)],p[1],4)
        n.pen.ellipse((27,24+b,46,36),p[2])
        n.eyes([(32,29+b),(41,29+b)],2,3,False)
        n.pen.ellipse((42,29+b,53+d,37+b),p[1])
        n.pen.ellipse((44,30+b,51+d,35+b),p[3])
        n.pen.line([(48,33+b),(53+d,32+b)],p[1],2)
        n.dx,n.dy = 5, 2-b//2
        n.angle = s
    elif n.id == 'ember':
        n.shade(.85+.03*b)
        n.body.paste((0,0,0,0),(0,34,64,55))
        n.eyes([(29,25),(44,25)],2)
        for j in range(4):
            x = 18+9*j
            y = 38+int((d if j%2 else s)/2)
            n.pen.ellipse((x-3,29,x+8,y+4),p[1])
            n.pen.ellipse((x-1,31,x+6,y+2),p[4])
            n.pen.line([(x,31),(x,36),(x+4,37),(x+4,34)],p[2],3)
            n.pen.point((x+3,y),PEARL)
        n.part((3,0,17,5),(42,13+b),dy=2-b)
        n.bg.ellipse((11,42,54,48),'#4f476e')
        n.bg.ellipse((7,39,29,47),'#786789')
        n.bg.ellipse((37,40,53,46),'#786789')
        n.pen.ellipse((17,31,22,35+s),p[2])
        n.pen.ellipse((45,31,50,35+d),p[2])
        n.dy = 2
    elif n.id == 'bamboo':
        n.weed(20,51,32,s)
        n.bg.line([(30,51),(35,42),(31,28),(33,14)],'#247e58',4)
        n.bg.line([(30,51),(35,42),(31,28),(33,14)],'#a4dd63',2)
        n.body.paste((0,0,0,0),(0,37,64,55))
        path = [(37,34),(44,39),(44,44),(39,47),(33,46),(31,42),(35,40)]
        n.pen.line(path,p[1],7,joint='curve')
        n.pen.line(path,p[2],4,joint='curve')
        n.pen.line(path[1:4],p[3],2)
        n.part((5,0,20,7),(45,21),dx=d,dy=b)
        n.eye(38+d,19+b,3,3)
        n.pen.line([(28,27),(23-s,32),(27,34)],p[1],4)
        n.pen.line([(28,27),(23-s,32),(27,34)],p[6],2)


def render(paint, ids):
    for name in ids:
        path = HERE.parent.parent / 'species' / (name + '.json')
        item = json.loads(path.read_text(encoding='utf-8'))
        sheet = Image.new('RGBA', (W*COUNT,H))
        seen = set()
        for i in range(COUNT):
            nap = Nap(item,i)
            paint(nap)
            tile = nap.finish()
            seen.add(tile.tobytes())
            sheet.paste(tile, (i*W,0))
        if len(seen) < 4:
            raise ValueError('Too few distinct frames in ' + name)
        save_layer(sheet, HERE / (name + '.png'))


if __name__ == '__main__':
    render(reef, REEF)
    render(wreck, WRECK)
    render(deep, DEEP)
    render(pond, POND)
    render(ice, ICE)
    render(ruins, RUINS)
