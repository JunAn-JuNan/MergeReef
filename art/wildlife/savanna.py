"""Grassland travellers and a lilac-breasted roller."""
from math import sin,cos
from studio import CREAM, INK, render


def giraffe(f):
    a,b,c,d='b15837','e18331','ffba43','ffe592'
    y=33+f.bob
    h=13+f.breathe
    nx=41+f.nod
    f.legs(True,(16,32),y,5,3,(a,b,c))
    t=round(7+sin(f.t-.5)*3)
    f.line(b,2,(15,y-2),(10,y),(t,y+6))
    f.oval(t,y+8,2,3,'633043')
    f.oval(24,y,14,7,b)
    f.oval(23,y-1,13,6,c)
    f.line(d,2,(16,y+4),(24,y+6),(33,y+4))
    f.poly(c,(24,y+3),(28,y-6),(nx-3,h-3),(nx+3,h),(38,y+2),(35,y+6))
    f.line('863844',3,(28,y-5),(nx-4,h-2))
    f.line(d,2,(36,y+3),(nx+3,h+1))
    for x,v in [(15,y-2),(23,y-4),(19,y+2),(28,y+1),(33,y-4),
                (35,y-10),(nx-1,h+5)]:
        f.poly('a64b36',(x-2,v-1),(x,v-2),(x+2,v-1),(x+1,v+2),(x-1,v+2))
    f.legs(False,(16,33),y+3,5,3,(b,c,d),'42243b')
    for x in [nx-2,nx+4]:
        f.line('ea9041',2,(x,h-3),(x,h-8))
        f.oval(x,h-8,1,1,'753139')
    f.oval(nx+1,h,7,6,c)
    f.poly(c,(nx,h-3),(nx-8,h-7+f.ear),(nx-7,h-3+f.ear),(nx-3,h+1))
    f.line('f78365',2,(nx-6,h-5+f.ear),(nx-3,h-3))
    f.oval(nx+7,h+3,6,4,'ffe5ad')
    f.eye(nx+3,h-1,True)
    f.box(nx+11,h+1,2,1,a)
    f.line(a,1,(nx+12,h+4),(nx+9,h+5),(nx+7,h+4))
    f.oval(nx-1,h+2,2,1,'ff925e')


def elephant(f):
    a,b,c,d='55537e','777bac','969fcc','c8c8ed'
    y=32+f.bob
    h=y-4+f.nod
    f.legs(True,(16,34),y+5,4,7,(a,b,c),a)
    t=round(7+sin(f.t)*3)
    f.line(a,2,(12,y-4),(8,y),(t,y+7))
    f.oval(t,y+8,2,2,'473e65')
    f.oval(25,y,17,13,b)
    f.oval(26,y-3,16,11,c)
    f.line(d,2,(12,y-10),(20,y-14),(31,y-14))
    f.legs(False,(16,35),y+5,4,7,(a,c,d),'e1dcf6',True)
    lift=round(5+sin(f.t-.65)*(7 if f.idle else 4))
    f.oval(41,h,11,11,c)
    f.oval(41,h+3,10,8,b)
    f.oval(43,h,9,8,c)
    f.line(b,6,(49,h+2),(49,h+10),(53,h+14-lift*.3),(57,h+13-lift))
    f.line(c,4,(50,h+1),(50,h+10),(54,h+13-lift*.3),(58,h+12-lift))
    f.line(d,2,(51,h+3),(51,h+9),(55,h+12-lift*.3),(58,h+11-lift))
    f.box(57,h+10-lift,4,2,a)
    f.poly(CREAM,(44,h+7),(48,h+8),(53,h+7),(50,h+10),(46,h+11),(44,h+10))
    e=28+f.ear
    f.oval(e,h,10,12,a)
    f.oval(e,h-1,10,11,c)
    f.oval(e,h,7,9,'dc8ca9')
    f.oval(e+1,h+1,5,7,'f1aab4')
    f.line(d,2,(e-8,h-8),(e-3,h-12),(e+3,h-12))
    f.eye(43,h)
    f.box(39,h+4,5,2,'e899b2')
    f.line(d,2,(40,h-9),(45,h-9),(48,h-7))


