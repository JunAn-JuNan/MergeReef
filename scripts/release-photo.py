"""Paint a release photo with shipped sprites, without web fonts or remote avatars."""
import json
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ART = Path(__file__).resolve().parents[1] / 'art'
W, H = 1440, 612
INK = '#102d3e'
CREAM = '#fff8e4'
SHADOW = '#39223c'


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


@lru_cache(maxsize=8)
def wordmark(repo, max_height):
    """Render on a small grid so type and scenery share the same pixel edges."""
    title = repo.replace('/', ' / ')
    face = font(20)
    left, top, right, bottom = face.getbbox(title)
    mask = Image.new('L', (right-left+8, bottom-top+8))
    ImageDraw.Draw(mask).text((4-left,4-top),title,255,face)
    mask = mask.point(lambda px: 255 if px >= 105 else 0)
    outline = mask.filter(ImageFilter.MaxFilter(3))
    sign = Image.new('RGBA',mask.size)
    sign.paste(SHADOW,(0,2,mask.width,mask.height+2),outline)
    sign.paste(SHADOW,mask=outline)
    sign.paste('#ffb956',(0,1,mask.width,mask.height+1),mask)
    sign.paste(CREAM,mask=mask)
    sign = sign.crop(sign.getbbox())
    scale = min(4,max_height/sign.height,1180/sign.width)
    if scale < 1.35:
        # Keep the full owner and project readable for exceptionally long names.
        owner, name = repo.split('/',1)
        sign = Image.new('RGBA',(1180,max_height))
        pen = ImageDraw.Draw(sign)
        for text, y in [(owner+' /',max_height//4),(name,3*max_height//4)]:
            face = fitted(text,1160,23)
            pen.text((590,y),text,CREAM,face,anchor='mm',stroke_width=2,stroke_fill=SHADOW)
        return sign.crop(sign.getbbox())
    return sign.resize((round(sign.width*scale),round(sign.height*scale)),Image.Resampling.NEAREST)


def caption(frame, data, page, pages, compact):
    # The first row of swimmers can reach y=132. Reserve that space even
    # when an owner name has both ascenders and descenders.
    sign = wordmark(data['repo'], 58 if compact else 74)
    x, y = (W-sign.width)//2, 17 if compact else 28
    frame.paste(sign,(x,y),sign)
    d = ImageDraw.Draw(frame)
    for side in (-1,1):
        cx = W//2+side*(sign.width//2+34)
        cy = y+sign.height//2-3
        for sx,sy,r in [(cx,cy,4),(cx+side*23,cy+10,2)]:
            for pad,color in [(2,SHADOW),(0,'#ffd268')]:
                d.rectangle((sx-3*r-pad,sy-r-pad,sx+3*r+pad,sy+r+pad),color)
                d.rectangle((sx-r-pad,sy-3*r-pad,sx+r+pad,sy+3*r+pad),color)
            d.rectangle((sx-r,sy-r,sx+r,sy+r),CREAM)
    count = len(data['people'])
    parts = [str(count)+' contributor'+('s' if count!=1 else '')]
    if data.get('demo'):
        parts.append('Demo')
    if pages>1:
        parts.append(f'{page} / {pages}')
    tag = data['tag']
    tail = ''.join('   ·   '+part for part in parts)
    # Preserve the version prefix, suffix and page number on long release tags.
    keep = len(tag)//2
    while font(20).getlength(tag+tail)>W-100 and keep>1:
        keep -= 1
        tag = data['tag'][:keep]+'…'+data['tag'][-keep:]
    line = tag+tail
    face = fitted(line,W-100,26)
    baseline = y+sign.height+(22 if compact else 26)
    d.text((W//2,baseline),line,CREAM,face,anchor='mm',stroke_width=3,stroke_fill=SHADOW)


def photo(data, page, pages, group):
    base = ART / data['theme']
    scene = Image.open(base.with_suffix('.png')).convert('RGBA')
    for layer in ['middle','near']:
        scene.alpha_composite(Image.open(str(base)+'-'+layer+'.png').convert('RGBA'))
    scene = scene.convert('RGB').resize((W,H), Image.Resampling.NEAREST)
    land = data['theme'] in ('desert','rainforest','savanna','wetland')
    extra = 265 if land and len(group)>6 else 36 if land else 0
    frame = Image.new('RGB',(W,H+extra),INK)
    frame.paste(scene,(0,0))
    if extra:
        # Keep the sky and tree line intact. Widen the strip of ground for
        # the rows in the photograph and keep the foreground at the edge.
        floor = 517 if data['theme']!='wetland' else 452
        strip = scene.crop((285,floor,W-285,571)).resize((W,571-floor),Image.Resampling.NEAREST)
        for i in range(2+extra//strip.height):
            part = strip if i%2==0 else strip.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
            frame.paste(part,(0,floor+i*strip.height))
        frame.paste(scene.crop((0,571,W,H)),(0,571+extra))
    edge = Image.open(str(base)+'-edge.png').convert('RGBA').resize((W,H),Image.Resampling.NEAREST)
    frame.paste(edge,(0,extra),edge)
    split = (len(group)+1)//2
    rows = [group] if len(group)<=6 else [group[:split],group[split:]]
    caption(frame,data,page,pages,not land and len(rows)==2)
    if not group:
        d = ImageDraw.Draw(frame)
        d.text((W//2,frame.height//2+40),'No linked contributors in this release',
               CREAM,font(27),anchor='mm',stroke_width=3,stroke_fill=INK)
        return frame
    for j,row in enumerate(rows):
        span = min(340,1320//len(row))
        y = (532+j*234 if land else 370 if len(rows)==1 else 270+j*230)
        for i,p in enumerate(row):
            x = W//2+round((i-(len(row)-1)/2)*span)
            portrait(frame,p,x,y,span,198 if len(rows)==1 else 138)
    return frame


if __name__=='__main__':
    data = json.load(sys.stdin)
    output = Path(sys.argv[1])
    pages = max(1,(len(data['people'])+11)//12)
    for i in range(pages):
        photo(data,i+1,pages,data['people'][12*i:12*i+12]).save(output/f'mergewild-{i+1:02}.png')
