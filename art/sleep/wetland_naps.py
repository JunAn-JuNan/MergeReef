"""Run with Pillow to rebuild wetland naps. Capybara has its own generator."""
from marsh_helpers import CREAM, INK, sheets
from dragonfly import abdomen, head, thorax, wing


def grebe(f):
    a,b,c,d='2a213a','623749','cb5b2b','ff9f45'
    y=35-f.rise
    f.oval(30,34,20,8,'c0b1b1')
    f.oval(36,y-2,14,8,CREAM)
    # The striped chick nestles against the parent's folded neck.
    v=23-f.lift
    f.oval(19,v+6,9,6,a)
    f.oval(19,v,7,6,CREAM)
    f.line(a,2,(13,v),(17,v-3),(19,v-6))
    f.line(a,2,(13,v+3),(17,v+1),(17,v+4),(20,v+6))
    f.poly('ff9551',(24,v),(28,v+2),(24,v+3))
    f.lid(22,v,2)
    h=23-f.lift
    f.line(a,9,(43,34),(46,h+2),(42,h))
    for j in range(4):
        f.poly(a,(35,h-2),(39+j*4,h-12+j%2*2),(42+j*4,h-10),(46,h-3))
    f.oval(40,h+1,10,9,a)
    f.oval(39,h+1,9,7,c)
    f.oval(36,h-2,8,5,a)
    f.oval(35,h+1,7,5,CREAM)
    f.poly('ed8c64',(31,h),(24,h+6),(31,h+3))
    f.lid(34,h,2,'ef6440')
    f.line(d,1,(46,h-1),(47,h+3),(44,h+6))
    f.oval(24,y-1,16,6,b)
    f.line('ab775a',2,(11,y-3),(18,y-7),(29,y-6),(34,y-4))
    for j in range(3):
        f.line('d29466',1,(14+j*5,y+1),(17+j*5,y-2))
    f.ripple()


def coot(f):
    a,b,c,d='24203e','393657','5a587a','807e9f'
    y=34-f.rise
    h=24-f.lift
    f.poly(a,(24,y),(11,y-8-f.flick),(10,y-2),(15,y+5))
    f.oval(32,33,19,9,b)
    f.oval(32,y-2,16,7,c)
    f.oval(42,31,10,9,a)
    f.oval(39,h,11,10,a)
    f.oval(39,h-2,10,8,'312c4e')
    f.line(c,2,(47,h-5),(42,h-10),(37,h-10))
    f.oval(32,h-5,4,7,'fffced')
    f.poly(CREAM,(33,h),(28,h),(22,h+5),(30,h+6),(33,h+3))
    f.line('c9a9ae',1,(30,h+3),(24,h+5))
    f.lid(39,h-1,3,'ff542e')
    f.oval(27,y,14,6,b)
    f.line(d,2,(15,y-4),(22,y-7),(29,y-6))
    for j in range(3):
        f.line(c,2,(16+j*5,y+2),(21+j*5,y-2))
    f.ripple()


def mallard(f):
    a,b,c,d='53324a','9c5543','cdcebf','fffad9'
    y=34-f.rise
    h=22-f.lift
    f.poly(a,(24,y+5),(8,y-11-f.flick),(8,y-3),(16,y+5))
    f.oval(31,34,19,8,b)
    f.oval(26,y,13,7,c)
    f.oval(43,33,8,7,'873834')
    f.oval(42,h+6,6,8,'0e514e')
    f.line(d,2,(36,h+10),(41,h+12),(47,h+11))
    f.oval(37,h,10,9,'086052')
    f.oval(37,h-2,10,7,'0d9666')
    f.line('62d797',2,(31,h-7),(34,h-9),(41,h-9))
    f.oval(35,h+3,6,3,'08826d')
    f.poly('ffc838',(29,h),(20,h+5),(22,h+7),(30,h+5),(32,h+3))
    f.line('c36f29',1,(28,h+4),(21,h+6))
    f.dot(25,h+3,'956046')
    f.lid(35,h)
    f.poly('e7ede4',(37,y+1),(32,y-7),(24,y-7),(10,y-5),(18,y+1),(29,y+4))
    f.poly('657286',(33,y),(24,y-4),(13,y-3),(19,y+2),(27,y+3))
    f.line('2d4fbb',3,(16,y-1),(26,y+2))
    f.line('86a9ff',1,(16,y-3),(26,y))
    f.line(d,2,(18,y+1),(25,y+4),(31,y+3))
    f.ripple()


