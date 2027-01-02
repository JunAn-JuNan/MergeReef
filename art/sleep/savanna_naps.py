"""Run with Pillow to rebuild the savanna's sleeping animals."""
from math import cos, pi, sin

from marsh_helpers import CREAM, INK, sheets


def curl(f, x, y, colors):
    """A folded haunch, with toes turned in at the same height as the belly."""
    a,b,c,d=colors
    f.oval(x+4,42,17,9,a)
    f.oval(x+4,y+6,17,8,b)
    f.oval(x+4,y+4,16,7,c)
    f.line(d,2,(x-9,y),(x-4,y-3),(x+4,y-4),(x+10,y-3))
    f.oval(x,44,10,7,b)
    f.oval(x,43,9,6,c)
    f.line(d,1,(x-6,39),(x-2,37),(x+2,37))
    f.line(b,2,(x+4,38),(x+8,41),(x+9,46),(x+6,47))
    f.oval(x+9,49,6,2,d)
    f.line(b,1,(x+12,49),(x+12,51))


def lion(f):
    a,b,c,d='ae5225','e48a2f','ffbf48','ffe580'
    curl(f,19,34-f.rise,(a,b,c,d))
    t=39-f.flick
    f.line(a,4,(20,48),(13,49),(7,46),(6,t))
    f.line(c,2,(20,48),(13,48),(8,46),(7,t))
    f.oval(7,t-2,4,5,'853239')
    f.oval(6,t-3,3,3,'de5a26')
    # Flatten the lower locks of the mane against the paws.
    y=36-f.lift
    for j in range(10):
        q=j*pi/5
        x,v=41+cos(q)*11,y+sin(q)*10
        f.oval(x,v,5,5,'893339')
        f.oval(x,v-1,4,4,'b94226' if j<5 else 'de5a26')
    f.oval(41,y,14,13,'bb4422')
    f.line('ff9725',2,(29,y-8),(32,y-12),(37,y-14))
    for v in (0,5):
        f.poly('e56a28',(27,y+v),(35,y-4+v),(32,y+v),(35,y+3+v))
    for x in (54,40):
        f.oval(x,49,7,2,b)
        f.oval(x,48,6,2,d)
        for u in (x+1,x+4):
            f.box(u,49,1,2,b)
    f.oval(36,y-6,4,4,c)
    f.oval(36,y-6,2,2,'d06542')
    f.oval(45,y+1,11,10,c)
    f.poly('ee832f',(37,y-5),(41,y-9),(49,y-9),(45,y-6),(42,y-7),(40,y-4))
    f.oval(51,y+6,8,5,CREAM)
    f.lid(46,y+1)
    f.line('7f3331',1,(43,y-4),(46,y-5),(49,y-4))
    f.poly('4b2231',(51,y+2),(57,y+2),(54,y+5))
    f.line('9d4430',1,(54,y+5),(53,y+7),(50,y+7))
    f.box(40,y+4,4,2,'ff9560')
    f.dot(49,y+5,b)
    f.dot(51,y+6,b)


def hyena(f):
    a,b,c,d='6c3944','a65d3f','dc964e','ffcb76'
    y=34-f.rise
    for j in range(5):
        x=18+j*4
        f.poly('593042',(x-3,y+4),(x-6,y-4-j),(x+1,y-2-j),(x+5,y+2))
    curl(f,20,y,(a,b,c,d))
    f.line(a,5,(12,39),(9,44),(14,49),(26,49))
    f.oval(17,48,6,3,'493042')
    f.line(b,5,(30,42),(35,48),(41,49))
    f.oval(42,49,5,2,'493042')
    f.oval(51,49,5,2,'493042')
    for u,v in [(14,0),(19,-2),(23,2),(27,-2),(32,0),(14,8),(19,6),(23,10),(29,7)]:
        f.oval(u,y+v,2 if u%3==1 else 1,1,'743841')
    h=39-f.lift
    f.oval(50,h-7,5,4,b)
    f.oval(46,h,11,9,c)
    x=37-f.flick
    f.oval(x,h-7,6,4,b)
    f.oval(x,h-7,4,3,'723447')
    f.line(d,1,(x-5,h-9),(x-2,h-11),(x+2,h-11))
    f.oval(52,h+4,8,5,'593144')
    f.oval(54,h+2,6,3,'75404a')
    f.oval(58,h+1,2,2,INK)
    f.line('ff9380',1,(57,h+5),(53,h+6),(49,h+4))
    f.lid(47,h-2,3,d)
    f.box(41,h+2,4,2,'ec7558')


