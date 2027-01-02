"""Rebuild the desert sleep atlases with Pillow. Fennec has its own file."""
from math import cos, sin

from forest_helpers import CREAM, INK, render


def roadrunner(f):
    # The second foot folds into the breast feathers.
    y,h=35-f.rise,27-f.nod
    f.line('c16a2e',3,(32,38),(34,45),(33,50))
    f.line('ffe594',1,(33,42),(34,47))
    f.box(30,50,10,2,'f79e38')
    f.poly('38324a',(25,y),(6,31-f.flick),(3,38-f.flick),(23,y+5))
    f.line(CREAM,2,(10,33-f.flick),(8,38-f.flick))
    f.oval(30,y,14,8,'754338')
    f.oval(34,y+3,10,6,CREAM)
    f.line(CREAM,6,(38,y+2),(43,h))
    f.folded_wing(y-1,'704137','935333','e6a762')
    for j in range(3):
        f.line('cc864a',2,(20+j*4,y+3),(26+j*4,y-4))
    f.oval(44,h,9,7,'463448')
    for j in range(3):
        f.line('463448',3,(44,h-3),(29+j*3,h-6-j))
    f.poly('ffa231',(49,h+1),(58,h+6),(49,h+4))
    f.line('21d7dd',2,(36,h+1),(42,h))
    f.box(37,h-2,4,2,'ff3d38')
    f.oval(46,h-1,4,3,CREAM)
    f.lid(46,h-1,2)


def bighorn(f):
    a,b,c='643540','ab6145','e6a364'
    h=35-f.nod
    f.oval(26,42,18,9,b)
    f.oval(26,38-f.rise,16,7,c)
    f.oval(12,40-f.rise,6,6,CREAM)
    f.line(a,5,(18,43),(15,48),(30,49))
    f.line(c,3,(18,43),(17,47),(27,48))
    f.box(28,47,5,4,a)
    f.oval(47,h+2,9,10,c)
    f.oval(54,h+9,6,5,CREAM)
    f.box(56,h+6,4,3,INK)
    f.line(a,1,(57,h+11),(54,h+12),(52,h+11))
    # The spiral curls down towards the folded hocks.
    for i in range(28):
        t=i/27
        r=14-10*t
        x=37+r*cos(-5.5*t)
        v=h+r*sin(-5.5*t)
        f.oval(x,v,4-t*2,4-t*2,a)
        f.oval(x,v-1,3-t*2,3-t*2,'f7cb81' if i%3 else 'b47f53')
    f.line(CREAM,1,(29,h-10),(35,h-13),(42,h-12))
    f.lid(52,h+3,3)
    f.oval(50,h+6,2,1,'ff9167')
    f.dot(56,h+7-f.flick*.5,'bf8058')


def armadillo(f):
    # Nine-banded armadillos tuck in without closing into a complete ball.
    a,b,c='542f46','b96b71','f3b18a'
    h=43-f.nod
    f.poly(a,(22,40),(5,51),(24,51))
    f.line(b,2,(8,50),(19,44))
    f.oval(29,39,18,12,'6b4058')
    f.oval(29,36-f.rise,17,11,'6b4058')
    for j in range(9):
        x=17+j*3
        v=25-f.rise+round((x-29)**2/26)
        f.line(b,2,(x,v),(x-2,37),(x,45))
        f.box(x-1,v,2,3,c)
        f.dot(x,42,c)
    f.oval(46,h,7,6,c)
    f.poly(c,(46,h),(50,h-1),(58,h+6),(46,h+7))
    f.oval(43-f.flick,h-6,3,5,b)
    f.line('fbac93',1,(42-f.flick,h-8),(43-f.flick,h-5))
    f.lid(49,h,2)
    f.box(56,h+5,3,2,INK)
    for x in (36,40):
        f.oval(x,49,2,1,CREAM)