def swan(f):
    a,b,c,d='8696c4','b5c9e4','e6f6fb','fffef4'
    y=34-f.rise
    h=19-f.lift
    # A long S-curve follows the breast back up and folds towards the wing.
    neck=[(42,35),(49,31),(51,26),(46,18),(46,13),(42,10),(37,11),(33,h)]
    f.line(b,9,*neck)
    f.line(d,6,*[(x+1,v-1) for x,v in neck])
    f.oval(33,h,7,5,d)
    f.line(c,1,(32,h-4),(36,h-4))
    f.poly('ff8539',(29,h),(21,h+7),(23,h+9),(30,h+4))
    f.line('d94d30',1,(28,h+4),(23,h+8))
    f.oval(28,h+1,2,2,INK)
    f.lid(34,h)
    f.oval(30,34,21,8,b)
    f.oval(31,y-1,19,7,d)
    f.poly(c,(24,y),(8,y-10),(6,y-6),(12,y+4),(19,y+6))
    for j in range(5):
        u=12+j*4
        v=y-12+j
        f.poly(b,(u,v),(u+9,v+2),(37,y+2),(21,y+6),(u+3,v+10))
        f.poly(d,(u,v-1),(u+7,v+1),(36,y-1),(21,y+5),(u+2,v+10))
        f.line('c0d3eb',1,(u+2,v+2),(u+4,v+8),(26,y+3))
    f.line(c,2,(36,y-6),(39,y-1),(34,y+3))
    f.ripple()


def pelican(f):
    a,b,c,d='535078','999ac4','ffded1','fff9e6'
    y=35-f.rise
    h=21-f.lift
    f.oval(30,34,20,8,c)
    f.oval(30,y-2,18,7,d)
    f.poly(a,(32,y),(13,y-4),(6,y-9-f.flick),(8,y+2),(19,y+5))
    f.line(b,10,(45,35),(48,h+4),(42,h-2))
    f.line(d,7,(46,35),(49,h+3),(44,h-3))
    f.poly(c,(42,h-5),(55,h-7),(52,h-3),(56,h-2),(47,h+2))
    f.oval(42,h,9,8,d)
    f.oval(40,h,5,4,'feb175')
    # The pouch rests on the near shoulder, with the bill between the feathers.
    f.poly('db5736',(41,h+3),(17,h+7),(22,h+11),(34,h+16),(39,h+14))
    f.poly('ff9041',(40,h+4),(18,h+7),(23,h+10),(34,h+14),(38,h+13))
    f.line('ffcf5a',2,(37,h+8),(34,h+11),(29,h+10))
    f.poly('ffbd36',(37,h-2),(17,h+5),(16,h+9),(19,h+7),(40,h+3))
    f.line('fff5a5',1,(35,h-1),(18,h+5))
    f.line('ae4134',1,(40,h+3),(19,h+7))
    f.lid(41,h-1,3,'85e2e4')
    f.oval(21,y-1,12,6,b)
    f.oval(24,y-2,11,6,c)
    for j in range(4):
        f.line(d,2,(23+j*3,y-5),(14+j*4,y-1),(12+j*4,y+2))
    f.ripple()


def wader(f, leg, toe, colors):
    """One straight support and a second ankle folded into the plumage."""
    a,b,c,d=colors
    y=19-f.rise
    f.line(leg,2,(32,20),(31,32),(32,41))
    f.oval(31,32,1,2,leg)
    f.line(toe,1,(30,42),(36,42))
    f.line(leg,2,(36,21),(41,29),(34,26))
    f.line(toe,1,(35,26),(31,25))
    f.oval(31,19,14,7,b)
    f.oval(32,y-1,13,6,c)
    f.poly(a,(31,y+1),(16,y-2),(9,y+5),(17,y+5),(29,y+4))
    f.poly(c,(33,y),(21,y-4),(13,y+2),(22,y+4),(30,y+3))
    f.line(d,2,(16,y),(24,y-5),(29,y-4))
    for x in (19,23,27):
        f.line(b,1,(x,y+3),(x+4,y))
    f.ripple(span=10)


