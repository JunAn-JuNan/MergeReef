"""Sand cat animation. Keep the ear tips, brow stripes and muzzle in every pose."""
from math import cos, sin, tau
from studio import INK

base,fur,shade,warm,belly='e89a50','ffcf80','a35a3e','f8b264','fff1cf'
cinnamon,dark,highlight='bd6743','653940','ffe59b'


def eye(f,x,y,closed):
    if closed:
        f.line('442739',1,(x-3,y-1),(x-2,y),(x+1,y),(x+2,y-1))
        f.box(x-2,y+1,4,1,'593041')
        return
    f.oval(x,y,2,3,dark)
    f.oval(x,y-1,2,2,INK)
    f.box(x-1,y+2,3,1,'bd7637')
    for dx,dy in ((-1,-2),(0,-2),(-1,-1)):
        f.dot(x+dx,y+dy,'ffffff')
    f.dot(x+1,y+1,'ffdc85')


def face(f,h,turn,nap=False,ear=0):
    # Raked ears, a pale inner tuft and dark tips. The ears stay wide on the crown.
    for d in (-1,1):
        x=43+16*d + (1 if d>0 and turn else 0)
        top=h-(9 if nap else 13)+ (ear if d==-1 else 0)+(1 if turn and d>0 else 0)
        f.poly(shade,(43+d*6,h-7),(x-4*d,top),(x-d,top),(x,top+2),(x,h-4),(x-3*d,h+1),(43,h))
        f.poly(warm,(43+d*6,h-6),(x-4*d,top+1),(x-2*d,top+1),(x-d,top+3),(x-d,h-4),(x-4*d,h),(43,h))
        f.poly('d97d5c',(43+d*7,h-5),(x-4*d,top+3),(x-2*d,top+3),(x-2*d,h-3),(x-5*d,h),(43+d*7,h+2))
        f.line('ffb395',2,(x-d*4,h-4),(x-d*3,top+4))
        f.line(dark,1,(x-4*d,top),(x-d,top),(x,top+1))
    f.oval(43,h+1,14,11,shade)
    f.oval(43,h,14,11,fur)
    f.oval(43,h+4,14,7,belly)
    f.oval(43,h-1,13,7,fur)
    f.oval(43,h+7,10,4,belly)
    f.line('ffe9b0',1,(34,h-8),(39,h-10),(45,h-10))
    center=43+turn
    for dx in [-4,0,4]:
        y=h-10+(1 if dx else 0)
        x=43+round(turn/2)+dx
        f.line('d48045',2,(x-1 if turn else x,y),(x,y+(2 if dx else 3)))
    for side in [-1,1]:
        x=center+side*(5 if turn>=3 else 6)
        f.oval(x,h+2,4,4,belly)
        f.line('c97245',1,(x+3*side,h),(x+4*side,h+1),(x+5*side,h+1))
        eye(f,x,h,nap or f.blink)
        f.box(x+(1 if side>0 else -3),h+4,3,1,'f68c6f')
    f.box(center-1,h+4,3,1,'9a4143')
    f.dot(center,h+5,'c06154')
    f.line('733642',1,(center-3,h+6),(center-2,h+7),(center-1,h+7),(center,h+6),(center+1,h+7),(center+2,h+7),(center+3,h+6))
    for d in (-1,1):
        for j in (0,2):
            x=center+8*d
            if d>0 and turn>=2:
                f.line('a75a3f',1,(x-1,h+5+j),(x,h+5+j))
            else:
                f.line('b66b47',1,(x,h+5+j),(min(56,x+4*d),h+4+2*j))
    for d in (-1,1):
        f.box(42+d*9,h-5,3,1,highlight)


def asleep(f):
    rise,flick = f.rise,f.flick
    f.oval(25,41,16,10,base)
    f.oval(24,40-rise*.5,14,9+rise*.5,fur)
    f.oval(21,42,10,9,warm)
    for j,(x,y) in enumerate([(13,37),(10,40),(10,44),(13,47),(17,48),(21,48),(25,48)]):
        f.oval(x,y-(flick if j==6 else 0),4-j*.2,3,dark if j==6 else shade if j in (0,2,4) else fur)
    f.line(highlight,1,(7,40),(8,39),(12,39))
    f.line(highlight,1,(11,46),(16,46))
    for x in [18,23,28]:
        y=32+abs(23-x)//3-rise
        f.line(cinnamon,2,(x+1,y),(x,y+2),(x+1,y+4))
    face(f,36-f.nod,0,True,flick)
    for x in (36,50):
        f.oval(x,48,6,3,base)
        f.oval(x,49,5,2,belly)
        f.dot(x-1,51,'dc9462')
        f.dot(x+2,51,'dc9462')


def sandcat(f):
    idle = f.idle
    y=36+f.bob
    h=28+round(.75*sin(f.t-.4)) if idle else 28+round(-cos(2*f.t-.4))
    # Follow the tail tangent so the bands move with the bend.
    tail=[]
    for j in range(15):
        t=j/14
        tx=23-17*t
        ty=y+3+((4*t-10*t*t*t) if idle else (-6*t-8*t*t))+t*3*sin(f.t-2*t)
        tail.append((round(tx),round(ty)))
        f.oval(tx,ty,3,3,fur)
    for j in (6,10):
        x,yy=tail[j]
        tangent=round((tail[j-1][1]-tail[j+1][1])*.82)
        f.line(shade,2,(x+tangent,yy-2),(x,yy),(x-tangent,yy+2))
    f.oval(*tail[14],3,3,dark)
    f.oval(*tail[13],2,2,dark)
    # Sandwich the body between the two leg pairs.
    for far in (True,False):
        if not far:
            f.oval(28,y,15,10,base)
            f.oval(28,y-2,14,9,fur)
            f.oval(31,y+4,13,4,belly)
            f.oval(33,y+7,8,2,base)
        for k,x in enumerate([21,38]):
            t=(f.i/16+(.5 if far else 0)+.30*k)%1
            air=max(0,-sin(tau*t))
            dx=1-4*t if t<.5 else -cos((t-.5)*tau)
            if idle: dx,air=(-.72 if far else .42),0
            foot=x+round(4*dx)
            bottom=51-round(3*air)
            knee=(x+foot)/2+(1 if k else -1)*(1.3+2*air)
            ink=shade if far else warm
            f.line(ink,5,(x,y+3),(knee,y+8),(foot,bottom-2))
            f.oval(x,y+3,5 if k else 6,5 if k else 6,ink)
            f.oval(foot+1,bottom-1,3,1,'ce7a4b' if far else belly)
            if not far:
                f.dot(foot+2,bottom,'df9f68')
    f.line(highlight,1,(16,y+1),(18,y-1),(21,y-2))
    for x in (18,23,28):
        top=y-10+abs(24-x)//3
        f.line(cinnamon,2,(x+1,top),(x,top+2),(x+1,top+4))
        f.dot(x+2,top+5,'e28b4e')
    turn = max(0,3-min(f.i,15-f.i)) if idle else 4
    ear = f.i-3 if idle and f.i in (4,5) else 0
    face(f,h,turn,ear=ear)