def lion(f):
    a,b,c,d='ae5225','e48a2f','ffbf48','ffe580'
    y=35+f.bob
    h=y-6+f.nod
    f.legs(True,(20,38),y+4,5,4,(a,b,c))
    end=round(y-8+6*cos(f.t))
    f.line('ad5226',3,(22,y+3),(13,y+6),(9,y+4),(7,end))
    f.line('ffb63b',1,(20,y+3),(13,y+5),(10,y+3),(8,end))
    f.oval(7,end-1,3,4,'853239')
    f.oval(6,end-2,2,3,'d55424')
    f.oval(28,y+2,14,8,b)
    f.oval(28,y,13,7,c)
    f.oval(28,y+6,9,3,d)
    f.line(d,2,(19,y-5),(25,y-7),(35,y-6))
    f.legs(False,(21,36),y+5,5,5,(a,c,d),'ffe593',True)
    # A ruff made of overlapping locks, with an asymmetric golden rim.
    for j in range(10):
        q=j*.628+sin(f.t)*.035
        yy=h+sin(q)*10
        xx=42+cos(q)*10
        f.oval(xx,yy,5,5,'893339')
        f.oval(xx,yy-2,4,4,'b94226' if j<5 else 'de5a26')
    f.oval(42,h,13,13,'bb4422')
    for j in range(4):
        q=1.7+j*.48
        xx,yy=42+cos(q)*11,h+sin(q)*11
        f.poly('e56a28',(xx-3,yy-2),(xx+3,yy+1),(xx+1,yy+3),(xx-3,yy+1))
    f.line('ff9725',2,(31,h-8),(34,h-12),(39,h-14))
    f.oval(38,h-7,4,4,'ffc656')
    f.oval(38,h-7,2,2,'d06542')
    f.oval(46,h,10,9,c)
    f.oval(51,h+4,7,5,CREAM)
    f.eye(47,h-1)
    f.box(45,h-6,4,1,'7f3331')
    f.poly('4b2231',(51,h+1),(57,h+1),(54,h+4))
    f.line('9d4430',1,(54,h+4),(53,h+5),(50,h+5))
    f.dot(49,h+3,b)
    f.dot(51,h+4,b)
    f.poly('ee832f',(38,h-6),(42,h-10),(50,h-10),(46,h-7),(42,h-8),(40,h-5))


def zebra(f):
    a,b,c,d='39334d','acaacb','f9f5ed','ffffff'
    y=30+f.bob
    h=20+f.nod
    f.legs(True,(17,36),y+3,6,3,(a,b,c))
    t=round(7+sin(f.t)*3)
    f.line(a,2,(15,y-4),(9,y-1),(t,y+8))
    f.oval(t,y+9,2,4,'31283e')
    f.oval(26,y,16,9,b)
    f.oval(26,y-2,15,8,c)
    for x in [15,20,26,32]:
        f.poly(a,(x,y-9+abs(x-23)*.32),(x+3,y-9+abs(x-23)*.32),
               (x+1,y+2),(x-2,y+5),(x-1,y-4))
    f.poly(c,(29,y+4),(33,y-9),(39,h-7),(47,h-6),(46,h+3),(37,y+5))
    f.poly(a,(30,y-7),(31,h-6),(34,h-6),(35,h-10),(42,h-10),(45,h-6),
           (40,h-4),(34,y-4))
    for i in range(3):
        f.poly(a,(36-i,h-2+i*4),(46-i*2,h+i*4),(43-i*2,h+2+i*4),(35-i,h+i*4))
    f.legs(False,(17,36),y+3,6,3,(b,c,d),a)
    f.oval(46,h,8,7,c)
    f.oval(52,h+4,6,5,'605875')
    f.oval(54,h+4,3,3,'908599')
    f.poly(c,(42,h-5),(39-f.ear,h-13),(44-f.ear,h-10),(45,h-5))
    f.line('ffb3b3',1,(41-f.ear,h-10),(43,h-7))
    f.line(a,2,(40,h-4),(43,h-2))
    f.line(a,2,(39,h),(42,h+2))
    f.eye(47,h-2,False)
    f.box(44,h+2,3,1,'ee9c90')
    f.dot(55,h+2,a)
    f.line(a,1,(56,h+6),(52,h+7),(50,h+6))


def roller(f):
    a,b,c,d='293365','2369ac','1abdd0','9ef6df'
    y=27+f.breathe
    wing=round(sin(f.t)*(5 if f.idle else 19))-(5 if f.idle else 0)
    q=round(cos(f.t)*4)
    f.poly(a,(28,y),(29+q,y+wing),(41+q,y+wing*.96),(41,y))
    f.poly(b,(30,y),(32+q,y+wing),(41+q,y+wing*.96),(39,y))
    f.line(a,2,(29,y+4),(4,y+8+f.nod))
    f.line(a,2,(28,y+4),(5,y+14+f.nod))
    f.poly(c,(31,y+3),(12,y+4),(10,y+9),(23,y+9))
    f.oval(32,y+2,13,7,b)
    f.oval(35,y+3,11,6,'d68edd')
    f.oval(42,y-2,8,8,'924489')
    f.oval(42,y-4,9,6,c)
    f.line(d,2,(35,y-7),(40,y-10),(47,y-9))
    f.poly(CREAM,(38,y-2),(43,y-6),(51,y-6),(49,y-3),(40,y))
    f.eye(46,y-4,True)
    f.poly('352741',(50,y-5),(60,y-3),(51,y))
    for j in range(5):
        u=10+j*3+q
        v=y+wing*(1-j*.118)
        f.poly(a,(34,y),(u-4,v),(u+3,v+2),(31,y+4))
        f.line(b,2,(u+1,v),(30,y))
    f.poly(c,(39,y),(24+q,y+wing*.78),(15+q,y+wing*.82),(28,y+4))
    f.line(d,2,(26+q,y+wing*.63),(36,y-1))


