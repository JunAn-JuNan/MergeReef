"""Build MergeWild Pet's embedded pixel art with Pillow 10+. No web requests."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets'
NEAREST = Image.Resampling.NEAREST
INK, WHITE, CREAM = '#122e40', '#fffef6', '#fff3cb'
GOLD, ORANGE, RED, PINK = '#ffbf45', '#ed792c', '#ce3551', '#ff6172'
LIGHT, BLUE, INDIGO = '#96eafc', '#419df2', '#32568c'
MINT, GREEN, TEAL = '#84fac4', '#28d982', '#109466'

# Pixel transcription of the original MergeWild mark.svg, inset for a square canvas.
FOX = """
........................
........................
.####..............####.
.######..........######.
.##oo##..........##oo##.
.##oooo##......##oooo##.
.##odoo##......##oodo##.
.##odddoo######oodddo##.
.##odddoo######oodddo##.
.##oddddoggggggoddddo##.
..##oggggggggggggggo##..
..##oggggggggggggggo##..
..##ooo##gggggg##ooo##..
.##yyyo##oggggo##oyyy##.
.##yyyy##oggggo##yyyy##.
.##yyrryyyooooyyyrryy##.
.####yyyyy####yyyyy####.
...##ooyyyy##yyyyoo##...
...####yyyyyyyyyy####...
......####yyyy####......
......############......
..........####..........
........................
........................
"""

# The 16px system-tray glyph has wider eyes and a separate silhouette.
TRAY = """
................
.##..........##.
.#o##......##o#.
.#doo#....#ood#.
.#ddoo####oodd#.
.#ddoggggggodd#.
.#oggggggggggo#.
..#o##gggg##o#..
.#yy##oggo##yy#.
.#yryyooooyyry#.
.#yyyy####yyyy#.
..##yyy##yyy##..
....##yyyy##....
......####......
................
................
"""


def pixels(rows):
    colors = {'#': INK, 'o': '#f88a36', 'd': '#bd5344', 'g': GOLD, 'y': CREAM, 'r': '#ffaf74'}
    grid = rows.strip().splitlines()
    size = len(grid)
    im = Image.new('RGBA', (size, size))
    for y, row in enumerate(grid):
        assert len(row) == size
        for x, pixel in enumerate(row):
            if pixel != '.':
                im.paste(colors[pixel], (x, y, x + 1, y + 1))
    return im


def logo():
    face, tray = pixels(FOX), pixels(TRAY)
    face.resize((96, 96), NEAREST).save(OUT / 'fox.png')
    frames = [tray]+[face.resize((n, n), NEAREST) for n in [24, 32, 48, 64, 128, 256]]
    frames[-1].save(OUT / 'app.ico', sizes=[f.size for f in frames], append_images=frames[:-1])
    return face, tray


def sprite(name):
    pic = Image.new('RGBA', (24, 24))
    draw = ImageDraw.Draw(pic)

    def box(color, x, y, w=1, h=1):
        draw.rectangle((x, y, x + w - 1, y + h - 1), color)

    def shine(x, y, color=GOLD):
        box(color, x, y-1, 1, 3)
        box(color, x-1, y, 3)
        box(WHITE, x, y)

    if name == 'running':
        for y in (2, 19):
            box(ORANGE, 5, y, 14, 3)
            box(GOLD, 5, y, 14, 2)
            box(CREAM, 6, y, 7)
        for y, length in enumerate((12,12,10,8,6,4,2,2,4,6,8,10,12,12), 5):
            start = 12 - length//2
            box(LIGHT, start, y, length)
            if length >= 6:
                box(WHITE, start, y, 2)
                box(BLUE, start+length-2, y, 2)
        for y, length in [(8,6),(9,4),(10,2),(16,4),(17,8),(18,12)]:
            box(GOLD, 12-length//2, y, length)
        box(ORANGE, 11, 10, 2, 3)
        box(ORANGE, 11, 14, 2, 1)
        box(ORANGE, 6, 18, 12)
    elif name == 'failure':
        box(GOLD, 4, 3, 2, 19)
        box(CREAM, 4, 5, 1, 13)
        box(ORANGE, 3, 2, 4, 3)
        box(GOLD, 3, 2, 4, 2)
        box(CREAM, 4, 2, 2)
        box(INK, 6, 5, 1, 10)
        for x, offset in enumerate((0,0,-1,-1,-1,-1,-1,0,0,1,1,1,0,0), 7):
            box(RED, x, 5+offset, 1, 10)
            box(PINK, x, 5+offset, 1, 8)
            box('#ffa18b', x, 5+offset)
        box(WHITE, 11, 5, 2, 4)
        box(WHITE, 11, 10, 2, 2)
    elif name == 'success':
        for x, y, w, h in [(8,2,8,20),(6,3,12,18),(5,4,14,16),(4,5,16,14),
                           (3,6,18,12),(2,8,20,8)]:
            box(TEAL, x, y, w, h)
        for x, y, w, h in [(8,2,8,17),(6,3,12,15),(5,4,14,13),(4,5,16,11),
                           (3,6,18,9),(2,8,20,5)]:
            box(GREEN, x, y, w, h)
        box(MINT, 8, 2, 8, 2)
        box(MINT, 6, 3, 3, 2)
        box(MINT, 4, 5, 3, 2)
        box(MINT, 3, 7, 2, 3)
        for dy, color in [(1, TEAL), (0, WHITE)]:
            for i in range(5):
                box(color, 5+i, 10+i+dy, 3, 3)
            for i in range(8):
                box(color, 9+i, 14-i+dy, 3, 3)
    elif name == 'approved':
        box(LIGHT, 2, 6, 20, 13)
        box(WHITE, 2, 6, 20, 10)
        for i in range(10):
            for x in (2+i, 21-i):
                box(CREAM, x, 6, 1, 1+2*i//3)
                box(INDIGO, x, 7+2*i//3)
                if i<7:
                    box(BLUE, x, 17-i//2)
        box(RED, 10, 12, 4, 4)
        box(PINK, 9, 11, 6, 4)
        box(PINK, 10, 10, 4)
        box(WHITE, 10, 11, 2)
        shine(19, 4)
    elif name == 'merged':
        for x in range(3, 16):
            start = max(8, 26-2*x)
            stop = min(20, 2*(15-x)+15, 22-x//2)
            for y in range(start, stop+1):
                box([ORANGE,GOLD,CREAM,PINK,RED][(x-y+20)%5], x, y)
        for i in range(8):
            box(INDIGO, 8+i, 8+i, 2, 2)
            box(PINK, 9+i, 8+i)
        for i in range(4):
            box(GOLD, 14+i, 8-i, 2, 2)
        box(MINT, 8, 3, 2, 3)
        box(MINT, 10, 5, 2, 2)
        box(PINK, 18, 12, 3, 2)
        box(PINK, 20, 14, 2, 2)
        shine(19, 3)
        shine(5, 6, LIGHT)
        shine(20, 19, MINT)
    elif name == 'issue':
        box(INDIGO, 5, 4, 14, 14)
        box(INDIGO, 3, 6, 18, 10)
        box(INDIGO, 5, 16, 6, 3)
        box(INDIGO, 5, 18, 4, 2)
        box(INDIGO, 5, 20, 2)
        box(BLUE, 2, 6, 20, 9)
        box(BLUE, 4, 4, 16, 12)
        box(BLUE, 6, 3, 12, 14)
        box(BLUE, 6, 17, 2, 2)
        box(LIGHT, 6, 3, 12, 2)
        box(LIGHT, 4, 5, 3, 2)
        box(LIGHT, 3, 7, 1, 4)
        for x in (6,11,16):
            box(INDIGO, x, 10, 2, 3)
            box(WHITE, x, 9, 2, 3)
    elif name == 'sleep':
        for x, y, n in [(2,14,7),(11,2,11)]:
            box(BLUE, x, y, n, 2)
            box(BLUE, x, y+n-2, n, 2)
            for i in range(n-2):
                box(LIGHT, x+n-3-i, y+i, 3, 2)
            box(WHITE, x, y, n)
            box(LIGHT, x, y+n-2, n)
        shine(6, 6)
        shine(16, 18)
    elif name == 'heart':
        for y, width in enumerate([20,20,20,20,18,16,14,12,10,8,6,4,2], 8):
            box(RED, 12-width//2, y, width)
            box(PINK, 12-width//2, y, width-2 if width>2 else 1)
        for x in (5,14):
            box(PINK, x, 4, 5, 4)
            box(PINK, x-1, 5, 7, 3)
            box(PINK, x-2, 7, 9)
        box(PINK, 3, 6, 3)
        box(RED, 19, 6, 2, 2)
        box(WHITE, 5, 7, 3, 2)
        box(WHITE, 4, 9, 2, 2)
        box('#ff9a95', 8, 6, 1, 2)
    elif name == 'snack':
        for x, width in enumerate((10,10,8,6,4,4,6,8,10,12,12,12,12,12,12,10,10,8,6,4), 2):
            y=12-width//2
            box(ORANGE, x, y, 1, width)
            box(GOLD, x, y, 1, width-2)
            box(CREAM, x, y)
        box(ORANGE, 10, 9, 2, 6)
        box(ORANGE, 13, 10, 1, 4)
        box(INK, 16, 9, 2, 3)
        box(WHITE, 16, 9)
        shine(6, 4)
        shine(18, 19)
    elif name == 'star':
        for i, width in enumerate([2,2,4,4,4,6,6,10,14,20]):
            for y in (2+i,21-i):
                box(ORANGE,12-width//2,y,width)
                box(GOLD,12-width//2,y,max(1,width-2))
        box(CREAM, 10, 8, 3, 7)
        box(WHITE, 11, 6, 1, 11)
        box(WHITE, 6, 11, 11)
        shine(5,5,LIGHT)
        shine(18,18,MINT)
    else:
        raise ValueError(name)
    mask = pic.getchannel('A').filter(ImageFilter.MaxFilter(3))
    frame = Image.new('RGBA', pic.size)
    frame.paste(INK, (0, 0, 24, 24), mask)
    frame.alpha_composite(pic)
    frame.save(OUT/(name+'.png'))
    return frame


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    icons = list(logo())
    for key in 'running failure success approved merged issue sleep heart snack star'.split():
        icons.append(sprite(key))
    preview = Image.new('RGBA',(6*132,2*132),'#fffbec')
    for i, icon in enumerate(icons):
        preview.alpha_composite(icon.resize((120,120),NEAREST), (i%6*132+6,i//6*132+6))
    (ROOT/'out').mkdir(exist_ok=True)
    preview.save(ROOT/'out'/'items.png')
