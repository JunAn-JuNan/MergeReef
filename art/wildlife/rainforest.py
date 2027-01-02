"""A canopy of wings, a red-eyed tree frog and a spotted jaguar."""
from math import sin, cos, tau
from studio import INK, CREAM, render


def toucan(f):
    a,b,c='252341','383462','464e83'
    y=28+f.breathe
    wing=round(sin(f.t)*(5 if f.idle else 17))-(6 if f.idle else 0)
    u=24+round(5*cos(f.t))
    f.poly(a,(22,y),(26,y+wing*.5),(30,y+wing),(37,y+wing),(35,y+2))
    f.poly(b,(20,y),(6,y+2),(3,y+12+f.nod),(21,y+8))
    f.line('df394b',3,(14,y+8),(23,y+8))
    f.oval(25,y+2,13,10,a)
    f.oval(33,y-4,10,10,a)
    f.oval(34,y,9,8,CREAM)
    f.oval(30,y+5,7,4,'ffd134')
    f.oval(33,y-6,5,5,'20cfe5')
    f.eye(33,y-6)
    f.poly('f5712d',(39,y-12),(49,y-12),(57,y-9),(60,y-5),
           (59,y+2),(56,y+4),(53,y),(42,y+1),(39,y-2))
    f.poly('ffbd19',(40,y-12),(50,y-12),(58,y-8),(57,y-4),(41,y-4))
    f.line('fff28c',2,(42,y-11),(50,y-11),(55,y-9))
    f.poly(a,(55,y-8),(59,y-7),(60,y-3),(58,y+3),(54,y+1),(53,y-4))
    f.line('c43932',1,(41,y-3),(54,y-3))
    f.poly(c,(31,y),(u+1,y+wing*.95),(u-14,y+wing),(u-12,y+wing*.5),(19,y+5))
    for i in range(4):
        v=y+wing*(1-i*.2)
        f.poly(b,(31,y+2),(u+4,v),(u-14+i*2,v),(u-9+i,v+3),(20,y+6))
        f.line(a,1,(u-12+i*2,v+2),(23+i,v*.5+y*.5))
    f.line('667aaf',2,(u+1,y+wing*.81),(29,y-2))


def macaw(f):
    a,b,c,d='82314d','c02b47','fb4542','ff7953'
    y=26+f.breathe
    up=round(sin(f.t)*(4 if f.idle else 19))-(5 if f.idle else 0)
    u=24+round(6*cos(f.t))
    f.poly(a,(29,y+4),(26,y+up*.72),(30,y+up),(39,y+up),(42,y))
    f.line('1a89c4',3,(26,y+up*.72),(30,y+up),(39,y+up))
    f.line('ffbd2e',3,(31,y+up*.52),(40,y+up*.6))
    f.poly('173b8a',(34,y+5),(4,y+15+f.nod),(18,y+8),(31,y))
    f.poly(c,(33,y+6),(5,y+18+f.nod),(23,y+8),(32,y+1))
    f.oval(35,y+3,12,9,b)
    f.oval(40,y,10,9,c)
    f.oval(46,y-5,9,10,c)
    f.line(d,2,(40,y-12),(45,y-15),(50,y-14))
    f.oval(48,y-4,7,6,CREAM)
    f.line('f2755d',1,(42,y-3),(45,y-2))
    f.line('f2755d',1,(43,y),(46,y+1))
    f.eye(48,y-5)
    f.poly(INK,(53,y-6),(58,y-5),(60,y),(55,y+5),(52,y+3))
    f.poly('f7d799',(54,y-8),(59,y-5),(60,y),(58,y+2),(57,y-1),(52,y-2))
    f.poly(c,(39,y),(u+6,y+up*.68),(u-7,y+up),(u-14,y+up),
           (u-7,y+up*.53),(24,y+5))
    for i in range(5):
        v=y+up*(1-i*.16)
        x=u-13+i*2
        f.poly('1a559b',(x,v),(x+8,v),(32,y+3),(23,y+4),(x+3,v+3))
        f.line('10adcf',2,(x+2,v),(25+i,y+up*.39))
    f.poly('ffce33',(37,y),(u+4,y+up*.65),(u-4,y+up*.77),(25,y+4),(32,y+5))
    f.poly(c,(39,y),(u+7,y+up*.57),(u+1,y+up*.65),(28,y+3),(35,y+5))
    f.line(d,2,(u+7,y+up*.52),(37,y))