def wilddog(f):
    a,b,c,d='38253b','693f3e','d27738','ffb638'
    y=33-f.rise
    curl(f,22,y,(a,b,c,d))
    f.oval(21,y+4,7,7,d)
    f.poly(a,(12,y+4),(16,y-2),(22,y-1),(21,y+4),(25,y+10),(18,y+8))
    f.poly(CREAM,(23,y-3),(28,y-4),(30,y),(34,y+6),(28,y+9),(26,y+5))
    f.poly(a,(29,y-4),(34,y-4),(42,y+2),(36,y+8),(31,y+4))
    h=35-f.lift
    for j in (1,0):
        u=33+18*j-f.flick*(1-j)
        v=h-7-j*2
        f.oval(u,v,7,6,a)
        f.oval(u,v,5,4,'ad5553')
        f.oval(u-1,v,3,3,'fb9381')
    f.oval(43,h,11,10,c)
    f.poly(a,(35,h-5),(40,h-6),(48,h-2),(56,h+1),(52,h+9),(39,h+6))
    f.line(d,2,(41,h-5),(46,h-3),(48,h-5))
    f.oval(51,h+4,7,5,a)
    f.oval(54,h+2,4,3,INK)
    f.dot(55,h+1,'ab8794')
    f.lid(44,h,3,'f8bd64')
    f.line(CREAM,1,(48,h+5),(51,h+6),(56,h+5))
    # White tail tip turns under the chin.
    f.line(a,8,(13,37),(14,43),(21,47),(39,47),(50,45))
    f.line(b,3,(13,36),(15,41),(20,44),(28,45))
    f.line(c,6,(26,47),(34,47))
    f.line(d,2,(26,45),(33,45))
    f.oval(49,46,8,4,CREAM)
    f.poly(CREAM,(49,42),(58,42),(54,47),(42,49),(39,46),(43,45),(40,43))


def cheetah(f):
    a,b,c,d='9c5538','dd8a34','ffbf46','ffe58e'
    y=37-f.rise
    f.oval(26,43,17,7,b)
    f.oval(26,y+3,17,6,c)
    f.line(d,2,(11,y),(19,y-3),(34,y-3))
    f.oval(16,44,9,6,c)
    f.line(a,2,(19,39),(24,42),(24,47),(21,47))
    f.oval(24,49,7,2,CREAM)
    for i in (0,1):
        u=50+i*6
        f.line(b,5,(31+i*3,43),(32+i*4,49),(u,49))
        f.line(c,3,(33+i*3,43),(34+i*4,48),(u,48))
        f.oval(u,49,5,2,CREAM)
        f.box(u+2,49,1,2,b)
    for x,v in [(12,2),(18,1),(22,4),(26,0),(30,3),(34,0),(15,6),(19,8),(26,7),(34,7)]:
        f.box(x,y+v,2,2,'523043')
    for u in (39,43):
        f.box(u,47,2,2,'523043')
    f.line(b,5,(12,39),(6,42),(6,46),(10,49),(30,49),(36,47))
    f.line(c,2,(12,38),(6,41),(6,45),(11,48),(31,48))
    for u in (12,18,24,30):
        f.box(u,47,3,5,INK)
    f.oval(36,48-f.flick,4,2,CREAM)
    h=38-f.lift
    f.oval(44,h,10,8,c)
    f.oval(38,h-6,4,4,INK)
    f.oval(38,h-6,2,2,'e47758')
    f.oval(49,h+4,7,4,CREAM)
    f.line(INK,2,(45,h),(48,h+4),(51,h+6))
    f.lid(47,h-1,3,d)
    f.box(53,h+1,4,2,INK)
    f.line(a,1,(55,h+4),(53,h+5),(51,h+5))
    for x,v in [(43,-5),(40,1),(43,4),(47,-6),(50,-5)]:
        f.box(x,h+v,2,1,INK)


