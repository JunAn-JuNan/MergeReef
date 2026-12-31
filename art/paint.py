"""Regenerate MergeWild's original pixel-art backgrounds. Requires Pillow.

    python art/paint.py

The site ships PNGs. Neither Python nor Pillow is needed to use or build it.
"""
from math import cos, pi, sin
from pathlib import Path
from random import Random

from PIL import Image, ImageColor, ImageDraw
import depths
from layers import save_layer

HERE = Path(__file__).resolve().parent
WATER = {
    'arctic': ['#ecfffa', '#6fe7ff', '#31afb9', '#3185bd', '#20599f', '#1c4074', '#102249'],
    'lotus': ['#fff7be', '#bddc72', '#4aae76', '#168276', '#0c5b5b', '#09434e', '#132a46'],
    'ruins': ['#ffe6e0', '#efa8d1', '#906dda', '#5955c9', '#273894', '#182668', '#151648'],
    'lagoon': ['#71f8dd', '#12bfd0', '#0087b7', '#07579a', '#073a7b', '#102656', '#0b1741'],
    'twilight': ['#ffc78b', '#f48593', '#ae589b', '#71439a', '#3b398a', '#26245a', '#17123c'],
    'abyss': ['#76c7ff', '#3966cd', '#283891', '#151f65', '#111550', '#0c113b', '#070b28'],
}
STONE = {
    'arctic': ['#10295b', '#1c5388', '#3972ad', '#73bbdc', '#a8faff', '#f4ffff'],
    'lotus': ['#102643', '#143d4b', '#1d5d57', '#317c61', '#789c52', '#c8df6b'],
    'ruins': ['#171438', '#23205a', '#34337c', '#554f9a', '#8271b7', '#f99fac'],
    'lagoon': ['#081335', '#112358', '#1c3c74', '#265894', '#318aac', '#51c4bf'],
    'twilight': ['#170e33', '#302256', '#573770', '#854880', '#c96688', '#ffb87d'],
    'abyss': ['#080729', '#13113b', '#231e6b', '#393497', '#6356c0', '#86a2eb'],
}


def color(value):
    return ImageColor.getrgb(value) if isinstance(value, str) else value


def blend(a, b, t):
    t = min(1, max(0, t))
    return tuple(round(x * (1 - t) + y * t) for x, y in zip(color(a), color(b)))