def tarantula(f):
    # Knees tucked close and feet under the body, never curled onto the back.
    a,b,c='3e2849','ed6430','ffce68'
    y=42-f.rise
    f.oval(29,43,15,8,'40243f')
    f.oval(28,y-3,13,7,'bc412b')
    f.line('ffad29',3,(19,y-6),(27,y-3),(36,y-7))
    for side in (-1,1):
        for j in range(4):
            x=33+side*(22-j*4)
            v=43-j*2-f.nod
            f.line(a,4,(31,41),(x,v),(x+side*2,50))
            f.oval(x,v,3,3,b)
            f.box(x-1,v-2,3,1,c)
    h=43-f.nod
    f.oval(36,h,11,8,'51344e')
    for x in (31,41):
        f.oval(x,h-2,4,3,'f6be54')
        f.lid(x,h-2,2)
        f.oval(x,49-f.flick*.5,2,2,'dc695a')
    f.line(CREAM,1,(34,h+3),(36,h+4),(38,h+3))


def coyote(f):
    a,b,c='58354a','b66744','d9a56e'
    y,h=36-f.rise,32-f.nod
    f.oval(27,40,19,11,b)
    f.oval(25,y,16,10,c)
    f.line('76505a',4,(10,y+1),(17,y-7),(29,y-8),(38,y-5))
    f.oval(44,h,9,9,c)
    for x in (38,46):
        f.poly(b,(x,h-2),(x-6-f.flick,h-13),(x+4,h-6))
        f.line('fa9473',2,(x,h-6),(x-3-f.flick,h-10))
    f.poly(CREAM,(35,h+3),(46,h+1),(57,h+3),(55,h+8),(42,h+11),(37,h+8))
    f.box(54,h+2,4,3,INK)
    f.lid(46,h-1)
    f.line(a,1,(49,h+6),(52,h+7),(55,h+6))
    f.oval(43,h+3,2,1,'fa9473')
    f.oval(42,43,7,2,CREAM)
    f.poly(a,(10,34),(5,39),(12,49),(37,51),(53,46),(59,39),(49,42),(32,45),(18,41))
    f.line(b,6,(10,37),(16,44),(33,47),(48,44))
    f.line(c,2,(11,36),(20,42),(32,44),(41,43))


def sandcat(f):
    a,b,c='994930','e59851','ffce7a'
    y,h=40-f.rise,38-f.nod
    for i in range(16):
        f.oval(23-i,46-.05*i*i-f.flick*i/15,4,4,a if i%6<3 else c)
    f.oval(26,43,15,8,b)
    f.oval(26,y,14,8,c)
    for x in (18,23,28):
        f.poly(a,(x,y-6),(x+3,y-6),(x+1,y))
    for x in (38,50):
        f.oval(x,49,6,2,CREAM)
        f.line(b,1,(x+2,50),(x+2,51))
    for s in (-1,1):
        u=44+16*s
        f.poly(a,(44,h),(u,h-8+f.flick),(u-s,h+1),(44+s*9,h+3))
        f.poly('f5807d',(44+s*7,h-4),(u-s*2,h-6+f.flick),(u-s*3,h))
    f.oval(44,h,13,10,c)
    f.oval(44,h+5,11,5,CREAM)
    for x in (39,49):
        f.lid(x,h-1)
        f.line(a,2,(x,h-8),(x,h-5))
    f.box(43,h+3,3,2,'b14744')
    f.line(a,1,(41,h+5),(43,h+6),(44,h+5),(46,h+6),(48,h+5))
    for s in (-1,1):
        f.oval(44+s*8,h+2,2,1,'fa8d69')
        for j in (0,3):
            f.line(INK,1,(44+s*7,h+4+j),(44+s*16,h+3+2*j))


def thornydevil(f):
    a,b,c='702f41','db5223','ffa432'
    y,h=44-f.rise,43-f.nod
    for i in range(17):
        f.oval(22-i,46-i*i*.015-f.flick*i/16,4-i/8,4-i/8,b if i%5<3 else c)
    f.oval(30,46,16,5,a)
    f.oval(30,y,16,5,b)
    for j in range(6):
        x=17+5*j
        k=y-9-j%3*2
        f.poly(a,(x-2,y-4),(x-4,k),(x+3,y-4))
        f.line('ffe37a',2,(x-4,k),(x,y-5))
        f.oval(x,y+j%2,2,2,a if j%2 else 'ffc857')
    for x in (20,37):
        f.line(b,3,(x,45),(x-4,49),(x+3,50))
        f.line(c,1,(x-3,49),(x+3,49))
    f.poly(c,(38,h-2),(39,h-13),(46,h-8),(54,h-11),(53,h-4),(60,h+3),(54,h+7),(40,h+5))
    f.line(a,1,(47,h+4),(51,h+5),(59,h+3))
    f.oval(49,h,5,3,'ffe482')
    f.lid(49,h)
    f.dot(56,h+1,a)