def rhino(f):
    y=32+f.bob
    a,b,c,d='504965','787293','a096ad','dec9c4'
    f.legs(True,(15,34),y+4,4,6,(a,b,c))
    t=8+round(3*sin(f.t))
    f.line(a,2,(12,y-4),(7,y-1),(t,y+7))
    f.oval(t,y+8,2,2,a)
    f.oval(24,y,16,12,b)
    f.oval(23,y-2,14,10,c)
    f.oval(33,y-2,11,12,b)
    f.oval(33,y-4,11,10,c)
    f.line(d,2,(11,y-8),(18,y-12),(26,y-12),(30,y-14),(36,y-14))
    f.legs(False,(15,33),y+4,4,6,(a,b,c),'595367')
    f.line(b,2,(36,y-9),(31,y-4),(31,y+2),(34,y+7))
    f.line(d,1,(34,y-7),(32,y-4),(32,y))
    h=y+f.nod+(round(3*sin(f.t)) if f.idle else 0)
    f.oval(43,h+2,10,9,b)
    for u in [37,43]:
        f.oval(u-f.ear,h-9,3,5,a)
        f.oval(u-f.ear,h-10,2,3,'cc8b9e')
    f.poly(c,(34,h-5),(42,h-10),(50,h-6),(58,h+4),(58,h+10),(44,h+10),(38,h+5))
    f.oval(52,h+6,8,5,b)
    f.oval(53,h+5,7,4,c)
    f.poly(CREAM,(46,h-7),(49,h-11),(51,h-4),(49,h-3))
    f.poly('c48e79',(49,h-2),(54,h-5),(59,h-15),(60,h-9),(58,h+1),(55,h+2))
    f.poly('ffeed0',(49,h-3),(54,h-6),(59,h-15),(58,h-6),(56,h))
    f.eye(44,h)
    f.line(a,2,(40,h-5),(46,h-4))
    f.box(55,h+3,3,2,a)
    f.line(a,1,(58,h+7),(55,h+8),(52,h+7))
    f.box(40,h+4,4,1,'eda3a5')


def ostrich(f):
    a,b,c,d='33263f','4c415d','fb8878','ffbd92'
    y=28+f.bob
    # Bent ankles and a long planted stride keep the two feet out of phase.
    for side in range(2):
        t=f.t+side*3.14159
        x=24+6*side
        swing=round(8*cos(t)) if not f.idle else side*5-3
        lift=round(7*max(0,sin(t))) if not f.idle else 0
        color=c if not side else d
        f.line(color,3,(x,y),(x-4+swing*.6,y+13-lift*.7),(x+swing,50-lift))
        f.line(c,2,(x+swing-1,50-lift),(x+swing+6,51-lift))
    f.oval(28,y,16,10,a)
    f.oval(30,y-3,14,8,b)
    for j in range(4):
        v=y-12+j*3+round(2*sin(f.t+j*.54))
        f.oval(13-j,v,5,4,CREAM if j!=2 else 'dec9d5')
    u=y+3+round(2*cos(f.t))
    f.poly('77718d',(16,u),(23,y-6),(34,y-4),(37,y+1),(32,y+6),(19,u+4))
    for j in range(3):
        f.line(CREAM,2,(17+j*4,u+j),(24+j*4,y-1+j))
    x=48+f.nod
    h=10+f.breathe+(round(5*(1-cos(f.t))) if f.idle else 0)
    f.line(c,6,(39,y),(44,y-5),(42,h+5),(x,h))
    f.line(d,3,(40,y-2),(45,y-5),(43,h+5),(x,h))
    f.oval(x,h,7,6,d)
    f.line(CREAM,2,(x-6,h-4),(x-2,h-6),(x+3,h-6))
    f.poly('ff8b47',(x+4,h),(x+10,h+1),(x+11,h+4),(x+4,h+4))
    f.line('b95446',1,(x+5,h+3),(x+11,h+3))
    f.eye(x+1,h-1,True)