def aardvark(f):
    a,b,c,d='843b49','bd6254','ed936a','ffc895'
    y=34-f.rise
    curl(f,21,y,(a,b,c,d))
    # The tapered tail curls back over a tucked leg.
    f.poly(b,(13,34),(7,39),(6,46),(12,50),(22,51),(32,47),(18,46))
    f.line(c,3,(12,35),(9,40),(10,45),(15,48),(24,48))
    f.line(d,1,(13,35),(10,40),(11,44),(18,47),(29,47))
    f.oval(39,49,7,2,a)
    for x in (39,42,45):
        f.box(x,50,2,2,'4f3041')
    h=41-f.lift
    for j in (1,0):
        x=17+j*10
        v=h-14-j*4-f.flick*(1-j)
        f.poly(b,(38+j*5,h-1),(x,v+3),(x-1,v),(x+2,v-3),(x+7,v-3),(44+j*5,h-5))
        f.line('ffb2a9',3,(x+3,v),(x+6,v),(38+j*5,h-5))
    f.oval(41,h,10,8,c)
    f.poly(c,(44,h+6),(42,h-7),(59,h+5),(58,h+10),(50,h+8))
    f.line(d,2,(44,h-7),(49,h-4),(58,h+4))
    f.oval(58,h+7,3,3,a)
    f.box(58,h+5,3,2,'f89e8c')
    f.line(a,1,(50,h+6),(54,h+8))
    f.lid(45,h-1)
    f.oval(41,h+3,3,1,'ee7467')


def rhino(f):
    a,b,c,d='504965','787293','a096ad','dec9c4'
    y=36-f.rise
    f.line(a,2,(13,36),(6,41),(6,47))
    f.oval(7,48,2,2,a)
    f.oval(25,41,18,10,b)
    f.oval(23,y+3,15,10,c)
    f.oval(32,y,12,10,b)
    f.oval(32,y-2,11,9,c)
    f.line(d,2,(11,y-3),(16,y-7),(22,y-7),(30,y-11),(36,y-11))
    f.line(b,2,(30,y-7),(26,y-2),(26,42),(30,47))
    f.line(d,1,(31,y-6),(28,y-2),(28,40))
    for x in (17,34):
        f.oval(x,45,8,6,b)
        f.oval(x-1,44,7,5,c)
        f.line(b,2,(x+2,45),(x+5,48),(x+3,49))
        f.oval(x+5,49,5,2,a)
        for u in (x+6,x+9):
            f.box(u,49,2,2,b)
    h=40-f.lift
    f.oval(43,h+2,10,9,b)
    for u in (38-f.flick,43):
        f.oval(u,h-9,3,5,a)
        f.oval(u,h-10,2,3,'cc8b9e')
    f.poly(c,(34,h-5),(42,h-10),(50,h-6),(58,h+4),(58,h+10),(44,h+10),(38,h+5))
    f.oval(52,46,8,5,b)
    f.oval(53,45,7,4,c)
    f.poly(CREAM,(46,h-7),(49,h-11),(51,h-4),(49,h-3))
    f.poly('c48e79',(49,h-2),(54,h-5),(59,h-15),(60,h-9),(58,h+1),(55,h+2))
    f.poly('ffeed0',(49,h-3),(54,h-6),(59,h-15),(58,h-6),(56,h))
    f.lid(44,h)
    f.line(a,2,(40,h-5),(46,h-4))
    f.box(55,43,3,2,a)
    f.line(a,1,(58,47),(55,48),(52,47))
    f.box(40,h+4,4,1,'eda3a5')


def warthog(f):
    a,b,c,d='713549','ab5250','d97b55','ffb270'
    y=36-f.rise
    f.line(b,2,(13,y),(7,y-1),(5,y-6))
    f.oval(5,y-7,2,3,'492537')
    f.oval(23,41,15,9,b)
    f.oval(23,y+3,15,8,c)
    f.line(d,2,(10,y),(15,y-4),(25,y-5))
    for j in range(6):
        u=17+4*j
        v=y-9-round(sin(j*.6)*5)
        f.poly('53293f',(u,y-3),(u-5,v),(u+1,v+2),(u+6,y-4))
        f.line('903343',2,(u-2,v+2),(u+3,y-4))
    for x in (16,32):
        f.oval(x,46,6,5,b)
        f.oval(x+1,45,5,5,c)
        f.box(x-7,48,6,4,a)
    h=40-f.lift
    f.oval(41,h,12,10,a)
    f.poly(c,(30,h-5),(39,h-12),(46,h-10),(57,h),(56,h+9),(43,h+10),(35,h+6))
    f.poly(b,(35,h-5),(25,h-10-f.flick),(32,h-13-f.flick),(40,h-8))
    f.line('ff9992',2,(29,h-10-f.flick),(37,h-7))
    f.oval(51,45,9,6,b)
    f.oval(57,46,4,5,'fa9280')
    f.box(56,44,2,3,a)
    f.box(60,44,1,3,a)
    f.oval(37,h+1,3,2,d)
    f.lid(44,h-4)
    f.line(a,2,(40,h-8),(46,h-7))
    f.poly(a,(49,h+9),(43,h+8),(39,h+3),(40,h-2),(46,h+2),(50,h+3))
    f.poly(CREAM,(48,h+8),(44,h+7),(40,h+3),(40,h-2),(45,h+3),(50,h+4))
    f.poly(CREAM,(50,h+6),(52,h+3),(53,h-5),(55,h+1),(54,h+6))
    f.line(a,1,(50,48),(56,48))


