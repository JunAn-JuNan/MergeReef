"""Rebuild rainforest sleeping poses with Pillow. Red panda has its own file."""
from math import cos, sin

from forest_helpers import CREAM, INK, render


def leaf(f, ceiling=False):
    # A broad blade curling up at the tip, with the central vein as a foothold.
    y=9 if ceiling else 45
    f.poly('168149',(4,y-6),(16,y-4),(38,y-7),(55,y-3),(60,y+2),(48,y+1),
           (36,y+5),(20,y+6),(11,y+3))
    f.poly('94d832',(4,y-6),(17,y-3),(37,y-7),(55,y-3),(59,y+1),(40,y-2),(21,y+1))
    f.line('e9ff8b',1,(7,y-4),(20,y),(40,y-3),(57,y+1))
    for x in (18,26,34):
        f.line('88cf46',1,(x,y+4),(x+5,y))


def okapi(f):
    a,b,c='472543','703045','ad4638'
    y,h=39-f.rise,33-f.nod
    f.line(a,3,(14,35),(8,41),(6,49-f.flick))
    f.oval(27,42,17,9,b)
    f.oval(26,y,16,8,c)
    f.oval(18,43,9,8,b)
    f.line(a,4,(16,48),(30,49))
    f.line(a,5,(35,44),(35,49),(46,49))
    for j in range(3):
        v=37+3*j
        f.line(CREAM,2,(11+j,v),(21,v+2),(25,v))
        f.line(CREAM,1,(31,v+4),(38,v+5))
    f.line(b,11,(34,y),(42,h))
    f.line(a,3,(33,y-4),(41,h-3))
    for x in (40,47):
        f.oval(x-3,h-6+f.flick,4,6,b)
        f.oval(x-3,h-6+f.flick,2,4,'d97867')
    f.oval(45,h,9,8,'c09380')
    f.poly(CREAM,(45,h),(55,h),(59,h+7),(54,h+10),(42,h+6))
    f.oval(56,h+6,3,3,a)
    f.lid(48,h-1)
    f.oval(44,h+3,2,1,'f69277')
    f.line(a,1,(51,h+6),(53,h+7),(56,h+6))


def tiger(f):
    a,b,c='98392b','ee671b','ffa52c'
    y,h=38-f.rise,36-f.nod
    f.oval(25,41,17,10,a)
    f.oval(24,y,16,9,b)
    for j in range(5):
        x=13+j*5
        f.poly(INK,(x,y-6),(x+3,y-8),(x+2,y+j%2*4))
    f.line(c,5,(23,43),(13,47),(5,48))
    f.oval(8,49,5,2,CREAM)
    # Wrap the ringed tip around the stretched hind legs.
    for j in range(27):
        t=j/26
        x=9+22*t-4*sin(t*5)
        v=38+10*min(1,3*t)-4*t**5-f.flick*t
        f.oval(x,v,3,3,INK if j%7<3 else c)
    for x in (38,51):
        f.oval(x,48,8,3,b)
        f.oval(x+1,49,6,2,CREAM)
        f.line(a,1,(x+3,50),(x+3,51))
    for x in (38,54):
        f.oval(x,h-8,4,4,INK)
        f.oval(x,h-8,2,2,'f9a384')
    f.oval(46,h,13,11,b)
    for x in (40,46,52):
        f.poly(INK,(x-2,h-9),(x+2,h-9),(x,h-4))
    for s in (-1,1):
        x=46+s*5
        f.lid(x,h-1)
        f.oval(x-s*2,h+6,6,4,CREAM)
        f.line(INK,2,(46+12*s,h+1),(46+9*s,h+2))
        f.oval(46+9*s,h+4,2,1,'f98957')
    f.oval(46,h+4,3,2,INK)
    f.line(a,1,(43,h+7),(46,h+6),(49,h+7))