def meerkat(f):
    a,b,c,d='7f393b','b95c32','dd9139','ffce75'
    # Start and finish low. Gather the hind feet before raising the shoulders.
    rise=(0,.06,.22,.46,.72,.92,1,1,1,1,1,.94,.75,.49,.23,.06)[f.i] if f.idle else 0
    gather=min(1,rise*1.7)
    y=38+f.bob
    hip=24+round(6*gather)
    chest=38-round(6*rise)
    v=y-round(13*rise)
    x=43-round(11*rise)
    h=y-8-round(14*rise)+(f.nod if not f.idle else 0)
    t=30+round(6*sin(f.t)+7*rise)
    f.line(b,4,(hip,y+1),(19,y+5),(13,y+4),(6,t))
    f.line(d,2,(hip,y),(19,y+3),(14,y+2),(6,t-2))
    f.oval(6,t-2,2,3,'523246')
    for back in (True,False):
        if not back:
            # The belly follows the spine as it pivots over the haunches.
            for dx,dy,r,tone in ((0,0,7,b),(1,-1,6,c),(2+rise*2,4-rise*3,3,CREAM)):
                for j in range(9):
                    u=hip+(chest-hip)*j/8
                    w=y+(v-y)*j/8
                    f.oval(u+dx,w+dy,r,r,tone)
            f.line(d,2,(hip-2,y-4),(hip+2,(v+y)/2-6),(chest+1,v-5))
            for j in (0,1,2):
                u=hip+j*4*(1-rise)-4*rise
                w=y-5+(3-j*4)*rise
                f.line(b,1,(u,w),(u+2+rise,w+3-2*rise))
        if not f.idle:
            f.legs(back,(hip,chest),y+2,4,3,(a,c,d),a)
            continue
        s=1 if back else -1
        color=b if back else c
        foot=hip-s*4
        f.line(color,4,(hip+s*2,y),(foot-1,y+6),(foot,50))
        f.box(foot-2,50,6,2,a)
        paw=chest+s*3+round(6*rise)
        floor=49-round((16+s)*rise)
        f.line(a if back else b,3,(chest+s*3,v+1),(chest+s*3,v+6),(paw,floor))
        if not back:
            f.line(c,1,(chest-3,v+2),(chest-3,v+5),(paw,floor))
        f.oval(paw,floor,2,2,'653041')
    f.oval(x,h,10,9,c)
    for u in [-9,8]:
        f.oval(x+u,h-4,3,4,b)
        f.oval(x+u,h-4,2,3,a)
    f.oval(x+1,h-1,10,8,d)
    m=x+2-round(rise)
    f.oval(m,h+4,8,5,CREAM)
    for s in (-1,1):
        u=m+s*5
        f.oval(u,h-1,4,4,'874340')
        f.eye(u,h)
    f.box(m-1,h+2,3,2,INK)
    f.line(a,1,(m-2,h+5),(m,h+6),(m+2,h+5))


def pangolin(f):
    a,b,c,d='542f44','954950','d77846','ffbf68'
    y=37+f.bob
    curl=(1-cos(f.t))*.5 if f.idle else 0
    # Tuck the snout against the chest and swing the tail over the scale armour.
    def scale(x,v,k):
        f.poly(a,(x-k,v),(x,v-k),(x+k,v),(x-2,v+k+1))
        f.poly(b,(x-k,v),(x,v-k),(x+k,v),(x-1,v+k-1))
        f.poly(c,(x-k,v),(x,v-k),(x+k,v),(x,v+1))
        f.line(d,1,(x-1,v-k+1),(x+1,v-k+1),(x+k-1,v))

    hips=(26,41-round(curl*4))
    for back in (True,False):
        if not back:
            f.oval(33,y,16,12,a)
            f.oval(36,y+3,12,9,'f6ac69')
        f.legs(back,hips,y+8,4,4,(a,b,c),a)
    h=y+1+f.nod+round(curl*5)
    x=49-round(curl*10)
    f.oval(x,h,8,7,c)
    f.poly('ffc374',(x-6,h+3),(x+2,h-4),(x+12,h+5),(x+10,h+7),(x-1,h+7))
    f.eye(x+3,h)
    f.box(x+10,h+4,3,2,INK)
    f.line(a,1,(x+10,h+7),(x+6,h+6))
    f.oval(x-2,h+3,2,1,'f48a66')
    for j in range(3):
        for i in range(4 if j==1 else 5):
            u=20+i*6+j%2*3
            v=y-10+j*5+round((u-32)**2*.027)
            scale(u,v,4)
    for j in range(11):
        t=j/10
        angle=3.14+t*3.36
        x=(20-15*t)*(1-curl)+(33+16*cos(angle))*curl
        v=(y+8*t+t*3*sin(f.t-t*3))*(1-curl)+(y+16*sin(angle))*curl
        scale(x,v,round(5-3*t))