def flamingo(f):
    a,b,c,d='60243c','dc3253','ff7291','ffc7ba'
    wader(f,b,a,(a,b,c,d))
    h=11-f.lift
    neck=[(40,20),(46,20),(49,16),(48,11),(44,7),(38,7),(34,h)]
    f.line(c,6,*neck)
    f.line(d,2,*[(x,v-2) for x,v in neck])
    f.oval(34,h,7,5,d)
    f.line(c,2,(38,h-4),(32,h-5))
    f.poly('fff5dc',(31,h),(26,h+1),(24,h+6),(29,h+9),(32,h+5))
    f.poly(INK,(27,h+4),(24,h+6),(26,h+10),(30,h+10),(29,h+7))
    f.lid(34,h)


def egret(f):
    a,b,c,d='8894c6','bac9e5','e4eff6','fffef6'
    wader(f,'574263','ffc744',(a,b,c,d))
    h=12-f.lift
    neck=[(42,21),(46,20),(44,13),(40,h-2),(35,h)]
    f.line(b,7,*neck)
    f.line(d,5,*[(x+1,v-1) for x,v in neck])
    f.oval(34,h,7,5,d)
    f.line(c,2,(38,h-4),(46,h-6),(52,h-5-f.flick))
    f.poly('ffa321',(30,h),(18,h+5),(30,h+3))
    f.lid(34,h,2,'ffe580')
    for j in range(3):
        f.line(d,2,(17+j*4,20-f.rise),(23+j*4,17-f.rise))


def softshell(f):
    a,b,c,d='384146','56644b','8c9448','c9ca72'
    y=36-f.rise
    h=35-f.lift
    f.oval(36,38,17,4,b)
    f.oval(26,35,19,7,a)
    f.oval(25,y-2,18,8,b)
    f.oval(25,y-5,13,6,c)
    f.line(d,2,(13,y-8),(21,y-11),(28,y-11))
    for u,v in [(14,-4),(19,-7),(26,-4),(33,-6),(37,-2)]:
        f.oval(u,y+v,3,2,b)
        f.oval(u,y+v,1,1,a)
    f.line(d,2,(9,y),(21,y+3),(33,y+2),(41,y))
    for u in (13,32):
        f.poly(c,(u+2,37),(u-5,39),(u-7,42),(u,41),(u+2,42),(u+6,39))
        f.line(b,1,(u-3,41),(u-2,39))
    f.oval(46,h,8,6,c)
    f.oval(48,h+3,7,3,'f5cf7d')
    f.line(d,3,(50,h),(56,h-2-f.flick))
    f.box(55,h-3-f.flick,3,2,a)
    f.line(a,1,(47,h+2),(50,h+3),(54,h+2))
    f.lid(47,h-2,3,d)
    f.box(41,h+1,3,2,'df863d')
    f.ripple()


def watersnake(f):
    a,b,c,d='26354a','1c736f','38b093','a0ecaa'
    # A double coil. Draw the patterned tail behind the resting chin.
    f.line(b,4,(17,35),(10,35),(6,30-f.flick))
    f.line(d,1,(17,34),(10,34),(6,29-f.flick))
    for x,y,rx in ((31,30-f.rise,17),(34,37,19)):
        f.oval(x,y,rx,5,b)
        f.oval(x,y-2,rx-1,4,c)
        f.line(d,1,(x-rx+3,y-3),(x-6,y-6),(x+7,y-6),(x+rx-3,y-3))
        for u in range(x-rx+5,x+rx-1,7):
            f.poly(a,(u-2,y-4),(u+1,y-4),(u+3,y-2),(u+2,y+2),(u,y-1))
    h=25-f.lift
    f.oval(36,h,10,7,b)
    f.oval(37,h-2,9,6,c)
    f.oval(39,h+3,8,3,'ffe398')
    f.line(d,2,(30,h-5),(34,h-8),(40,h-8))
    f.lid(38,h-1,3,'ffdb53')
    f.dot(44,h,a)
    f.line(a,1,(38,h+2),(41,h+3),(45,h+2))
    f.ripple()


