"""Paint the four terrestrial biomes, including separate portrait compositions.

Run with Python 3.10+ and Pillow. Coordinates are in native artwork pixels.
The lower third of each scene is deliberately reserved for moving actors.
"""
from math import sin, cos, sqrt, pi, exp
from pathlib import Path
from random import Random
from functools import lru_cache

from PIL import Image, ImageDraw, ImageColor
from layers import save_layer

HERE = Path(__file__).resolve().parent
LAND = ('desert', 'rainforest', 'savanna', 'wetland')


@lru_cache(None)
def rgb(value):
    return ImageColor.getrgb('#' + value) if isinstance(value, str) else value


def blend(a, b, t):
    t = min(1, max(0, t))
    return tuple(round(x + (y-x)*t) for x, y in zip(rgb(a), rgb(b)))


def ramp(stops, amount):
    for i in range(len(stops)-1):
        t, a = stops[i]
        u, b = stops[i+1]
        if amount <= u:
            return blend(a, b, (amount-t)/(u-t))
    return rgb(stops[-1][1])


def palette(line):
    return tuple(rgb(s) for s in line.split())


class Landscape:
    def __init__(self, name, small):
        self.name, self.small = name, small
        self.w, self.h = (240, 228) if small else (480, 204)
        self.r = Random(613 + LAND.index(name)*13)
        self.base = name + ('-small' if small else '')
        self.layers = {}
        self.layer('water')

    def layer(self, key):
        self.im = Image.new('RGB' if key == 'water' else 'RGBA', (self.w, self.h))
        self.layers[key] = self.im
        self.d = ImageDraw.Draw(self.im)

    def line(self, points, fill, width=1):
        self.d.line([(round(x), round(y)) for x,y in points],rgb(fill),max(1,round(width)),joint='curve')

    def poly(self, points, fill):
        self.d.polygon([(round(x),round(y)) for x,y in points],rgb(fill))

    def rect(self,x,y,u,v,c):
        self.d.rectangle((round(min(x,u)),round(min(y,v)),round(max(x,u)),round(max(y,v))),rgb(c))

    def dot(self,x,y,c):
        self.d.point((round(x),round(y)),rgb(c))

    def oval(self,x,y,a,b,c):
        self.d.ellipse((round(x-a),round(y-b),round(x+a),round(y+b)),rgb(c))

    def sky(self, stops, x, y, radius, light, disc):
        self.sun = (x,y)
        # Sixteen-band glow with sparse interleaved pixels at the band boundaries.
        for v in range(self.h):
            base = ramp(stops, int(v/2)*2/self.h)
            self.line([(0,v),(self.w,v)],base)
            for u in range(max(0,x-radius*5),min(self.w,x+radius*5)):
                d = ((u-x)**2+(v-y)**2)**.5
                f = .83*exp(-(d/(radius*2.13))**2)
                if f<.02:
                    continue
                f = int(f*30+(u%2)*.32+(v%2)*.18)/30
                self.dot(u,v,blend(base,light,f))
        if not disc:
            return
        self.oval(x,y,radius+2,radius+2,blend(light,disc,.28))
        self.oval(x,y,radius,radius,disc)
        for k in range(5):
            v = y + int(radius*(.5+k*.12))
            if k%2:
                self.line([(x-radius+4,v),(x+radius+7,v)],light)
            else:
                self.line([(x-radius-8,v),(x-3,v)],light)

    def cloud(self,x,y,width,colors,scale=1):
        a,b,c=colors
        r=self.r
        self.line([(x-width*.78,y+2),(x+width*.67,y+2)],c)
        for i in range(15):
            u=x+width*r.uniform(-.42,.42)
            q=r.uniform(.05,.18)*width
            v=y-int(q*r.uniform(.18,.57)*scale)
            self.oval(u,v,q,max(1,(y-v)*.91),c)
            self.oval(u-1,v+1,q-1,max(1,(y-v)*.84),b)
        self.rect(x-width/2,y-1,x+width/2,y,a)
        for _ in range(8):
            u=x+r.uniform(-.68,.68)*width
            v=y+r.randint(-5,5)
            self.line([(u,v),(u+r.randint(3,17),v)],r.choice([a,b,c]))

    def birds(self,x,y,count,ink):
        for _ in range(count):
            u=x+self.r.randint(-24,24)
            v=y+self.r.randint(-7,7)
            k=self.r.randint(1,3)
            self.line([(u-k-1,v-1),(u-1,v),(u,v+1),(u+1,v),(u+k,v-1)],ink)

    def ridge(self, level, a, c, scale=55, texture=1, offset=0):
        """A stratified skyline with coherent noise at three scales."""
        r=self.r
        phase = r.random()*6
        n=0
        for x in range(self.w):
            n = n*.8 + r.uniform(-texture,texture)
            v = (level + offset + a*(.65*sin(x/scale+phase)+.3*sin(x/scale*2.2+phase)
                 + .1*cos(x/scale*4.7)) + n)
            self.line([(x,v),(x,self.h)],c)

    def ground(self, at, levels, inks, density=2):
        w,h,r=self.w,self.h,self.r
        for y in range(at,h):
            self.line([(0,y),(w,y)],ramp(levels,(y-at)/(h-at)))
        for _ in range(int(w*density)):
            x = r.randint(0,w)
            y = r.randint(at,h-1)
            length = r.randint(1,8)
            self.line([(x,y),(x+length,y)],r.choice(inks))

    def water(self,at,colors,reflection):
        w,h,r=self.w,self.h,self.r
        a,b,c,d,e = colors
        self.ground(at,[(0,a),(.22,b),(.60,c),(1,d)],[a,b,c,d],1.3)
        for y in range(at,h):
            v=(y-at)/(h-at)
            for _ in range(r.randint(3,8)):
                x = self.sun[0]+r.gauss(0,11+v*27)
                self.line([(x,y),(x+r.randint(2,14),y)],blend(e,reflection,r.random()))
            if r.random()<.22:
                u=r.randint(0,w)
                self.line([(u,y),(u+17,y)],e)

    def tuft(self,x,y,k,colors,blades=7,wind=0):
        r = self.r
        for _ in range(blades):
            length = r.uniform(.45,1)*k
            dx = length*(r.uniform(-.94,.94)+wind)
            h = length*r.uniform(.69,1)
            width = max(1,int(k*r.uniform(.07,.16)))
            u=x+r.randint(-2,2)
            ink=r.choice(colors)
            self.poly([(u-width,y),(u+dx*.4-width,y-h*.57),(u+dx,y-h),
                       (u+dx*.44+width,y-h*.57),(u+width,y)],ink)
            if k>8:
                self.line([(u+dx*.34,y-h*.5),(u+dx,y-h)],colors[-1])

    def pebbles(self,x,y,size,pal):
        a,b,c,d=pal
        self.oval(x,y,size*1.35,size*.31,a)
        self.poly([(x-size,y),(x-size*.5,y-size*.68),(x+size*.3,y-size*.81),
                   (x+size,y-size*.16),(x+size*.6,y+1)],b)
        self.poly([(x-size,y-1),(x-size*.5,y-size*.68),(x+size*.3,y-size*.81),
                   (x,y-size*.31)],c)
        self.line([(x-size*.5,y-size*.68),(x+size*.3,y-size*.81)],d)

    def blossom(self,x,y,k,colors):
        for i in range(5):
            a=i*pi*.4+.3
            self.oval(x+cos(a)*k,y+sin(a)*k,k*.68,k*.8,colors[i%2])
        self.oval(x,y,k*.61,k*.61,colors[-1])

    def mass(self,x,y,rx,ry,colors,detail=2):
        """A ragged cluster of foliage with a highlighted canopy."""
        r=self.r
        self.oval(x,y,rx,ry,colors[0])
        for i in range(max(9,round(rx*detail))):
            a=r.uniform(0,pi*2)
            l=r.uniform(.24,1)
            xx,yy=x+cos(a)*rx*l,y+sin(a)*ry*l
            k=r.uniform(.13,.41)*ry
            idx=min(len(colors)-1,max(0,round((y-yy)/max(1,ry)*1.8+r.random()*.96)))
            self.oval(xx,yy,k*1.33,k,colors[idx])
            self.line([(xx-k*.5,yy-k),(xx+k*.55,yy-k)],colors[min(idx+1,len(colors)-1)])
        for _ in range(int(rx*1.8)):
            u=r.uniform(-.96,.96)
            v=y-ry*sqrt(1-u*u)+r.uniform(-2,ry*.6)
            xx=x+u*rx
            self.line([(xx,v),(xx+r.randint(0,2),v)],r.choice(colors[1:] or colors))

    def acacia(self,x,y,h,trunk,leaf,rim=0):
        r=self.r
        w=max(h*.078,1)
        side=1 if x<self.w/2 else -1
        self.poly([(x-w,y),(x+w,y),(x+w*.25+side*h*.025,y-h*.35),
                   (x+side*h*.18+w*.52,y-h*.64),(x+side*h*.13,y-h*.73),
                   (x-w*.23,y-h*.41)],trunk)
        self.line([(x-w*2,y),(x,y-4),(x+w*1.7,y)],trunk,2)
        for i,t in enumerate([-.51,.12,.55,-.25,.32,.7,-.64]):
            xx=x+side*t*h
            yy=y-h*(1.0-abs(t)*.32)+r.randint(-2,2)
            fork = (x+side*t*h*.39,y-h*(.57+abs(t)*.22))
            self.line([(x+side*h*.06,y-h*.48),fork,(xx,yy)],trunk,max(1,w*.49))
            self.line([fork,(xx-h*.16,yy+3)],trunk,max(1,w*.2))
            self.line([(xx*.48+fork[0]*.52,yy*.48+fork[1]*.52),
                       (xx+h*.15,yy-3)],trunk,max(1,w*.2))
            self.mass(xx,yy,max(2,h*r.uniform(.19,.34)),max(1,h*.075),leaf,1)
        if rim:
            self.line([(x+w*side,y-1),(x+w*.45*side,y-h*.35),
                       (x+side*h*.21,y-h*.64)],rim)

    def cliff(self,x,y,width,h,pal):
        """Stepped sandstone buttress, fissures and illuminated bedding planes."""
        r=self.r
        a,b,c,d,e=pal
        for i in [0,1,2]:
            u=x+(i-1)*width*.55
            v=y-h*r.uniform(.62,1.0)
            k=width*r.uniform(.31,.8)
            self.poly([(u-1.35*k,y),(u-.75*k,v+h*.52),(u-k*.61,v+6),
                       (u-k*.46,v),(u+k*.41,v),(u+k*.57,v+7),(u+k*.6,v+h*.5),(u+k*1.44,y)],a)
            self.poly([(u-k*.5,v),(u+k*.32,v),(u+k*.48,v+7),(u+k*.52,v+h*.45),
                       (u+k*.86,y-1),(u-k*.4,y-4),(u-k*.33,v+h*.39)],b)
            self.poly([(u+k*.23,v),(u+k*.39,v),(u+k*.54,v+10),
                       (u+k*.5,v+h*.4),(u+k*.85,y-9),(u+k*.49,y-h*.21)],c)
            for j in range(12):
                z=r.uniform(-.42,.32)
                v1 = r.randint(2,max(3,int(h*.4)))
                self.line([(u+k*z,v+v1),(u+k*z+1,v+v1+r.randint(2,max(3,int(h*.26))))],r.choice([a,c,b]))
            for f in [.08,.21,.34,.44,.53]:
                self.line([(u-k*.55,v+f*h),(u+k*.54,v+f*h)],r.choice([a,c]))
            self.rect(u-k*.53,v,u+k*.45,v+3,d)
            self.rect(u-k*.56,v-1,u+k*.39,v,e)
            self.line([(u+k*.46,v+1),(u+k*.52,v+7),(u+k*.59,v+h*.32)],d)

    def cactus(self,x,y,h,sign=1):
        a,b,c,e=palette('163441 1f6361 489471 b8bd6e')
        w=max(2,round(h*.062))
        def segment(u,v,end):
            self.oval(u,end,w,w,a)
            self.rect(u-w,end,u+w,v,a)
            self.rect(u-w+1,end,u+w-1,v,b)
            self.rect(u,end-1,u+w-1,v,c)
            self.line([(u+w-1,end),(u+w-1,v)],e)
            self.line([(u-1,end+2),(u-1,v)],a)
            for t in range(round(end+3),round(v),6):
                self.dot(u-w,t,e)
                self.dot(u+2,t+2,e)
        segment(x,y,y-h)
        for s,t in [(-1,.46),(1,.31)]:
            u=x+h*.24*s*sign
            v=y-t*h
            self.line([(x,v),(u-s*2,v),(u,v-3)],a,w*2+1)
            self.line([(x,v-1),(u,v-1)],c,w)
            segment(u,v-2,v-h*(.33 if s<0 else .24))
        self.blossom(x-1,y-h-w,2,palette('b72866 fa6560 ffd37b'))

    def desert(self):
        w,h,r=self.w,self.h,self.r
        self.sky([(0,'714481'),(.17,'da6774'),(.38,'ff9a58'),(.58,'ffda7f'),(1,'f99853')],
                 round(w*.63),int(h*.33),28,'ffcb70','fff5ae')
        for i in range(8):
            self.cloud(r.randrange(w),r.randint(12,65),r.randint(30,92),palette('f39172 fda472 ffc78b'),.46)
        self.birds(w*.52,h*.24,7,'994563')
        self.ridge(h*.52,10,'d77163',41,.55)
        for u in [0,.14,.28,.88,1]:
            self.cliff(w*u,h*.62,23,r.randint(32,64),palette('ad5165 b95c65 cf6461 e9765a f88e63'))
        self.ridge(h*.59,9,'bd5359',31,.4)
        self.layer('middle')
        self.cliff(w*.124,h*.73,32,84,palette('733153 9c3f54 c75545 e47549 faac61'))
        self.cliff(w*.95,h*.65,27,50,palette('873959 a84055 cd574d ef794e fbb365'))
        for i,pal in enumerate(['c85846 fa9050 ffb763 ffd284','ac4549 ed6e3e fd9647 ffc368','d8583d f3813c ffab50 ffc769']):
            a,b,c,d=palette(pal)
            for x in range(w):
                theta=x/(w*.108)+i*2.55-2.35
                f=sin(theta)
                v=round(h*(.625+i*.062)+f*(10+i)-cos(x/93)*4)
                shade=min(1,max(0,(1-cos(theta))*.59))
                tint=blend(a,b,shade)
                self.line([(x,v),(x,h)],tint)
                # A curling slip face, narrower near the dune's crest.
                cap=round((1+sin(theta+.48))**1.5*12)
                for j in range(cap):
                    self.dot(x,v+j,blend(c,b,j/(cap+1)*.42))
                self.dot(x,v,d)
                if x%4==0 and cap>8:
                    self.dot(x,v+cap-2,d)
        self.ground(round(h*.743),[(0,'ffa74c'),(.2,'ffbd63'),(.54,'fba34e'),(1,'bc5043')],
                    palette('ffb95b ffd080 f69246 da6840'),3.7)
        for u in range(int(w*.35)):
            x=r.randint(0,w)
            y=r.randint(int(h*.7),h-1)
            self.dot(x,y,r.choice(palette('8e4242 fff188 f8783e')))
        for x in [w*.23,w*.30,w*.84]:
            self.cactus(x,h*.73,r.randint(14,29))
        self.layer('near')
        for sign in [1,-1]:
            x=10 if sign==1 else w-11
            self.cactus(x+sign*16,h-19,69 if sign==1 else 52,sign)
            self.cactus(x+sign*2,h-23,36)
            for i in range(6):
                self.pebbles(x+sign*i*8,h-r.randint(9,21),r.randint(5,13),palette('742e49 9e4144 ca613d fd9850'))
                self.tuft(x+sign*i*5,h-r.randint(6,26),r.randint(5,16),palette('4c5356 547659 9c9c48 fbd669'))
        self.layer('edge')
        for i in range(24):
            x=r.randrange(w)
            self.pebbles(x,h+r.randint(0,4),r.randint(4,14),palette('401e3a 612540 873540 c45042'))
        for u in [0,.06,.145,.33,.68,.82,.89,.99]:
            x=u*w
            outer=u<.16 or u>.82
            self.tuft(x,h+1,r.randint(20,37) if outer else 12,palette('172b39 203e43 2b5652 55856a'),14)
            if outer:
                self.blossom(x+3,h-r.randint(7,14),2,palette('be2264 ff4b55 ffdd71'))

    def savanna(self):
        w,h,r=self.w,self.h,self.r
        self.sky([(0,'934f85'),(.16,'ec6d56'),(.3,'ff9851'),(.54,'ffda73'),(1,'f59852')],
                 int(.38*w),int(h*.36),32,'ffcc57','fff7a8')
        for i in range(12):
            self.cloud(r.randrange(w),r.randint(4,72),r.randint(32,94),palette('d56a66 eb7962 ffb459'),.55)
        self.birds(w*.54,h*.28,9,'953e51')
        self.ridge(h*.53,10,'de7b4a',49,.41)
        x,y=int(.64*w),int(h*.45)
        self.poly([(x-112,y+19),(x-65,y),(x-28,y-23),(x-6,y-27),(x+16,y-24),
                   (x+39,y-9),(x+85,y+13),(x+96,y+23)],'bf6159')
        self.poly([(x-44,y-13),(x-25,y-24),(x-6,y-27),(x+16,y-24),(x+33,y-13),
                   (x+12,y-19),(x+15,y-14),(x-10,y-20),(x-20,y-13),(x-22,y-17)],'fbac68')
        self.rect(x-112,y+20,x+96,h,'bf6159')
        for i in range(8):
            u=x-19+i*6
            self.poly([(u,y-16+abs(i-3)),(u+5,y-12+abs(i-3)),
                       (u+(i-3)*13,y+20)],'b55654')
        self.ridge(h*.537,9,'b84c43',38,.55)
        self.ridge(h*.63,7,'863a43',32,.72)
        for i in range(12):
            self.acacia(r.randrange(w),h*.66,r.randint(8,26),'783942',palette('864040 9a4643 b55940'))
        self.layer('middle')
        self.ground(int(h*.65),[(0,'ec7d25'),(.13,'fdad29'),(.39,'ffcb53'),(.62,'fbb541'),(1,'cb5124')],
                    palette('fc9032 ffca50 ffdf75 d96a24'),3.8)
        for _ in range(int(w*.8)):
            x,y=r.randrange(w),r.randint(int(h*.668),int(h*.775))
            self.tuft(x,y,r.randint(3,10),palette('bf5a25 dc7a21 f7a72d ffd260'),4,.3)
        for x,k in [(w*.095 if self.small else w*.14,68 if self.small else 91),(w*.91,51)]:
            self.acacia(x,h*.726,k,'4b253b',palette('542837 703130 92442e c46732'),'ee8342')
            self.oval(x,h*.728,k*.45,2,'be5328')
        self.layer('near')
        self.acacia(w*.958,h*.88,int(h*(.54 if self.small else .64)),'331e33',palette('26192c 39202a 582724 8e422c'),'ff9a3f')
        for side in [0,1]:
            sign=1 if side==0 else -1
            for i in range(18):
                x=w*side+sign*r.randint(0,round(w*.16))
                self.tuft(x,h-r.randint(8,26),r.randint(9,26),palette('943e23 ac5120 e27a26 ffb635'),7,.48)
        self.layer('edge')
        for x in range(0,w+6,4):
            k= r.randint(3,14)+round((abs(x/w-.5)*2)**5*31)
            self.tuft(x,h+2,k,palette('361f30 452128 64282a 9c4325'),7,.47)
            if r.random()<.21:
                self.line([(x,h),(x+7,h-k-6)],'542327')
                self.line([(x+6,h-k-3),(x+8,h-k-9)],'a24523',3)
                self.dot(x+7,h-k-9,'ec922f')
        for x in [2,w-17]:
            self.pebbles(x,h-3,20,palette('281527 392032 4b2432 8e412d'))

    def palm_leaf(self,x,y,dx,dy,k,colors):
        r=self.r
        a,b,c=colors
        def at(t):
            return x+dx*t,y+dy*t-abs(dx)*.32*sin(t*pi)
        for j in range(1,16):
            u,v=at(j/16)
            u0,v0=at((j-1)/16)
            spread=sin(j/16*pi)**.55*k*r.uniform(.68,1.08)
            for side in [-1,1]:
                end=(u+dx*.15+side*dy*.16,v+side*spread+dy*.12+3)
                self.poly([(u0,v0),(u,v),end],a if side>0 else b)
                self.line([(u,v),end],c if j%3==0 else b)
        self.line([at(q/18) for q in range(19)],a,2)
        self.line([at(q/18) for q in range(19)],c)

    def banana_leaf(self,x,y,dx,dy,w,colors):
        a,b,c,d=colors
        mag=max(1,(dx*dx+dy*dy)**.5)
        nx,ny=-dy/mag,dx/mag
        def at(t,f=0):
            k=w*abs(sin(pi*t))**.62
            return x+t*dx+nx*k*f,y+t*dy-abs(dx)*.24*sin(pi*t)+ny*k*f
        for s in [-1,1]:
            for i in range(13):
                start=i/13
                end=(i+1)/13
                f=self.r.uniform(.84,1.04)
                offset=.06 if i<11 else 0
                self.poly([at(start),at(end),at(end+offset,s*f),at(start+offset,s)],
                          (b if i%3 else a) if s>0 else (b if i%4 else c))
                self.line([at(start),at(start+offset,s)],c if s<0 else a)
                if i%4!=1:
                    self.line([at(start+offset,s),at(end+offset,s*f)],d if s<0 else c)
        self.line([at(j/18) for j in range(19)],d)

    def jungle(self,x,y,h,pal):
        a,b,c,d=pal
        r=self.r
        for i in range(5):
            u=x+r.randint(-13,13)
            self.line([(u-8,y),(u,y-h*.47),(u+4,y-h)],a,r.randint(2,6))
            self.mass(u+4,y-h,r.randint(10,25),r.randint(7,16),pal)
            for _ in range(3):
                dx=r.randint(-15,15)
                self.line([(u,y-h*.68),(u+dx,y-h*.82)],b,2)
                self.mass(u+dx,y-h*.82,10,6,pal)

    def waterfall(self,x,y,k,width):
        r=self.r
        self.poly([(x-width,y-2),(x+width,y-1),(x+width+7,y+k),(x-width-6,y+k)],'6abeac')
        for u in range(-width,width+1):
            q=abs(u)/width
            tint=r.choice(palette('abf3da 7cdbca d5f8dc aae8ca'))
            self.line([(x+u,y),(x+u+u*.11,y+k)],blend(tint,'60bea9',q*.5))
            gap=r.randrange(0,int(k*.95))
            self.line([(x+u,y+gap),(x+u,y+gap+r.randint(2,13))],'ecffe0')
        for j in range(75):
            u=x+r.randint(-width-12,width+12)
            v=y+k+r.randint(-6,3)
            self.oval(u,v,r.randint(2,6),r.randint(1,3),r.choice(palette('aff3ce ccffde f1ffe3')))

    def rainforest(self):
        w,h,r=self.w,self.h,self.r
        self.sky([(0,'5abcb2'),(.18,'acf2cd'),(.36,'fbf6ae'),(.60,'78c397'),(1,'0a626a')],
                 round(w*.54),39,23,'fff9c8',None)
        for i in range(8):
            self.cloud(r.randrange(w),r.randint(11,59),r.randint(45,80),palette('bdeec4 dcffcf fbfbd7'))
        for i,(color,fog) in enumerate([('96d4ad','abe4b9'),('66b8a1','7bc4a1'),('368b83','429d8a')]):
            for u in range(-9,w+16,10):
                k=abs(u/w-.49)*2
                v=h*(.48+.072*i)-k*h*.46+sin(u/18+i)*11+r.randint(-10,5)
                self.line([(u,v),(u-1,h*.7)],color,19)
                self.mass(u,v,16,9,palette(color+' '+fog))
                for _ in range(4):
                    z=u+r.randint(-11,10)
                    self.line([(z,v+5),(z,v+r.randint(9,52))],fog)
        self.birds(w*.51,44,8,'469b8b')
        for x in [w*.13,w*.33,w*.68,w*.84]:
            self.jungle(x,h*.7,r.randrange(60,93),palette('1a696c 237b6e 2c8d72 4fa677'))
        u=round(w*.57)
        v=round(h*.38)
        for x in range(-6,w+6,8):
            y=v+round(sin(x/27)*9)
            self.line([(x,y+16),(x,h*.73)],'20696a',18)
            for j in range(6):
                xx=x+r.randint(-6,6)
                self.line([(xx,y+13),(xx,y+13+r.randint(4,44))],r.choice(palette('227276 25756e 328870')))
            self.mass(x,y+10,12,8,palette('195d55 1b7356 45925c 62ac65'))
        self.waterfall(u,v+6,round(h*.32),round(w*.033))
        self.waterfall(u-round(w*.076),v+12,round(h*.29),round(w*.012))
        for side in [0,1]:
            for _ in range(6):
                x=w*side+(1-2*side)*r.randint(4,int(.31*w))
                self.jungle(x,h*.78,r.randint(57,131),palette('0f5255 146355 217a59 398b5c'))
        # Misty shafts of light cross the far canopy and stop at the river.
        for x,width,level in [(w*.52,29,.085),(w*.63,15,.15),(w*.44,9,.16),(w*.5,5,.11)]:
            for y in range(int(h*.68)):
                u=round(x-y*.51)
                for j in range(width+int(y*.1)):
                    if 0<=u+j<w:
                        self.dot(u+j,y,blend(self.im.getpixel((u+j,y)),'fffedc',level))
        self.layer('middle')
        self.ground(int(h*.712),[(0,'72d6a0'),(.15,'26ad8a'),(.3,'238671'),(.39,'62a354'),
                                 (.63,'b1be5b'),(.88,'769141'),(1,'275e46')],palette('48a774 a6e6a9 d3e98c 409665'),1.55)
        self.oval(w*.536,h*.716,37,4,'9aefc1')
        self.oval(w*.536,h*.714,30,2,'d4ffe3')
        for side in [0,1]:
            sign=1-2*side
            x=w*side
            for i in range(int(w*.36)):
                u=x+sign*r.randrange(int(w*.38))
                self.tuft(u,h*.795-r.randint(0,13),r.randint(4,16),palette('187147 42903f 8abc46 b3ce62'),6)
            for z in [23,55,82]:
                xx=x+sign*z
                self.pebbles(xx,h*.77,r.randint(9,21),palette('09464a 1a624b 27845e 85ba5d'))
                self.tuft(xx,h*.73,17,palette('124633 1a7050 298143 99cc69'))
            xx=x+sign*(38 if not self.small else 22)
            self.poly([(x,h*.85),(xx,h*.68),(xx+sign*9,h*.14),(xx+sign*35,0),
                       (xx-15*sign,0),(xx-20*sign,h*.65)],'133f4b')
            for i in range(8):
                z=xx+sign*r.randint(-21,10)
                self.line([(z+10*sign,0),(z,h*.36),(z-4*sign,h*.62),(z+sign*r.randint(6,24),h*.82)],
                          r.choice(palette('164e4b 1c6253 195651 23684d')),r.randint(2,7))
            for z in [0,14,44,65,91]:
                self.mass(x+sign*z,7,32,22,palette('0a4050 14514f 2e7453 4f9857'))
        self.layer('near')
        for side in [0,1]:
            x,sign=w*side,1-2*side
            span=int(w*(.32 if side else .27))
            for i in range(span//7):
                u=x+sign*i*7
                v=round(31*(1-i*7/span))+r.randint(-5,8)
                self.mass(u,v-5,14,11,palette('0c3747 0d4c48 12604d 238256'))
                if r.random()<.5:
                    length=r.randint(21,57)
                    for j in range(length):
                        xx=u+round(2*sin(j/7))
                        self.dot(xx,v+j,'153f3d')
                        if j%6==2:
                            self.oval(xx+(2 if j%4 else -2),v+j,2,3,'268347')
                            self.dot(xx,v+j,'8cc957')
            for z in [10,26,37,51]:
                self.banana_leaf(x+sign*16,h-18,sign*z,-r.randint(31,68),9,
                                 palette('0f4551 105845 178250 62b14d'))
            for _ in range(12):
                self.tuft(x+sign*r.randint(0,43),h-r.randint(3,16),r.randint(11,35),palette('0c4039 186442 329449 72ba48'))
            for k in range(4):
                self.blossom(x+sign*(11+k*9),h-r.randint(22,38),3,palette('ee484a f88844 ffff89'))
        self.layer('edge')
        for s in [1,-1]:
            x=0 if s>0 else w-1
            self.palm_leaf(x,0,73*s,32,15,palette('08293e 0d3b44 196351'))
            self.palm_leaf(x,h,s*76,-21,9,palette('06263b 0c423e 0b6452'))
            for z in range(0,55,13):
                self.banana_leaf(x+s*z,h+4,s*r.randint(-25,29),-r.randint(18,55),9,
                                 palette('08233a 0b3940 11524b 24744b'))
        for x in range(0,w,9):
            self.tuft(x,h+2,r.randint(5,14),palette('08293b 0b3543 104340 11604d'),9)

    def willow(self,x,y,k):
        r=self.r
        self.poly([(x+dx*k,y+dy*k) for dx,dy in [(-12,0),(15,0),(4,-12),(-4,-32),
                   (-5,-58),(6,-92),(-5,-88),(-14,-38),(-7,-16)]],'303959')
        self.line([(x+9*k,y-2),(x-8*k,y-41*k),(x-3*k,y-70*k)],'386070',2*k)
        for dx in [-45,-30,9,30,52]:
            u=x+dx*k
            v=y-(97-abs(dx)*.26)*k
            self.line([(x-8*k,y-25*k),(x+dx*.46*k,y-68*k),(u,v)],'303959',4*k)
            self.line([(x-6*k,y-25*k),(x+dx*.46*k+2,y-68*k),(u+1,v)],'396471')
            self.mass(u,v,25*k,14*k,palette('205363 2b746b 509573 92b875'))
            for j in range(-12,16,3):
                length=round(r.randrange(13,58)*k)
                for i in range(length):
                    xx=u+j+round(1.6*sin(i/7+j))
                    self.dot(xx,v+i,'326c65')
                    if i%2:
                        self.line([(xx,v+i),(xx+1,v+i+3)],r.choice(palette('457d66 6b9c62 abbe76')))

    def wetland(self):
        w,h,r=self.w,self.h,self.r
        self.sky([(0,'657bbd'),(.22,'ca9ecc'),(.42,'ffbcaa'),(.61,'fff5d3'),(1,'47779c')],
                 int(w*.65),int(h*.375),21,'ffdbab','fffad6')
        for i in range(11):
            self.cloud(r.randrange(w),r.randint(7,71),r.randint(24,81),palette('d19bbd f4b0ba ffe0c2'))
        self.birds(w*.48,h*.29,6,'7c5781')
        self.ridge(h*.496,10,'a68aa3',43,.75)
        self.ridge(h*.535,8,'797b9c',23,.89)
        for i in range(47):
            x=r.randint(-6,w+6)
            k=abs(x/w-.58)*2
            y=h*.58-r.randint(8,24)*k
            self.line([(x,y),(x,h*.59)],'567386',2)
            self.mass(x,y,9,6,palette('547286 657e92 809295'))
        # Timber footbridge and its reflection.
        u,v=int(w*.515),round(h*.589)
        self.d.arc((u-62,v-22,u+62,v+20),180,359,'#513f63',4)
        self.d.arc((u-62,v-33,u+62,v+11),180,359,'#aa4e57',2)
        self.d.arc((u-62,v-29,u+62,v+15),180,359,'#bd6763',1)
        for j in range(-60,61,10):
            z=round(v-21*sqrt(1-(j/62)**2))
            self.line([(u+j,z-14),(u+j,z)],'833c50',2)
            self.dot(u+j,z-14,'ffde97')
            if abs(j)>=38:self.line([(u+j,z+1),(u+j,v+1)],'543d63',3)
        self.layer('middle')
        self.water(v,palette('ffcfad eb9ca8 887faa 337c97 56b7ba'),'fff2bc')
        for j in range(190):
            x=r.randint(-65,65)
            y=v+abs(round(cos(x/41)*14))+r.randint(1,4)
            self.line([(u+x,y),(u+x+r.randint(2,6),y)],r.choice(palette('da8c91 99728d')))
        for sign in [1,-1]:
            x=0 if sign>0 else w
            for _ in range(30):
                xx=x+sign*r.randint(0,round(w*.25))
                self.mass(xx,v+1,r.randint(5,19),r.randint(3,10),palette('295769 376766 549272 88a971'))
                self.line([(xx,v+5),(xx+sign*12,v+5)],'dcb89d')
        self.willow(w*.11 if self.small else w*.15,h*.64,.92 if self.small else 1.08)
        for x in ([int(w*.96)] if self.small else [int(w*.84),int(w*.91)]):
            self.willow(x,h*.61,.65)
        for _ in range(75):
            x=r.randrange(w);y=r.randint(v+8,h)
            if abs(x-w*.5)<w*.24 and y<h*.85:continue
            q=r.randint(3,11)
            self.oval(x,y,q,2,'2d6272')
            self.oval(x,y-1,q-1,1,r.choice(palette('5c9a77 69a879 8abb70')))
            self.dot(x+q*.62,y-2,'fee1a5')
        self.layer('near')
        for sign in [1,-1]:
            x=0 if sign>0 else w
            for i in range(27):
                xx=x+sign*r.randint(0,round(w*.18))
                y=h-r.randint(14,48)
                self.tuft(xx,y,r.randint(12,22),palette('22575a 2c7860 73a65b bacc6f'),7,.18)
                if i%3==0:
                    self.line([(xx,y),(xx+2,y-32)],'396b46')
                    self.line([(xx+2,y-33),(xx+2,y-26)],'8d4550',3)
                    self.dot(xx+1,y-32,'ffd072')
            for z in range(11):
                xx=x+sign*r.randint(0,round(w*.35));y=h-r.randint(7,21)
                self.oval(xx,y,19,4,'193a53')
                self.oval(xx,y-1,18,3,'278076')
                self.line([(xx-11,y-4),(xx+8,y-4)],'72be88')
                if z%3==1:
                    for j in [-2,2,-1,1,0]:
                        self.poly([(xx,y),(xx+j*4-3,y-5),(xx+j*5,y-13+abs(j)*2),(xx+j*3+2,y-5)],
                                  'ef6393' if abs(j)==2 else 'ff99ae' if j else 'ffe0cc')
                    self.line([(xx-2,y-2),(xx+2,y-2)],'ffe083',2)
        self.layer('edge')
        for x in range(0,w,6):
            k=r.randint(4,10)+round((abs(x/w-.5)*2)**5*47)
            self.tuft(x,h+3,k,palette('182843 1e4154 1c5358 286261'),7)
            if k>20 and x%4:
                self.blossom(x+4,h-r.randint(5,24),2,palette('856ce1 c695f4 ffd090'))

    def render(self):
        getattr(self,self.name)()
        for key,im in self.layers.items():
            suffix='' if key=='water' else '-'+key
            save_layer(im,HERE/(self.base+suffix+'.png'))


if __name__=='__main__':
    import sys
    for biome in sys.argv[1:] or LAND:
        for small in [False,True]:
            Landscape(biome,small).render()