def sidewinder(f):
    # Stack overlapping loops, leaving the striped rattle motionless on top.
    a,b,c='88412e','d67433','fac75c'
    for y,offset,r in ((36-f.rise,12,14),(41-f.nod,10,17),(47,8,21)):
        for i in range(r*2):
            x=offset+i
            v=y-round(3*((i-r)/r)**2)
            f.oval(x,v,4,4,a)
            f.oval(x,v-1,4,3,c if i%9<5 else b)
            if i%9==3:
                f.box(x-2,v-3,3,2,'723444')
    for j in range(6):
        f.oval(12+j*2,40-j*2,2,2,b if j%2 else CREAM)
    h=36-f.nod
    f.oval(44,h,11,7,c)
    f.oval(46,h+4,9,3,CREAM)
    f.poly(b,(36,h-3),(34,h-11),(42,h-5),(46,h-10),(49,h-4))
    f.oval(47,h-1,4,3,'f48832')
    f.lid(47,h-1)
    f.dot(52,h,a)
    f.line(a,1,(51,h+4),(48,h+5),(45,h+4))


def jackrabbit(f):
    a,b,c='724156','b5755d','edb477'
    y,h=38-f.rise,35-f.nod
    f.oval(12,y+4,6,6,CREAM)
    f.oval(30,41,16,10,b)
    f.oval(28,y,13,9,c)
    f.oval(24,42,10,8,c)
    f.line(b,2,(23,36),(28,37),(31,41),(29,46))
    f.oval(29,49,10,2,c)
    f.oval(42,49,6,2,CREAM)
    for j in (0,1):
        u=30-9*j
        v=h-17+j*6-f.flick*j
        f.line(c,7,(43-j*5,h),(u,v))
        f.line('ee8380',3,(42-j*5,h-3),(u,v))
        f.oval(u,v,3,3,INK)
    f.oval(43,h,11,10,c)
    f.oval(50,h+5,7,4,CREAM)
    f.lid(46,h)
    f.oval(43,h+4,2,1,'ee8380')
    f.box(55,h+2,3,2,a)
    f.line(a,1,(55,h+4),(54,h+6),(52,h+6))
    f.box(52,h+8,2,2,CREAM)


def hedgehog(f):
    a,b,c,d='583046','a14b38','e88643','ffda7b'
    y=36-f.rise
    f.oval(30,37,19,14,a)
    for i,n in enumerate((5,6,6,5)):
        for j in range(n):
            x=15+j*6+(3 if n==5 else 0)
            z=y-10+i*6+round((x-29)**2*.015)
            f.poly(b,(x-4,z+2),(x-6,z-7),(x+4,z-1),(x+4,z+3))
            f.poly(c,(x-2,z),(x-6,z-7),(x+3,z-2))
            f.line(d,2,(x-6,z-7),(x-2,z-5))
    h=42-f.nod
    f.oval(42,h,9,8,c)
    f.oval(37,h-7,4,5,d)
    f.oval(37,h-7,2,3,'d86556')
    f.oval(44,h+2,9,6,CREAM)
    f.lid(45,h)
    f.oval(53,h+3,2,2,INK)
    f.dot(53,h+2,'fffdf1')
    f.oval(41,h+4,2,1,'ff9885')
    x=26+f.flick
    f.poly('258566',(x-2,y-14),(x-12,y-20),(x-5,y-20),(x,y-17),(x+9,y-23),(x+6,y-17))
    for j in range(5):
        angle=j*1.257
        f.oval(x+4*sin(angle),y-19+4*cos(angle),3,3,'fc486a' if j%2 else 'd32658')
    f.oval(x,y-19,2,2,'ffd439')
    f.box(x-1,y-20,2,1,CREAM)


