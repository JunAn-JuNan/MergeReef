"""Dune dwellers. Each animal has a moving and an attentive pose cycle."""
from math import cos, sin
from studio import CREAM, INK, render


def fennec(f):
    y=35+f.bob
    h=y-5+f.nod
    a,b,c,d='b65339','ec8340','ffb851','ffdc80'
    f.legs(True,(24,38),y+5,5,4,(a,c,d))
    # A big tapered brush. The tip follows the root with a phase lag.
    t=round(28+6*cos(f.t-.5))
    f.poly(a,(26,y+2),(16,y-2),(10,t-5),(4,t-4),(6,t+3),(9,t+9),(16,y+7),(23,y+8))
    f.poly(c,(24,y+3),(19,y-2),(11,t-6),(4,t-4),(11,t+7),(18,y+5))
    f.poly(CREAM,(11,t+6),(6,t+1),(4,t-4),(9,t-5),(15,t),(13,t),(15,t+5))
    f.poly('593047',(4,t-5),(9,t-5),(10,t-3),(8,t+2))
    f.oval(31,y+2,13,8,b)
    f.oval(30,y,12,6,c)
    f.oval(32,y+5,9,4,CREAM)
    f.line(d,2,(22,y-4),(27,y-6),(37,y-6))
    f.legs(False,(23,38),y+5,5,4,(a,c,d),CREAM,True)
    e=f.ear
    f.poly(b,(45,h-6),(51+e,h-21),(54+e,h-20),(54,h-6),(50,h))
    f.poly('ac474c',(48,h-5),(52+e,h-17),(52,h-6))
    f.oval(44,h+1,11,10,c)
    f.poly(c,(35,h-4),(29-e,h-19),(30-e,h-22),(35-e,h-20),(43,h-8),(42,h+1))
    f.poly('de6460',(36,h-5),(31-e,h-19),(35-e,h-17),(41,h-7))
    f.line('ffb992',2,(36,h-7),(34-e,h-15),(39,h-8))
    f.poly(d,(39,h-7),(45,h-9),(49,h-8),(44,h-7),(42,h-4))
    f.poly(CREAM,(33,h+1),(40,h+4),(44,h+5),(51,h+1),(57,h+1),(55,h+6),
           (48,h+10),(40,h+10),(37,h+7),(32,h+5),(35,h+5))
    f.eye(46,h)
    f.box(54,h,4,3,INK)
    f.line(a,1,(55,h+3),(53,h+5),(50,h+5))
    f.line('fb8054',2,(41,h+4),(44,h+4))
    f.box(45,h-5,3,1,CREAM)


def jerboa(f):
    s=round(13*f.hop)
    y=39-s+f.breathe
    tail=round(31-s*.53+6*sin(f.t))
    f.line('a56156',2,(27,y+4),(19,y+7),(13,y+5),(10,tail),(6,tail-3))
    f.line(CREAM,1,(23,y+6),(17,y+8),(12,y+5),(9,tail),(6,tail-2))
    f.oval(6,tail-3,3,2,'623044')
    f.dot(5,tail-4,CREAM)
    for side in [1,-1]:
        u=27+side*4+round(5*sin(f.t-.3)*f.hop)
        v=51-s+round(2*f.hop)
        f.line('cb7263',3,(31,y),(u-4,v-5),(u+4,v-1))
        f.box(u+1,v-1,6,2,'ffd3a2' if side<0 else 'b66059')
    f.oval(31,y,9,8,'ec8d54')
    f.oval(34,y+1,6,7,CREAM)
    f.oval(27,y+1,5,5,'ffba72')
    x=38+round(2*f.hop)
    h=y-9+f.nod
    f.oval(x+2,h-8,4,7,'dc7955')
    f.oval(x+2,h-8,2,5,'ffb086')
    e=f.ear
    f.oval(x-5-e,h-8,5,8,'ffbe75')
    f.oval(x-5-e,h-8,3,6,'f28b85')
    f.oval(x,h,9,8,'ffbe75')
    f.oval(x+2,h+4,7,4,CREAM)
    f.eye(x+2,h-1)
    f.box(x+8,h+1,3,2,'643444')
    f.line('a46158',1,(x+4,h+3),(x+13,h+2))
    f.line('a46158',1,(x+4,h+4),(x+14,h+5))
    f.oval(x-3,h+3,2,1,'fa9281')
    f.line('fff2bc',3,(35,y-1),(40,y+2),(43+round(3*f.hop),y))
    f.line('ca7759',1,(35,y),(40,y+3),(43+round(3*f.hop),y+1))


