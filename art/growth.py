"""Paint construction stages with the same brushes and palettes as the scenery."""
from pathlib import Path
from random import Random
from PIL import Image, ImageDraw
from landscapes import Landscape, palette
from paint import Reef

# Each cell is rooted at (36, 40) in the source landscape's pixel grid.
TYPES = ['tree','cactus','vine','nest','dam','lily','coral','pond']
W, H = 72, 48


def stage(kind, n):
    im = Image.new('RGBA', (W, H))
    land = Landscape('rainforest', False)
    land.im = im
    land.d = ImageDraw.Draw(im)
    x, y = 36, 40
    r = land.r = Random(32 + n)
    if kind == 'tree':
        land.acacia(x,y,(10,17,25)[n],'76353b',palette('7a3738 97403b b55139 d2673b'),'f99143')
        for j in range(4):
            land.tuft(x+r.randint(-9,9),y+1,4,palette('a94c32 c7602f e88937 ffc957'),5)
    if kind == 'cactus':
        if n:
            land.cactus(x+4,y-1,12+n*6)
        land.oval(x-5,y-3,3,5,'1f6361')
        land.oval(x-6,y-6,2,3,'489471')
        land.blossom(x-7,y-8,1.4,palette('b72866 fa6560 ffd37b'))
        for j in range(4):
            land.tuft(x+r.randint(-9,9),y+1,5,palette('b35642 dc773b fea048 ffc956'),4)
    if kind in ('nest','vine'):
        if kind == 'nest':
            land.mass(x,y-6,10+3*n,4+n*2,palette('402c39 723e2c 99573f cc7846'))
            land.oval(x-2,y-1,2+n,2+n,'261e2e')
        for i in range(3+n*2):
            dx=(1 if i%2 else -1)*(6+i*2)
            land.banana_leaf(x,y-(6+n if kind=='nest' else 0),dx,-r.randrange(4,10+4*n),
                             2+n,palette('0e4a40 197453 4ba557 9ac954'))
        if n==2:
            land.blossom(x+5,y-9,1.8,palette('d63435 fd6231 ffe959'))
    if kind == 'dam':
        for j in range(6+n*5):
            sx=x+r.randint(-17,-3)
            sy=y-j//2
            ex=x+r.randint(3,20)
            ey=sy+r.randint(-3,3)
            land.line([(sx,sy),(ex,ey)],'493249',3)
            land.line([(sx,sy-1),(ex,ey-1)],r.choice(['985249','c97950','d6885a']))
            land.dot(ex,ey-1,'ffc27c')
        for dx in [-14,12]:
            land.tuft(x+dx,y,6+3*n,palette('22575a 2c7860 73a65b bacc6f'),6,.18)
        for j in range(8):
            u=x+r.randint(-21,15)
            v=y+r.randint(0,4)
            land.line([(u,v),(u+r.randint(4,9),v)],r.choice(['ffcfad','ffe0cb','ac789c']))
    if kind=='lily':
        for j in range(n+1):
            u,v=x+(0,-11,9)[j],y+(0,-3,2)[j]
            land.oval(u,v,9,2,'2d6272')
            land.oval(u,v-1,8,1,'69a879')
            land.line([(u-4,v-2),(u+3,v-2)],'bfce82')
        if n:
            for j in [-2,2,-1,1,0]:
                land.poly([(x,y-2),(x+j*3-2,y-5),(x+j*3,y-6-n*3+abs(j)*2),
                           (x+j*2+2,y-5)],'ef6393' if abs(j)==2 else 'ff99ae' if j else 'ffe0cc')
            land.line([(x-1,y-3),(x+2,y-3)],'ffe083')
    if kind in ('coral','pond'):
        sea = Reef('lagoon',False)
        sea.d = land.d
        sea.rng = r
        if kind=='pond':
            sea.grass(x,y,8+n*6,['#165449','#2d9c61','#65cc68','#bcf574'])
        else:
            sea.coral(x,y,4+3*n,['#39215f','#bc3976','#eb677c','#ffb273'])
            land.oval(x,y,8,2,'282361')
            land.line([(x-5,y-2),(x+3,y-2)],'705097')
    a,b,c,d = im.getbbox()
    assert a>0 and b>0 and c<W and d<H,(kind,n,im.getbbox())
    return im


def build():
    atlas = Image.new('RGBA',(W*len(TYPES),H*3))
    for i, kind in enumerate(TYPES):
        for n in range(3):
            atlas.paste(stage(kind,n),(i*W,n*H))
    colors = sorted(atlas.getcolors(256),reverse=True)
    lookup = {color:i for i,(_,color) in enumerate(colors)}
    pixels = atlas.get_flattened_data() if hasattr(atlas,'get_flattened_data') else atlas.getdata()
    indexed = Image.frombytes('P',atlas.size,bytes(lookup[c] for c in pixels))
    indexed.putpalette(bytes(v for c in lookup for v in c),rawmode='RGBA')
    assert indexed.convert('RGBA').tobytes()==atlas.tobytes()
    target = Path(__file__).with_suffix('.png')
    indexed.save(target,optimize=True)
    print(target,target.stat().st_size)


if __name__=='__main__':
    build()
