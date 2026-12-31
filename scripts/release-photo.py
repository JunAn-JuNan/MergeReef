"""Paint a release photo with shipped sprites, without web fonts or remote avatars."""
import json
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ART = Path(__file__).resolve().parents[1] / 'art'
W, H = 1440, 612
INK = '#102d3e'
CREAM = '#fff8e4'


@lru_cache(None)
def font(size):
    for name in ['DejaVuSans-Bold.ttf', 'arialbd.ttf']:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)


def fitted(text, width, size):
    while size > 9 and font(size).getlength(text) > width:
        size -= 1
    return font(size)


def sprite(item):
    if 'pixels' in item:
        image = Image.new('RGBA', (20, 14))
        d = ImageDraw.Draw(image)
        for j, row in enumerate(item['pixels']):
            for i, v in enumerate(row):
                if v != '.':
                    d.point((i, j), item['colors'][int(v)-1])
    else:
        sheet = Image.open(ART / 'wildlife' / (item['id']+'.png')).convert('RGBA')
        # Freeze the upper wing stroke or a quiet, open-eyed resting pose.
        rect = (768, 0, 832, 56) if item['anchor']==28 else (0, 56, 64, 112)
        image = sheet.crop(rect)
    return image.crop(image.getbbox())


def portrait(canvas, person, x, baseline, span, height):
    image = sprite(person['animal'])
    if x > W//2:
        image = image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    scale = min((span-22)/image.width, height/image.height)
    image = image.resize((round(image.width*scale), round(image.height*scale)), Image.Resampling.NEAREST)
    d = ImageDraw.Draw(canvas, 'RGBA')
    r = image.width//3
    if person['animal'].get('anchor')==52:
        d.ellipse((x-r,baseline-7,x+r,baseline+8), fill='#24183566')
    canvas.paste(image,(x-image.width//2,baseline-image.height),image)
    name = '@'+person['login']
    parts = [name] if len(name)<=16 else [name[i:i+14] for i in range(0,len(name),14)]
    face = fitted(max(parts,key=lambda t:font(20).getlength(t)),span-42,20 if len(parts)==1 else 14)
    pad = round(max(face.getlength(t) for t in parts)/2)+13
    y = baseline+11
    step = face.size+3
    d.rounded_rectangle((x-pad,y,x+pad,y+step*len(parts)+9),9,CREAM,INK,3)
    for j, part in enumerate(parts):
        d.text((x,y+4+j*step+step//2),part,INK,face,anchor='mm')


def photo(data, page, pages, group):
    base = ART / data['theme']
    scene = Image.open(base.with_suffix('.png')).convert('RGBA')
    for layer in ['middle','near']:
        scene.alpha_composite(Image.open(str(base)+'-'+layer+'.png').convert('RGBA'))
    scene = scene.convert('RGB').resize((W,H), Image.Resampling.NEAREST)
    banner = 106
    land = data['theme'] in ('desert','rainforest','savanna','wetland')
    extra = 265 if land and len(group)>6 else 36 if land else 0
    frame = Image.new('RGB',(W,H+extra+banner),INK)
    frame.paste(scene,(0,banner))
    if extra:
        # Keep the sky and tree line intact. Widen the strip of ground for
        # the rows in the photograph and keep the foreground at the edge.
        floor = 517 if data['theme']!='wetland' else 452
        strip = scene.crop((285,floor,W-285,571)).resize((W,571-floor),Image.Resampling.NEAREST)
        for i in range(2+extra//strip.height):
            part = strip if i%2==0 else strip.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
            frame.paste(part,(0,banner+floor+i*strip.height))
        frame.paste(scene.crop((0,571,W,H)),(0,banner+571+extra))
    edge = Image.open(str(base)+'-edge.png').convert('RGBA').resize((W,H),Image.Resampling.NEAREST)
    frame.paste(edge,(0,banner+extra),edge)
    d = ImageDraw.Draw(frame)
    label = data['repo']+'   /   '+data['tag']
    d.text((48,30),label,CREAM,fitted(label,1030,35),anchor='lm')
    line = ('DEMO   /   ' if data.get('demo') else '')+'RELEASE CONTRIBUTORS'
    d.text((50,76),line,'#93edca',font(17),anchor='lm')
    number = str(len(data['people']))+' contributor'+('s' if len(data['people'])!=1 else '')
    if pages>1:
        number += f'    {page} / {pages}'
    d.text((W-48,51),number,CREAM,font(24),anchor='rm')
    d.rectangle((0,banner-5,W,banner-1),'#97ecca')
    split = (len(group)+1)//2
    rows = [group] if len(group)<=6 else [group[:split],group[split:]]
    for j,row in enumerate(rows):
        span = min(340,1320//len(row))
        y = banner+(532+j*234 if land else 370 if len(rows)==1 else 270+j*230)
        for i,p in enumerate(row):
            x = W//2+round((i-(len(row)-1)/2)*span)
            portrait(frame,p,x,y,span,198 if len(rows)==1 else 138)
    if not group:
        d.rounded_rectangle((390,366,1050,450),16,INK)
        d.text((W//2,408),'No linked contributors in this release',CREAM,font(24),anchor='mm')
    return frame


if __name__=='__main__':
    data = json.load(sys.stdin)
    output = Path(sys.argv[1])
    pages = max(1,(len(data['people'])+11)//12)
    for i in range(pages):
        photo(data,i+1,pages,data['people'][12*i:12*i+12]).save(output/f'mergewild-{i+1:02}.png')