def meerkat(f):
    a,b,c,d='7f393b','b95c32','dd9139','ffce75'
    y=33-f.rise
    f.oval(28,40,16,11,b)
    f.oval(27,y+5,14,11,c)
    f.oval(34,42,10,7,CREAM)
    f.line(d,2,(16,y-2),(21,y-5),(27,y-6))
    for u in (18,23,28):
        f.line(b,2,(u,y-2),(u+1,y+1))
    x,h=40,35-f.lift
    for u in (-9,8):
        f.oval(x+u,h-4,3,4,b)
        f.oval(x+u,h-4,2,3,a)
    f.oval(x,h,11,9,c)
    f.oval(x+1,h-1,10,8,d)
    f.oval(x+2,h+4,8,5,CREAM)
    for u in (37,46):
        f.lid(u,h-1,3,'88474a')
    f.box(x,h+2,5,2,INK)
    f.line(b,1,(x+2,h+4),(x+2,h+5),(x,h+6))
    f.line(b,6,(15,38),(17,44),(24,48),(40,48),(49,45))
    f.line(d,2,(15,38),(18,43),(24,46),(41,46),(48,44))
    f.oval(50,44-f.flick,4,3,'523246')
    f.line(c,4,(24,38),(29,42),(34,43))
    for u in (34,41):
        f.oval(u,45,3,2,a)
        f.box(u,44,1,2,b)


def porcupine(f):
    a,b,c,d='36263d','653649','ad5a49','eb9867'
    y=40-f.rise
    f.oval(31,43,17,8,b)
    for j in range(14):
        t=j/13
        angle=.04+1.22*t
        u,v=29+8*t,y+6-8*t
        w=24-3*(j%2)
        x,tip=u-w*cos(angle),v-w*sin(angle)
        f.line(a,4,(u,v),(x,tip))
        f.line(CREAM,2,(x,tip),(x*.8+u*.2,tip*.8+v*.2))
        f.line('f0c8ad',2,(x*.58+u*.42,tip*.58+v*.42),(x*.4+u*.6,tip*.4+v*.6))
    f.oval(34,42,13,9,b)
    for j in range(6):
        f.line(a,3,(34,y+3-j),(16+3*j,y+7-4*j))
        f.line(d,1,(34,y+3-j),(20+3*j,y+6-4*j))
    h=41-f.lift
    f.oval(44,h,10,9,c)
    f.oval(39,h-6,4,4,b)
    f.oval(39,h-6,2,2,'fa9380')
    f.oval(51,h+4,7,4,d)
    f.oval(56,h+2,2,2,INK)
    f.lid(47,h-2)
    f.box(43,h+3,4,2,'ed756b')
    f.line(a,5,(34,47),(40,49),(49,49),(54,47))
    f.oval(55,47,4,3,b)
    for u in (53,56,59):
        f.line('f0c8ad',1,(u,45),(u-1,47))


def pangolin(f):
    a,b,c,d='542f44','954950','d77846','ffbf68'

    def scale(x,v,k):
        f.poly(a,(x-k,v),(x,v-k),(x+k,v),(x-2,v+k+1))
        f.poly(b,(x-k,v),(x,v-k),(x+k,v),(x-1,v+k-1))
        f.poly(c,(x-k,v),(x,v-k),(x+k,v),(x,v+1))
        f.line(d,1,(x-1,v-k+1),(x+1,v-k+1),(x+k-1,v))

    y=34-f.rise
    f.oval(32,36,18,15,a)
    f.oval(32,37,14,12,b)
    f.oval(35,37,11,10,'f6ac69')
    for j in range(4):
        for i in range(3 if j<2 else 2):
            scale(17+i*6+j%2*2,y-6+j*5,4)
    # The nose and toes peek through the centre of the curl.
    h=37-f.lift
    f.oval(37,h,8,7,c)
    f.poly('ffc374',(31,h+3),(38,h-4),(46,h+4),(45,h+7),(36,h+7))
    f.lid(39,h)
    f.box(44,h+3,3,2,INK)
    f.oval(34,h+3,2,1,'f48a66')
    for j in range(6):
        scale(18+5*j,45-abs(j-3)**2*.52,4)
    for j in range(12):
        angle=pi+j*.33
        r=5 if j<8 else 4-(j-8)//2
        scale(32+16*cos(angle),y+16*sin(angle),r)