def hippo(f):
    a,b,c,d='4f4069','856087','af80a0','edacca'
    y=37-f.rise
    h=29-f.lift
    f.oval(24,36,19,6,a)
    f.oval(25,y-2,18,6,b)
    f.line(c,2,(10,y-5),(17,y-8),(28,y-8))
    f.oval(38,h+3,16,10,b)
    for x in (26-f.flick,46):
        f.oval(x,h-9,4,5,a)
        f.oval(x,h-10,3,3,'f0959a')
        f.oval(x+1,h-10,2,2,'b45673')
    f.oval(38,h+1,14,10,c)
    f.line(d,2,(30,h-6),(36,h-9),(42,h-8))
    for x in (35,48):
        f.oval(x,h-3,5,5,c)
        f.lid(x,h-3)
    f.oval(46,36,15,6,'b46180')
    f.oval(46,35,15,6,'e9969f')
    for x in (43,55):
        f.oval(x,31,3,3,'e9969f')
        f.oval(x,31,1,2,a)
    f.line(d,2,(34,32),(39,30))
    f.oval(29,h+2,3,2,'f08c95')
    f.line(a,1,(37,38),(43,40),(56,40),(59,38))
    f.ripple(span=25)


def otter(f):
    a,b,c,d='643c43','8d513a','bf7144','ffb574'
    y=35-f.rise
    h=27-f.lift
    # Floating belly up. The tail tip and whiskers lag behind the chest.
    for j in range(16):
        u=20-j
        v=37-j*j/30-j*f.flick/16
        r=4-j//5
        f.oval(u,v,r,r,b)
        f.dot(u,v-r,d)
    f.oval(28,35,15,7,b)
    f.oval(28,y-2,14,6,c)
    f.oval(29,y-3,11,5,'ffdda4')
    for x in (13,19):
        f.oval(x,y-5,3,4,a)
        f.box(x-1,y-7,1,2,d)
        f.box(x+1,y-7,1,2,d)
    f.oval(45,h+3,13,11,b)
    for x in (34,55):
        f.oval(x,h-7,3,3,a)
        f.oval(x,h-7,2,2,'ee9565')
    f.oval(45,h,12,10,c)
    f.line(d,2,(37,h-7),(42,h-10),(48,h-10))
    f.oval(46,h+6,11,6,'ffdda4')
    f.oval(46,h+4,8,5,CREAM)
    for x in (40,52):
        f.lid(x,h-2)
    f.oval(46,h+1,3,2,INK)
    f.box(45,h,2,1,d)
    f.line(a,1,(46,h+3),(46,h+5),(44,h+6),(43,h+5))
    f.line(a,1,(46,h+5),(48,h+6),(49,h+5))
    for side in (-1,1):
        f.oval(46+side*9,h+2,2,1,'f87d61')
        for j in (0,1):
            f.line(a,1,(46+side*5,h+4+j*2),(46+side*14,h+2+j*5+f.lift))
    for u,v in ((29,y-6),(31,y)):
        f.line(a,5,(37,v+4),(u,v))
        f.line(b,3,(37,v+4),(u,v))
        f.oval(u,v,4,3,a)
        f.oval(u,v-1,3,2,b)
        f.box(u-1,v-2,1,2,d)
        f.box(u+1,v-2,1,2,d)
    f.ripple()


