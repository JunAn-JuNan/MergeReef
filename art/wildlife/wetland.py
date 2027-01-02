"""Paddlers leave wakes. Egrets and dragonflies follow the shoreline."""
from math import sin, cos, tau
from studio import INK, CREAM, render


def wake(f):
    def foam(d):
        for j in range(4):
            x=7+j*12+round(4*sin(f.t+j*1.5))
            y=42+j%2*2
            d.line([(x,y),(x+9,y)],'#81edf2')
            d.line([(x+2,y),(x+6,y)],'#f2fff4')
    f.overlays.append(foam)


def mallard(f):
    y=33+f.breathe
    h=y-13+f.nod
    a,b,c,d='53324a','9c5543','cdcebf','fffad9'
    f.poly(a,(24,y+6),(8,y-10),(8,y-3),(16,y+5))
    f.oval(29,y,18,8,b)
    f.oval(24,y,13,7,c)
    f.oval(41,y-1,7,7,'873834')
    f.oval(41,h+6,6,8,'0e514e')
    f.line(d,2,(35,h+10),(40,h+12),(46,h+11))
    f.oval(43,h,9,9,'086052')
    f.oval(43,h-2,9,7,'0d9666')
    f.line('62d797',2,(37,h-7),(40,h-9),(47,h-9))
    f.oval(45,h+3,6,3,'08826d')
    f.poly('ffc838',(50,h),(59,h+3),(57,h+5),(49,h+5),(47,h+3))
    f.line('c36f29',1,(51,h+4),(58,h+4))
    f.dot(54,h+2,'956046')
    f.eye(45,h-1)
    u=y+round(2*sin(f.t-.7))
    f.poly('e7ede4',(36,y+1),(30,y-7),(22,y-6),(10,u-5),(18,y+1),(29,y+4))
    f.poly('657286',(33,y),(24,y-4),(13,u-3),(19,y+2),(27,y+3))
    f.line('2d4fbb',3,(16,u-1),(26,y+2))
    f.line('86a9ff',1,(16,u-3),(26,y))
    f.line(d,2,(18,u+1),(25,y+4),(31,y+3))
    wake(f)


def capybara(f, *, sleeping=False):
    a,b,c,d='753c3b','a95432','db8546','ffbf6c'
    # Keep the belly at the waterline as the back rises under a sleeping head.
    y=(35 if sleeping else 34)+f.breathe
    h=30+round(sin(f.t-.5)) if sleeping else 27+f.nod
    f.oval(28,35 if sleeping else y,19,8,b)
    f.oval(25,y-2,16,7,c)
    f.line(d,2,(11,y-5),(17,y-8),(26,y-9))
    f.line(b,1,(15,y-3),(13,y))
    f.line(b,1,(19,y-4),(17,y-1))
    f.oval(47,h-8,3,4,b)
    f.oval(39,h,13,11,c)
    # The near ear flicks back without carrying the whole head with it.
    if sleeping:
        ear=0 if f.i==6 else 2
    else:
        ear=round(2*max(0,cos(f.t-1.4))**6)
    f.oval(30-ear,h-8+ear,4,4,b)
    f.oval(30-ear,h-8+ear,2,2,a)
    f.line('f49563',1,(29-ear,h-9+ear),(31-ear,h-9+ear),(32-ear,h-8+ear))
    f.line(d,2,(34,h-10),(41,h-11),(47,h-9))
    f.oval(40,h+6,10,5,d)
    f.oval(48,h+5,10,7,a)
    f.oval(47,h+3,10,6,'994638')
    sniff=max(0,-f.breathe) if sleeping else round(max(0,sin(f.t*2)))
    f.oval(54,h-sniff,3,2,INK)
    f.box(53,h-1-sniff,2,1,'f49563')
    f.line(INK,1,(54,h+1),(54,h+5),(52,h+6),(50,h+5))
    f.line(INK,1,(54,h+5),(56,h+6),(57,h+5))
    f.dot(48,h+3,d)
    f.dot(46,h+4,d)
    f.line('67343d',1,(45,h+4),(40,h+5))
    f.line('67343d',1,(46,h+6),(42,h+8))
    if sleeping or (f.idle and f.i not in (0,1,14,15)) or f.i in (8,9):
        f.line(INK,2,(33,h-3),(36,h-2),(39,h-3))
    else:
        f.eye(36,h-3)
    f.oval(34,h+1,3,1,'fa805d')
    f.box(32,h+1,2,1,'ffb27a')
    # Paddle in a small oval under the cheek, then tuck the paw to rest.
    if sleeping:
        u,v=34,40
    elif f.idle:
        u,v=28,38+f.breathe
    else:
        u,v=28+round(4*cos(f.t)),38+round(2*sin(f.t))
    f.line(b,5,(29,y+1),(u,v))
    f.oval(u,v,4,2,b)
    for tip in (0,2):
        f.box(u+tip,v-1,1,2,d)
    # A loose leaf trails the rolling tangerine by a fraction of a beat.
    x=40+round((1 if sleeping else 2)*sin(f.t-.7))
    f.oval(x,h-15,5,5,'ec5218')
    f.oval(x-1,h-16,4,4,'ff9c23')
    f.box(x-3,h-18,3,1,'fff192')
    tip=h-21+round(sin(f.t-1.4))
    f.poly('6eaf40',(x,h-19),(x+2,tip),(x+6,tip-1),(x+4,h-19))
    f.line('c7ed70',1,(x+1,h-19),(x+4,tip))
    wake(f)