def atlasmoth(f):
    leaf(f,ceiling=True)
    # Six feet brace the underside. The forewing covers the hindwing.
    for i in range(6):
        x=27+i*3
        f.line(INK,1,(x,18),(x-2,13),(x+1,10))
    f.oval(32,18,13,3,'61293a')
    f.oval(44,17,5,4,'ef923a')
    f.lid(45,17,2)
    f.line(INK,1,(47,16),(51,14),(55,16+f.flick))
    v=47-f.rise
    f.poly('892546',(16,19),(38,18),(30,v-6),(16,v-2),(9,v-12))
    f.line('ffc138',3,(13,v-12),(17,v-6),(26,v-10))
    f.poly('ffd27c',(16,24),(18,33),(26,24))
    f.poly('892546',(22,21),(42,20),(51,v-10),(50,v+1),(41,v),(27,v-9))
    f.line('f8862f',4,(28,24),(40,v-5),(47,v-2),(48,v-9))
    f.poly(CREAM,(31,23),(40,24),(44,v-10))
    f.line('f99b97',1,(25,24),(28,v-12),(37,v-3))
    f.oval(46,v-5,2,2,INK)
    f.dot(46,v-6,CREAM)


def lemur(f):
    dark,shade,fur,silver='40314d','695b77','93849b','c9b7bb'
    y,h=34-f.rise,24-f.nod
    f.perch(47)
    f.oval(29,36,14,11,shade)
    f.oval(28,y-1,13,11,fur)
    f.oval(34,y+3,8,9,CREAM)
    f.oval(37,47,4,2,dark)
    # The rings wrap the torso, with one hand resting on the last one.
    for i in range(38):
        t=i/37
        x=18-11*sin(4.6*t)+18*t
        v=28+15*min(1,t*2)-5*t**5-f.flick*t
        f.oval(x,v,4,4,INK if i//5%2==0 else CREAM)
    for s in (-1,1):
        u=37+s*11
        f.oval(u,h-5,5,6,silver)
        f.oval(u,h-5,4,5,CREAM)
        f.oval(u,h-5,3,3,'dd8c86')
    f.oval(37,h,13,11,silver)
    f.oval(38,h+1,13,10,CREAM)
    f.poly(fur,(32,h-9),(35,h-12),(37,h-10),(41,h-11),(43,h-9),(38,h-4))
    for s in (-1,1):
        u=38+6*s
        f.oval(u,h-1,6,5,dark)
        f.lid(u,h,3,CREAM)
        f.box(u+2*s-1,h+5,3,1,'fb957f')
    f.oval(39,h+4,2,1,INK)
    f.line(dark,1,(37,h+7),(39,h+8),(42,h+6))
    f.line(fur,5,(25,30),(26,37),(31,41))
    f.oval(32,41,4,3,dark)
    f.line(silver,1,(30,40),(33,41))


def cassowary(f):
    y,h=33-f.rise,29-f.nod
    for x in (21,33):
        f.line('846965',4,(x,37),(x-1,44),(x,49))
        f.box(x-2,49,8,3,INK)
    f.oval(26,34,18,10,'1c203d')
    f.oval(25,y,17,10,'1c203d')
    for j in range(6):
        f.line('383561',3,(21+j*3,y-8),(16+j*3,y-1),(9+j*4,y+7))
    f.line('1546a2',8,(37,y),(42,h+4),(44,h))
    f.line('11ccfa',3,(41,y),(45,h+4),(47,h))
    f.line('ef243b',4,(45,h+5),(47+f.flick,h+13))
    f.oval(45,h,8,7,'0087de')
    f.poly('923d32',(38,h-3),(43,h-10),(48,h-10),(51,h-4))
    f.line('ffad64',2,(41,h-7),(44,h-10),(48,h-10))
    f.poly(INK,(50,h-1),(55,h+8),(49,h+5))
    f.oval(46,h,4,3,'ffc033')
    f.lid(46,h)


def hornbill(f):
    y,h=32-f.rise,22-f.nod
    f.perch()
    f.line(CREAM,7,(23,32),(8,43))
    f.line(INK,5,(12,36),(15,42))
    f.oval(32,31,14,10,INK)
    f.oval(36,y+3,10,6,CREAM)
    f.oval(40,h,10,10,INK)
    # Show the casque and tuck the long bill back across the shoulder.
    f.poly('ffc339',(36,h-3),(24,h-1),(18,h+3),(16,h+9),(21,h+6),(36,h+5))
    f.line('dc5423',2,(35,h+4),(24,h+3),(18,h+6))
    f.poly('f4421d',(38,h-5),(33,h-11),(27,h-11),(21,h-15),(23,h-7),(26,h-3),(33,h-2))
    f.line('ff9031',2,(35,h-5),(29,h-6),(24,h-9))
    f.oval(41,h,5,4,'f35830')
    f.lid(41,h)
    f.folded_wing(y,'1e1e39','394267','7885ac')
    for x in (31,37):
        f.toes(x)


def leafcutter(f):
    leaf(f)
    for i in range(6):
        x=21+i*4
        f.line('6c2339',2,(x,38),(x-3,41),(x-2,45))
    for x,w,y in [(17,9,37-f.rise),(30,5,39),(42,8,38-f.nod)]:
        f.oval(x,y,w,w-2,'a62829')
        f.oval(x,y-2,w-1,w-4,'fa5723')
        f.box(x-3,y-w+3,4,1,'ffb042')
    f.line(INK,1,(42,33),(48,29),(54,32+f.flick))
    f.line(INK,1,(47,34),(52,31),(56,35+f.flick))
    f.oval(43,38-f.nod,4,3,'ffce50')
    f.lid(43,38-f.nod)


def anteater(f):
    a,b,c='46334c','9c7361','d19761'
    y,h=38-f.rise,38-f.nod
    f.oval(28,42,18,9,b)
    f.oval(26,y,16,8,c)
    f.oval(42,49,11,2,CREAM)
    # The giant brush turns up from the rump and drapes across the spine.
    f.oval(15,38,11,10,a)
    for j in range(6):
        f.poly(a if j%2 else b,(5,41+j),(10,y-9+j),(19,y-15+j*2),
               (31,y-13+j*2),(42-j,y-4+j*2),(24,y-5+j*2))
    f.line(c,2,(10,y-5),(20,y-12),(28,y-11))
    f.poly(CREAM,(20,y-6),(35,y-3),(43,45),(38,48))
    f.poly(INK,(23,y-4),(35,y-1),(43,44),(37,45))
    f.oval(42,h,8,7,b)
    f.oval(39,h-5-f.flick,3,3,a)
    f.poly(c,(42,h-3),(57,h+7),(58,h+10),(53,h+10),(41,h+4))
    f.lid(45,h)
    f.box(55,h+7,4,3,INK)


def orangutan(f):
    a,b,c='7c2c29','cb4825','fd882c'
    y,h=34-f.rise,26-f.nod
    f.perch(47)
    f.oval(30,36,17,12,a)
    f.oval(27,y-3,14,13,b)
    f.oval(36,h,14,13,b)
    f.oval(36,h-3,12,10,c)
    f.oval(37,h,10,9,'713442')
    f.oval(38,h+6,9,6,'dc895d')
    f.oval(38,h+2,3,2,INK)
    for x in (32,42):
        f.lid(x,h-2,3,CREAM)
    f.line(a,1,(32,h+7),(37,h+9),(43,h+7))
    for s in (1,-1):
        x=32+16*s
        f.line(b,8,(32+12*s,y-7),(x,39),(32-2*s,44))
        f.line(c,2,(32+13*s,y-7),(x,38),(32+5*s,42))
        f.oval(32-3*s,44,5,3,'663543')
    for i in range(6):
        x=10+i*7
        f.poly('46853d',(x,48),(x-2,41+i%3),(x+9,47),(x+12,50))
        f.line('80b93f',1,(x,44+i%3),(x+6,48))


def squirrelmonkey(f):
    a,b,c,d='60334a','ad5933','eb9232','ffd557'
    y,h=34-f.rise,24-f.nod
    f.perch(47)
    # A loose hook at the back balances the animal. The feet grip the fork.
    curve=[(26,41),(15,41),(11,36),(12,29),(16,25),(21,25+f.flick),(22,31+f.flick)]
    f.line(a,5,*curve)
    f.line(c,3,*curve[:5])
    f.line(d,1,*curve[:4])
    f.oval(30,37,11,10,b)
    f.oval(30,y,10,9,c)
    f.oval(32,40,8,6,CREAM)
    for x in (25,38):
        f.oval(x,47,4,2,a)
    for s in (-1,1):
        f.oval(36+s*11,h,5,5,c)
        f.oval(36+s*11,h,3,3,'ee8561')
    f.oval(36,h,12,12,a)
    f.oval(36,h-2,11,10,b)
    f.poly(c,(30,h-9),(28,h-15),(34,h-12),(37,h-16),(41,h-10))
    for s in (-1,1):
        f.oval(37+s*5,h+1,6,8,CREAM)
        f.lid(38+s*5,h)
        f.oval(37+s*8,h+4,2,1,'ff9273')
    f.oval(38,h+6,6,4,a)
    f.box(37,h+3,3,2,INK)
    f.line('ffaf81',1,(36,h+7),(38,h+8),(41,h+6))
    for s in (-1,1):
        f.line(c,4,(34+s*9,33),(34+s*8,39),(34-s*2,41))
        f.oval(34-s*2,41,2,2,a)


def flyingfox(f):
    a,b,c,d='362043','612862','944278','cf6381'
    f.perch(8,dry=True)
    for s in (-1,1):
        x=32+5*s
        f.line(a,3,(x,19),(x,8),(x+2,7))
        f.line('de824a',1,(x+2,7),(x+3,8),(x+2,11))
    h=36+f.nod
    f.oval(32,24,9,12,a)
    f.oval(32,h-7,9,6,'dc6633')
    f.line('ffab42',2,(25,h-6),(32,h-9),(39,h-6))
    for s in (-1,1):
        u=32+10*s
        f.poly(a,(u,h),(u+s*2,h+13),(u-s*8,h+6))
        f.line('f07c78',2,(u+s,h+9),(u-s*3,h+4))
    f.oval(32,h,10,8,a)
    f.oval(32,h-3,6,4,'944548')
    for x in (27,37):
        f.lid(x,h+2,2,'ffca63')
    f.oval(32,h-2,2,1,INK)
    f.line(CREAM,1,(30,h-4),(32,h-5),(35,h-4))
    for s in (-1,1):
        u=32+s*(11+f.rise)
        f.poly(b,(32+s*3,13),(u,20),(u,32),(32,26),(32-s*3,15))
        f.poly(c,(u,19),(u,30),(32,21))
        f.line(d,1,(u,22),(32+s,15))
        f.line('d592d3',1,(u,29),(32,21))


def jaguar(f):
    a,b,c,d='b65928','e28c31','ffb536','ffe386'
    y,h=38-f.rise,37-f.nod
    f.oval(28,41,17,10,b)
    f.oval(28,y,16,9,c)
    for x,v in [(16,-1),(23,-6),(25,1),(32,-3),(34,4),(19,5),(13,3)]:
        f.oval(x,y+v,2,2,'53303a')
        f.dot(x,y+v,'ed8431')
    f.oval(47,48,11,3,CREAM)
    f.line(a,1,(52,48),(52,50))
    f.oval(39,h-7,4,5,INK)
    f.oval(39,h-7,2,3,'f78978')
    f.oval(50,h-7,3,4,INK)
    f.oval(45,h,11,9,c)
    f.oval(49,h+4,8,5,CREAM)
    f.oval(39,h+2,2,2,'543137')
    f.oval(42,h-4,1,2,'543137')
    f.box(45,h-8,2,3,'543137')
    f.box(50,h-7,2,3,'543137')
    f.lid(48,h-1)
    f.poly('482136',(52,h+1),(57,h+1),(54,h+4))
    f.line(a,1,(54,h+4),(52,h+5),(49,h+5))
    f.dot(47,h+3,a)
    f.dot(46,h+5,a)
    f.line(a,6,(13,36),(8,40),(12,48),(24,48),(35,46))
    f.line(c,4,(13,36),(8,40),(12,48),(24,49),(35,46))
    for x in (12,19,27):
        f.line('57313c',2,(x,47),(x+1,50))
    f.line(INK,5,(35,46),(39,44-f.flick))


def treefrog(f):
    a,b,c,d='1a7870','4fbd4a','a2df3d','e0fa64'
    y,h=37-f.rise,34-f.nod
    leaf(f)
    f.oval(29,y,14,8,b)
    f.oval(34,40,10,5,'ffe97e')
    f.oval(22,39,8,6,c)
    f.line('288948',2,(16,40),(21,36),(26,37))
    f.oval(38,h,12,7,c)
    f.oval(40,h+4,9,4+f.nod,CREAM)
    # A sliver of the red iris remains visible below each green eyelid.
    for x in (33,44):
        f.oval(x,h-4,6,6,b)
        f.oval(x,h-3,5,4,'fd4927')
        f.oval(x,h-5,5,5,c)
        f.lid(x,h-3)
    f.line(a,1,(36,h+2),(39,h+4),(44,h+4),(48,h+2))
    for x in (40,43):
        f.dot(x,h+1,a)
    f.line(c,4,(32,38),(33,43),(39,44))
    f.line(d,1,(32,38),(34,42),(39,43))
    for x in (22,40):
        for j in (-1,0,1):
            f.line('ff9621',2,(x,43),(x+j*4,46))
            f.oval(x+j*4,46,1,1,'ffad33')


def toucan(f):
    a,b,c='252341','383462','464e83'
    y,h=32-f.rise,20-f.nod
    f.perch()
    f.poly(b,(24,31),(8,39),(8,47),(26,38))
    f.line('df394b',3,(18,40),(23,38))
    f.oval(33,31,14,10,a)
    f.oval(41,h,11,11,a)
    f.oval(42,h+6,9,8,CREAM)
    f.oval(40,y+4,6,4,'ffd134')
    f.oval(41,h,5,5,'20cfe5')
    f.lid(41,h)
    # Bill turned back into the scapular feathers.
    f.poly('f5712d',(35,h-3),(25,h-4),(16,h-1),(13,h+4),
           (15,h+10),(18,h+11),(21,h+7),(33,h+7),(35,h+5))
    f.poly('ffbd19',(34,h-3),(24,h-4),(16,h),(17,h+4),(34,h+4))
    f.line('fff28c',2,(32,h-2),(25,h-3),(20,h-1))
    f.poly(a,(17,h),(14,h+2),(13,h+6),(16,h+11),(20,h+8),(19,h+3))
    f.line('c43932',1,(34,h+5),(20,h+5))
    f.folded_wing(y,a,b,c)
    for x in (31,37):
        f.toes(x)


def macaw(f):
    a,b,c,d='82314d','c02b47','fb4542','ff7953'
    y,h=31-f.rise,19-f.nod
    f.perch()
    f.poly('173b8a',(32,31),(5,48),(13,46),(30,38))
    f.poly(c,(30,35),(6,51),(22,43),(35,35))
    f.oval(34,31,13,10,b)
    f.oval(38,y-1,11,10,c)
    f.oval(39,h,11,11,c)
    f.line(d,2,(34,h-9),(40,h-11),(45,h-9))
    f.oval(37,h+2,8,7,CREAM)
    f.line('f2755d',1,(44,h+3),(41,h+4))
    f.line('f2755d',1,(43,h+6),(40,h+7))
    f.lid(37,h+2)
    f.folded_wing(y,'1a559b','10adcf','fbd556')
    f.oval(29,y-2,8,5,'ffce33')
    f.oval(30,y-4,8,4,c)
    f.line(d,1,(25,y-6),(30,y-7),(35,y-5))
    f.poly(INK,(31,h-1),(26,h),(24,h+5),(29,h+9),(32,h+7))
    f.poly('f7d799',(30,h-2),(25,h+1),(24,h+5),(26,h+7),(27,h+4),(32,h+3))
    f.toes(35)


def morpho(f):
    leaf(f,ceiling=True)
    # The two blue inner faces meet. Show the eyespots on the folded underside.
    for i in range(6):
        x=24+3*i
        f.line(INK,1,(x,18),(x-2,14),(x,12))
    f.oval(32,18,12,3,INK)
    f.line('61316c',2,(24,18),(36,18))
    f.oval(43,17,3,3,INK)
    f.line(INK,1,(44,16),(52,14),(55,17+f.flick))
    f.line(INK,1,(44,18),(51,18),(54,21+f.flick))
    h=36-f.rise
    f.oval(22,h-2,12,12,'203461')
    f.oval(22,h-3,10,10,'1d77d7')
    f.oval(22,h-4,8,8,'4addfa')
    f.poly('242b5e',(22,18),(38,18),(49,h+5),(46,h+10),(32,h+9),(19,h-3))
    f.poly('2686df',(25,20),(37,20),(46,h+4),(41,h+7),(31,h+4))
    f.poly('48edff',(26,21),(35,20),(42,h+2),(33,h+1))
    for j in range(3):
        f.line('334797',1,(30,20),(31+j*6,h+5))
        f.box(33+j*5,h+7,2,1,CREAM)
    for x,y in ((15,h-2),(21,h+4),(39,h+3)):
        f.oval(x,y,3,3,'30255e')
        f.oval(x,y,2,2,'ba784a')
        f.dot(x,y,'ffe980')


def tapir(f):
    a,b,c,d='302842','413955','655773','9590ae'
    y,h=39-f.rise,40-f.nod
    f.oval(26,41,18,10,b)
    f.oval(21,y,14,10,c)
    f.oval(19,48,10,3,a)
    f.oval(39,49,9,2,a)
    f.poly('c0bedc',(9,y-4),(12,y-8),(19,y-10),(32,y-8),(29,y+3),
           (31,y+10),(22,y+9),(18,y+6),(12,y+4))
    f.poly('fff5df',(9,y-6),(15,y-10),(23,y-11),(32,y-8),(29,y+2),(27,y+7),
           (20,y+5),(15,y+1),(9,y))
    f.oval(41,h,12,10,b)
    f.oval(43,h,11,9,c)
    for x in (34,42):
        f.oval(x-f.flick,h-9,4,5,CREAM)
        f.oval(x-f.flick,h-8,4,5,b)
        f.oval(x-f.flick,h-8,2,3,'d9878a')
    f.line(d,2,(43,h-8),(49,h-7),(52,h-4))
    f.poly(c,(47,h-6),(54,h-2),(59,h+7),(54,h+9),(50,h+7),(45,h+7))
    f.line(b,2,(46,h+6),(50,h+6),(54,h+9))
    f.line(d,2,(54,h),(58,h+5))
    f.oval(56,h+8,3,2,a)
    f.dot(57,h+7,'ffad9a')
    f.lid(46,h-1)
    f.box(40,h+3,4,2,'d98688')


def chameleon(f):
    a,b,c,d='226779','2eaf7c','89d74c','ffeb65'
    y,h=37-f.rise,35-f.nod
    f.perch(47)
    points=[]
    for i in range(48):
        t=i*.19
        r=10-7*i/48
        points.append((16+r*cos(t),38+r*.84*sin(t)))
    f.line(a,5,*points)
    f.line(c,3,*points)
    f.line(d,1,*points[:32])
    f.oval(32,39,13,7,b)
    f.oval(32,y-1,12,8,c)
    for i in range(6):
        x=20+i*4
        v=y-8+abs(31-x)*.36
        f.poly('00938c',(x,v+2),(x+2,v-4),(x+4,v))
        f.line(('fa8627','f8cd34','25a892')[i%3],2,(x+1,v+1),(x+3,y-2),(x+1,y+1))
    f.line(d,2,(23,40),(29,43),(39,42))
    for x in (24,39):
        f.line(b,4,(x,39),(x-3,44),(x,48))
        f.line(d,2,(x-2,45),(x,48),(x+2,47))
    f.poly('229dae',(37,h+4),(36,h-12),(40,h-13),(48,h-8),(54,h+2),(52,h+5))
    f.oval(45,h,9,8,c)
    f.oval(47,h+3,8,4,d)
    f.oval(46,h-3,6,6,a)
    f.oval(46,h-3,5,5,'ffbd25')
    f.oval(46,h-3,4,4,CREAM)
    f.lid(46,h-3)
    f.line(a,1,(54,h+4),(49,h+5),(45,h+4))


def hummingbird(f):
    a,b,c,d='163d66','04767a','13c996','b9f5a8'
    y,h=33-f.rise,22-f.nod
    f.perch()
    for i in (0,1):
        v=40+i*4
        f.poly(a,(28,30),(8+i*6,v),(7+i*6,v+4),(22,v-1),(30,37))
        f.line('348fd1',2,(10+i*6,v+1),(24,36))
    f.oval(32,33,11,8,b)
    f.oval(33,y,11,7,c)
    f.oval(35,35,8,5,CREAM)
    f.oval(38,h,9,8,b)
    f.oval(38,h-2,8,6,c)
    f.line(d,2,(33,h-6),(38,h-8),(42,h-6))
    f.poly('b52159',(34,h+3),(44,h+2),(38,h+11),(33,h+7))
    f.line('ff426b',3,(35,h+5),(42,h+3))
    f.line(INK,1,(44,h),(52,h+12))
    f.line(a,1,(44,h+1),(49,h+9))
    f.lid(40,h-1)
    f.line(d,1,(35,h+2),(40,h+3))
    f.folded_wing(y,a,b,'459bcf')
    f.line('a0edfb',1,(23,y-3),(31,y-5))
    for x in (31,35):
        f.toes(x)


if __name__ == '__main__':
    render(okapi,tiger,lemur,cassowary,leafcutter,anteater,orangutan,
           squirrelmonkey,jaguar,treefrog,tapir,chameleon,
           perched=(atlasmoth,hornbill,flyingfox,toucan,macaw,morpho,hummingbird))