def beaver(f):
    a,b,c,d='5c3144','864139','ae5d35','e89345'
    y=35-f.rise
    h=27-f.lift
    f.oval(25,35,16,7,b)
    f.oval(25,y-1,15,7,c)
    f.line(d,2,(12,y-4),(19,y-8),(27,y-8))
    # Broad crosshatched tail folds forward to cushion both incisors.
    f.line(a,6,(12,34),(16,39),(34,39))
    f.oval(41,38,15,4,a)
    for x in range(30,53,4):
        f.line('a5685c',1,(x,36),(x+3,40))
        f.line('a5685c',1,(x+3,36),(x,40))
    f.oval(39,h,12,10,c)
    for x in (30-f.flick,45):
        f.oval(x,h-8,3,4,b)
        f.oval(x,h-8,2,2,'ec966a')
    f.oval(40,h+2,12,9,d)
    f.oval(41,h+5,6,4,'ffca84')
    f.oval(48,h+5,6,4,'ffca84')
    f.lid(39,h-1)
    f.oval(45,h+2,3,2,INK)
    f.box(44,h+1,2,1,'d69e93')
    f.oval(34,h+3,2,1,'df674e')
    for x in (43,46):
        f.box(x,h+5,2,4,CREAM)
    f.oval(32,36,5,3,b)
    f.box(31,34,3,1,d)
    f.ripple()


def kingfisher(f):
    a,b,c,d='103972','1764a1','159acf','68f5e6'
    y=29-f.rise
    h=23-f.lift
    f.perch(43,(26,33),True)
    f.poly(c,(23,y+2),(8,37-f.flick),(10,42-f.flick),(26,y+9))
    f.line(a,2,(10,42-f.flick),(25,y+9))
    f.oval(28,29,14,11,b)
    f.oval(32,y+3,12,9,'df551a')
    f.oval(34,y+1,10,9,'ff9823')
    f.oval(38,y,7,6,CREAM)
    f.oval(36,h,11,10,b)
    f.oval(36,h-3,11,7,c)
    f.line(d,2,(29,h-8),(38,h-10),(45,h-5))
    for i in range(4):
        f.box(28+i*4,h-5,2,2,d)
    f.poly('fc7223',(26,h+1),(36,h-1),(39,h+4),(33,h+7),(28,h+5))
    f.line(CREAM,2,(35,h+5),(41,h+3))
    f.poly(INK,(44,h),(57,h+10),(42,h+4))
    f.line('e97948',1,(44,h+4),(55,h+9))
    f.lid(40,h)
    f.poly(a,(30,y+1),(19,y-4),(11,y+9),(23,y+8),(30,y+6))
    f.oval(24,y+1,8,6,b)
    f.poly(c,(32,y),(23,y-5),(15,y),(17,y+4),(25,y+5))
    f.line(d,2,(19,y-3),(24,y-4),(30,y-1))
    for i in range(3):
        f.box(19+i*3,y+1,2,1,'9cfff6')


def ibis(f):
    a,b,c,d='402041','b72445','fe4637','ff9171'
    y=25-f.rise
    h=17-f.lift
    f.line('377343',3,(8,49),(20,43),(39,42),(50,44))
    f.line('a4d25b',1,(8,48),(20,42),(39,41),(50,43))
    f.poly('61973d',(20,43),(10,42),(4,37),(16,38))
    f.oval(52,44,5,2,'bc743b')
    f.line(b,3,(32,27),(31,36),(32,42))
    f.line(d,1,(33,27),(32,36),(33,41))
    f.line(a,2,(30,43),(31,41),(35,41),(36,43))
    f.line(b,2,(36,26),(41,34),(34,31))
    f.oval(32,25,14,8,b)
    f.oval(33,y-2,13,7,c)
    f.line(c,7,(43,y),(47,21),(44,h-3),(38,h-3))
    f.line(d,2,(49,19),(45,h-5),(39,h-6))
    f.oval(35,h,7,6,c)
    f.line(d,2,(30,h-4),(34,h-6),(39,h-5))
    f.poly(a,(31,h),(26,h),(21,h+4),(18,h+11),(23,h+6),(30,h+3))
    f.lid(35,h)
    f.poly(a,(30,y+1),(16,y+2),(10,y+8),(24,y+8))
    f.poly(c,(36,y+1),(28,y-4),(20,y-2),(14,y+6),(31,y+6))
    f.line(d,2,(21,y-1),(27,y-4),(32,y-3),(36,y))
    for u in (20,24,28):
        f.line(b,1,(u,y+5),(u+4,y+1))