def otter(f):
    a,b,c,d='643c43','8d513a','bf7144','ffb574'
    y=35+f.breathe
    h=27+f.nod
    # A wave runs from the hips to the narrow tip of the tail.
    for j in range(16):
        radius=4-j//5
        u=20-j
        v=37-j*j/21+sin(f.t-j*.21)*j*(.16 if f.idle else .38)
        f.oval(u,v,radius,radius,b)
        f.dot(u,v-radius,d)
    f.oval(28,y,13,6,b)
    f.oval(29,y-2,12,5,c)
    f.line(d,2,(20,y-5),(26,y-7),(32,y-6))
    f.oval(44,h+2,13,11,b)
    for dx in [-10,10]:
        f.oval(44+dx,h-7,3,3,a)
        f.oval(44+dx,h-7,2,2,'ee9565')
    f.oval(44,h,12,10,c)
    f.line(d,2,(36,h-7),(41,h-10),(47,h-10))
    f.oval(45,h+6,11,6,'ffdda4')
    f.oval(46,h+4,8,5,CREAM)
    rub=round(8*max(0,-cos(f.t))) if f.idle else 0
    for x in (39,51):
        if rub>=5 or (not f.idle and f.i==11):
            f.line(INK,2,(x-2,h-1),(x,h-2),(x+2,h-1))
        else:
            f.eye(x,h-2)
    f.oval(46,h+2,3,2,INK)
    f.box(45,h+1,2,1,d)
    f.line(a,1,(46,h+3),(46,h+5),(44,h+6),(43,h+5))
    f.line(a,1,(46,h+5),(48,h+6),(49,h+5))
    for side in [-1,1]:
        f.oval(45+side*9,h+2,2,1,'f87d61')
        for j in (0,1):
            f.line(a,1,(46+side*5,h+4+j*2),(46+side*14,h+2+j*5+f.breathe))
        # Alternate swimming strokes, then bring both forepaws up to wash.
        u=45+side*9 if f.idle else 44+side*10+side*round(3*cos(f.t))
        v=h+11-rub if f.idle else y+1+side*round(3*sin(f.t))
        f.line(a,5,(45+side*7,38),(u,v))
        f.line(b,3,(45+side*7,38),(u,v))
        f.oval(u,v,4,3,a)
        f.oval(u,v-1,3,2,b)
        f.box(u-1,v-2,1,2,d)
        f.box(u+1,v-2,1,2,d)
    wake(f)


def egret(f):
    y=26+f.breathe
    a,b,c,d='8894c6','bac9e5','e4eff6','fffef6'
    wing=round(sin(f.t)*(5 if f.idle else 19))-(6 if f.idle else 0)
    u=24+round(cos(f.t)*3)
    # Long legs trail behind the tail, neck retracts in flight.
    for k in [0,2]:
        f.line('574263',1,(30,y+3),(11,y+6+k),(5,y+6+k+f.breathe))
        f.line('ffc744',1,(7,y+6+k+f.breathe),(4,y+6+k+f.breathe))
    f.poly(a,(29,y),(25,y+wing*.8),(34,y+wing),(43,y+wing*.75),(38,y))
    f.line(b,2,(33,y+wing),(40,y+wing*.78),(40,y+wing*.52))
    f.poly(c,(33,y-4),(14,y),(11,y+4),(27,y+6),(37,y+4))
    f.oval(31,y+2,11,6,b)
    f.oval(34,y,10,6,d)
    h=y-8+f.nod
    f.line(b,6,(39,y+2),(43,y+1),(40,h+4),(46,h))
    f.line(d,4,(38,y+1),(43,y),(40,h+3),(46,h-1))
    f.oval(48,h,6,4,d)
    f.line(c,2,(45,h-3),(37,h-2),(32,h))
    f.poly('ffa321',(52,h-1),(61,h+1),(52,h+1))
    f.eye(49,h-1,True,'ffe580')
    for j in range(5):
        x=u-13+j*2
        v=y+wing*(1-j*.14)
        f.poly(b,(36,y+2),(x+10,v),(x,v),(x+2,v+3),(22,y+5))
        f.line(c,2,(x+1,v),(32,y))
    f.poly(d,(38,y),(u+5,y+wing*.88),(u-9,y+wing),(25,y+4))
    f.line('d1deff',1,(u+3,y+wing*.68),(36,y))