def camel(f):
    y=30+f.bob
    h=13+f.nod
    a,b,c,d='904334','cf6630','ea973a','ffd976'
    f.legs(True,(16,37),y+2,6,3,(a,b,c))
    t=round(7+3*sin(f.t))
    f.line(b,2,(14,y-1),(10,y+2),(t,y+9))
    f.oval(t,y+10,2,3,'6c3042')
    f.oval(26,y,16,8,b)
    f.oval(25,y-2,15,7,c)
    f.poly(c,(12,y-3),(17,y-10),(20,y-16),(26,y-17),(30,y-13),
           (32,y-8),(39,y-3))
    f.line(d,2,(13,y-6),(17,y-10),(20,y-16),(26,y-17),(29,y-14))
    f.poly(b,(16,y-6),(19,y-11),(21,y-12),(19,y-4))
    f.line(d,2,(18,y+4),(29,y+6),(34,y+5))
    f.line(b,10,(36,y+2),(43,y-2),(47,h+2))
    f.line(c,8,(37,y),(42,y-3),(46,h+1))
    f.line(d,2,(37,y-6),(40,y-8),(44,h+1))
    f.legs(False,(16,37),y+3,6,3,(a,c,d),'53293b')
    f.oval(48,h,7,6,c)
    f.oval(54,h+3,5,4,'ffcb77')
    f.oval(43,h-5,2,3,b)
    f.line(d,2,(45,h-6),(50,h-6),(52,h-4))
    f.eye(49,h-1,True)
    f.box(56,h+1,2,1,'814338')
    f.line(a,1,(58,h+4),(54,h+5),(52,h+4))
    # A little woven saddle, fringe swinging just behind the stride.
    f.poly('a03048',(16,y-5),(31,y-5),(34,y+2),(25,y+5),(16,y+2))
    f.poly('13838b',(17,y-5),(30,y-5),(32,y+1),(25,y+3),(17,y+1))
    for x in [20,25,30]:
        f.poly('ffed92',(x-2,y-2),(x,y-4),(x+2,y-2),(x,y))
        f.dot(x,y-2,'dd4a38')
        f.line('fb4d39',2,(x,y+4),(x-f.breathe,y+6))


def falcon(f):
    a,b,c='423049','774148','b56545'
    y=27+f.breathe
    q=sin(f.t)
    wing=round(q*(4 if f.idle else 19)) - (6 if f.idle else 0)
    u=21+round(cos(f.t)*4)
    # Far wing sweeps forward as the near wing folds.
    f.poly(a,(31,y+1),(27,y-6+wing*.5),(34,y-4+wing),(44,y-4+wing),
           (45,y-1+wing*.51),(39,y))
    f.line(c,2,(35,y-3+wing),(43,y-3+wing),(44,y+wing*.5))
    f.poly(b,(26,y+2),(5,y+4+f.nod),(3,y+10+f.nod),(28,y+7))
    f.line('ffe5a0',2,(8,y+5+f.nod),(7,y+10+f.nod))
    f.oval(32,y+1,15,7,b)
    f.oval(36,y+4,10,5,'fff0c4')
    f.line('f99e31',2,(36,y+9),(30,y+10))
    f.oval(45,y-2,8,8,a)
    f.oval(46,y,7,6,CREAM)
    f.poly(a,(42,y-6),(51,y-6),(52,y-4),(46,y-3),(43,y+2))
    f.poly('ffb533',(51,y-2),(56,y-2),(59,y),(57,y+4),(55,y+1),(51,y+1))
    f.eye(48,y-3,True,'ffdd64')
    f.poly(b,(39,y),(u+14,y+wing*.44),(u+6,y+wing),(u-12,y+wing-f.breathe*2),
           (u-8,y+wing*.61),(23,y+4))
    upper=1 if wing<0 else -1
    for i in range(4):
        v=y+wing+upper*i*3
        f.poly(a,(u+9,v+upper*3),(u-5+i*3,v+upper*3),(u-13+i*3,v),
               (u+4+i,v-upper))
    f.poly(c,(37,y),(u+9,y+wing*.82),(u-2,y+wing*.86),(26,y+3))
    for j in range(3):
        f.line('e89957',1,(u+6+j*3,y+wing*.67),(27+j*3,y+wing*.34))