def morpho(f):
    y=26+round(2*sin(f.t))
    # Near and far wings have different foreshortening as they fold.
    for k in [-1,1]:
        opening=.24+.76*(.5+sin(f.t+k*.32)*.5)
        dx=round(k*(7+opening*8))
        h=round((11 if f.idle else 19)*opening)+3
        x=30+dx
        f.oval(x,y+4,10,max(3,h*.58),'203461')
        f.oval(x,y+4,8,max(2,h*.48),'1d77d7')
        f.oval(x,y+4,5,max(1,h*.37),'4addfa')
        f.poly('242b5e',(30,y+4),(x-k*7,y-h+2),(x+k*10,y-h),
               (x+k*12,y-h+4),(x+k*6,y-1))
        f.poly('2686df',(30,y+2),(x-k*6,y-h+5),(x+k*8,y-h+2),(x+k*5,y-3))
        f.poly('48edff',(30,y),(x-k*5,y-h+6),(x+k*4,y-h+4),(x+1,y-3))
        for j in range(3):
            f.line('334797',1,(30,y+3),(x+(j-1)*6,y-h+3))
            f.box(x+k*(9-j*2),y-h+2+j*3,2,1,CREAM)
        f.oval(x+k*5,y+6,2,2,'30255e')
        f.dot(x+k*5,y+5,'cfc3ff')
    f.oval(32,y+2,3,8,INK)
    f.line('61316c',2,(32,y-2),(32,y+6))
    f.oval(34,y-5,3,3,INK)
    f.line(INK,1,(34,y-6),(42,y-13),(45,y-13))
    f.line(INK,1,(34,y-6),(34,y-16),(37,y-17))
    f.dot(35,y-6,CREAM)


def treefrog(f):
    q=f.hop
    y=40+f.breathe-round(q*16)
    h=y-6+f.nod
    a,b,c,d='1a7870','4fbd4a','a2df3d','e0fa64'
    # The hind legs unfold backwards during launch and tuck for landing.
    for k in [-1,1]:
        u=24+k*5-round(q*12)
        v=51-round(q*9)
        f.line(a,5,(28,y+2),(u+3,y+7),(u,v-2))
        for j in [-1,0,1]:
            f.line('ff8b23',2,(u,v-2),(u+j*4,v))
            f.oval(u+j*4,v,1,1,'ffb32b')
    f.oval(30,y,13,9,b)
    f.oval(34,y+3,10,6,'ffe97e')
    f.oval(23,y+2,7,6,c)
    f.line('288948',2,(18,y+3),(23,y-1),(28,y))
    x=38+round(4*q)
    f.oval(x,h,11,7,c)
    f.oval(x+2,h+3,9,4,CREAM)
    f.oval(x-5,h-5,6,7,b)
    f.oval(x-5,h-5,5,5,'fd4927')
    f.eye(x-5,h-5)
    f.oval(x+5,h-5,5,6,c)
    f.oval(x+5,h-5,4,5,'fd4927')
    f.eye(x+5,h-5)
    f.line(a,1,(x-2,h+1),(x+1,h+3),(x+6,h+3),(x+10,h+1))
    f.dot(x+2,h,a)
    f.dot(x+5,h,a)
    u,v=40+round(q*12),51-round(q*19)
    f.line(c,4,(34,y+1),(36,y+7),(u,v-1))
    f.line(d,1,(35,y+2),(37,y+7),(u,v-1))
    for j in [-1,0,1]:
        f.line('ff9621',2,(u,v-2),(u+j*4,v))
        f.oval(u+j*4,v,1,1,'ffad33')


def jaguar(f):
    a,b,c,d='b65928','e28c31','ffb536','ffe386'
    y=35+f.bob
    h=y-4+f.nod
    f.legs(True,(22,41),y+4,5,5,(a,b,d))
    t=round(18+8*sin(f.t))
    mid=round((t+y)*.5)
    f.line(c,4,(22,y+2),(15,y+4),(10,y+2),(7,mid),(10,t))
    f.line(INK,4,(9,t+2),(11,t-2))
    f.line('57313c',4,(7,mid),(7,mid+2))
    f.oval(30,y+1,15,8,b)
    f.oval(30,y-1,14,7,c)
    f.oval(32,y+5,11,4,CREAM)
    f.legs(False,(22,39),y+5,5,5,(a,c,d),CREAM,True)
    for x,v in [(19,-1),(24,-5),(26,1),(33,-3),(36,3),(23,7),(40,7)]:
        f.oval(x,y+v,2,2,'53303a')
        f.dot(x,y+v,'ed8431')
    f.oval(41,h-7,4,5,INK)
    f.oval(41,h-7,2,3,'f78978')
    f.oval(52,h-7,3,4,INK)
    f.oval(47,h,10,9,c)
    f.oval(51,h+4,8,5,CREAM)
    f.oval(41,h+2,2,2,'543137')
    f.oval(44,h-4,1,2,'543137')
    f.box(47,h-8,2,3,'543137')
    f.box(52,h-7,2,3,'543137')
    f.eye(50,h-1)
    f.poly('482136',(54,h+1),(59,h+1),(56,h+4))
    f.line(a,1,(56,h+4),(54,h+5),(51,h+5))
    f.dot(49,h+3,a)
    f.dot(48,h+5,a)