def stand(f, hips, y, width, colors, toe=INK, hock=False):
    """Keep three feet planted. Let the near hind leg rest on its toe."""
    a,b,c=colors
    for j,x in enumerate(hips):
        f.line(a,width,(x-2,y),(x-5,42),(x-5,50))
        f.box(x-5-width//2,50,width+1,2,a)
        bent=hock and j==0
        u=x+(3 if bent else 1)
        v=48 if bent else 50
        f.line(b,width,(x,y),(x-1 if not j else x+2,42),(u,v))
        f.line(c,1,(x+width//2,y),(x+width//2-(1 if not j else -2),42),(u+width//2,v))
        f.box(u-width//2,v,width+1,2,toe)


def giraffe(f):
    a,b,c,d='b15837','e18331','ffba43','ffe592'
    y=35-f.rise
    stand(f,(20,37),36,3,(a,c,d),'42243b')
    t=9+f.flick
    f.line(b,2,(18,33),(12,36),(t,42))
    f.oval(t,44,2,3,'633043')
    f.oval(29,35,15,7,b)
    f.oval(28,y-1,14,6,c)
    f.line(d,2,(20,39),(29,41),(38,39))
    # The long neck loops back. Horns and closed muzzle rest above the spots.
    h=18-f.lift
    neck=[(37,35),(43,29),(45,h+2),(42,h-4),(36,h-6),(30,h-4),(26,h)]
    f.line('863844',11,*neck)
    f.line(c,9,*neck)
    f.line(d,2,(42,35),(48,28),(49,h+1),(46,h-5),(40,h-9),(34,h-9))
    for x,v in [(19,y-2),(27,y-4),(24,y+2),(33,y+1),(38,y-4),(43,25),(44,h),(37,h-6)]:
        f.poly('a64b36',(x-2,v-1),(x,v-2),(x+2,v-1),(x+1,v+2),(x-1,v+2))
    for x in (20,26):
        f.line('ea9041',2,(x,h-3),(x,h-10))
        f.oval(x,h-10,1,1,'753139')
    f.oval(24,h,8,7,c)
    f.poly(c,(25,h-4),(34,h-3),(36,h+1),(30,h),(26,h+1))
    f.line('f78365',2,(28,h-2),(33,h-1))
    f.oval(17,h+4,7,4,'ffe5ad')
    f.lid(22,h-1)
    f.box(12,h+2,2,1,a)
    f.line(a,1,(12,h+5),(15,h+6),(17,h+5))
    f.oval(26,h+2,2,1,'ff925e')


def elephant(f):
    a,b,c,d='55537e','777bac','969fcc','c8c8ed'
    y=33-f.rise
    stand(f,(18,36),35,7,(a,c,d),'e1dcf6')
    f.line(a,2,(12,29),(8,33),(6,40))
    f.oval(6,41,2,2,'473e65')
    f.oval(25,32,17,12,b)
    f.oval(26,y-3,16,11,c)
    f.line(d,2,(12,y-10),(20,y-14),(31,y-14))
    for u in (19,37):
        f.oval(u,41,4,5,c)
        f.line(b,1,(u-2,46),(u+2,46))
        for x in (u-2,u+1):
            f.box(x,49,1,3,b)
    h=33-f.lift
    f.oval(41,h,11,11,b)
    f.oval(43,h,10,9,c)
    # The trunk curls inwards, just clear of the planted front toes.
    trunk=[(50,h+2),(54,h+5),(56,44),(54,48),(49,48),(47,45)]
    f.line(a,7,*trunk)
    f.line(c,5,*trunk)
    f.line(d,1,(52,h+1),(56,h+4),(58,44),(56,48),(52,50))
    f.box(45,44,5,2,a)
    f.poly(CREAM,(43,h+7),(49,h+8),(53,h+6),(51,h+10),(46,h+11),(43,h+10))
    e=27-f.flick
    f.oval(e,h,10,12,a)
    f.oval(e,h-1,10,11,c)
    f.oval(e,h,7,9,'dc8ca9')
    f.oval(e+1,h+1,5,7,'f1aab4')
    f.line(d,2,(e-8,h-8),(e-3,h-12),(e+3,h-12))
    f.lid(43,h)
    f.box(39,h+4,5,2,'e899b2')
    f.line(d,2,(40,h-9),(45,h-9),(48,h-7))


def zebra(f):
    a,b,c,d='39334d','acaacb','f9f5ed','ffffff'
    y=31-f.rise
    stand(f,(18,36),34,3,(a,c,b),a,True)
    t=7+f.flick
    f.line(a,2,(15,y-4),(9,y-1),(t,39))
    f.oval(t,41,2,4,'31283e')
    f.oval(26,30,16,9,b)
    f.oval(26,y-2,15,8,c)
    for x in (15,20,26,32):
        f.poly(a,(x,y-9+abs(x-23)*.32),(x+3,y-9+abs(x-23)*.32),
               (x+1,y+2),(x-2,y+5),(x-1,y-4))
    h=32-f.lift
    f.poly(c,(29,35),(32,22),(38,h-9),(46,h-7),(48,h+2),(37,36))
    f.poly(a,(29,y-8),(32,h-13),(34,h-12),(37,h-15),(45,h-13),(48,h-6),(40,h-4),(35,y-4))
    for i in range(3):
        f.line(a,2,(36-i,h-6+i*4),(44-i,h-4+i*4))
    f.oval(46,h,8,7,c)
    f.oval(52,h+6,6,5,'605875')
    f.oval(54,h+6,3,3,'908599')
    f.poly(c,(43,h-4),(35,h-10),(40,h-11),(46,h-6))
    f.line('ffb3b3',1,(38,h-9),(43,h-6))
    f.line(a,2,(40,h-4),(43,h-2))
    f.line(a,2,(39,h),(42,h+2))
    f.lid(47,h)
    f.box(44,h+3,3,1,'ee9c90')
    f.dot(55,h+4,a)
    f.line(a,1,(56,h+8),(52,h+9),(50,h+8))


def kudu(f):
    a,b,c,d='794138','ac633e','d89257','ffd38b'
    y=32-f.rise
    h=27-f.lift
    stand(f,(19,35),34,3,(a,b,c),INK,True)
    f.line(b,3,(18,y-4),(10,y-2),(7,36))
    f.oval(7,38,2,3,CREAM)
    f.oval(26,32,14,8,a)
    f.oval(26,y,14,7,b)
    f.oval(26,y-3,12,5,c)
    for j in range(5):
        f.line(CREAM,1,(15+4*j,y-6),(17+4*j,y+2+j%2*2))
    f.poly(b,(29,36),(31,y-8),(41,h-4),(48,h+2),(38,39))
    f.line(a,2,(30,y-7),(39,h-5))
    f.line(d,2,(39,35),(47,h+2))
    for u in (40,49):
        horn=[(u,h-4),(u-4,h-9),(u,h-13),(u-4,h-17)]
        f.line('412a3a',3,*horn)
        f.line('bf8461',1,*horn)
        f.line(d,2,(u-4,h-9),(u-2,h-10))
    f.oval(45,h,8,7,c)
    f.poly(c,(40,h+1),(30,h-2-f.flick),(28,h-6-f.flick),(36,h-6),(42,h-4))
    f.line('ae5152',2,(31,h-4-f.flick),(39,h-3))
    f.oval(52,h+6,6,4,CREAM)
    f.line(CREAM,2,(46,h-5),(51,h-1),(52,h-4))
    f.lid(46,h)
    f.oval(56,h+4,2,2,INK)
    f.line(a,1,(55,h+7),(52,h+7))


def wildebeest(f):
    a,b,c,d='40344d','70526b','957482','e1a37c'
    y=32-f.rise
    h=36-f.lift
    stand(f,(19,34),35,4,(a,b,c))
    f.line(a,3,(17,y-5),(10,y-3),(7,39))
    f.oval(7,42,3,6,INK)
    f.oval(26,32,15,8,a)
    f.oval(26,y,15,7,b)
    f.oval(31,y-4,12,10,c)
    for j in range(5):
        x=17+j*4
        f.line(b,2,(x,y-7-j),(x-2,y-3),(x,y+3))
        f.poly(INK,(x-3,y-6-j),(x,y-12-j),(x+4,y-15-j),(x+4,y-9-j))
    f.line(d,2,(15,y-7),(27,y-12),(34,y-13))
    f.poly(INK,(35,h-4),(38,h+10),(42,h+15),(43,h+10),(46,h+14),(49,h+5))
    f.oval(44,h,10,11,a)
    f.poly(b,(40,h-6),(49,h-8),(58,h+4),(55,h+10),(45,h+7))
    f.oval(54,h+7,6,5,a)
    f.oval(55,h+6,5,3,b)
    f.box(56,h+4,3,2,INK)
    f.line(INK,1,(57,h+9),(51,h+9))
    f.poly(c,(38,h-5),(28,h-7-f.flick),(32,h-2-f.flick),(39,h-1))
    for u,j in ((49,1),(43,-1)):
        horn=[(u,h-7),(u+j*6,h-8),(u+j*9,h-11),(u+j*8,h-16)]
        f.line(INK,4,*horn)
        f.line('dfb890',2,*[(x,v-1) for x,v in horn])
    f.lid(46,h-1,3,d)
    f.line(c,2,(47,h-5),(52,h+1))


def guineafowl(f):
    a,b,c,d='272543','4f4866','827c99','c9d5df'
    y=39-f.rise
    f.poly(a,(20,y-5),(6,y+1),(9,y+7),(25,y+7))
    f.oval(29,39,19,12,a)
    f.oval(29,y-1,18,11,b)
    f.line(c,2,(15,y-8),(25,y-12),(34,y-11))
    for x in (30,39):
        f.box(x,50,6,2,'f59a54')
    h=36-f.lift
    f.oval(44,h+3,9,9,'2468a1')
    f.oval(46,h,8,7,'36bfcc')
    f.poly('bf5940',(41,h-5),(44,h-12),(48,h-11),(50,h-6))
    f.line('ffbd4e',2,(43,h-8),(45,h-11),(47,h-11))
    f.oval(43,h+5,4,5,'ed3f37')
    f.oval(44,h+4,2,3,'ff8d5c')
    f.poly('ffaf39',(52,h),(58,h+5),(51,h+5))
    f.lid(48,h,3,CREAM)
    f.oval(25,y,15,9,a)
    for j in range(5):
        for k in range(6-j%2):
            u=14+k*4+j%2*2
            v=y-9+j*4+round((u-25)**2*.02)
            f.box(u,v,2,2,CREAM if j in (1,3) else d)


def ostrich(f):
    a,b,c,d='33263f','4c415d','fb8878','ffbd92'
    y=39-f.rise
    h=23-f.lift
    f.line(c,4,(24,45),(15,49),(45,49))
    f.line(d,2,(16,49),(48,49))
    f.oval(29,40,18,10,a)
    f.oval(29,y-2,16,9,b)
    for j in range(4):
        v=y-12+j*3+f.flick
        f.oval(13-j,v,5,4,CREAM if j!=2 else 'dec9d5')
    f.poly('77718d',(14,y+2),(23,y-6),(34,y-4),(37,y+1),(32,y+6),(19,y+7))
    for j in range(3):
        f.line(CREAM,2,(17+j*4,y+3+j),(24+j*4,y-1+j))
    neck=[(43,39),(48,33),(48,23),(45,18),(40,16),(34,h-4),(31,h)]
    f.line(c,7,*neck)
    f.line(d,3,*[(x+1,v-1) for x,v in neck])
    f.oval(29,h,8,7,d)
    f.line(CREAM,2,(24,h-5),(28,h-7),(34,h-6))
    f.poly('ff8b47',(23,h),(18,h+3),(17,h+6),(24,h+4))
    f.line('b95446',1,(23,h+3),(18,h+5))
    f.lid(28,h)


def secretarybird(f):
    a,b,c,d='283052','657094','b7c6d2','fffcda'
    y=26-f.rise
    h=24-f.lift
    f.line(a,5,(31,26),(31,36))
    f.line('da5530',3,(31,34),(29,41),(31,50))
    f.line('ffbd48',1,(32,34),(30,41),(32,50))
    f.box(29,50,9,2,INK)
    f.line('da5530',3,(35,28),(40,36),(33,34))
    f.line('ffbd48',1,(36,28),(40,35),(34,33))
    for k in (0,1):
        v=y+11+k*4
        f.line(a,3,(27,y+2),(6+k*2,v))
        f.line(d,2,(10+k*2,v-2),(5+k*2,v))
    f.oval(30,26,14,7,c)
    f.oval(32,y+1,11,5,d)
    for j in range(5):
        end=(26-j%2*5,h-13+2*j-f.flick)
        f.line(a,1,(44,h),end)
        f.oval(*end,3,1,a)
    f.oval(46,h,9,8,c)
    f.line(d,2,(42,h-7),(47,h-8),(51,h-7))
    f.oval(49,h,5,4,'fa602b')
    f.poly('ffbc30',(53,h),(58,h+2),(59,h+7),(56,h+5),(53,h+5))
    f.lid(49,h)
    f.line(INK,1,(46,h-3),(51,h-3),(52,h-4))
    f.poly(a,(37,y),(24,y-5),(11,y+2),(9,y+6),(27,y+5))
    f.poly(b,(38,y),(30,y-7),(21,y-4),(14,y+2),(25,y+4))
    f.poly(c,(38,y),(30,y-6),(23,y-4),(21,y),(29,y+3))
    for j in range(3):
        f.line(d,1,(23+j*4,y-2),(27+j*4,y))


def roller(f):
    a,b,c,d='293365','2369ac','1abdd0','9ef6df'
    y=29-f.rise
    h=19-f.lift
    f.perch(41,(29,36),True)
    for j in (0,1):
        f.line(a,2,(29,y),(9+6*j,46+4*j-f.flick))
    f.poly(c,(31,y+3),(10,y+11),(13,y+15),(26,y+9))
    f.oval(32,28,14,10,b)
    f.oval(35,y+1,11,8,'d68edd')
    f.oval(36,h,10,8,'924489')
    f.oval(36,h-2,10,7,c)
    f.line(d,2,(30,h-7),(36,h-9),(43,h-7))
    f.poly(CREAM,(41,h-2),(36,h-5),(26,h-4),(28,h),(38,h+1))
    f.lid(33,h-2)
    f.poly('352741',(28,h-2),(18,h+4),(28,h+3))
    f.poly(a,(36,y),(27,y-4),(12,y+6),(11,y+9),(28,y+6))
    f.poly(b,(36,y),(31,y-6),(21,y-4),(14,y+6),(25,y+5))
    f.oval(29,y-1,8,5,c)
    f.line(d,2,(23,y-4),(28,y-6),(33,y-5))
    for u in (16,20,24):
        f.line(c,1,(u,y+5),(u+5,y+1))


def vulture(f):
    a,b,c,d='34283e','614257','ae7451','f0b476'
    y=29-f.rise
    h=17-f.lift
    f.perch(43,(30,37))
    f.poly(a,(26,y-4),(7,y+8),(9,y+15),(27,y+5))
    f.line(c,2,(9,y+10),(20,y+4))
    f.oval(32,29,16,11,b)
    f.oval(33,y-2,14,10,c)
    f.line('cb5e57',7,(44,y),(47,21),(45,h-2),(38,h))
    f.line('ff9b74',3,(45,y),(49,21),(45,h-3),(38,h))
    for j in range(4):
        f.oval(33+j*4,y-6+j,4,4,CREAM if j<3 else 'e6bfac')
    f.oval(34,h,8,7,'e67c65')
    f.oval(34,h-2,7,5,'ffb67b')
    f.line(CREAM,2,(30,h-6),(34,h-8),(38,h-7))
    f.poly('ffb532',(29,h),(23,h+1),(21,h+5),(22,h+9),(24,h+5),(30,h+4))
    f.line(INK,1,(28,h+4),(24,h+4),(22,h+7))
    f.lid(33,h)
    f.line(a,1,(31,h-4),(36,h-3))
    f.oval(27,y,13,8,a)
    f.oval(29,y-2,11,6,b)
    f.line(d,2,(21,y-5),(29,y-8),(35,y-6))
    for x in (16,21,26):
        f.line(c,2,(x,y+4),(x+5,y-1))


if __name__ == '__main__':
    sheets((hyena,wildebeest,porcupine,guineafowl,wilddog,cheetah,warthog,
            aardvark,kudu,secretarybird,pangolin,giraffe,elephant,lion,zebra,
            rhino,ostrich,meerkat),bottom=52)
    sheets((roller,vulture))