def tortoise(f):
    y=37+f.bob
    h=y+1+f.nod
    a,b,c='306551','75ac56','d1d75b'
    f.legs(True,(18,37),y+6,4,5,(a,b,c),a)
    f.poly(b,(17,y+2),(5,y+3),(9,y+6),(17,y+7))
    f.oval(42,y+3,9,5,b)
    f.oval(49,h,8,7,c)
    f.oval(51,h+3,6,4,'ffe583')
    f.eye(50,h-1)
    f.line(a,1,(57,h+3),(54,h+4),(53,h+3))
    f.dot(55,h-1,a)
    f.legs(False,(17,37),y+6,4,6,(a,b,c),'fff294',True)
    f.oval(27,y-1,16,12,'773943')
    f.oval(27,y-3,15,11,'ab5531')
    for x,v,k in [(18,-7,4),(27,-9,5),(35,-7,4),(15,0,3),(23,0,5),(32,0,4),(39,0,3)]:
        f.poly('ed9735',(x-k,y+v),(x-2,y+v-4),(x+2,y+v-4),(x+k,y+v),
               (x+2,y+v+3),(x-2,y+v+3))
        f.line('ffc84e',2,(x-2,y+v-2),(x+1,y+v-2))
    f.line('ffe282',3,(10,y+4),(18,y+6),(34,y+6),(44,y+4))
    f.line('9d4f37',1,(12,y+6),(20,y+8),(34,y+8),(43,y+6))


def oryx(f):
    a,b,c,d='504059','b48979','edd9b0','ffffe5'
    y=33+f.bob
    h=23+f.nod
    tail=8+round(sin(f.t)*3)
    f.line(b,2,(15,y-2),(10,y+2),(tail,y+7))
    f.oval(tail,y+9,2,3,a)
    f.legs(True,(17,36),y+3,6,3,(a,b,d))
    f.oval(26,y,16,8,c)
    f.oval(25,y-2,15,6,d)
    f.line(b,2,(15,y+5),(23,y+7),(35,y+6))
    f.legs(False,(17,36),y+3,6,3,(a,b,c),a)
    f.line(c,10,(36,y),(43,h+2))
    f.line(d,6,(34,y-3),(42,h+1))
    # The far and near horns sweep behind the forehead at different angles.
    for side in (0,1):
        u=46-side*4
        v=h-5
        j=round(sin(f.t+.2)*2)
        f.line(a,2,(u,v),(u-10,v-8),(u-23+j,v-12+side*2))
        f.line('d1986e',1,(u-2,v-3),(u-10,v-9))
    f.oval(45,h,8,7,d)
    f.oval(52,h+4,6,4,c)
    f.poly(a,(45,h-6),(48,h-6),(51,h+1),(55,h+4),(52,h+5),(46,h+1))
    f.oval(56,h+3,2,2,INK)
    f.poly(d,(40,h),(30,h-8+f.ear),(37,h-8+f.ear),(43,h-2))
    f.line('e38d83',2,(34,h-6+f.ear),(40,h-2))
    f.eye(47,h-1,True)
    f.line(a,1,(56,h+6),(52,h+6),(50,h+5))