def secretarybird(f):
    a,b,c,d='283052','657094','b7c6d2','fffcda'
    y=25+f.bob
    # Long shanks alternate in a high step. At rest, stamp a foot.
    for j in (0,1):
        t=f.t+j*3.1416
        lift=max(0,sin(t)) if not f.idle else (max(0,sin(f.t))**2 if j else 0)
        x=29+5*j
        u=x+(cos(t)*6 if not f.idle else (12*lift+2 if j else -3))
        v=51-round(lift*(13 if f.idle else 6))
        f.line(a,5,(x,y+3),(x+1,y+10))
        f.line('da5530',3,(x+1,y+10),(x-2,40-lift*3),(u,v-1))
        f.line('ffbd48',1,(x+2,y+10),(x-1,40-lift*3),(u+1,v-1))
        f.box(u-2,v-1,8,2,INK)
    for k in (0,1):
        v=y+11+k*4+f.nod
        f.line(a,3,(27,y+2),(6+k*2,v))
        f.line(d,2,(10+k*2,v-2),(5+k*2,v))
    f.oval(30,y,14,7,c)
    f.oval(32,y+1,11,5,d)
    h=12+f.nod
    f.line(c,8,(38,y),(41,h+6),(45,h))
    f.line(d,4,(41,y),(44,h+6),(46,h))
    for j in range(5):
        end=(24-j%2*4,h-5+3*j+f.ear)
        f.line(a,1,(44,h),end)
        f.oval(*end,3,1,a)
    f.oval(46,h,8,7,c)
    f.line(d,2,(42,h-6),(47,h-7),(51,h-6))
    f.oval(49,h,5,4,'fa602b')
    f.poly('ffbc30',(53,h-1),(58,h),(60,h+4),(57,h+3),(54,h+4))
    f.eye(49,h,True)
    f.line(INK,1,(46,h-3),(51,h-3),(52,h-4))
    f.poly(a,(37,y),(24,y-5),(11,y+2),(9,y+6),(27,y+5))
    f.poly(b,(38,y),(30,y-7),(21,y-4),(14,y+2),(25,y+4))
    f.poly(c,(38,y),(30,y-6),(23,y-4),(21,y),(29,y+3))
    for j in range(3):
        f.line(d,1,(23+j*4,y-2),(27+j*4,y))


def cheetah(f):
    a,b,c,d='9c5538','dd8a34','ffbf46','ffe58e'
    y=34+f.bob
    h=y-6+f.nod
    # Ringed tail balances the long stride. Only the tip curls back up.
    trail=[]
    for j in range(20):
        t=j/19
        v=y-2+7*sin(t*4)+sin(f.t-t*3)*t*6
        x=21-16*sin(t*1.87)
        trail.append((x,v))
    f.line(b,4,*trail)
    f.line(c,2,*[(x,v-1) for x,v in trail])
    for j in (9,13,17):
        f.line(INK,4,*trail[j:j+2])
    f.oval(*trail[-1],2,2,CREAM)
    f.walk((18,39),y,7,6,3,(a,c,d),CREAM)
    f.oval(19,y,6,7,c)
    f.oval(38,y-1,6,7,c)
    f.line(d,2,(16,y-6),(21,y-7),(31,y-6),(39,y-8))
    f.line(CREAM,2,(24,y+4),(31,y+5),(36,y+4))
    for x,v in [(16,-3),(18,1),(20,4),(21,-5),(24,-1),(27,2),
                (29,-4),(33,-1),(37,2),(37,-5),(40,-2)]:
        f.box(x,y+v,2,2,'523043')
    f.oval(46,h,9,8,c)
    f.oval(42-f.ear,h-6,4,4,INK)
    f.oval(42-f.ear,h-6,2,2,'e47758')
    f.oval(51,h+4,7,4,CREAM)
    f.line(INK,2,(48,h),(50,h+4),(53,h+6))
    f.eye(49,h-1,False,d)
    f.box(55,h+1,4,2,INK)
    f.line(a,1,(57,h+4),(55,h+5),(53,h+5))
    for x,v in [(45,-4),(43,1),(45,4),(49,-6),(52,-5)]:
        f.box(x,h+v,2,1,INK)


def warthog(f):
    a,b,c,d='713549','ab5250','d97b55','ffb270'
    y=35+f.bob
    h=y+f.nod+(round(4*sin(f.t)) if f.idle else -1)
    x=7+round(2*sin(f.t))
    f.line(b,2,(16,y-4),(9,y-6),(x,y-16))
    f.oval(x,y-17,2,4,'492537')
    f.walk((15,34),y,10,4,5,(a,b,c))
    f.line(d,2,(12,y-6),(17,y-9),(25,y-9))
    for j in range(6):
        u=17+4*j
        v=y-11-round(sin(j*.6)*5)+f.breathe
        f.poly('53293f',(u,y-6),(u-5,v),(u+1,v+2),(u+6,y-7))
        f.line('903343',2,(u-2,v+2),(u+3,y-7))
    f.oval(41,h,12,10,a)
    f.poly(c,(30,h-5),(39,h-12),(46,h-10),(57,h),(56,h+9),(43,h+10),(35,h+6))
    f.poly(b,(35,h-5),(26,h-13+f.ear),(33,h-14+f.ear),(40,h-8))
    f.line('ff9992',2,(30,h-12+f.ear),(37,h-7))
    f.oval(51,h+5,9,6,b)
    f.oval(57,h+4,4,5,'fa9280')
    f.box(56,h+2,2,3,a)
    f.box(60,h+2,1,3,a)
    f.oval(39,h+1,3,2,d)
    f.eye(44,h-4,True)
    f.line(a,2,(40,h-8),(46,h-7))
    f.poly(a,(49,h+9),(43,h+8),(39,h+3),(40,h-2),(46,h+2),(50,h+3))
    f.poly(CREAM,(48,h+8),(44,h+7),(40,h+3),(40,h-2),(45,h+3),(50,h+4))
    f.poly(CREAM,(50,h+6),(52,h+3),(53,h-5),(55,h+1),(54,h+6))
    f.line(a,1,(50,h+8),(56,h+8))