def reed(f):
    f.poly('27674d',(4,20),(20,12),(38,11),(55,15),(60,19),(38,17),(24,17))
    f.line('5baf4c',3,(6,19),(21,14),(37,13),(54,16))
    f.line('c5ed69',1,(7,18),(20,13),(36,12),(54,15))
    for u in (28,33,38):
        f.line(INK,1,(u+1,26),(u-3,20),(u-2,16))
        f.line(INK,1,(u+2,27),(u+4,21),(u+3,16))


def firefly(f):
    a,b,c,d='302854','544179','56b8ce','b3f7e3'
    reed(f)
    y=30-f.rise
    h=30-f.lift
    f.oval(27,y,13,7,a)
    # The lantern keeps a little reflected light, without a flashing halo.
    f.oval(16,y-2,8,7,'bb6537')
    f.oval(15,y-2,6,5,'e89942')
    f.oval(13,y-4,2,2,'f7c765')
    f.line(b,3,(26,y-5),(28,y),(28,y+6))
    f.oval(35,28,7,8,'ee5735')
    for j in (0,1):
        x=45+10*j+f.flick
        f.line(a,1,(44+j*4,h+5),(x-2,h+13),(x,h+15))
        f.oval(x,h+15,2,2,'ffb835')
    f.oval(45,h,10,9,a)
    f.oval(45,h+2,9,7,b)
    f.lid(48,h+1,3,d)
    f.box(42,h+4,4,2,'ff8289')
    f.poly(c,(36,y+2),(25,y+2),(13,y+5),(11,y+9),(15,y+11),(28,y+9),(35,y+6))
    f.line(d,2,(13,y+8),(17,y+6),(33,y+3))
    f.line(b,1,(17,y+9),(31,y+5))


def dragonfly(f):
    # The feet grip the same blade as the head nods and the wings settle.
    f.poly('27704b',(5,46),(13,41),(28,38),(46,38),(56,40),(60,43),
           (47,42),(26,43),(14,44))
    f.line('69b544',2,(9,44),(25,40),(47,40),(55,41))
    f.line('d3ee82',1,(13,42),(28,39),(46,39))
    f.oval(17,40,2,2,'54b3b2')
    f.dot(16,39,'ffffff')
    f.dot(17,39,'dbfffa')
    y=30-f.rise
    for x in (34,40,45):
        f.line('7b3541',1,(x+1,y+2),(x+2,36),(x,39),(x-2,39))
    wing(f,40,y-4,-18,-13-f.lift,far=True,wide=False)
    wing(f,37,y-3,-24,-9-f.lift,far=True,wide=True)
    abdomen(f,y,f.flick)
    thorax(f,y)
    wing(f,37,y-3,-26,-6-f.flick,far=False,wide=True)
    wing(f,39,y-4,-22,-10-f.flick,far=False,wide=False)
    head(f,30-f.lift,closed=True)


def platypus(f):
    a,b,c,d='553048','88423a','b66236','ec9c51'
    y=35-f.rise
    h=29-f.lift
    f.oval(28,35,17,7,b)
    f.oval(27,y,15,6,c)
    f.oval(26,y-2,12,5,'ffcd78')
    f.oval(41,h+3,11,10,b)
    f.oval(41,h+1,10,8,c)
    f.line(d,2,(35,h-5),(40,h-7),(45,h-6))
    f.oval(42,h+5,7,4,'ffcd78')
    f.oval(51,h+2,10,5,'4d4664')
    f.oval(51,h+1,10,4,'89809b')
    f.line('cab3b5',2,(45,h),(49,h-2),(56,h-3))
    f.line(a,1,(47,h+3),(56,h+4),(60,h+3))
    f.box(55,h-1,2,1,a)
    f.lid(39,h,3,'ffe4aa')
    f.oval(35,h+3,2,1,'df715a')
    # Fold the paddle tail over the belly and clasp it with webbed feet.
    f.poly(a,(20,41),(10,40),(7,y-3),(10,y-8),(19,y-10),(26,y-8),(27,y-3),(17,36))
    f.line(b,3,(10,36),(13,y-5),(19,y-7),(24,y-6))
    for u in (15,28):
        f.poly('d67b43',(u+3,40),(u-3,37),(u-5,y-4),(u-1,y-3),(u+1,y-5),(u+3,y-3),(u+6,y-4))
        f.line(d,1,(u-2,y-2),(u,36))
    f.ripple()