def scorpion(f):
    a,b,c,d='802342','cb3f30','f47131','ffcc52'
    y=42+f.bob
    # Eight walking feet. The tail swings in a springy arc above the pincers.
    for side in range(2):
        for j in range(4):
            t=f.t+j*1.8+side*3.14
            x=19+5*j
            u=x-4+round(3*cos(t)) if not f.idle else x-3
            v=51-round(3*max(0,sin(t))) if not f.idle else 51
            f.line(a if not side else c,2,(x,y),(u,y+3),(u-2,v))
            f.dot(u-2,v,d)
    for j in range(8):
        t=j*.42
        wave=sin(f.t-j*.34)*j*.75
        x=22-11*sin(t)+wave
        v=y-13*(1-cos(t))
        f.oval(x,v,4,4,a)
        f.oval(x,v-1,3,3,b if j<5 else c)
        f.box(x-1,v-3,3,1,d)
    f.poly('50213e',(x+1,v-3),(x+7,v-2),(x+11,v+6),(x+4,v+2),(x,v+2))
    f.line('c95969',1,(x+5,v-2),(x+9,v+4))
    f.oval(27,y,13,6,a)
    for j in range(3):
        f.oval(19+j*5,y-1,4,5,b)
        f.line(c,2,(18+j*5,y-5),(17+j*5,y-2))
    f.oval(38,y-3,9,8,c)
    f.eye(36,y-6,True)
    f.eye(42,y-6,True)
    f.line(a,1,(37,y-1),(39,y),(41,y-1))
    for j in range(2):
        x=50+j*3
        v=y-3-j*11+round(2*sin(f.t+j*1.5))
        k=round(2*(1+sin(f.t+j)))
        f.line(b,4,(38+j*5,y+1),(x-3,v+4),(x+1,v))
        f.oval(x,v,5,4,b)
        f.poly(c,(x-4,v),(x-2,v-5),(x+4,v-6-k),(x+7,v-3-k),(x+1,v-2))
        f.poly(c,(x-2,v+1),(x+7,v-1),(x+3,v+4),(x,v+4))
        f.line(d,1,(x-3,v-4),(x+3,v-6-k))