def vulture(f):
    a,b,c,d='34283e','614257','ae7451','f0b476'
    y=26+f.breathe
    f.wings(29,y,20,(a,b,c),True)
    f.poly(a,(26,y-4),(6,y-3+f.nod),(4,y+6+f.nod),(27,y+5))
    f.line(c,2,(7,y),(20,y+1))
    f.oval(28,y,16,8,b)
    f.oval(30,y-2,14,7,c)
    f.oval(31,y-4,11,5,CREAM)
    h=y-3+f.nod+(round(4*sin(f.t)) if f.idle else 0)
    f.line('cb5e57',6,(39,y),(46,y+1),(49,h))
    f.line('ff9b74',3,(40,y-2),(46,y-1),(49,h-1))
    for j in range(4):
        f.oval(39+sin(j)*2,y-7+j*4,4,4,CREAM if j<3 else 'e6bfac')
    f.oval(50,h,7,7,'e67c65')
    f.oval(49,h-2,6,5,'ffb67b')
    f.line(CREAM,2,(45,h-6),(49,h-8),(53,h-7))
    f.poly('ffb532',(54,h),(59,h+1),(61,h+4),(60,h+8),(58,h+5),(53,h+4))
    f.line(INK,1,(55,h+4),(59,h+4),(60,h+7))
    f.eye(51,h-1,True)
    f.line(a,1,(48,h-4),(53,h-3))
    f.wings(29,y,20,(a,b,c))
    f.line(d,2,(24,y-3),(30,y-5),(34,y-3))


def aardvark(f):
    a,b,c,d='843b49','bd6254','ed936a','ffc895'
    y=36+f.bob
    h=y-3+f.nod+(round(5*sin(f.t)) if f.idle else 1)
    v=y+7+round(4*sin(f.t))
    f.poly(b,(21,y-6),(10,y+3),(3,v),(10,v+1),(22,y+5))
    f.line(d,2,(4,v),(11,y+3),(18,y-4))
    f.walk((20,36),y,9,4,5,(a,b,c),'4f3041')
    f.oval(24,y-3,12,10,c)
    f.line(d,2,(13,y-7),(20,y-13),(27,y-13),(34,y-9))
    for j in (1,0):
        x=32+11*j+f.ear
        tip=h-19-j*3
        f.poly(b,(37+j*5,h-1),(x-4,tip+3),(x-3,tip),(x+1,tip-1),
               (x+4,tip+3),(42+j*5,h-3))
        f.line('ffb2a9',3,(x,tip+2),(39+j*5,h-6))
    f.oval(42,h,10,8,c)
    f.poly(c,(44,h+6),(42,h-7),(59,h+5),(58,h+10),(50,h+8))
    f.line(d,2,(44,h-7),(49,h-4),(58,h+4))
    f.oval(58,h+7,3,3,a)
    f.box(58,h+5,3,2,'f89e8c')
    f.line(a,1,(50,h+6),(54,h+8))
    f.eye(45,h-1)
    f.oval(41,h+3,3,1,'ee7467')