def scarab(f):
    a,b,c,d='242356','24469b','119caa','5ffcdc'
    y=43-f.rise
    f.oval(20,44,14,7,a)
    f.oval(20,y-2,13,8,b)
    f.oval(20,y-4,12,6,c)
    for j in range(3):
        f.line(a,1,(14+j*5,y-8),(11+j*5,y-5),(11+j*5,y+1))
        f.line(d,1,(15+j*5,y-9),(13+j*5,y-7))
        f.line(c,2,(12+j*6,46),(10+j*6,49),(14+j*6,50))
    f.line('a0ffe7',2,(13,y-8),(19,y-10),(23,y-10))
    # No rolling. The lowered antenna rests against the ball.
    h=43-f.nod
    f.line(a,2,(29,h),(31,h-8),(37,h-10+f.flick))
    f.oval(37,h-10+f.flick,2,2,'ffaf3d')
    f.oval(49,40,11,11,'a6442e')
    f.oval(49,39,11,10,'e57823')
    f.oval(49,37,10,8,'ffc435')
    for j in range(6):
        angle=j*1.047
        f.oval(49+7*cos(angle),40+7*sin(angle),1,1,'dc7522' if j%2 else 'fff187')
    f.line('fffbaf',2,(41,36),(44,32),(49,31))
    f.box(44,35,2,2,'fffef0')
    f.oval(32,h,7,6,c)
    f.oval(33,h,4,3,'85efdd')
    f.lid(33,h)


def camel(f):
    a,b,c,d='904334','cf6630','ea973a','ffd976'
    y,h=39-f.rise,32-f.nod
    f.line(b,2,(14,37),(8,42),(6,48))
    f.oval(6,48,2,3,'6c3042')
    f.oval(26,42,16,8,b)
    f.oval(25,y-2,15,7,c)
    f.poly(c,(12,y-3),(17,y-10),(20,y-16),(26,y-17),(30,y-13),(32,y-8),(39,y-3))
    f.line(d,2,(13,y-6),(17,y-10),(20,y-16),(26,y-17),(29,y-14))
    f.poly(b,(16,y-6),(19,y-11),(21,y-12),(19,y-4))
    # Knees and hocks folded under the sternal pad.
    f.line(a,5,(15,42),(14,48),(27,49))
    f.line(c,3,(15,42),(15,47),(24,48))
    f.line(a,5,(38,43),(43,49),(31,49))
    f.line(c,3,(38,42),(42,48),(33,48))
    f.line(b,10,(36,41),(42,38),(44,h-4))
    f.line(c,8,(37,40),(41,36),(44,h-5))
    f.line(d,2,(36,y-4),(40,h-4),(43,h-6))
    f.oval(48,h,8,7,c)
    f.oval(54,h+6,6,5,'ffcb77')
    f.oval(42-f.flick,h-5,3,3,b)
    f.line(d,2,(45,h-6),(50,h-6),(52,h-4))
    f.lid(49,h+1)
    f.box(56,h+4,2,1,'814338')
    f.line(a,1,(58,h+7),(54,h+8),(52,h+7))
    f.poly('a03048',(16,y-5),(31,y-5),(34,y+2),(25,y+5),(16,y+2))
    f.poly('13838b',(17,y-5),(30,y-5),(32,y+1),(25,y+3),(17,y+1))
    for x in [20,25,30]:
        f.poly('ffed92',(x-2,y-2),(x,y-4),(x+2,y-2),(x,y))
        f.dot(x,y-2,'dd4a38')
        f.line('fb4d39',2,(x,y+4),(x,y+6))


def jerboa(f):
    y,h=41-f.rise,34-f.nod
    f.oval(28,43,11,8,'ec8d54')
    f.oval(28,y,11,9,'ffba72')
    f.oval(34,44,7,6,CREAM)
    f.oval(24,43,7,6,'ec8d54')
    f.oval(24,42,6,5,'ffba72')
    f.oval(38,h-8,4,7,'dc7955')
    f.oval(38,h-8,2,5,'ffb086')
    f.oval(29-f.flick,h-8,5,8,'ffbe75')
    f.oval(29-f.flick,h-8,3,6,'f28b85')
    f.oval(36,h,10,8,'ffbe75')
    f.oval(38,h+4,7,4,CREAM)
    f.lid(38,h-1)
    f.box(44,h+1,3,2,'643444')
    f.line('a46158',1,(40,h+3),(49,h+2))
    f.line('a46158',1,(40,h+4),(50,h+5))
    f.oval(33,h+3,2,1,'fa9281')
    f.oval(39,43,4,2,'ffd3a2')
    f.oval(35,48,7,2,'b66059')
    f.line('a56156',2,(20,40),(13,43),(17,49),(29,50),(46,50),(50,46))
    f.line(CREAM,1,(19,42),(15,44),(18,48),(27,49),(45,49))
    f.oval(50,45,3,2,'623044')
    f.dot(49,44,CREAM)