def tapir(f):
    y=31+f.bob
    h=y+f.nod
    a,b,c,d='302842','413955','655773','9590ae'
    f.legs(True,(15,35),y+5,5,5,(a,b,c))
    f.line(a,3,(11,y-3),(6,y+1),(5,y+5+f.breathe))
    f.oval(25,y,18,12,b)
    f.oval(21,y-1,14,13,c)
    f.line(d,2,(13,y-11),(21,y-14),(31,y-12))
    f.legs(False,(15,35),y+4,5,5,(a,b,c),a)
    f.poly('c0bedc',(9,y-4),(12,y-10),(19,y-13),(32,y-11),(29,y+3),
           (31,y+11),(22,y+12),(18,y+6),(12,y+4))
    f.poly('fff5df',(9,y-6),(15,y-12),(23,y-14),(32,y-11),(29,y+2),(27,y+8),
           (20,y+5),(15,y+1),(9,y))
    f.oval(41,h,12,10,b)
    f.oval(43,h,11,9,c)
    for u in (36,44):
        f.oval(u+f.ear,h-10,4,5,CREAM)
        f.oval(u+f.ear,h-9,4,5,b)
        f.oval(u+f.ear,h-9,2,3,'d9878a')
    f.line(d,2,(43,h-8),(49,h-7),(52,h-4))
    lift=round((7 if f.idle else 3)*sin(f.t-.2))
    f.poly(c,(47,h-6),(54,h-2),(59,h+9+lift),(54,h+11+lift),
           (50,h+7),(45,h+7))
    f.line(b,2,(46,h+6),(50,h+6),(54,h+11+lift))
    f.line(d,2,(54,h),(58,h+7+lift))
    f.oval(56,h+10+lift,3,2,a)
    f.dot(57,h+9+lift,'ffad9a')
    f.eye(46,h-1,False,'917491')
    f.box(40,h+3,4,2,'d98688')


def chameleon(f):
    a,b,c,d='226779','2eaf7c','89d74c','ffeb65'
    y=39+f.bob
    f.legs(True,(24,40),y+2,3,3,(a,b,d))
    # A tightly coiling tail changes radius as the hind foot lands.
    points=[]
    for i in range(48):
        t=i*.19
        r=(11-8*i/48)*(1+.10*cos(f.t+i*.1))
        points.append((15+r*cos(t),y-1+r*.84*sin(t)))
    f.line(a,5,*points)
    f.line(c,3,*points)
    f.line(d,1,*points[:32])
    f.oval(31,y,13,7,b)
    f.oval(31,y-3,12,8,c)
    for i in range(6):
        x=19+i*4
        v=y-10+abs(30-x)*.36
        f.poly('00938c',(x,v+2),(x+2,v-4),(x+4,v))
        f.line(['fa8627','f8cd34','25a892'][(i+int(f.idle and f.i>=8))%3],2,
               (x+1,v+1),(x+3,y-4),(x+1,y))
    f.line(d,2,(23,y+2),(29,y+5),(39,y+4))
    f.legs(False,(24,39),y+3,3,3,(a,b,d),d,True)
    h=y-5+f.nod
    f.poly('229dae',(37,h+4),(36,h-12),(40,h-13),(48,h-8),(54,h+2),(52,h+5))
    f.oval(45,h,9,8,c)
    f.oval(47,h+3,8,4,d)
    f.oval(46,h-3,6,6,a)
    f.oval(46,h-3,5,5,'ffbd25')
    f.oval(46,h-3,4,4,CREAM)
    f.eye(47+round(cos(f.t)),h-3+round(sin(f.t)),True)
    f.line(a,1,(54,h+4),(49,h+5),(45,h+4))
    if f.idle and 4<=f.i<9:
        u=55+round(5*sin((f.i-4)*.78))
        f.line('ef4479',2,(52,h+4),(u,h+2))
        f.oval(u,h+2,1,1,'ff7993')


def hummingbird(f):
    a,b,c,d='163d66','04767a','13c996','b9f5a8'
    y=28+f.breathe
    q=sin(f.t)
    wing=(18 if not f.idle else 13)*q
    tip=15+round(7*cos(f.t))
    f.poly(a,(27,y+1),(28,y-4+wing),(38,y-4+wing),(34,y+2))
    f.line('6094d9',2,(32,y),(35,y-4+wing))
    # The two outer tail feathers flare on the upstroke.
    for i in [0,1]:
        v=y+9+i*(5+f.breathe)
        f.poly(a,(28,y+3),(5+i*6,v),(4+i*6,v+4),(21,v-1),(30,y+7))
        f.line('348fd1',2,(7+i*6,v+1),(24,y+6))
    f.oval(29,y+1,12,7,b)
    f.oval(31,y,11,6,c)
    f.poly(CREAM,(24,y+8),(33,y+1),(42,y-4),(41,y+3),(34,y+8))
    x=40+f.breathe
    h=y-6+f.nod
    f.oval(x,h,8,8,b)
    f.oval(x,h-2,7,6,c)
    f.line(d,2,(35,h-6),(40,h-8),(44,h-6))
    f.poly('b52159',(36,h+3),(46,h+2),(40,h+10),(35,h+7))
    f.line('ff426b',3,(37,h+5),(44,h+3))
    f.line(INK,1,(46,h-1),(60,h-5))
    f.line(a,1,(46,h),(56,h-3))
    f.eye(x+2,h-1,True)
    f.line(d,1,(37,h+1),(42,h+2))
    for i in range(4):
        u=tip+i*3
        v=y+wing*(1-i*.14)-3
        f.poly(a,(33,y+1),(u-4,v),(u+3,v),(31,y+5))
        f.line('459bcf',2,(u-2,v+1),(31,y+1))
    f.line('a0edfb',1,(tip+3,y+wing*.8-3),(32,y))
    f.line(c,3,(24,y+wing*.43),(33,y+1))