def dragonfly(f):
    y=27+round((2 if f.idle else 1)*sin(f.t-.5))
    # Hold the wings open for a short glide, then catch up on the downstroke.
    beat=(0,1,2,3,4,4,4,4,5,6,8,10,11,12,14,15) if f.idle else range(16)
    for front in (False,True):
        phase=beat[f.i if front else f.i-2]*tau/16
        sweep=sin(phase)
        direction=1 if front else -1
        root=36 if front else 33
        reach=round((19 if front else 21)-3*sweep)
        height=round(15+(4 if front else 6)*sweep)
        for side in (-1,1):
            # A broad, rounded outer panel stays visible at the shallowest angle.
            x=root+direction*reach
            v=y+side*height
            mid=root+direction*(reach//2)
            k=y+side*round(height*.63)
            f.poly('80ccea',(root,y),(mid,k-side),(x,v-3*side),
                   (x+2*direction,v),(x,v+3*side),(mid,k+3*side))
            f.line('cffaff',3,(root,y),(mid,k+side),(x,v+side))
            f.line('f2ffff',1,(root,y),(mid,k+3*side),(x,v+3*side))
            f.line('5397ba',1,(mid,k-side),(mid+4*direction,k+3*side))
            f.oval(x,v,2,2,'ffbf45')
            f.box(x-1,v-1,2,2,'ffed83')
    f.line('a72846',4,(38,y),(22,y),(6,y+f.nod))
    f.line('ff7140',2,(38,y-1),(22,y-1),(6,y-1+f.nod))
    for i in range(5):
        f.box(8+i*4,y-1+round(f.nod*(4-i)/4),1,3,'ffbe41')
    f.oval(35,y,7,5,'b82443')
    f.oval(35,y-1,6,4,'f44238')
    f.box(33,y-4,4,2,'ff9652')
    f.oval(46,y-2,4,4,'195071')
    f.oval(47,y-3,2,2,'48ccde')
    f.oval(44,y+1,6,5,'ff7842')
    f.oval(42,y-1,5,5,'195071')
    f.oval(42,y-1,4,4,'36ccd2')
    f.oval(43,y-1,3,3,'143353')
    f.box(42,y-3,2,2,'ffffff')
    f.dot(44,y,'74f3e5')
    f.line(INK,1,(45,y+3),(46,y+4),(48,y+3))


def swan(f):
    a,b,c,d='8696c4','b5c9e4','e6f6fb','fffef4'
    y=34+f.breathe
    # Let the head dip towards the surface without bending the entire torso.
    lean=round((1-cos(f.t))*(5 if f.idle else 1))
    h=11+lean
    x=45+round(sin(f.t)*2)
    neck=[(41,y),(46,y-6),(44,h+11),(39,h+7),(39,h+2),(x,h)]
    f.line(b,8,*neck)
    f.line(d,5,*[(u+1,v-1) for u,v in neck])
    f.oval(x,h,6,5,d)
    f.line(c,1,(x,h-4),(x+3,h-4))
    f.poly('ff8539',(x+4,h),(x+12,h+4),(x+11,h+6),(x+4,h+4))
    f.line('d94d30',1,(x+6,h+4),(x+11,h+5))
    f.oval(x+5,h+1,2,2,INK)
    f.eye(x+1,h,True)
    f.oval(28,y,20,8,b)
    f.oval(29,y-2,19,7,d)
    f.poly(c,(24,y),(7,y-10),(5,y-6),(12,y+4),(19,y+6))
    lift=round(3*sin(f.t-.9))
    for j in range(5):
        u=12+j*4
        v=y-16+lift+j
        f.poly(b,(u,v),(u+9,v+2),(37,y+2),(21,y+6),(u+3,v+10))
        f.poly(d,(u,v-1),(u+7,v+1),(36,y-1),(21,y+5),(u+2,v+10))
        f.line('c0d3eb',1,(u+2,v+2),(u+4,v+8),(26,y+3))
    f.line(c,2,(36,y-6),(39,y-1),(34,y+3))
    wake(f)


def beaver(f):
    a,b,c,d='5c3144','864139','ae5d35','e89345'
    y=35+f.breathe
    h=y-8+f.nod
    # A crosshatched paddle tail and the sprig it carries.
    v=y-6+round(6*sin(f.t))
    f.oval(11,v,8,5,a)
    f.line(a,6,(10,v),(22,y+3))
    for x in (6,10,14):
        f.line('a5685c',1,(x,v-3),(x+3,v+2))
        f.line('a5685c',1,(x+3,v-3),(x,v+2))
    f.oval(28,y,15,7,b)
    f.oval(29,y-1,14,7,c)
    f.line(d,2,(17,y-4),(24,y-8),(33,y-7))
    f.oval(41,h,12,10,c)
    for x in (32,47):
        f.oval(x,h-8,3,4,b)
        f.oval(x,h-8,2,2,'ec966a')
    f.oval(42,h+2,12,9,d)
    f.oval(43,h+5,6,4,'ffca84')
    f.oval(50,h+5,6,4,'ffca84')
    f.eye(41,h-1)
    f.oval(47,h+2,3,2,INK)
    f.box(46,h+1,2,1,'d69e93')
    f.oval(36,h+3,2,1,'df674e')
    end=h+1+round(2*cos(f.t))
    f.line('623631',3,(34,h+11),(48,h+7),(59,end))
    f.line('efaa4a',1,(34,h+10),(48,h+6),(59,end-1))
    f.poly('26a352',(55,end+2),(52,end-6),(57,end-5),(59,end))
    f.line('bcf269',1,(54,end-4),(56,end))
    for x in (45,48):
        f.box(x,h+5,2,4,CREAM)
    f.oval(36,y+2,4,3,b)
    f.box(35,y,3,1,d)
    wake(f)


def kingfisher(f):
    a,b,c,d='103972','1764a1','159acf','68f5e6'
    y=27+f.breathe
    wing=round(sin(f.t)*(6 if f.idle else 19))
    q=round(cos(f.t)*4)
    f.poly(a,(26,y+3),(22,y+wing),(32,y+wing),(38,y+1))
    f.poly(c,(20,y+5),(5,y+5+f.nod),(5,y+10+f.nod),(20,y+10))
    f.line(a,2,(5,y+10+f.nod),(21,y+9))
    f.oval(26,y+1,13,10,b)
    f.oval(29,y+4,12,8,'df551a')
    f.oval(32,y+2,9,8,'ff9823')
    f.oval(35,y,6,6,CREAM)
    f.line('ff9568',2,(28,y+12),(23,y+11))
    h=y-5+f.nod
    f.oval(37,h,10,9,b)
    f.oval(37,h-3,10,6,c)
    f.line(d,2,(30,h-8),(39,h-9),(46,h-5))
    for i in range(4):
        f.box(29+i*4,h-5,2,2,d)
    f.poly('fc7223',(27,h+1),(37,h-1),(40,h+4),(34,h+7),(29,h+5))
    f.line(CREAM,2,(36,h+5),(42,h+3))
    f.poly(INK,(43,h-2),(60,h-1),(43,h+3))
    f.line('e97948',1,(45,h+2),(58,h-1))
    f.eye(40,h-1,True)
    for i in range(4):
        u=12+i*3+q
        v=y+wing*(1-i*.1)
        f.poly(a,(30,y),(u-4,v),(u+2,v),(29,y+6))
        f.line(b,2,(u-1,v),(29,y))
    f.poly(c,(31,y),(18+q,y+wing*.85),(11+q,y+wing),(22,y+4))
    f.line(d,2,(16+q,y+wing*.8),(30,y))
    for i in range(3):
        f.box(19+q+i*3,y+wing*(.65-i*.1)+2,2,1,'9cfff6')


def alligator(f):
    a,b,c,d='185049','327b47','84be43','d9e95d'
    y=36+f.breathe
    t=y-4+round(4*sin(f.t))
    f.poly(b,(23,y+6),(8,y+4),(3,t),(4,t-7),(10,t-2),(22,y-3))
    f.line(d,2,(4,t-6),(11,t-1),(18,y))
    f.oval(24,y,16,6,b)
    f.oval(24,y-2,14,5,c)
    for j in range(5):
        x=13+4*j
        v=y-6+abs(j-2)
        f.poly(a,(x-3,v+2),(x,v-4),(x+3,v+2))
        f.line(d,1,(x,v-3),(x+2,v+1))
        f.box(x-2,y+1+j%2*2,3,2,b)
    f.oval(39,y-2,11,8,c)
    # The lower jaw stays right at the waterline during a yawn.
    gape=round(12*max(0,sin(f.t))**2) if f.idle else 0
    f.oval(46,y+3,14,3,'ffdf7a')
    f.poly('9d3450',(36,y),(58,y-2-gape),(58,y+2),(42,y+3))
    f.line('ff8a7c',2,(44,y+1),(55,y+1))
    for j in range(4):
        u=42+j*5
        v=y-2-gape*(u-36)/22
        f.poly(CREAM,(u-2,v),(u+1,v),(u,v+4))
    f.poly(c,(34,y-7),(58,y-7-gape),(60,y-3-gape),(42,y-1),(35,y))
    f.line(d,2,(39,y-7),(57,y-7-gape))
    f.oval(57,y-7-gape,3,2,c)
    f.box(57,y-8-gape,2,2,a)
    for x in (41,34):
        f.oval(x,y-9,5,6,b)
        f.oval(x,y-10,4,5,c)
        f.eye(x,y-10,True,'fff8ae')
    f.oval(32,y-4,2,1,'f0a448')
    f.line(a,1,(36,y),(39,y+2),(51,y+2))
    wake(f)


def pelican(f):
    a,b,c,d='535078','999ac4','ffded1','fff9e6'
    y=34+f.breathe
    # Hinge the pouch below a long, rigid upper bill.
    dip=round(7*(1-cos(f.t))) if f.idle else f.nod
    h=14+dip
    x=35+round(2*sin(f.t))
    neck=[(32,y),(37,y-6),(x-4,h+6),(x,h)]
    f.line(b,10,*neck)
    f.line(d,7,*[(u+1,v-1) for u,v in neck])
    f.oval(25,y,17,8,c)
    f.oval(25,y-2,16,7,d)
    f.poly(a,(30,y),(9,y-4),(4,y-9+f.nod),(6,y+2),(15,y+5))
    f.oval(21,y-2,12,6,b)
    f.oval(24,y-3,11,6,c)
    for j in range(4):
        f.line(d,2,(23+j*3,y-6),(14+j*4,y-2),(12+j*4,y+1))
    f.poly(c,(x,h-5),(x-13,h-7+f.breathe),(x-10,h-3),(x-14,h-2),(x-5,h+2))
    f.oval(x,h,8,7,d)
    f.oval(x+2,h,5,4,'feb175')
    v=h+4+round(dip*.46)
    f.poly('db5736',(x,h+3),(59,v),(53,v+4),(x+7,h+13),(x+2,h+11))
    f.poly('ff9041',(x+1,h+4),(58,v),(53,v+3),(x+7,h+11),(x+3,h+10))
    f.line('ffcf5a',2,(x+4,h+6),(x+7,h+9),(x+12,h+8))
    f.poly('ffbd36',(x+5,h-2),(59,v-2),(60,v+2),(57,v),(x+2,h+3))
    f.line('fff5a5',1,(x+7,h-1),(58,v-2))
    f.line('ae4134',1,(x+2,h+3),(57,v))
    f.eye(x+2,h-1,True,'85e2e4')
    wake(f)


def hippo(f):
    a,b,c,d='4f4069','856087','af80a0','edacca'
    y=33+f.breathe
    h=24+f.nod
    f.oval(24,y,19,8,a)
    f.oval(25,y-2,18,8,b)
    f.line(c,2,(10,y-7),(17,y-10),(28,y-10))
    f.oval(38,h+4,16,13,b)
    for j,x in enumerate((26-f.ear,46+f.breathe)):
        f.oval(x,h-9,4,5,a)
        f.oval(x,h-10,3,3,'f0959a')
        f.oval(x+1,h-10,2,2,'b45673')
    f.oval(38,h+1,14,10,c)
    f.line(d,2,(30,h-6),(36,h-9),(42,h-8))
    for x in (35,48):
        f.oval(x,h-3,5,5,c)
        f.eye(x,h-3,True)
    f.oval(45,36,15,5,a)
    f.oval(46,36,13,4,'8c405d')
    y=h+6-(round(4*max(0,sin(f.t))) if f.idle else 0)
    for x in (37,52):
        f.oval(x,y+7,2,3,CREAM)
    f.oval(46,y,15,7,'b46180')
    f.oval(46,y-1,15,6,'e9969f')
    for x in (43,55):
        f.oval(x,y-4,3,3,'e9969f')
        f.oval(x,y-4,1,2,a)
    f.line(d,2,(34,y-4),(39,y-6))
    f.oval(29,h+2,3,2,'f08c95')
    wake(f)


def flamingo(f):
    a,b,c,d='60243c','dc3253','ff7291','ffc7ba'
    y=27+f.breathe
    f.wings(28,y,18,(a,b,c),True)
    for j in (0,1):
        tip=y+2+j*4+round(2*sin(f.t+j))
        f.line(b,2,(25,y+2),(14,tip-2),(4,tip))
        f.line(a,1,(6,tip),(2,tip+j))
    f.oval(27,y,11,6,b)
    f.oval(28,y-2,11,5,c)
    h=y-7+f.nod
    # A folded neck and a two-tone downturned bill.
    neck=[(34,y),(42,y+1),(45,y-2),(43,h-2),(48,h-5),(52,h-5)]
    f.line(c,5,*neck)
    f.line(d,2,*[(x,v-2) for x,v in neck])
    f.oval(52,h-4,6,5,d)
    f.line(c,2,(48,h-8),(54,h-9))
    f.poly('fff5dc',(54,h-4),(59,h-3),(61,h+2),(56,h+5),(53,h+1))
    f.poly(INK,(58,h),(61,h+2),(59,h+6),(55,h+7),(56,h+3))
    f.eye(52,h-4,True)
    f.wings(28,y,18,(INK,b,c))
    f.line(d,2,(25,y-3),(30,y-4),(34,y-2))


def platypus(f):
    a,b,c,d='553048','88423a','b66236','ec9c51'
    y=35+f.breathe
    v=31+round(4*sin(f.t))
    f.poly(a,(24,y-3),(11,v-5),(4,v-4),(3,v+1),(7,v+5),(24,y+5))
    f.line(b,3,(6,v-2),(13,v),(20,y))
    f.oval(29,y,16,7,b)
    f.oval(28,y-2,15,6,c)
    f.line(d,2,(17,y-5),(24,y-8),(31,y-8))
    h=26+f.nod
    f.oval(40,h+2,11,10,b)
    f.oval(40,h,10,8,c)
    f.line(d,2,(34,h-6),(39,h-8),(44,h-7))
    f.oval(40,h+4,7,4,'ffcd78')
    f.oval(50,h+5,11,5,'4d4664')
    f.oval(51,h+4,10,4,'89809b')
    f.line('cab3b5',2,(45,h+2),(49,h),(56,h+1))
    f.line(a,1,(47,h+6),(56,h+7),(60,h+6))
    f.box(55,h+2,2,1,a)
    f.eye(40,h-1,False,'ffe4aa')
    f.oval(34,h+2,2,1,'df715a')
    u=29+round(5*cos(f.t))
    f.poly('d67b43',(32,36),(u-4,38),(u-6,43),(u,41),(u+3,43),(u+4,38))
    wake(f)


def bullfrog(f):
    a,b,c,d='275449','528339','92b839','dbe953'
    y=34+f.breathe
    h=25+f.nod
    kick=round(5*cos(f.t)) if not f.idle else f.breathe
    f.oval(28,y,15,8,a)
    f.oval(25,y-3,14,8,b)
    f.line(c,2,(14,y-6),(21,y-11),(29,y-10))
    f.line(b,4,(21,y+4),(14,y+4),(10+kick,y))
    for j in range(3):
        f.line(c,2,(10+kick,y),(8+kick,y-4+j*3))
    f.oval(20,y,8,7,c)
    for x,v in [(16,-1),(19,-4),(24,-1),(22,3)]:
        f.oval(x,y+v,1,1,b)
    f.oval(40,h+4,14,10,b)
    # An inflated throat sac settles back down between calls.
    r=round((1+sin(f.t))*(3 if f.idle else 1))
    throat=min(h+9,37-r)
    f.oval(45,throat,8+r,5+r,'d58432')
    f.oval(46,throat-1,7+r,5+r,'ffcb3e')
    f.oval(49+r,throat+2,3,2,CREAM)
    f.oval(41,h,15,8,c)
    for x in (35,48):
        f.oval(x,h-5,6,7,c)
        f.oval(x,h-6,5,5,'ffcc49')
        f.eye(x+1,h-6)
    f.line(a,1,(32,h+2),(39,h+5),(51,h+5),(55,h+3))
    f.box(52,h,2,1,a)
    f.oval(32,h,2,1,'ffa45b')
    f.line(c,4,(32,h+5),(30,36),(35+f.nod,40))
    f.box(33+f.nod,40,7,2,d)
    wake(f)


def firefly(f):
    a,b,c,d='302854','544179','56b8ce','b3f7e3'
    y=27+f.breathe
    pulse=(1+sin(f.t-.6))/2
    tip=round(y+6+3*cos(f.t))
    u=round(19+sin(f.t)*4)
    v=y-(9 if f.idle else 12)-round((5 if f.idle else 10)*cos(f.t))
    f.poly(c,(32,y),(u+3,v+1),(u+5,v-1),(u+13,v),(38,y))
    for x in [32,39]:
        f.line(a,2,(x,y+3),(x-1,y+10),(x+3+f.nod,y+12))
    f.oval(28,y+2,13,7,a)
    f.oval(18,tip,8,7,'f08c33' if pulse<.4 else 'ffd138')
    f.oval(17,tip,6,5,'ffcf34' if pulse<.4 else 'fff966')
    f.oval(15,tip-1,2+round(pulse*2),2+round(pulse*2),CREAM)
    f.line(b,3,(27,y-3),(29,y+2),(29,y+8))
    f.oval(36,y,7,8,'ee5735')
    for j in (0,1):
        x=45+10*j+f.nod
        f.line(a,1,(44+j*4,y-5),(x-2,y-15),(x,y-17))
        f.oval(x,y-17,2,2,'ffb835')
    f.oval(46,y-2,10,9,a)
    f.oval(46,y-4,9,7,b)
    f.eye(50,y-4,False,d)
    f.box(44,y,4,2,'ff8289')
    f.poly(c,(35,y-1),(u-8,v),(u-12,v+4),(u-10,v+9),(20,y+4),(32,y+3))
    f.line(d,2,(u-10,v+4),(u-8,v+1),(33,y))
    f.line(b,1,(u-7,v+6),(31,y+1))
    if pulse>.4:
        def glow(draw):
            for x,h in [(6,tip-6),(11,tip+10),(24,tip+10)]:
                r=1+round((pulse-.4)*2)
                draw.line((x-r,h,x+r,h),'#ffcd34')
                draw.line((x,h-r,x,h+r),'#fffd97')
        f.overlays.append(glow)


def grebe(f):
    a,b,c,d='2a213a','623749','cb5b2b','ff9f45'
    y=34+f.breathe
    h=17+f.nod
    f.poly(b,(28,y-7),(9,y-5),(6,y+1),(18,y+6),(33,y+5))
    f.oval(28,y,18,8,'c0b1b1')
    f.oval(33,y-1,14,8,CREAM)
    f.line(a,9,(37,y),(40,h+6),(43,h))
    f.line(CREAM,6,(41,y),(44,h+7),(44,h))
    for j in range(4):
        f.poly(a,(44,h-2),(30+j*4,h-10-j%2*2+f.breathe),(34+j*4,h-10),(49,h-3))
    f.oval(41,h+1,10,9,a)
    f.oval(42,h+1,9,7,c)
    f.oval(45,h-2,8,5,a)
    f.oval(46,h+1,7,5,CREAM)
    f.poly('ed8c64',(51,h),(61,h-2),(57,h+2),(50,h+3))
    f.eye(47,h,True,'ef6440')
    f.line(d,1,(35,h-1),(34,h+3),(37,h+6))
    # A striped chick rides just above the folded wing.
    v=y-14+round(2*cos(f.t))
    f.oval(18,v+5,8,6,a)
    f.oval(18,v,6,6,CREAM)
    f.line(a,2,(13,v),(17,v-3),(19,v-6))
    f.line(a,2,(13,v+3),(17,v+1),(17,v+4),(20,v+6))
    f.poly('ff9551',(23,v),(27,v+1),(23,v+2))
    f.eye(21,v-1,True)
    f.oval(22,y-1,14,6,b)
    f.line('ab775a',2,(11,y-3),(18,y-7),(29,y-6),(34,y-4))
    for j in range(3):
        f.line('d29466',1,(14+j*5,y+1),(17+j*5,y-2))
    wake(f)


def ibis(f):
    a,b,c,d='402041','b72445','fe4637','ff9171'
    y=28+f.breathe
    f.wings(27,y,19,(a,b,c),True)
    for j in (0,1):
        v=y+2+j*3+round(2*sin(f.t+j))
        f.line('e23c60',2,(26,y+2),(13,v-1),(4,v))
        f.box(2,v,4,1,a)
    f.poly(b,(11,y+2),(18,y-3),(27,y+5),(15,y+5))
    f.oval(28,y,12,7,b)
    f.oval(29,y-2,12,6,c)
    h=y-7+f.nod
    neck=[(35,y),(40,y-2),(41,h+1),(45,h)]
    f.line(c,7,*neck)
    f.line(d,2,*[(x-1,v-3) for x,v in neck])
    f.oval(45,h,6,6,c)
    f.line(d,2,(41,h-5),(46,h-6),(49,h-4))
    f.poly(a,(48,h),(53,h),(58,h+4),(61,h+11),(56,h+6),(49,h+3))
    f.eye(46,h-1,True)
    f.wings(27,y,19,(a,c,d))
    f.line(d,2,(25,y-4),(32,y-4),(36,y-2))


def coot(f):
    a,b,c,d='24203e','393657','5a587a','807e9f'
    y=33+f.breathe
    h=22+f.nod
    x=42+round((1 if f.idle else 3)*cos(f.t))
    f.poly(a,(24,y),(10,y-9+f.ear),(9,y-2),(15,y+5))
    f.oval(29,y,18,9,b)
    f.oval(29,y-2,16,7,c)
    f.oval(26,y,13,6,b)
    f.line(d,2,(15,y-4),(22,y-7),(29,y-6))
    for j in range(3):
        f.line(c,2,(16+j*5,y+2),(21+j*5,y-2))
    f.oval(40,y-3,9,9,a)
    f.oval(x,h,10,10,a)
    f.oval(x,h-2,9,8,'312c4e')
    f.line(c,2,(x-8,h-5),(x-3,h-10),(x+2,h-10))
    f.oval(x+7,h-5,4,7,'fffced')
    f.poly(CREAM,(x+6,h),(x+11,h),(x+16,h+3),(x+9,h+5),(x+6,h+3))
    f.line('c9a9ae',1,(x+9,h+3),(x+14,h+3))
    f.oval(x+1,h-1,3,4,'ff542e')
    f.eye(x+1,h-1,True)
    wake(f)


def softshell(f):
    a,b,c,d='384146','56644b','8c9448','c9ca72'
    y=35+f.breathe
    h=29+f.nod
    x=47+round(3*cos(f.t))
    f.line(b,9,(32,y),(41,y-1),(x,h))
    f.line('ebc872',4,(38,y+2),(45,y+1),(x+4,h+2))
    f.oval(24,y,18,7,a)
    f.oval(23,y-2,17,8,b)
    f.oval(23,y-5,13,6,c)
    f.line(d,2,(11,y-8),(19,y-11),(26,y-11))
    for u,v in [(12,-4),(17,-7),(24,-4),(31,-6),(35,-2)]:
        f.oval(u,y+v,3,2,b)
        f.oval(u,y+v,1,1,a)
    f.line(d,2,(7,y+1),(19,y+4),(31,y+3),(39,y+1))
    u=28+round(6*cos(f.t))
    f.poly(c,(33,y+2),(u-6,40),(u-5,42),(u,41),(u+2,42),(u+6,39))
    f.oval(x,h,8,6,c)
    f.oval(x+2,h+3,7,3,'f5cf7d')
    f.line(d,3,(x+4,h),(x+10,h-2-f.breathe))
    f.box(x+9,h-3-f.breathe,3,2,a)
    f.line(a,1,(x+1,h+2),(x+4,h+3),(x+8,h+2))
    f.eye(x+1,h-2,True,d)
    f.box(x-5,h+1,3,2,'df863d')
    wake(f)


def watersnake(f):
    a,b,c,d='26354a','1c736f','38b093','a0ecaa'
    # The travelling wave rolls along the back even as the head rises.
    posture=round(4*sin(f.t)) if f.idle else f.breathe
    wave=[]
    for j in range(40):
        amp=min(j/6,1)*(2 if f.idle else 4)
        wave.append((5+j,35+amp*sin(f.t-j*.31)))
    for j,(x,v) in enumerate(wave):
        k=min(4,1+j//4)
        f.oval(x,v,k,k,b)
        f.oval(x,v-1,k-1,k-1,c if j%8>2 else a)
        f.dot(x,v-k,d)
    h=23+posture
    f.line(b,9,wave[-5],(44,34),(40,h+5),(45,h))
    f.line('ffcf71',4,(42,36),(48,34),(44,h+6),(47,h))
    f.oval(47,h,9,7,b)
    f.oval(48,h-2,8,6,c)
    f.oval(50,h+3,7,3,'ffe398')
    f.line(d,2,(41,h-5),(45,h-8),(51,h-8))
    f.eye(49,h-2,True,'ffdb53')
    f.dot(55,h,a)
    f.line(a,1,(49,h+2),(52,h+3),(56,h+2))
    if f.i in (2,3,4,5,11,12):
        f.line('ee4764',1,(56,h+3),(59,h+4),(61,h+3))
        f.line('ee4764',1,(59,h+4),(61,h+5))
    wake(f)


if __name__ == '__main__':
    render(mallard,capybara,otter,egret,dragonfly,swan,beaver,kingfisher,alligator,pelican)
    render(hippo,flamingo,platypus,bullfrog,firefly)
    render(grebe,ibis,coot,softshell,watersnake)
