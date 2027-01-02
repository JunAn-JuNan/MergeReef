"""Side-view red dragonfly, shared by the flight and sleep sheets."""
from math import cos, pi, sin, tau
from studio import INK


def wing(f,x,y,u,v,*,far,wide):
    # Section of the wing, expressed as points along the leading edge and depth.
    length=(u*u+v*v)**.5
    def p(t,d):
        return (x+t*u+v*d/length, y+t*v-u*d/length)
    r=2.6 if wide else 2.4
    def shape(a):
        return [p(t,d*r*a) for t,d in ((0,0),(.30,-.36),(.69,-.9),(.89,-.95),
                                      (.99,-.5),(1,0),(.94,.57),(.81,1),(.61,1.05),(.23,.45))]
    f.poly('467399' if far else '659cc5', *shape(1))
    f.poly('9dd9eb' if far else 'ccf8ff',*shape(.70))
    f.line('caeeed' if far else 'fffef4',1,p(.22,0),p(.66,-.45*r),p(.86,-.4*r))
    f.line('6296b9' if far else '88ccdb',1,p(.45,0),p(.53,.8*r))
    f.line('ed8b43' if far else 'f89736',1,p(.75,-.85*r),p(.87,-.85*r))
    f.line('ffe285',1,p(.75,-.46*r),p(.84,-.46*r))


def abdomen(f,y,bend):
    def tail(x):
        q=(35-x)/31
        return y+1+2.8*sin(q*pi)-q*q*(4+bend)
    for x in range(4,37):
        v=round(tail(x))
        w=1 if x<27 else 2
        f.box(x,v-w,1,2*w+1,'9f2247')
        f.box(x,v-w,1,w+1,'fa4935')
        if x>=11:f.dot(x,v-w,'ff9450')
    for x in (8,13,19,25,31):
        v=round(tail(x))
        f.box(x,v-1,1,3,'cc2444')
        f.box(x+1,v-1,1,2,'ffb648')
    f.oval(6,tail(6),2,1,'ba2046')
    f.box(5,tail(6)-1,3,2,'fb5931')
    f.box(5,tail(6)-1,2,1,'ffb24a')


def thorax(f,y):
    f.oval(39,y,8,6,'b5263b')
    f.oval(39,y-1,7,5,'ee3434')
    f.oval(40,y-3,5,3,'ff7842')
    f.line('ffe592',1,(35,y-3),(37,y-4),(40,y-4))
    f.line('ff9e49',1,(36,y+3),(40,y+4),(43,y+3))


def head(f,h,closed):
    f.oval(52,h,8,8,'bd2b3e')
    f.oval(52,h-1,8,7,'ff5334')
    f.oval(53,h+3,7,5,'ffaf50')
    f.oval(53,h+4,6,3,'fff1c2')
    f.oval(51,h-5,5,2,'ff7b44')
    f.line('ffe697',1,(47,h-5),(49,h-6),(51,h-6))
    f.oval(52,h-1,5,5,'ffca72')
    if closed:
        f.line('351b38',2,(49,h),(51,h+1),(54,h+1),(56,h-1))
    else:
        f.oval(52,h-1,4,4,'432340')
        f.oval(53,h-2,3,3,INK)
        f.box(50,h-4,2,2,'fffefb')
        f.dot(50,h-2,'fffefb')
        f.box(53,h+1,2,1,'df7670')
    f.box(47,h+3,4,1,'fa6753')
    f.line('73273c',1,(53,h+4),(54,h+5),(56,h+5),(57,h+4))


def dragonfly(f):
    t=f.t
    # Pause briefly at full extension when hovering.
    y=31+round((1.5 if f.idle else .8)*sin(t-.6))
    u=(0,1,2,3,4,4,4,4,5,6,8,10,11,12,14,15)[f.i]*tau/16 if f.idle else t
    fore=sin(u)
    # Lag by about two frames. Rounding the angle changes the pixel tips.
    hind=sin(u-.78)
    sway=round(2*cos(u))
    wing(f,40,y-4,5+sway,-18-4*fore,far=True,wide=False)
    wing(f,37,y-3,-4+round(1.4*hind),-19-5*hind,far=True,wide=True)
    abdomen(f,y,2*sin(t-1)+.8*f.idle)
    for x in (35,41):
        v=y+10+round(.8*sin(t+x))
        f.line('9b3f3e',1,(x+2,y+3),(x+2,v-2),(x-1,v))
    thorax(f,y)
    wing(f,37,y-3,-25+round(2.4*hind),-10-4.2*hind,far=False,wide=True)
    wing(f,39,y-4,-19+round(2.2*fore),-17-5*fore,far=False,wide=False)
    h=y-2+round(sin(t+.6)) if f.idle else y-2
    head(f,h,f.blink)