class Reef:
    def __init__(self, theme, narrow):
        self.narrow = narrow
        self.w, self.h = (240, 228) if narrow else (480, 204)
        self.rng = Random(714+list(WATER).index(theme)*73)
        self.img = Image.new('RGB', (self.w, self.h))
        self.d = ImageDraw.Draw(self.img)
        self.theme = theme
        self.sea = list(map(color, WATER[theme]))
        self.rock = STONE[theme]

    def water(self):
        w, h, r = self.w, self.h, self.rng
        # Striated sunlight fans out from the water line. Quantize the light
        # bands to keep the scene legible when magnified by an integer scale.
        rays = [(r.uniform(-30, w+30), r.uniform(2, 27), r.uniform(.05, .22))
                for _ in range(w // 16)]
        for y in range(h):
            t = (y / h)**.68 * 5.99
            level = int(t)
            base = blend(self.sea[level], self.sea[level+1], t - level)
            for x in range(w):
                u = (x + .24 * y) / (1 + y / h * .42)
                light = sum(k * min(1, max(0, (width - abs(u-c)) * .32))
                            for c, width, k in rays)
                light = int(light * 24) / 24 * (1-y/h)**1.65
                shade = abs(x/w-.5) ** 2 * .65 * (1 - y/h)
                self.d.point((x, y), blend(blend(base, self.sea[-1], shade), self.sea[0], light))
        # A broken surface of flat, staggered diamonds.
        for _ in range(w * 2):
            x = r.randrange(-12, w)
            y = int(r.random() ** 2 * 18)
            length = r.randint(1, 16)
            ink = blend(self.sea[1], '#faffef', r.uniform(.08, .85) * (1-y/19))
            self.d.line((x, y, x+length, y), ink)
            if r.random() < .4:
                self.d.line((x+length, y+1, x+length+4, y+1), ink)
        for _ in range(w // 2):
            x, y = r.randrange(w), r.randrange(15, h-26)
            self.d.point((x, y), blend(self.img.getpixel((x, y)), self.sea[0], r.uniform(.06, .47)))

    def rocks(self, x, base, width, height, pal):
        """An angular boulder with a stepped face, ledge and reflected light."""
        d, r = self.d, self.rng
        x, base, width, height = map(int, (x, base, width, height))
        a, b, c, e, f, g = pal
        edge = base-height
        left = x-width//2
        right = x+width//2
        ltop = left + r.randint(1, max(1, width//3))
        rtop = right - r.randint(1, max(1, width//3))
        front = edge+int(height*.32)
        shoulder = edge+int(height*.53)
        cut = x + r.randint(-width//5, width//4)
        d.polygon([(left, base), (left-1, shoulder), (ltop, edge), (rtop, edge),
                   (right, front), (right+1, base)], a)
        d.polygon([(left, shoulder), (ltop, edge), (rtop, edge),
                   (right, front), (cut, shoulder+1), (left+1, base-2)], b)
        d.polygon([(cut, shoulder+1), (rtop, edge), (right, front),
                   (right-2, shoulder+1), (x+1, base)], c)
        d.polygon([(left, shoulder), (ltop, edge), (rtop, edge),
                   (right-1, front), (cut, front+1), (left+3, shoulder)], e)
        d.line([(ltop-1, edge+1), (ltop, edge), (rtop, edge), (rtop+2, edge+1)], f)
        d.line((ltop+1, edge, min(rtop, ltop+width//4), edge), g)
        if height > 10:
            for _ in range(max(2, width//4)):
                u, v = r.randint(left+2, right-2), r.randint(shoulder, base-1)
                d.line((u, v, u+r.randint(0, 2), v), r.choice([a, b, c]))

    def grass(self, x, y, height, pal, blades=6):
        d, r = self.d, self.rng
        for _ in range(blades):
            span, tilt = r.randint(height//2, height), r.uniform(-.47, .47)
            amp, phase = r.uniform(.02, .13), r.uniform(0, pi)
            k = r.randint(0, len(pal)-3)
            for i in range(span+1):
                t = i/span
                u = round(x + t*(tilt*span + amp*span*sin(8*t+phase)))
                half = int((1-t)**.6*span*.07)
                d.line((u-half, y-i, u+half+1, y-i), pal[k])
                d.line((u, y-i, u+half, y-i), pal[k+1])
                if i > span*.65:
                    d.point((u, y-i), pal[k+2])

    def kelp(self, x, y, height, pal, sign):
        r, d = self.rng, self.d
        path = [(x+sign*round(5*sin(i/9)+i*.18), y-i) for i in range(height)]
        d.line(path, pal[0], 3)
        d.line(path, pal[1])
        for j, (u, v) in enumerate(path[::6]):
            side = 1 if j % 2 else -1
            size = r.randint(6, 13)
            end = u+side*size
            mid = u+side*(size//2)
            d.polygon([(u, v), (mid, v-6), (end, v-size), (end-side, v-5),
                       (mid, v-1)], pal[1+j % 2])
            d.line([(u, v), (mid, v-4), (end, v-size)], pal[2+j % 2])
            d.line((end, v-size, end-side, v+3-size), pal[-1])

    def coral(self, x, y, size, pal):
        """Antler coral. Paint shadow, body and cap as separate passes."""
        d, r = self.d, self.rng
        paths = []

        def arm(u, v, length, direction, level):
            mx, my = round(u+length*direction), v-round(length*.55)
            ex, ey = mx + r.randint(-1, 1), v-length
            paths.append(([(u, v), (mx, my), (ex, ey)], level))
            if level:
                arm(ex, ey+1, max(3, int(length*r.uniform(.54, .83))), r.uniform(-.4, .4), level-1)
                arm(mx, my, max(3, int(length*.78)), r.choice([-1, 1])*r.uniform(.46, .98), level-1)

        for direction in [-.88, .02, .85]:
            arm(x, y, size+r.randint(-2, 3), direction, 2)
        for path, level in paths:
            d.line(path, pal[0], level+4, joint='curve')
        for path, level in paths:
            d.line(path, pal[1], level+2, joint='curve')
            d.line([(u-1, v) for u, v in path], pal[2], 1)
            u, v = path[-1]
            d.rectangle((u-1, v, u, v+1), pal[3])

    def tubes(self, x, y, height, pal):
        r, d = self.rng, self.d
        for i in range(5):
            u, v = x+(i-2)*4, y+r.randint(-2, 2)
            k = r.randint(height//2, height)
            path = [(u, v), (u+i-2, v-k)]
            d.line(path, pal[0], 8)
            d.line(path, pal[1], 6)
            d.line([(a-1, b) for a, b in path], pal[2], 2)
            u += i-2
            d.ellipse((u-4, v-k-2, u+3, v-k+1), pal[-1])
            d.ellipse((u-2, v-k-1, u+1, v-k), pal[0])

    def distance(self):
        r, w, h = self.rng, self.w, self.h
        for layer in range(3):
            tone = self.sea[3+layer]
            pal = [blend(tone, self.sea[6], a) for a in [.45, .4, .36, .3, .23, .19]]
            for x in range(-6, w+20, 10):
                falloff = abs(x/w-.5)*2
                y = int(h*(.75+layer*.062) - (57-layer*7)*falloff**2 + 6*cos(x/32+layer))
                if r.random() < .47:
                    self.grass(x, y, r.randint(8, 34), pal)
                self.rocks(x, h+23, r.randint(22, 52), h-y+18+r.randint(0, 11), pal)
        # The smallest shoals are silhouettes in the distant water.
        for x, y, sign in [(int(w*.19), int(h*.31), 1), (int(w*.74), int(h*.49), -1)]:
            for _ in range(9):
                u, v = x+r.randint(-24, 24), y+r.randint(-9, 9)
                ink = (*self.sea[-1], 80)
                width = r.randint(2, 4)
                self.d.line((u, v, u+width*sign, v), ink)
                self.d.point((u+2*sign, v-1), ink)
                self.d.point((u-sign, v-1), ink)
                self.d.point((u-sign, v+1), ink)

    def floor(self):
        w, h, d, r = self.w, self.h, self.d, self.rng
        # A path of illuminated sand behind the foreground shelves.
        for i in range(37):
            yy = h - 37 + i
            spread = round(w*.22 + (w*.4*i/37))
            center = w//2 + int(9*sin(i*.2))
            ink = blend(self.sea[3], self.sea[6], i/37)
            d.line((center-spread, yy, center+spread, yy), ink)
            for _ in range(18):
                left = r.randint(center-spread, center+spread)
                d.line((left, yy, left+r.randint(1, 8), yy),
                       blend(ink, r.choice([self.sea[6], self.sea[1]]), r.uniform(.07, .31)))
        for _ in range(40):
            self.rocks(r.randrange(w), h-r.randint(1, 28), r.randint(5, 16), r.randint(3, 7), self.rock)

    def foreground(self):
        h, w, r = self.h, self.w, self.rng
        teal = ['#062b50','#07536d','#078792','#1bd3b5','#9ef1bf']
        emerald = ['#08294a','#14596d','#159475','#52c866','#ccf477']
        blue = ['#0d1949','#15316e','#125886','#198faf','#78dfe2']
        red = ['#731c5b','#d93c65','#ff795f','#ffcf91']
        pink = ['#57165f','#a73687','#ff67a5','#ffc89a']
        violet = ['#341551','#6b3eae','#aa6bfa','#f3b6ff']
        if self.theme == 'abyss':
            teal, emerald, red = blue, teal, ['#155179','#42a3bb','#77fcea','#fffac0']
        if self.theme == 'twilight':
            teal, emerald = blue, ['#38205e','#853170','#b35673','#ff9676','#ffe187']
        if self.theme == 'ruins':
            teal, emerald, red = blue, teal, ['#653485','#ba5598','#ef97cc','#fffaf1']
        if self.theme == 'arctic':
            teal, emerald = blue, teal
            red = pink = violet = ['#253680','#417ece','#7be9ff','#f2fffa']
        if self.theme == 'lotus':
            teal, red, pink = emerald, ['#713153','#ca4d74','#ff8293','#fff0ca'], emerald
        if self.theme == 'lotus':
            blue=['#083447','#195950','#4d934c','#94c34d','#fff4a6']
        elif self.theme == 'twilight':
            blue=['#2d1f5b','#442867','#763572','#c45278','#ffa674']
        elif self.theme == 'ruins':
            blue=['#20164e','#302874','#4b4198','#8954c3','#faa2ed']
        for sign in [1, -1]:
            def edge(offset):
                return offset if sign > 0 else w-1-offset
            span = round(w * (.33 if sign > 0 else .29))
            for offset in range(1, span, 13):
                base = h-24-int(36*(1-offset/span)**1.8)
                self.grass(edge(offset), base+1, r.randint(18, 43), blue, 8)
                self.rocks(edge(offset), h+9, r.randint(28, 49), h-base+10, self.rock)
            if self.theme not in ['arctic','abyss']:
                self.kelp(edge(6), h-43, 69 if sign > 0 else 63, teal, sign)
                self.kelp(edge(28), h-33, 51, emerald if sign > 0 else blue, sign)
            if self.theme in ['arctic', 'ruins', 'abyss']:
                self.crystals(edge(32), h-29, 38)
            elif self.theme == 'lotus':
                self.kelp(edge(16), h-38, 94, emerald, sign)
                self.lily(edge(35), h-43)
            else:
                self.coral(edge(19), h-31, 15, red if sign > 0 else pink)
                self.tubes(edge(43), h-33, 17, violet)
            if not self.narrow:
                self.grass(edge(64), h-21, 50, teal, 10)
                if self.theme in ['arctic', 'abyss', 'ruins']:
                    self.crystals(edge(97 if sign > 0 else 133), h-16, 21)
                else:
                    self.coral(edge(97 if sign > 0 else 133), h-16, 9, pink if sign > 0 else red)
                self.grass(edge(115 if sign > 0 else 150), h-12, 25, emerald, 6)
                self.tubes(edge(130 if sign > 0 else 65), h-9, 13, pink if sign > 0 else red)
            for offset in range(0, span, 14):
                size = int(27*(1-offset/span)) + r.randint(5, 14)
                self.rocks(edge(offset), h+5, r.randint(21, 36), size, self.rock)
            self.grass(edge(6), h, 33, teal, 9)
            self.grass(edge(31), h+8, 25, emerald, 9)
            self.coral(edge(67 if not self.narrow else 45), h+2, 8, red if sign > 0 else violet)
        for x in range(0, w+10, 12):
            self.rocks(x, h+5, r.randint(15, 29), r.randint(6, 11), self.rock)
        self.chest(w-(72 if self.narrow else 107), h-20)
        self.star(round(w*.34), h-13)

    def star(self, x, y):
        points = []
        for i in range(10):
            a = i*pi/5 - 1.66
            radius = 8 if i % 2 == 0 else 3
            points.append((x+round(cos(a)*radius), y+round(sin(a)*radius*.75)))
        self.d.polygon(points, '#ff7961', '#b33954')
        self.d.line((x, y-4, x, y), '#ffb552')
        self.d.line((x-5, y-1, x+3, y-1), '#ffe39a')

    def chest(self, x, y):
        rows = [
            '...1111111111111111..',
            '..182222222222222281.',
            '.18373333333333337381',
            '.18372222222222227381',
            '.18272222222222227281',
            '.11111111111111111111',
            '...1156611111665111..',
            '..156757665668667661.',
            '.17777777777777777771',
            '.1828333388833338281.',
            '.1828222881882228281.',
            '.1828222881882228281.',
            '.1828111188811118281.',
            '.1828333333333338281.',
            '.1777777777777777771.',
            '..11111111111111111..',
        ]
        pal = ['#11112e','#823a40','#d2784c','#ff6454','#fffbad','#ffd45c','#e9903c','#ffc04a']
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    self.d.point((x+i-10, y+j-15), pal[int(ch)-1])
        for dx, dy in [(-12,-9), (8,-21), (12,-1)]:
            self.d.line((x+dx, y+dy-2, x+dx, y+dy+2), '#fffbad')
            self.d.line((x+dx-1, y+dy, x+dx+1, y+dy), '#fff7a0')

    def crystals(self, x, y, length):
        """Faceted clusters with bright, asymmetric edge highlights."""
        d = self.d
        if self.theme == 'arctic':
            ink = ['#284b91','#337abb','#62cbea','#96f6ff','#ecffff']
        elif self.theme == 'ruins':
            ink = ['#562877','#a24fa4','#ef73b1','#ffa6de','#fffbe7']
        else:
            ink = ['#271e72','#3645af','#7b74ff','#79f8eb','#f2fffc']
        for tilt, scale, offset in [(-.44,.76,-4), (.38,.86,6), (.1,1,0), (-.18,.57,1)]:
            v = round(length*scale)
            a = x+offset
            b = a+round(v*tilt)
            d.polygon([(a-5,y),(b-5,y-v+6),(b,y-v-2),(b+5,y-v+4),(a+5,y)], ink[0])
            d.polygon([(a-4,y),(b-4,y-v+6),(b,y-v-1),(b+4,y-v+5),(a+3,y)], ink[1])
            d.polygon([(a-3,y-3),(b-4,y-v+6),(b,y-v),(b+1,y-v+6)], ink[2])
            d.polygon([(b-4,y-v+6),(b,y-v-1),(b+4,y-v+5),(b,y-v+8)], ink[3])
            d.line((b-4,y-v+5,b,y-v-1,b+3,y-v+3), ink[4])
            d.line((b,y-v+8,b-(b-a)//2,y-v//2+4), ink[3])

    def lily(self, x, y):
        d = self.d
        for side in [-1, 1]:
            d.ellipse((x+side*9-14,y-4,x+side*9+14,y+4), '#257253')
            d.arc((x+side*9-14,y-4,x+side*9+14,y+4), 170,350,'#dcee8c',2)
        for i in [-2, 2, -1, 1, 0]:
            v = y - (15-abs(i)*2)
            d.polygon([(x,y), (x+i*5-3,v+6),(x+i*6,v),(x+i*5+3,v+6)],
                      '#f97d96' if abs(i)==2 else '#ffb3ba')
            d.line((x+i*6,v, x+i*4+1,y-4),'#ffe5be')
        d.rectangle((x-3,y-4,x+3,y-1),'#ffcb54')

    def details(self):
        w, h, d, r = self.w, self.h, self.d, self.rng
        if self.theme == 'ruins':
            # Sunken gate and stone lanterns.
            u, v = int(w*.24), int(h*.77)
            a,b,c = '#342061','#843d89','#ff92ab'
            for x in [u-25,u+25]:
                d.rectangle((x-4,v-77,x+4,v+10),a)
                d.rectangle((x-3,v-75,x,v+9),b)
                d.rectangle((x-6,v-11,x+6,v-6),a)
                d.rectangle((x-7,v-55,x+7,v-52),b)
            d.rectangle((u-34,v-58,u+34,v-55),a)
            d.rectangle((u-33,v-60,u+33,v-58),b)
            d.rectangle((u-34,v-67,u+34,v-63),b)
            d.polygon([(u-45,v-78),(u-34,v-76),(u+34,v-76),(u+45,v-78),
                       (u+37,v-69),(u-37,v-69)],a)
            d.line((u-45,v-78,u-26,v-75,u+26,v-75,u+45,v-78),c)
            d.rectangle((u-5,v-68,u+5,v-56),a)
            d.rectangle((u-3,v-66,u+3,v-58),c)
            for x in [u-35,u+35]:
                d.line((x,v-72,x,v-52),a)
                d.ellipse((x-4,v-52,x+4,v-40),c)
                d.rectangle((x-2,v-48,x+2,v-43),'#ffe2a6')
            for _ in range(52):
                x, y = r.randrange(w), r.randrange(h-42)
                d.line((x,y,x+2,y-1),r.choice(['#fc96c8','#ffd2c7','#c66ccd']))
        elif self.theme == 'arctic':
            for x in range(-20,w+5,24):
                k = r.randint(6,25)+int(abs(x/w-.5)*27)
                d.polygon([(x-4,0),(x+34,0),(x+19,k//2),(x+13,k),(x+2,k-8)],'#88dcef')
                d.polygon([(x+3,0),(x+22,0),(x+17,k//2),(x+12,k-1)],'#c7f1ff')
                d.polygon([(x-5,0),(x+34,0),(x+21,4),(x+5,7)],'#f8ffff')
            for _ in range(80):
                x, y = r.randrange(w), r.randrange(h-19)
                d.point((x,y),'#ebffff')
        elif self.theme == 'lotus':
            for u in [15,round(.21*w),round(.83*w),w-10]:
                v = r.randint(6,29)
                d.line([(u,v),(u+4,v+45),(u-6,h-70),(u+2,h-20)],'#24594b',2)
                d.arc((u-48,v-11,u+48,v+10),0,180,'#266c4b',4)
                d.ellipse((u-46,v-9,u+46,v+3),'#8cae4b')
                self.lily(u,v)
            self.lily(int(w*.73),h-37)
        elif self.theme == 'twilight':
            x, y = int(w*.71), int(h*.70)
            d.polygon([(x-43,y-5),(x+34,y+4),(x+53,y-3),(x+43,y+19),(x-35,y+20)],'#472457')
            d.line((x-42,y-6,x+34,y+3,x+53,y-4),'#bb6378',3)
            d.line((x-1,y+3,x+11,y-65),'#45255b',4)
            d.line((x-13,y-50,x+32,y-42),'#663362',3)
            d.polygon([(x+10,y-62),(x+27,y-58),(x+23,y-52),(x+8,y-54)],'#df7180')
            d.line((x-34,y-4,x+12,y-62,x+42,y),'#663866')
            for k in range(6):
                d.rectangle((x-22+10*k,y+4+k,x-19+10*k,y+7+k),'#df8974')
        elif self.theme == 'abyss':
            for u in [25,55,w-65,w-22]:
                self.crystals(u,h-40,r.randint(38,65))
            for _ in range(20):
                u,v = r.randint(2,w-10),r.randint(14,h-58)
                d.line((u-1,v,u+1,v),'#8edffc')
                d.line((u,v-2,u,v+2),'#aaeaff')
        else:
            # A natural arch under the tropical lagoon.
            x,y = round(w*.75),round(h*.72)
            d.arc((x-31,y-44,x+31,y+36),175,360,'#113f72',13)
            d.arc((x-37,y-51,x+37,y+37),183,359,'#236591',3)
            for dx in [-27,-14,-3,8,17,31]:
                self.rocks(x+dx,y-28+abs(dx)//3,18,22-abs(dx)//3,
                           ['#103b6d','#16497b','#18517c','#1e6289','#217798','#3693ae'])

    def border(self):
        """Nearest blades mask actors passing behind them."""
        w, h, d = self.w, self.h, self.d
        dark = depths.shadow(self.theme)
        for s in [1,-1]:
            edge = 0 if s==1 else w
            if self.theme in ['lagoon','twilight','lotus','ruins']:
                self.kelp(edge+3*s,h+3,int(h*.61),dark,s)
                self.kelp(edge+11*s,h+12,int(h*.39),dark,s)
            self.grass(edge+30*s,h+3,36,dark)
            self.grass(edge+int(.27*w)*s,h+11,26,dark)
            for x in range(6):
                self.rocks(edge+s*x*8,h+11,23,28-x*3,(*dark,'#20988f'))
            self.grass(edge+7*s,h+2,65,dark,6)
        for i in range(6):
            x = self.rng.randint(17,w-19)
            self.grass(x,h+9,14,dark,4)

    def save(self):
        self.water()
        name = self.theme + ('-small' if self.narrow else '')
        depths.horizon(self)
        self.distance()
        self.img.save(HERE / (name+'.png'), optimize=True)
        self.img = Image.new('RGBA',(self.w,self.h))
        self.d = ImageDraw.Draw(self.img)
        self.details()
        depths.landmark(self)
        self.floor()
        depths.sand(self)
        save_layer(self.img, HERE / (name+'-middle.png'))
        self.img = Image.new('RGBA',(self.w,self.h))
        self.d = ImageDraw.Draw(self.img)
        self.foreground()
        depths.reef(self)
        save_layer(self.img, HERE / (name+'-near.png'))
        self.img = Image.new('RGBA',(self.w,self.h))
        self.d = ImageDraw.Draw(self.img)
        self.border()
        depths.frame(self)
        save_layer(self.img, HERE / (name+'-edge.png'))


if __name__ == '__main__':
    import sys
    for theme in sys.argv[1:] or WATER:
        for narrow in [False, True]:
            Reef(theme, narrow).save()