def owl(f):
    a,b,c,d='593549','92503b','d68b50','ffdf94'
    y=27+f.breathe
    wing=round((5 if f.idle else 13)*sin(f.t))
    for side in (-1,1):
        for j in range(4):
            u=32+side*(26-j*3)
            v=y+wing+j*2
            f.poly(a,(32+side*8,y-5),(u,v-4),(u,v+1),(u-4*side,v+5),(32+side*8,y+7))
            f.line(c,2,(u-3*side,v-3),(32+side*9,y))
    f.oval(32,y+5,13,11,b)
    f.oval(34,y+7,10,9,d)
    for v in [8,12]:
        for x in [29,34,39]:
            f.line(b,1,(x-1,y+v),(x,y+v+1),(x+1,y+v))
    for x in [28,38]:
        f.box(x-1,y+15,4,2,'ffad35')
    h=y-5+f.nod
    x=33+f.breathe
    f.oval(x,h,14,12,b)
    f.oval(x,h-2,14,10,c)
    for dx in [-6,6]:
        f.oval(x+dx,h+1,6,7,CREAM)
        f.oval(x+dx,h+1,5,5,a)
        f.oval(x+dx,h+1,4,4,'ffcb34')
        f.eye(x+dx+1,h+1)
        f.line(d,2,(x+dx*2,h-6),(x+dx,h-7),(x+dx//2,h-5))
    f.poly('ef7028',(x-2,h+4),(x+2,h+4),(x,h+8))
    f.line(d,1,(x-2,h-10),(x+2,h-10))


def hedgehog(f):
    # A desert hedgehog sniffs the air, with a cactus bloom caught in its spines.
    shadow,rust,sand,tip='583046','a14b38','e88643','ffda7b'
    y=36+f.bob
    f.legs(True,(19,39),y+9,3,3,(shadow,rust,sand))
    f.oval(29,y,21,12,rust)
    f.oval(30,y+3,20,9,CREAM)
    f.legs(False,(19,39),y+9,3,3,(shadow,rust,sand),shadow)
    f.oval(26,y-2,18,13,shadow)
    for i,(x,v,n) in enumerate([(17,-11,5),(11,-5,6),(10,1,5),(12,6,4)]):
        for j in range(n):
            u=x+j*6
            z=y+v+round((u-26)**2*.021)
            point=u-6-f.breathe
            f.poly(rust,(u-4,z+2),(point,z-7),(u+4,z-1),(u+4,z+3))
            f.poly(sand,(u-2,z),(point,z-7),(u+3,z-2))
            f.line(tip,2,(point,z-7),(u-2,z-5))
    h=y+(round(3*cos(f.t)) if f.idle else f.nod)
    f.oval(44,h,10,10,sand)
    f.oval(38,h-9,5,6,tip)
    f.oval(38,h-9,3,4,'d86556')
    f.poly(CREAM,(33,h+6),(41,h-3),(48,h-6),(52,h-3),(60,h+3),
           (51,h+8),(41,h+10),(36,h+8))
    f.eye(47,h-1)
    f.oval(58,h+2+f.breathe,2,2,INK)
    f.dot(58,h+1+f.breathe,'fffdf1')
    f.line(shadow,1,(56,h+5),(52,h+6),(50,h+5))
    f.oval(43,h+4,3,1,'ff9885')
    x=25+f.breathe
    f.poly('258566',(x-2,y-14),(x-12,y-20),(x-5,y-20),(x,y-17),(x+9,y-23),(x+6,y-17))
    for j in range(5):
        a=j*1.257+f.breathe*.2
        f.oval(x+4*sin(a),y-19+4*cos(a),3,3,'fc486a' if j%2 else 'd32658')
    f.oval(x,y-19,2,2,'ffd439')
    f.box(x-1,y-20,2,1,CREAM)


def scarab(f):
    # The front feet brace the ball. Its flecks rotate, the highlight stays put.
    a,b,c,d='242356','24469b','119caa','5ffcdc'
    x,y=21,40+f.bob
    for back in (True,False):
        for i in range(3):
            t=f.t+i*3.14+back*3.14
            u=x-10+i*9+(0 if f.idle else 4*cos(t))
            v=51-(0 if f.idle else 4*max(0,sin(t)))
            if i==2:
                u,v=38,39+round(3*sin(t))
            f.line(a,3,(x-5+i*5,y+2),(u-2,y+4),(u,v-1))
            f.line(c,1,(x-5+i*5,y+1),(u-2,y+3),(u,v-2))
            f.box(u-1,v-1,4,2,INK)
        if back:
            f.oval(x,y-3,13,10,a)
            f.oval(x,y-5,12,9,b)
            f.oval(x,y-7,11,6,c)
            for j in range(3):
                f.line(a,1,(x-6+j*5,y-11),(x-9+j*5,y-7),(x-9+j*5,y))
                f.line(d,1,(x-5+j*5,y-12),(x-7+j*5,y-9))
            f.line('a0ffe7',2,(14,y-11),(20,y-13),(24,y-13))
    f.oval(30,y-2,7,7,c)
    f.line(a,2,(30,y-8),(29,y-12),(32,y-16+f.ear))
    f.oval(32,y-16+f.ear,2,2,'ffaf3d')
    f.oval(49,40,11,11,'a6442e')
    f.oval(49,39,11,10,'e57823')
    f.oval(49,37,10,8,'ffc435')
    for j in range(6):
        angle=j*1.047+(0 if f.idle else f.t/3)
        f.oval(49+7*cos(angle),40+7*sin(angle),1,1,'dc7522' if j%2 else 'fff187')
    f.line('fffbaf',2,(41,36),(44,32),(49,31))
    f.box(44,35,2,2,'fffef0')
    f.eye(31,y-3,False,'85efdd')
    if f.idle:
        k=round(4*(1+cos(f.t)))
        f.line('fffcd2',1,(51-k,27),(51+k,27))
        f.line('fffcd2',1,(51,27-k),(51,27+k))


def sandcat(f):
    a,b,c='994930','e59851','ffce7a'
    y=36+f.bob
    h=y-9+f.nod
    for j in range(13):
        t=j/12
        v=y+2-17*t*t+4*sin(f.t-3*t)*t
        f.oval(23-17*t,v,3,3,a if j in (6,7,10,12) else c)
    f.walk((24,38),y,8,4,4,(a,b,c),CREAM)
    for x in (22,27,32):
        f.poly(a,(x,y-6),(x+3,y-6),(x+1,y))
    for d in (-1,1):
        u=44+16*d
        f.poly(a,(44,h),(u,h-13+f.ear),(u-d,h-3),(44+d*9,h+3))
        f.poly('f5807d',(44+d*7,h-4),(u-d*2,h-10+f.ear),(u-d*3,h-2))
    f.oval(44,h,13,11,c)
    f.oval(44,h+5,11,6,CREAM)
    for x in (39,49):
        f.eye(x,h-1,False,'3cb4b7')
        f.line(a,2,(x,h-9),(x,h-6))
    f.box(43,h+3,4,2,'b14744')
    f.line(a,1,(41,h+6),(44,h+5),(47,h+6))
    for d in (-1,1):
        for j in (0,3):
            f.line(INK,1,(44+d*7,h+3+j),(44+d*16,h+1+2*j))


def thorny_spines(f,y):
    # Uneven pairs, each swept towards the tail.
    for x,height in ((17,3),(21,6),(25,4),(30,8),(34,3),(38,6)):
        tip=(x-height//2-1,y-4-height)
        f.poly('9b4340',(x-3,y-2),tip,(x+3,y-4))
        f.line('ffcf5c',2,tip,(x+1,y-4))
        f.dot(*tip,CREAM)
    for x in (20,28,36):
        f.oval(x,y-1,2,2,'b64a34')
        f.box(x-1,y-3,2,2,'ffca5c')
        f.box(x+3,y-2,2,2,'ffe881')


def thorny_head(f,h,asleep=False):
    a,b,c='853643','d9622b','ffa736'
    f.oval(46,h,11,9,b)
    f.oval(47,h,10,9,c)
    f.oval(53,h+3,7,5,c)
    f.oval(50,h+6,9,3,'ffe896')
    # The long horn projects backwards from the cheek, behind the brow.
    f.poly(b,(41,h+2),(33,h-6),(40,h-4),(36,h-13),(47,h-6))
    f.line('ffe077',2,(36,h-13),(44,h-6))
    f.poly(c,(45,h-6),(44,h-11),(51,h-7))
    f.line('ffea89',1,(44,h-11),(50,h-8))
    f.oval(49,h-1,5,5,'ffe77e')
    if asleep or f.blink:
        f.line(INK,2,(46,h-1),(48,h),(51,h),(52,h-1))
    else:
        f.oval(50,h-1,3,4,INK)
        f.box(49,h-3,2,2,'ffffff')
        f.box(50,h+1,2,1,'ac6161')
    f.oval(44,h+3,2,1,'f4794e')
    f.dot(57,h+1,a)
    f.line(a,1,(50,h+4),(52,h+5),(57,h+5),(59,h+4))


def thornydevil(f):
    a,b,c='873b3e','d9622b','ffa736'
    y=39+f.bob
    for i in range(17):
        t=i/16
        v=y+2+4*t-9*t*t+sin(f.t-3*t)*t*2
        f.oval(21-i,v,4-3*t,4-3*t,b if i%6<4 else c)
    for far in (True,False):
        if not far:
            f.oval(29,y,15,7,a)
            f.oval(29,y-1,15,6,b)
            f.oval(30,y+3,12,2,'ffce71')
            thorny_spines(f,y)
        for x,side in ((22,-1),(38,1)):
            step=side*(-1 if far else 1)
            lift=0 if f.idle else round(3*max(0,step*sin(f.t)))
            dx=0 if f.idle else round(-3*step*cos(f.t))
            knee=(x+side*5+dx//2,y+4-lift)
            u=x+(4 if far else -3)+dx
            v=50-lift
            tone=a if far else b
            f.line(tone,4,(x,y+1),knee,(u,v-2))
            if not far:
                f.line(c,2,(x,y+1),knee,(u,v-2))
            f.line(tone,1,(u-3,v+1),(u,v-1),(u+2,v+1))
            f.line(a if far else c,1,(u,v-1),(u+5,v))
    h=y-6+f.nod
    thorny_head(f,h)
    if f.idle and 3<=f.i<=5:
        f.line('ff6590',2,(56,h+6),(59,h+7),(61,h+7+(f.i==4)))


def sidewinder(f):
    a,b,c='88412e','d67433','fac75c'
    for j in range(5):
        f.oval(6+j,31+j*3+f.nod,2,2,b if j%2 else CREAM)
    for j in range(42):
        x=10+j*.93
        v=44+3*cos(f.t*2-j*.36)-max(0,j-28)**2*.105
        f.oval(x,v,4,4,a)
        f.oval(x,v-1,4,3,c if j%8<5 else b)
        if j%8==3:f.box(x-2,v-3,3,2,'723444')
    h=24+f.nod
    f.oval(48,h,10,7,c)
    f.oval(50,h+4,8,3,CREAM)
    f.poly(b,(40,h-3),(38,h-12),(46,h-5),(50,h-10),(53,h-4))
    f.eye(51,h-1,False,'f48832')
    f.dot(56,h,a)
    f.line(a,1,(55,h+4),(52,h+5),(49,h+4))
    if f.idle or f.i<6:
        f.line('eb3245',1,(56,h+4),(59,h+6),(61,h+4))
        f.line('eb3245',1,(59,h+6),(60,h+9))


def jackrabbit(f):
    a,b,c='724156','b5755d','edb477'
    lift=round(11*f.hop)
    y=37-lift+f.breathe
    h=y-9+f.nod
    f.oval(13,y,5,5,CREAM)
    f.oval(30,y,15,10,b)
    f.oval(33,y+3,12,7,CREAM)
    for j in (0,1):
        u=22+6*j-round(11*f.hop)
        v=51-lift-j*round(3*f.hop)
        f.line(a if not j else c,5,(22,y),(u-5,v-3),(u+5,v-1))
        f.line(b,3,(36+j*4,y),(34+j*5+10*f.hop,v-1))
        f.box(33+j*5+10*f.hop,v-1,6,2,CREAM)
    f.oval(23,y,9,9,c)
    for j in (0,1):
        u=40-12*j-14*f.hop+f.ear
        v=h-19+j*3+10*f.hop
        f.line(c,7,(43-j*5,h),(u,v))
        f.line('ee8380',3,(43-j*5,h-4),(u,v))
        f.oval(u,v,3,3,INK)
    f.oval(43,h,10,9,c)
    f.oval(50,h+4,7,4,CREAM)
    f.eye(46,h)
    f.box(55,h+1,3,2,a)
    f.box(52,h+7,2,3,CREAM)


def hoopoe(f):
    y=28+f.breathe
    h=y-6+f.nod
    bands=(INK,CREAM,'fc942e')
    f.wings(30,y,18,bands,True)
    f.poly(INK,(26,y-2),(4,y+3),(6,y+10),(24,y+6))
    f.line(CREAM,3,(12,y+2),(14,y+9))
    f.oval(30,y+1,14,7,'db5d28')
    f.oval(35,y,11,6,'ffa33f')
    for i in range(6):
        u=39-3*i
        v=h-14+i*2+f.ear
        f.line('ff8a26',3,(41,h),(u,v))
        f.line(CREAM,2,(u,v),(u+2,v+2))
        f.box(u-1,v-1,3,3,INK)
    f.oval(41,h,7,6,'ffae54')
    f.line(INK,2,(46,h),(55,h+3),(60,h+9))
    f.eye(43,h-1,True)
    f.wings(30,y,18,bands)


def roadrunner(f):
    y=31+f.bob
    h=17+f.nod
    f.legs(False,(26,34),y+4,6,2,('532e40','c16a2e','ffe594'))
    t=21+round(5*sin(f.t))
    f.poly('38324a',(23,y-2),(5,t-4),(3,t+3),(21,y+4))
    f.line(CREAM,2,(9,t-2),(7,t+3))
    f.oval(29,y,13,6,'754338')
    f.line(CREAM,6,(23,y+3),(35,y+3),(46,h))
    for j in range(4):
        f.line('cc864a',2,(19+j*4,y+2),(25+j*4,y-4))
    f.oval(46,h,8,6,'463448')
    for j in range(3):
        f.line('463448',3,(45,h-3),(32+j*3,h-7-j+f.ear))
    f.poly('ffa231',(51,h-1),(61,h+2),(50,h+3))
    f.line('21d7dd',2,(39,h+1),(44,h))
    f.box(38,h-2,4,2,'ff3d38')
    f.eye(48,h-1,True,CREAM)


def bighorn(f):
    a,b,c='643540','ab6145','e6a364'
    y=33+f.bob
    f.walk((16,36),y,10,5,4,(a,b,c))
    f.oval(11,y,4,6,CREAM)
    f.line(b,11,(37,y),(43,y-10))
    h=18+f.nod+(round(6*(1-cos(f.t))) if f.idle else 0)
    f.oval(48,h+3,8,10,c)
    f.oval(54,h+9,6,5,CREAM)
    f.box(56,h+6,4,3,INK)
    for i in range(27):
        t=i/26
        r=13-9*t
        x=38+r*cos(-5.5*t)
        v=h+r*sin(-5.5*t)
        f.oval(x,v,4-t*2,4-t*2,a)
        f.oval(x,v-1,3-t*2,3-t*2,'f7cb81' if i%3 else 'b47f53')
    f.line(CREAM,1,(30,h-9),(36,h-12),(42,h-11))
    f.eye(52,h+2,False,CREAM)


def armadillo(f):
    a,b,c='542f46','b96b71','f3b18a'
    y=38+f.bob
    f.walk((21,41),y,8,3,3,(a,b,c),CREAM)
    f.poly(a,(23,y+1),(4,y+7+f.nod),(18,y+7))
    f.oval(30,y-1,16,12,'6b4058')
    for j in range(9):
        x=17+j*3
        v=y-11+round((x-30)**2/28)
        f.line(b,2,(x,v),(x-2,y-3),(x,y+5))
        f.box(x-1,v,2,3,c)
        f.dot(x,y+1,c)
    h=y+f.nod
    f.oval(48,h,6,6,c)
    f.poly(c,(47,h),(53,h-1),(60,h+6),(48,h+6))
    f.oval(45-f.ear,h-7,2,5,b)
    f.eye(50,h,True)
    f.box(58,h+5,3,2,INK)


def tarantula_face(f,h,asleep=False):
    f.oval(34,h,12,10,'533249')
    f.oval(34,h-1,11,9,'80454a')
    f.line('b86246',2,(29,h-8),(32,h-10),(34,h-8),(36,h-10),(38,h-9))
    for side in (-1,1):
        x=34+side*5
        f.oval(x,h-1,4,5,'ffc778')
        if asleep or f.blink:
            f.line(INK,2,(x-3,h-2),(x-1,h-1),(x+1,h-1),(x+3,h-2))
        else:
            f.oval(x,h-1,3,4,INK)
            f.box(x-1,h-3,2,2,'ffffff')
            f.dot(x+1,h+1,'f7b493')
        f.box(x+side*3-1,h+3,3,1,'ff9792')
        # The fuzzy palps move independently of the walking feet.
        p=h+8-(f.flick//2 if asleep else round(sin(f.t+side)))
        f.oval(x,p,3,2,'532943')
        f.oval(x,p-1,2,2,'cf7050')
        f.box(x-1,p-2,2,1,'ffb06d')
    f.line(CREAM,1,(32,h+4),(33,h+5),(35,h+5),(36,h+4))


def tarantula(f):
    y=36+f.bob
    f.oval(28,y-5,12,10,'452942')
    f.oval(27,y-8,9,6,'a94c3b')
    f.line('ea843f',2,(20,y-11),(25,y-9),(32,y-12))
    # Two alternating sets of four legs. Keep daylight between the feet.
    for side in (-1,1):
        for j in range(4):
            step=side*(-1 if j%2 else 1)
            dx=0 if f.idle else step*round(1.4*sin(f.t))
            lift=0 if f.idle else round(4*max(0,step*cos(f.t)))
            u=32+side*(27-j*7)+dx
            v=51-lift
            x=32+side*(22-j*5)+dx
            k=y+1-j*3-lift//2
            f.line('512d45',3,(32,y+3),(x,k))
            f.line('452942',2,(x,k),(u,v))
            f.oval(x,k,2,2,'a74a37')
            f.box(x-1,k-1,3,2,'e98749')
    tarantula_face(f,y+f.nod)


def coyote(f):
    a,b,c='58354a','b66744','d9a56e'
    y=33+f.bob
    t=y+4+round(5*cos(f.t))
    f.poly(a,(20,y),(11,y-3),(3,t+9),(12,t+7),(19,y+5))
    f.line(c,4,(18,y-1),(9,t+3))
    f.walk((22,39),y,8,5,3,(a,b,c))
    f.line('76505a',4,(16,y-3),(24,y-6),(38,y-5))
    h=y-10+f.nod
    f.line(b,12,(38,y),(44,h))
    f.oval(46,h,8,8,c)
    for x in (40,48):
        f.poly(b,(x,h-2),(x-5,h-13+f.ear),(x+4,h-6))
        f.line('fa9473',2,(x,h-6),(x-2,h-10+f.ear))
    up=round(11*(1-cos(f.t))*.5) if f.idle else 0
    f.poly(CREAM,(38,h+3),(49,h),(60,h+1-up),(57,h+6-up*.6),(45,h+10),(41,h+12))
    f.box(57,h-up,4,3,INK)
    f.eye(48,h-2)
    f.line(a,2,(50,h+5),(56,h+4-up*.6))


if __name__ == '__main__':
    render(fennec,jerboa,camel,falcon,tortoise,oryx,scorpion,owl,hedgehog,scarab)
    render(sandcat,thornydevil,sidewinder,jackrabbit,hoopoe)
    render(roadrunner,bighorn,armadillo,tarantula,coyote)