def squirrelmonkey(f):
    a,b,c,d='60334a','ad5933','eb9232','ffd557'
    y=33+f.bob
    # Tail curls up behind the back, with its dark tip trailing the root.
    curve=[]
    for j in range(26):
        t=j/25
        theta=t*5.1
        x=24-13*sin(theta*.77)-9*t+sin(f.t-3*t)*t*3
        v=y+1-13*(1-cos(theta))+8*max(0,t-.54)
        curve.append((x,v))
    f.line(a,5,*curve)
    f.line(c,3,*curve[:20])
    f.line(d,1,*[(x,v-1) for x,v in curve[:17]])
    f.legs(True,(24,39),y+6,5,3,(a,b,c),a)
    f.oval(31,y,13,8,b)
    f.oval(31,y-2,12,7,c)
    f.oval(34,y+3,9,5,CREAM)
    f.oval(24,y+2,6,6,d)
    f.legs(False,(24,) if f.idle else (24,39),y+6,5,4,(a,c,d),a)
    h=y-10+f.nod
    x=44+f.breathe
    for j in (-1,1):
        f.oval(x+j*11,h,5,5,c)
        f.oval(x+j*11,h,3,3,'ee8561')
    f.oval(x,h,12,12,a)
    f.oval(x,h-2,11,10,b)
    f.poly(c,(x-6,h-9),(x-8,h-15),(x-2,h-12),(x+1,h-16),(x+5,h-10))
    for j in (-1,1):
        f.oval(x+1+j*5,h+1,6,8,CREAM)
        f.eye(x+2+j*5,h)
        f.oval(x+1+j*8,h+4,2,1,'ff9273')
    f.oval(x+2,h+6,6,4,a)
    f.box(x+1,h+3,3,2,INK)
    f.line('ffaf81',1,(x,h+7),(x+2,h+8),(x+5,h+6))
    if f.idle:
        # Raise a half-peeled banana to the mouth.
        v=41-round(4*(1+sin(f.t)))
        f.line(c,4,(38,y),(41,y+8),(50,v+2))
        f.line('fff6b1',4,(52,v+3),(54,v-3),(52,v-8))
        f.poly('ffbd16',(48,v+6),(51,v-2),(57,v-3),(60,v+1),(55,v),(54,v+5))
        f.oval(50,v+3,3,2,b)


def flyingfox(f):
    # Three long fingers stretch each membrane. Fold them in when hovering.
    a,b,c,d='362043','612862','944278','cf6381'
    y=26+f.breathe
    q=sin(f.t)
    reach=16 if f.idle else 25
    for s in (-1,1):
        def pt(dx,dy):
            return (32+s*dx,y+dy)
        wrist=pt(reach*.6,-8+(6 if f.idle else 11)*q)
        tip=pt(reach+round(cos(f.t)*2),(-11 if f.idle else -2)+(6 if f.idle else 18)*q)
        m=pt(reach*.77,6+q*13)
        n=pt(reach*.48,12+q*8)
        f.poly(b,pt(3,-3),wrist,tip,pt(reach*.78,1+q*14),m,
               pt(reach*.58,6+q*9),n,pt(9,9+q*4),pt(4,14))
        f.poly(c,wrist,tip,pt(reach*.78,1+q*14),m)
        for finger in (tip,m,n,pt(4,14)):
            f.line(a,2,wrist,finger)
            f.line(d,1,(wrist[0],wrist[1]+1),finger)
        f.line(a,3,pt(5,0),wrist,tip)
        f.line('d592d3',1,pt(5,-1),(wrist[0],wrist[1]-1),tip)
        f.line(CREAM,1,wrist,(wrist[0]-s,wrist[1]-3))
        f.box(31+s*4,y+13,3,3,'de824a')
    f.oval(32,y+6,7,10,a)
    f.oval(33,y+2,8,7,'dc6633')
    f.poly('ffab42',(26,y-1),(40,y),(37,y+7),(35,y+5),(32,y+10),(30,y+5))
    h=y-4+f.nod
    for s in (-1,1):
        u=33+10*s
        f.poly(a,(u,h+1),(u+s*2,h-13),(u-s*8,h-6))
        f.line('f07c78',2,(u+s,h-9),(u-s*3,h-4))
    f.oval(33,h,10,8,a)
    f.oval(34,h+3,6,4,'944548')
    for x in (29,39):
        f.eye(x,h-1,True,'ffb33d')
    f.oval(34,h+2,2,1,INK)
    f.line(CREAM,1,(32,h+4),(34,h+5),(37,h+4))