def tortoise(f):
    # Pull the entire neck behind the projecting upper lip of the shell.
    y=39-f.rise
    f.oval(30,40,18,11,'773943')
    f.oval(30,y-2,17,11,'ab5531')
    for x,v,k in [(20,-5,4),(30,-8,5),(39,-5,4),(17,1,3),(25,0,5),(35,0,4),(43,1,3)]:
        f.poly('ed9735',(x-k,y+v),(x-2,y+v-4),(x+2,y+v-4),(x+k,y+v),
               (x+2,y+v+3),(x-2,y+v+3))
        f.line('ffc84e',2,(x-2,y+v-2),(x+1,y+v-2))
    f.oval(16,48,5,3,'306551')
    f.oval(40,48,4,3,'306551')
    f.oval(46,45,7,5,'75ac56')
    f.oval(47-f.nod,45,6,4,'d1d75b')
    f.oval(48-f.nod,47,5,2,'ffe583')
    f.lid(48-f.nod,45,2)
    f.dot(52-f.nod,46,'306551')
    f.line('ffe282',3,(11,y+3),(20,y+6),(35,y+6),(46,y+3))
    f.line('9d4f37',1,(13,y+5),(22,y+8),(35,y+8),(41,y+6))


def oryx(f):
    a,b,c,d='504059','b48979','edd9b0','ffffe5'
    y,h=34-f.rise,31-f.nod
    f.line(b,2,(15,y-2),(10,36),(7,41))
    f.oval(7,43,2,3,a)
    for x in (15,20,34,39):
        # Only the near hind hoof is resting on its tip.
        v=49 if x==20 else 51
        k=x-3 if x==20 else x
        f.line(a if x in (15,34) else b,3,(x,36),(k,44),(x,v-2))
        f.box(x-2,v-2,5,3,a)
    f.oval(26,34,16,8,c)
    f.oval(25,y-2,15,6,d)
    f.line(b,2,(15,39),(23,41),(35,40))
    f.line(c,10,(36,35),(43,h+2))
    f.line(d,6,(34,y-3),(42,h))
    for side in (0,1):
        x=46-side*4
        f.line(a,2,(x,h-5),(x-10,h-15),(x-20,h-22+side*3))
        f.line('d1986e',1,(x-2,h-8),(x-10,h-15))
    f.oval(45,h,8,7,d)
    f.oval(52,h+6,6,4,c)
    f.poly(a,(45,h-6),(48,h-6),(51,h+2),(55,h+6),(52,h+7),(46,h+1))
    f.oval(56,h+5,2,2,INK)
    f.poly(d,(40,h),(30,h-6+f.flick),(37,h-6+f.flick),(43,h-2))
    f.line('e38d83',2,(34,h-4+f.flick),(40,h-2))
    f.lid(47,h)
    f.line(a,1,(56,h+8),(52,h+8),(50,h+7))