def bullfrog(f):
    a,b,c,d='275449','528339','92b839','dbe953'
    y=31-f.rise
    h=25-f.lift
    # The lily pad supports the splayed toes without bobbing with the throat.
    f.oval(32,38,27,4,'186053')
    f.oval(32,37,27,3,'37985b')
    f.line('91da57',2,(7,36),(15,35),(32,35),(52,36))
    f.oval(27,31,16,7,a)
    f.oval(24,y-1,14,8,b)
    f.line(c,2,(13,y-5),(20,y-9),(28,y-8))
    f.line(b,4,(20,35),(12,35),(9,32))
    for j in range(3):
        f.line(c,2,(9,32),(6,29+j*3))
    f.oval(20,31,8,6,c)
    for x,v in [(16,30),(19,27),(24,30),(22,34)]:
        f.oval(x,v,1,1,b)
    f.oval(40,h+4,14,9,b)
    r=f.rise
    f.oval(45,33,8+r,4+r,'d58432')
    f.oval(46,32,7+r,4+r,'ffcb3e')
    f.oval(49+r,34,3,2,CREAM)
    f.oval(41,h,15,7,c)
    for x in (35,48):
        f.oval(x,h-5,6,7,c)
        f.oval(x,h-6,5,5,'ffcc49')
        f.lid(x+1,h-6)
    f.line(a,1,(32,h+2),(39,h+5),(51,h+5),(55,h+3))
    f.box(52,h,2,1,a)
    f.oval(32,h,2,1,'ffa45b')
    f.line(c,4,(32,h+5),(28,34),(31,37))
    for u in (31,34,37):
        f.line(d,2,(31,36),(u,39))
    f.ripple(span=24)


def alligator(f):
    a,b,c,d='185049','327b47','84be43','d9e95d'
    y=38-f.rise
    h=36-f.lift
    f.poly(b,(23,40),(8,39),(3,36),(4,30),(10,35),(22,36))
    f.line(d,2,(4,31),(11,36),(18,37))
    f.oval(24,37,16,5,b)
    f.oval(24,y-2,14,4,c)
    for j in range(5):
        x=13+4*j
        v=y-5+abs(j-2)
        f.poly(a,(x-3,v+2),(x,v-4),(x+3,v+2))
        f.line(d,1,(x,v-3),(x+2,v+1))
        f.box(x-2,y+j%2,3,2,b)
    f.oval(39,36,11,6,c)
    f.oval(46,40,14,2,'ffdf7a')
    f.poly(c,(34,32),(58,33),(60,37),(58,39),(42,39),(35,37))
    f.line(d,2,(39,32),(57,33))
    f.oval(57,33,3,2,c)
    f.box(57,32,2,2,a)
    for x in (42,33):
        f.oval(x,h-7,5,6,b)
        f.oval(x,h-8,4,5,c)
        f.lid(x,h-8,3,'fff8ae')
    f.oval(32,35,2,1,'f0a448')
    f.line(a,1,(36,37),(39,39),(58,39))
    for x in (42,49,56):
        f.poly(CREAM,(x-1,39),(x+1,39),(x,41))
    f.ripple(span=25)


if __name__ == '__main__':
    sheets((grebe,coot,softshell,watersnake,hippo,flamingo,platypus,bullfrog,
            alligator,pelican,otter,mallard,egret,swan,beaver),bottom=43)
    sheets((ibis,firefly,dragonfly,kingfisher))