def redpanda(f):
    dark,coat,rust,ginger,gold='382239','623044','bd3c24','f6702d','ffad53'
    y=35+f.bob
    nibble=max(0,-cos(f.t)) if f.idle else 0
    # A flexible brush. The sway reaches the last ring after the hips turn.
    brush=[]
    for i in range(28):
        t=i/27
        x=24-15*sin(t*1.65)+1.6*t*sin(f.t-2*t)
        v=y+2+4*sin(t*3.7)-13*t*t+4*t*sin(f.t-2.3*t)
        r=4+round(2*sin(t*3))
        brush.append((x,v,r,i//5%2))
    for x,v,r,light in brush:
        f.oval(x,v,r,r,rust)
    for x,v,r,light in brush:
        f.oval(x,v-1,r-1,r-1,'ffcc72' if light else 'df5428')
    for x,v,r,light in brush[-4:]:
        f.oval(x-1,v-1,r-2,r-2,'ffdf8d')

    # The dark socks plant for half a cycle, travelling exactly eight pixels.
    def leg(x,phase,far):
        phase=(f.i/16+phase)%1
        lift=max(0,-sin(phase*tau))
        swing=1-4*phase if phase<.5 else cos(phase*tau)
        dx,up=((-3 if far else 2),0) if f.idle else (round(4*swing),round(4*lift))
        foot=x+dx
        knee=(x+foot)/2+(1 if x>30 else -1)*(1+up*.6)
        fur=dark if far else coat
        f.line(fur,6,(x,y+4),(knee,44-up*.5),(foot,49-up))
        f.oval(x,y+5,4,5,fur)
        f.oval(foot+1,49-up,3,2,INK)
        if not far:
            f.line(dark,2,(knee-1,44-up*.5),(foot-1,49-up))
            f.box(foot+1,49-up,2,1,'92505a')

    leg(24,.5,True)
    leg(40,.8,True)
    f.oval(31,y,15,9,dark)
    f.oval(29,y-2,13,9,rust)
    f.oval(29,y-4,12,7,ginger)
    f.line(gold,2,(19,y-8),(24,y-10),(31,y-10))
    leg(24,0,False)
    if not f.idle:
        leg(40,.3,False)

    # The far ear follows the head. Only the near ear flicks outwards.
    x=44+round(nibble)
    h=y-9+round(nibble if f.idle else sin(f.t-.45))
    for s in (-1,1):
        u=x+10*s
        flick=2 if s<0 and f.idle and f.i in (3,4) else 0
        tip=u+3*s-flick
        v=h-14+flick
        f.poly(CREAM,(u-5*s,h-9),(tip-3*s,v),(tip,v),(u+5*s,h-10),
               (u+4*s,h-3),(u,h))
        f.poly(coat,(u-2*s,h-8),(tip-s,v+3),(u+3*s,h-6),(u,h-4))
        f.line('ed8370',2,(u,h-8),(u+s,h-6))
    f.oval(x,h,14,12,rust)
    f.oval(x,h-2,13,10,ginger)
    f.line(gold,1,(x-6,h-10),(x-3,h-11),(x+3,h-11))
    for s in (-1,1):
        u=x+1+6*s
        f.poly(CREAM,(u,h-1),(x+12*s,h-5),(x+15*s,h+2),(x+13*s,h+2),
               (x+14*s,h+5),(x+8*s,h+9),(x+4*s,h+9))
        f.line(rust,2,(u,h-1),(u+s,h+3),(u+3*s,h+6))
        f.oval(u-s,h-6,2,1,CREAM)
        f.box(u+4*s-1,h+3,3,2,'ff947a')
        if nibble>.8:
            f.line(INK,2,(u-2,h+1),(u,h-1),(u+2,h+1))
        else:
            f.eye(u,h)
    u=x+2
    f.oval(u,h+6,7,5,CREAM)
    f.oval(u,h+3,2,1,INK)
    f.dot(u-1,h+2,'9f6d65')
    f.line(coat,1,(u-3,h+6),(u-2,h+7),(u,h+6),(u+2,h+7),(u+3,h+6))
    if f.idle:
        # Bend the wrist and bring a bamboo sprig up to the muzzle.
        px,py=44+round(3*nibble),46-round(6*nibble)
        f.line(coat,6,(35,y+3),(36,44),(px-2,py))
        f.line('458344',2,(px-2,py+2),(px+6,py-6))
        f.poly('3f9942',(px+2,py-2),(px+5,py-7),(px+13,py-9),(px+9,py-3))
        f.line('caf25d',2,(px+3,py-3),(px+10,py-7))
        f.poly('99d544',(px+1,py-2),(px,py-7),(px+3,py-9),(px+4,py-4))
        f.oval(px,py,4,3,dark)
        f.line('ac6165',1,(px-2,py-2),(px,py-2))


def hornbill(f):
    y=28+f.breathe
    h=y-6+f.nod
    wing=('1e1e39','394267','7885ac')
    f.wings(27,y,18,wing,True)
    f.line(CREAM,7,(20,y+2),(5,y+7+f.nod))
    f.line(INK,5,(11,y+2),(13,y+9))
    f.oval(27,y,13,8,INK)
    f.oval(30,y+5,9,4,CREAM)
    f.oval(37,h,8,9,INK)
    f.poly('ffc339',(43,h-5),(53,h-3),(59,h+1),(61,h+7),(56,h+4),(43,h+4))
    f.line('dc5423',2,(44,h+3),(54,h+2),(59,h+4))
    f.poly('f4421d',(39,h-7),(45,h-13),(51,h-13),(56,h-17),(54,h-9),(51,h-5),(44,h-4))
    f.line('ff9031',2,(42,h-7),(48,h-8),(53,h-11))
    f.eye(39,h-1,True,'f35830')
    f.wings(27,y,18,wing)


def leafcutter(f):
    y=41+f.bob
    for i in range(6):
        t=f.t+3.14*i
        x=23+i*3
        end=x+(i-3)*4+3*cos(t)
        v=51-(0 if f.idle else max(0,5*sin(t)))
        f.line('6c2339',2,(x,y),(end+1,y+3),(end,v))
    for x,w in [(17,9),(30,5),(43,8)]:
        f.oval(x,y-2,w,w-1,'a62829')
        f.oval(x,y-4,w-1,w-3,'fa5723')
        f.box(x-3,y-w,4,1,'ffb042')
    f.line(INK,1,(43,y-10),(48,y-17+f.breathe),(53,y-17+f.breathe))
    # A leaf held by its stem sways above the ant.
    u=12+round(5*cos(f.t))
    v=9+f.nod
    f.poly('168149',(48,y-9),(27,v+22),(u+3,v+10),(u,v),(u+17,v+1),(42,v+9))
    f.poly('94d832',(48,y-9),(u,v),(u+14,v),(37,v+4),(37,v+9),(42,v+8))
    f.line('f4ff8e',2,(u+3,v+2),(37,y-17),(52,y-1))
    f.line('adf255',1,(u+6,v+11),(28,v+10),(29,v+3))
    f.eye(43,y-3,False,'ffce50')


def anteater(f):
    a,b,c='46334c','9c7361','d19761'
    y=34+f.bob
    t=26+round(5*sin(f.t))
    for j in range(6):
        f.poly(a if j%2 else b,(29,y-5),(15,t-6+j*3),(3+j,t+j*4),(21,y+6))
    f.walk((24,39),y,9,4,5,(a,b,c),CREAM)
    f.poly(CREAM,(21,y-7),(38,y-3),(45,y+7),(37,y+9))
    f.poly(INK,(25,y-5),(40,y-1),(45,y+5),(38,y+6))
    h=y-3+f.nod
    f.oval(44,h,7,6,b)
    f.oval(41,h-5,3,3,a)
    f.poly(c,(44,h-3),(57,h+8),(58,h+11),(53,h+11),(42,h+4))
    f.eye(47,h,True)
    f.box(55,h+8,4,3,INK)
    f.line('ff6678',2,(57,h+11),(60,h+12+2*sin(f.t)))


def orangutan(f):
    a,b,c='883031','cf4927','ff8b38'
    y=31+f.bob
    # Alternate the load on the two long arms. Only the returning wrist lifts.
    def arm(near):
        phase=(f.i/16+(.5 if near else 0))%1
        lift=0 if f.idle else max(0,-sin(tau*phase))
        reach=0 if f.idle else (1-4*phase if phase<.5 else -cos(tau*(phase-.5)))
        x=(30 if near else 51)+round(5*reach)
        h=48-round(6*lift)
        elbow=(x-8 if near else x-2,y+5-round(3*lift))
        shoulder=(27 if near else 37,y-6)
        coat,lit=(b,c) if near else (a,b)
        f.line(coat,10,shoulder,elbow,(x,h-2))
        f.oval(*elbow,5,5,coat)
        f.line(lit,3,(shoulder[0]-2,y-6),(elbow[0]-3,elbow[1]),(x-2,h-3))
        f.oval(x,h,5,3,'603040')
        f.oval(x+1,h-1,4,2,'aa5650' if near else '884044')
        for u in (x,x+3):f.box(u,h,1,2,'603040')

    arm(False)
    f.legs(True,(21,),y+4,4,4,(a,b,c),a)
    f.oval(26,y,14,13,a)
    f.oval(26,y-4,13,11,b)
    f.line(c,2,(15,y-9),(20,y-13),(26,y-14))
    f.legs(False,(17,),y+4,4,4,(a,b,c),'663543')
    arm(True)
    h=y-10+f.nod
    x=38+(f.breathe if f.idle else 0)
    f.oval(x,h,14,13,b)
    f.oval(x,h-3,12,10,c)
    f.poly(c,(x-6,h-11),(x-3,h-15),(x+1,h-12),(x+3,h-14),(x+5,h-10))
    f.oval(x+1,h,11,9,'943d38')
    for s in (-1,1):
        u=x+1+s*5
        f.oval(u,h-2,5,5,'d9795a')
        f.oval(u,h-3,4,4,'ed996b')
        f.eye(u,h-2)
        f.box(u+s*2-1,h+1,3,2,'ff9a77')
    f.oval(x+2,h+6,9,6,'a94b44')
    f.oval(x+2,h+5,9,6,'f3a974')
    f.oval(x+2,h+1,4,2,'da805b')
    for u in (x,x+3):f.box(u,h+1,2,2,'602c38')
    f.line('82343c',1,(x-3,h+6),(x-1,h+7),(x+5,h+7),(x+7,h+6))


def okapi(f):
    a,b,c='472543','703045','ad4638'
    y=32+f.bob
    f.line(a,3,(14,y-3),(9,y+1),(6+f.breathe,y+10))
    f.walk((17,36),y,8,5,4,(a,b,c))
    for j in range(4):
        v=y-2+3*j
        f.line(CREAM,2,(11+j,v),(21,v+2),(24,v))
        f.line(CREAM,1,(31,v+3),(38,v+4))
    h=17+f.nod
    f.line(b,11,(36,y),(44,h))
    f.line(a,3,(33,y-4),(41,h-3))
    for x in (42,49):
        f.oval(x-3,h-6,4,6,b)
        f.oval(x-3,h-6,2,4,'d97867')
    f.oval(46,h,8,7,'c09380')
    f.poly(CREAM,(46,h),(56,h),(60,h+6),(55,h+10),(43,h+6))
    f.oval(57,h+6,3,3,a)
    f.eye(48,h-1,True)
    if f.idle:f.line('9a659d',2,(55,h+9),(58,h+12+f.nod))


def tiger(f):
    a,b,c='98392b','ee671b','ffa52c'
    y=34+f.bob
    for j in range(20):
        x=24-j
        v=y+3-20*(j/20)**2+4*cos(f.t-j*.2)
        f.oval(x,v,2,2,INK if j%6<3 else c)
    f.walk((22,41),y,9,5,4,(a,b,c),CREAM)
    for j in range(4):
        x=18+j*5
        f.poly('492638',(x,y-7),(x+3,y-8),(x+2,y+1+j%2*3))
    # The muzzle turns towards the viewer as the cub comes to a stop.
    turn=round(1+cos(f.t)) if f.idle else 2
    m=46+turn
    h=y-9+f.nod
    for s in (-1,1):
        x=46+9*s
        v=h-9+(round(f.ear*.5) if s<0 else 0)
        f.oval(x,v,5,5,'452438')
        f.oval(x,v,3,3,'ffad89')
    f.oval(46,h,13,12,b)
    f.oval(46,h-1,13,10,c)
    f.oval(m,h+5,10,6,CREAM)
    for j in (-1,0,1):
        x=m+4*j
        f.poly('4f2a35',(x-1,h-10),(x+1,h-10),(x,h-6-abs(j)))
    for s in (-1,1):
        x=m+5*s
        f.oval(x,h+3,6,5,CREAM)
        f.oval(x,h-1,4,4,'ffdd85')
        f.eye(x,h)
        f.box(x+s*2-1,h+3,3,2,'ff9972')
        for j in (0,4):
            f.line('502537',2,(46+s*13,h-2+j),(46+s*10,h-1+j))
    f.box(m-1,h+3,3,2,'873a40')
    f.dot(m,h+5,'873a40')
    f.line('873a40',1,(m-3,h+6),(m-2,h+7),(m,h+6),(m+2,h+7),(m+3,h+6))


def atlasmoth(f):
    y=27+f.breathe
    span=20+round((4 if f.idle else 7)*cos(f.t))
    for s in (-1,1):
        def pt(t,v):
            return 32+s*t*span,y+v
        f.line(INK,1,pt(0,-6),pt(.2,-13),pt(.4,-16))
        f.poly('892546',pt(0,-2),pt(.64,-19),pt(1,-21),pt(1,-11),pt(.72,1),
               pt(.8,11),pt(.55,19),pt(.24,16),pt(0,6))
        f.line('f8862f',4,pt(.1,-1),pt(.66,-17),pt(.93,-19),pt(.85,-10))
        f.line('ffc138',3,pt(.15,9),pt(.54,16),pt(.73,10),pt(.69,4))
        f.poly(CREAM,pt(.21,0),pt(.63,-12),pt(.55,-2))
        f.poly('ffd27c',pt(.23,5),pt(.48,4),pt(.5,12))
        f.oval(*pt(.88,-15),2,2,INK)
        f.dot(*pt(.87,-16),CREAM)
        f.line('f99b97',1,pt(.18,2),pt(.66,0),pt(.82,-8))
    f.oval(32,y,3,11,'61293a')
    f.oval(32,y-7,4,5,'ef923a')
    for x in (30,34):f.eye(x,y-8,True)


def lemur(f):
    dark,shade,fur,silver='40314d','695b77','93849b','c9b7bb'
    # Anticipate the hop and absorb the landing while the trail is stationary.
    q=f.hop
    crouch=0 if f.idle else (1,3,1,0,0,0,0,0,0,0,2,3,2,1,0,0)[f.i]
    lean=round(2*sin(f.t)) if f.idle else round(2*q)
    lift=round(10*q)
    y=34-lift+crouch+(f.breathe if f.idle else 0)
    # The striped tail unfurls behind the hips in flight, then curls back up.
    curl=2.12 if f.idle else 2.45-.85*q
    for i in range(36):
        t=i/35
        x=28-17*sin(t*curl)-3*q*t+round(3*t*sin(f.t-2*t))
        v=y+5-(31-12*q)*t+3*t*sin(f.t-2*t)
        f.oval(x,v,3,3,INK if i//4%2==0 else CREAM)

    # Push off with the hind feet, then swing both feet under for landing.
    reach=0 if f.idle else (0,0,-3,-8,-9,-8,-4,1,5,4,1,0,0,0,0,0)[f.i]
    def hind(x,near):
        foot=x+4+reach+round((-4 if near else 2)*q)
        floor=51-lift-(0 if near else round(3*q))
        knee=x+6+round(reach*.55)
        color=shade if near else dark
        f.line(color,5,(x-1,y+4),(knee,y+8),(foot-3,floor-3))
        f.oval(knee,y+8,3,3,color)
        f.oval(foot,floor-2,5,2,INK)
        if near:
            f.line(fur,2,(x,y+3),(knee,y+7))
            f.box(foot+1,floor-3,3,1,shade)

    hind(35,False)
    f.oval(31,y,10,11,shade)
    f.oval(32,y-2,10,10,fur)
    f.oval(36,y+1,7,10,CREAM)
    hind(25,True)
    # Reach forward with the far hand and use the near arm for balance.
    def arm(x,u,v,color):
        f.line(color,4,(x,y-3),((x+u)/2,y+5-round(q*4)),(u,v))
        f.oval(u,v,3,2,dark)
        f.box(u+1,v-1,2,1,silver)
    arm(40,46+round(11*q),y+4-round(7*q),shade)
    h=y-10
    x=40+lean
    for s in (-1,1):
        u=x+11*s
        f.oval(u,h-5,5,6,silver)
        f.oval(u,h-5,4,5,CREAM)
        f.oval(u,h-5,3,3,'dd8c86')
    f.oval(x,h,13,11,silver)
    f.oval(x+1,h+1,13,10,CREAM)
    f.poly(fur,(x-5,h-9),(x-2,h-12),(x,h-10),(x+4,h-11),(x+6,h-9),(x+1,h-4))
    for s in (-1,1):
        u=x+1+6*s
        f.oval(u,h-1,6,5,dark)
        f.box(u+2*s-1,h+5,3,1,'fb957f')
        if f.blink:
            f.line(CREAM,1,(u-2,h),(u-1,h-1),(u+1,h-1),(u+2,h))
        else:
            f.oval(u,h-1,3,4,'ec9035')
            f.oval(u,h,3,3,'ffcf60')
            f.oval(u,h-1,2,3,INK)
            f.box(u-1,h-3,2,2,'ffffff')
            f.dot(u+1,h,'ffd575')
    f.oval(x+2,h+4,2,1,INK)
    f.line(dark,1,(x,h+7),(x+2,h+8),(x+5,h+6))
    if f.idle:
        # A quick scratch just behind the near ear.
        scratch=(0,0,0,.10,.33,.59,.86,1,1,1,.9,.74,.45,.19,0,0)[f.i]
        u=40-round(15*scratch)
        v=y+8-round(19*scratch)
        if f.i in (7,9):
            v-=4
        f.line(fur,5,(31,y-1),(31-round(6*scratch),y+5-round(7*scratch)),(u,v))
        f.oval(u,v,3,3,dark)
        f.line(silver,1,(u-1,v-2),(u+1,v-2))
    else:
        arm(32,40+round(8*q),y+8-round(1.5*q),fur)


def cassowary(f):
    y=30+f.bob
    f.legs(True,(21,32),y+5,6,4,('846965','ccb278',CREAM))
    f.oval(25,y,17,11,'1c203d')
    for j in range(6):
        f.line('383561',3,(21+j*3,y-8),(16+j*3,y-1),(9+j*4,y+7+f.breathe))
    h=15+f.nod
    f.line('1546a2',8,(38,y),(41,h+7),(45,h))
    f.line('11ccfa',3,(41,y),(45,h+4),(48,h))
    f.line('ef243b',4,(46,h+5),(49+f.breathe,h+16))
    f.oval(46,h,7,6,'0087de')
    f.poly('923d32',(39,h-3),(44,h-10),(49,h-10),(52,h-4))
    f.line('ffad64',2,(42,h-7),(45,h-10),(49,h-10))
    f.poly(INK,(51,h-1),(59,h+3),(51,h+4))
    f.eye(48,h,True,'ffc033')


if __name__ == '__main__':
    render(jaguar,treefrog,toucan,macaw,morpho,tapir,chameleon,hummingbird,squirrelmonkey,flyingfox)
    render(redpanda,hornbill,leafcutter,anteater,orangutan)
    render(okapi,tiger,atlasmoth,lemur,cassowary)