def kudu(f):
    a,b,c,d='794138','ac633e','d89257','ffd38b'
    y=32+f.bob
    h=20+f.breathe
    x=45+f.nod
    tail=7+round(2*sin(f.t))
    f.line(b,3,(17,y-4),(9,y-2),(tail,y+5))
    f.oval(tail,y+6,2,3,CREAM)
    f.walk((17,34),y,8,5,3,(a,b,c))
    for j in range(5):
        f.line(CREAM,1,(14+4*j,y-6),(16+4*j,y+2+j%2*2))
    f.poly(b,(29,y+4),(31,y-8),(x-4,h-4),(x+3,h+2),(38,y+7))
    f.line(a,2,(30,y-7),(x-6,h-5))
    f.line(d,2,(39,y+3),(x+2,h+2))
    for j in (0,1):
        u=x-5+j*9
        horn=[(u,h-4),(u-4,h-9),(u,h-13),(u-4,h-16)]
        f.line('412a3a',3,*horn)
        f.line('bf8461',1,*horn)
        f.line(d,2,(u-4,h-9),(u-2,h-10))
    f.oval(x,h,8,7,c)
    f.poly(c,(x-5,h+1),(x-15,h-5+f.ear),(x-15,h-9+f.ear),(x-8,h-8),(x-3,h-4))
    f.line('ae5152',2,(x-13,h-6+f.ear),(x-6,h-3))
    f.oval(x+7,h+5,6,4,CREAM)
    f.line(CREAM,2,(x+1,h-5),(x+6,h-1),(x+7,h-4))
    f.eye(x+1,h,True)
    f.oval(x+11,h+3,2,2,INK)
    f.line(a,1,(x+10,h+6),(x+7,h+6))


def hyena(f):
    a,b,c,d='6c3944','a65d3f','dc964e','ffcb76'
    y=35+f.bob
    h=y-7+f.nod
    t=7+round(2*sin(f.t))
    f.line(a,5,(16,y-2),(9,y),(t,y+7))
    f.oval(t,y+7,3,5,'493042')
    f.legs(True,(16,35),y+3,5,4,(a,b,c))
    f.poly(a,(12,y+3),(15,y-7),(34,y-17),(38,h-1),(35,y+6))
    for j in range(5):
        u=20+j*4
        f.poly('593042',(u-2,y-6),(u-5,y-9-j*2+f.breathe),(u+4,y-7-j*2),(u+4,y))
    f.oval(20,y,10,7,b)
    f.oval(34,y-4,11,11,b)
    f.poly(c,(11,y+2),(14,y-5),(34,y-14),(42,h-3),(41,y+3),(34,y+6))
    f.line(d,2,(15,y-5),(31,y-12),(37,y-13))
    f.legs(False,(17,36),y+3,5,4,(a,c,d),INK)
    for u,v in [(16,-2),(21,-5),(22,1),(26,-2),(28,-8),(32,-5),(31,1),(36,-1),(18,5)]:
        f.oval(u,y+v,2 if u%3==1 else 1,1,'743841')
    f.oval(46,h,10,9,c)
    for u in [49,40-f.ear]:
        f.oval(u,h-8,4,5,b)
        f.oval(u,h-9,3,3,'723447')
        f.line(d,1,(u-3,h-11),(u,h-13),(u+3,h-11))
    f.oval(52,h+4,8,5,'593144')
    f.oval(54,h+2,6,3,'75404a')
    f.oval(58,h+1,2,2,INK)
    f.line('ff9380',1,(57,h+5),(53,h+6),(49,h+4))
    f.eye(47,h-2,False,d)
    f.box(41,h+2,4,1,'ec7558')


def wildebeest(f):
    a,b,c,d='40344d','70526b','957482','e1a37c'
    y=32+f.bob
    h=y-3+f.nod+(round(5*sin(f.t)) if f.idle else 0)
    f.line(a,3,(17,y-5),(10,y-3),(7,y+7))
    f.oval(7+f.breathe,y+10,3,6,INK)
    f.walk((17,33),y,8,5,4,(a,b,c))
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
    f.poly(c,(38,h-5),(28,h-9+f.ear),(32,h-4+f.ear),(39,h-1))
    for u,j in [(49,1),(43,-1)]:
        horn=[(u,h-7),(u+j*6,h-8),(u+j*9,h-11),(u+j*8,h-16)]
        f.line(INK,4,*horn)
        f.line('dfb890',2,*[(x,v-1) for x,v in horn])
    f.eye(46,h-1,True,d)
    f.line(c,2,(47,h-5),(52,h+1))


def porcupine(f):
    a,b,c,d='36263d','653649','ad5a49','eb9867'
    y=37+f.bob
    h=y+f.nod
    f.walk((22,40),y+2,8,3,5,(a,b,c),a)
    # Two fans of banded quills bristle independently when pausing.
    rise=(1-cos(f.t))*.17 if f.idle else sin(f.t)*.04
    for j in range(14):
        t=j/13
        angle=-.12+1.38*t+rise
        u=30+7*t
        v=y+4-8*t
        w=26-3*(j%2)
        x=u-w*cos(angle)
        tip=v-w*sin(angle)
        f.line(a,4,(u,v),(x,tip))
        f.line(CREAM,2,(x,tip),(x*.8+u*.2,tip*.8+v*.2))
        f.line('f0c8ad',2,(x*.58+u*.42,tip*.58+v*.42),
               (x*.4+u*.6,tip*.4+v*.6))
    f.oval(37,y,12,9,b)
    for j in range(6):
        f.line(a,3,(34,y+3-j),(19+3*j,y+7-4*j))
        f.line(d,1,(34,y+3-j),(22+3*j,y+6-4*j))
    f.oval(45,h,10,9,c)
    f.oval(41,h-6,4,4,b)
    f.oval(41,h-6,2,2,'fa9380')
    f.oval(52,h+4,7,4,d)
    f.oval(57,h+2,2,2,INK)
    f.eye(48,h-2)
    f.line(a,1,(51,h+6),(55,h+6))
    f.box(44,h+3,4,2,'ed756b')