def scorpion(f):
    a,b,c,d='802342','cb3f30','f47131','ffcc52'
    y,h=44-f.rise,41-f.nod
    for x in (19,24,29,34):
        f.line(a,3,(x,44),(x-4,48),(x-3,50))
        f.dot(x-3,50,d)
    for j in range(8):
        t=j*.43
        x=19-10*sin(t)
        v=43-9*(1-cos(t))-f.rise*j/7
        f.oval(x,v,4,4,a)
        f.oval(x,v-1,3,3,b if j<5 else c)
        f.box(x-1,v-3,3,1,d)
    f.poly('50213e',(x+1,v-3),(x+7,v-2),(x+12,v+5),(x+4,v+2),(x,v+2))
    f.line('c95969',1,(x+5,v-2),(x+9,v+3))
    f.oval(27,44,13,6,a)
    for j in range(3):
        f.oval(19+j*5,y-1,4,5,b)
        f.line(c,2,(18+j*5,y-5),(17+j*5,y-2))
    f.oval(39,h,10,8,c)
    for x in (35,43):
        f.lid(x,h-1,2)
    f.line(a,1,(37,h+2),(39,h+3),(41,h+2))
    for x,v in ((51,43),(36,48)):
        f.oval(x,v,7,3,b)
        f.poly(c,(x-5,v),(x-1,v-4),(x+7,v-4),(x+5,v-1))
        f.line(d,1,(x-3,v-3),(x+3,v-4))


def hoopoe(f):
    y,h=31-f.rise,21-f.nod
    f.perch(dry=True)
    f.poly(INK,(28,28),(6,36),(8,42),(23,38))
    f.line(CREAM,3,(13,34),(15,41))
    f.oval(32,31,14,10,'db5d28')
    f.oval(35,y,12,10,'ffa33f')
    for i in range(5):
        u=34-3*i
        v=h-11+i*2+f.flick
        f.line('ff8a26',3,(41,h),(u,v))
        f.line(CREAM,2,(u,v),(u+2,v+2))
        f.box(u-1,v-1,3,3,INK)
    f.oval(40,h,9,7,'ffae54')
    f.line(INK,2,(39,h+3),(35,h+6),(22,h+10))
    f.lid(39,h)
    f.folded_wing(y,INK,'e3722e',CREAM)
    for i in range(3):
        f.line(CREAM,2,(16+i*4,y+4-i*2),(19+i*4,y+8-i*2))
    for x in (29,35):
        f.toes(x)


def falcon(f):
    a,b,c='423049','774148','b56545'
    y,h=29-f.rise,21-f.nod
    f.perch(dry=True)
    f.poly(b,(27,30),(8,40),(11,47),(30,39))
    f.line('ffe5a0',2,(13,38),(16,45))
    f.oval(33,30,13,11,b)
    f.oval(36,y,11,11,'fff0c4')
    for x in (38,42):
        f.line(c,1,(x-1,y+3),(x,y+5),(x+1,y+3))
    f.oval(37,h,10,10,a)
    f.oval(39,h+2,8,6,CREAM)
    f.poly(a,(35,h-5),(43,h-5),(46,h-2),(39,h-2),(36,h+3))
    f.lid(40,h+1)
    f.folded_wing(y,a,b,'e89957')
    f.poly('ffb533',(35,h+1),(30,h+1),(27,h+6),(31,h+4),(35,h+4))
    f.line('ffe785',1,(29,h+3),(31,h+1),(34,h+1))
    for x in (31,37):
        f.toes(x)


def owl(f):
    a,b,c,d='593549','92503b','d68b50','ffdf94'
    y,h=32-f.rise,22-f.nod
    f.perch(dry=True)
    f.oval(32,32,13,10,b)
    f.oval(34,y,10,9,d)
    for x in (28,34,40):
        f.line(b,1,(x-1,y+5),(x,y+6),(x+1,y+5))
    for x in (21,43):
        f.oval(x,y,4,8,a)
        f.line(c,2,(x-1,y+1),(x,y+4))
    f.oval(32,h,15,12,b)
    f.oval(32,h-2,14,10,c)
    for dx in (-6,6):
        f.oval(33+dx,h+1,6,7,CREAM)
        f.oval(33+dx,h+1,5,5,'ffda75')
        f.lid(33+dx,h+2)
        f.line(d,2,(33+dx*2,h-6),(33+dx,h-7),(33+dx//2,h-5))
    f.poly('ef7028',(31,h+4),(35,h+4),(33,h+8))
    f.line(d,1,(30,h-10),(34,h-10))
    for x in (28,37):
        f.toes(x)


if __name__ == '__main__':
    render(roadrunner,bighorn,armadillo,tarantula,coyote,sandcat,thornydevil,
           sidewinder,jackrabbit,hedgehog,scarab,camel,jerboa,tortoise,oryx,
           scorpion,perched=(hoopoe,falcon,owl))