def guineafowl(f):
    a,b,c,d='272543','4f4866','827c99','c9d5df'
    y=30+f.bob
    for j in (0,1):
        t=f.t+3.1416*j
        u=25+j*7
        x=u+(0 if f.idle else round(4*cos(t)))
        v=50-(0 if f.idle else round(4*max(0,sin(t))))
        f.line('c0654d',3,(u,y+5),(u-2,43),(x,v))
        f.box(x-2,v-1,8,2,'f59a54')
    f.poly(a,(20,y-5),(6,y+4+f.nod),(9,y+10+f.nod),(25,y+7))
    f.oval(28,y,18,13,a)
    f.oval(28,y-2,17,12,b)
    f.line(c,2,(15,y-10),(25,y-14),(34,y-13))
    f.oval(24,y,13,9,a)
    for j in range(5):
        for k in range(6-j%2):
            u=15+k*4+j%2*2
            v=y-9+j*4+round((u-25)**2*.02)
            f.box(u,v,2,2,CREAM if j in (1,3) else d)
    h=16+f.nod+(round(5*(1-cos(f.t))) if f.idle else 0)
    f.line('2468a1',8,(40,y),(42,h+7),(46,h))
    f.oval(46,h,8,7,'36bfcc')
    f.poly('bf5940',(41,h-5),(44,h-12),(48,h-11),(50,h-6))
    f.line('ffbd4e',2,(43,h-8),(45,h-11),(47,h-11))
    f.oval(43,h+5,4,5,'ed3f37')
    f.oval(44,h+4,2,3,'ff8d5c')
    f.poly('ffaf39',(52,h),(59,h+3),(52,h+5))
    f.eye(48,h-1,True,CREAM)


def wilddog(f):
    a,b,c,d='38253b','693f3e','d27738','ffb638'
    y=33+f.bob
    h=y-8+f.nod
    v=y+2+round(7*cos(f.t))
    f.line(a,6,(19,y-4),(11,y-1),(6,v))
    f.oval(6,v,3,4,CREAM)
    f.walk((18,37),y,8,5,4,(a,b,c),CREAM)
    f.oval(20,y,7,8,d)
    f.poly(a,(14,y-2),(17,y-8),(23,y-6),(22,y),(25,y+6),(20,y+4),(18,y))
    f.poly(CREAM,(24,y-7),(31,y-7),(32,y-2),(36,y+3),(30,y+6),(27,y+2))
    f.poly(a,(28,y-5),(34,y-9),(42,y-7),(39,y+6),(35,y+2),(30,y+1))
    f.oval(38,y-3,4,5,d)
    f.line(a,4,(17,y+7),(17,y+10))
    # The near ear swivels independently above the two-tone mask.
    for s in (-1,1):
        swivel=f.ear if s<0 else 0
        u=45+s*9-swivel
        w=h-10+round(swivel*.5)
        f.oval(u,w,6,7,a)
        f.oval(u,w,4,5,'a8544e')
        f.oval(u,w-1,3,3,'ffa583')
    f.oval(45,h,11,10,c)
    f.oval(46,h-1,10,9,d)
    f.oval(47,h+2,11,8,a)
    f.poly(a,(38,h-6),(45,h-8),(49,h-4),(43,h+2))
    f.poly('ffda7c',(46,h-9),(49,h-9),(48,h-5),(50,h+1),(47,h+2))
    for x in (42,53):
        f.oval(x,h-2,4,4,'925044')
        f.box(x-1,h-6,4,2,'ffcd81')
        f.eye(x,h-1)
    f.oval(50,h+6,8,5,'70403f')
    f.oval(51,h+6,7,5,CREAM)
    if f.idle:
        f.oval(51,h+9+f.breathe,3,4,'a23a51')
        f.oval(51,h+10+f.breathe,2,3,'ff858c')
        f.box(51,h+8+f.breathe,1,3,'ce465a')
    f.oval(51,h+4,3,2,INK)
    f.box(50,h+3,3,1,'ae7882')
    f.line(a,1,(45,h+6),(47,h+8),(51,h+7),(54,h+8),(57,h+6))


if __name__ == '__main__':
    render(giraffe,elephant,lion,zebra,roller,rhino,ostrich,meerkat,pangolin,secretarybird)
    render(cheetah,warthog,vulture,aardvark,kudu)
    render(hyena,wildebeest,porcupine,guineafowl,wilddog)
