"""Redraw the curled-up fennec on its original 64 x 56 pixel grid."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
SIZE = (64, 56)
# Match the coat, ears and muzzle in art/wildlife/fennec.png.
INK, DARK, SHADE = '#241c37', '#593047', '#b65339'
RUST, FUR, GOLD = '#ec8340', '#ffb851', '#ffdc80'
CREAM, PINK, EAR, INNER, BLUSH = '#fff4ce', '#ffb992', '#de6460', '#ac474c', '#fb8054'


def frame(i):
    # The back rises before the head. Paws and the outside of the tail stay planted.
    lift = (0, 0, 1, 2, 2, 1, 1, 0)[i]
    up = (0, 0, 0, 1, 1, 1, 0, 0)[i]
    twitch = (0, 0, 0, 0, 1, -1, 0, 0)[i]
    fox = Image.new('RGBA', SIZE)

    def layer():
        image = Image.new('RGBA', SIZE)
        return image, ImageDraw.Draw(image)

    def stamp(im):
        edge = im.getchannel('A').filter(ImageFilter.MaxFilter(3))
        fox.paste(INK, (0, 0, *SIZE), edge)
        fox.alpha_composite(im)

    # The hind legs tuck under the arched back.
    coat, back = layer()
    back.polygon([(5,40),(6,35),(9,31-lift),(14,28-lift),(19,27-lift),
                  (27,27-lift),(33,29-lift),(39,34),(42,43),(35,48),
                  (16,48),(9,45)], FUR)
    back.polygon([(6,37),(8,35),(11,34),(9,39),(13,42),(24,44),
                  (30,40),(28,34),(30,35),(31,31),(40,38),(42,44),
                  (31,48),(17,47),(6,42)], RUST)
    back.polygon([(10,31-lift),(16,28-lift),(23,27-lift),(26,28-lift),
                  (18,29-lift),(13,31-lift),(9,34-lift)], GOLD)
    back.line([(14,39),(16,36-up),(20,35-up),(23,36-up)], RUST)
    back.line([(23,36-up),(25,39-up)], RUST)
    stamp(coat)

    face, head = layer()
    def shape(color, *points):
        head.polygon([(x,y-up) for x,y in points], color)

    # The farther ear is turned away and sits in shadow.
    shape(RUST, (41,32),(47,22),(51,18),(54,17),(55,20),(54,32),(51,36))
    shape(INNER, (45,31),(51,22),(53,21),(52,32))
    shape(EAR, (46,31),(51,26),(51,32))
    shape(SHADE, (53,29),(54,25),(54,33),(52,34))
    # A large ear with a tiny tip flick, anchored at the same cheek.
    dx, dy = -2*twitch, twitch
    shape(FUR, (30,35),(23+dx,21+dy),(22+dx,16+dy),(22+dx,13+dy),
          (26+dx,14+dy),(31+dx,17+dy),(40,29),(40,34))
    shape(EAR, (32,32),(25+dx,19+dy),(25+dx,17+dy),(30+dx,21+dy),(37,31))
    shape(PINK, (34,32),(27+dx,22+dy),(29+dx,22+dy),(36,31))
    shape(PINK, (30,28),(32,28),(36,32),(32,32))
    shape(GOLD, (23+dx,14+dy),(26+dx,15+dy),(30+dx,18+dy),(25+dx,16+dy))
    shape(FUR, (31,31),(33,33),(37,30),(40,28),(47,29),(52,32),
          (54,37),(58,39),(57,42),(51,45),(40,46),(33,43),(29,39))
    shape(GOLD, (36,30),(41,28),(48,30),(43,30),(39,32),(39,31))
    shape(CREAM, (30,37),(33,39),(40,41),(46,41),(51,39),(54,38),
          (58,39),(57,42),(51,45),(40,46),(33,43),(29,39))
    shape(CREAM, (42,33),(43,32),(46,32),(47,33))
    shape(INK, (42,35),(45,37),(48,37),(49,36),(48,38),(44,38),(42,37))
    shape(BLUSH, (38,39),(41,39),(42,40),(38,40))
    shape(INK, (55,38),(58,38),(58,40),(56,41),(55,40))
    shape(SHADE, (51,42),(54,42),(55,41),(54,43),(52,43))
    stamp(face)

    # Tail curls beneath the chin and ends in a dark-tipped cream tuft.
    tuft, tail = layer()
    tail.polygon([(4,38),(7,35),(11,35),(13,36),(11,37),(16,37),
                  (19,39),(25,41),(30,42),(38,44),(49,45),(55,45),
                  (60,43),(59,46),(56,48),(50,50),(43,51),(20,51),
                  (12,49),(7,46),(4,42)], FUR)
    tail.polygon([(4,39),(6,43),(12,46),(20,48),(28,49),(40,49),
                  (45,51),(20,51),(12,49),(7,46),(4,42)], RUST)
    tail.polygon([(5,43),(11,47),(20,50),(33,51),(20,51),(12,49),(7,46)], SHADE)
    tail.polygon([(14,38),(19,39),(25,41),(31,43),(24,42),(26,44),(18,41)], GOLD)
    tail.polygon([(34,44),(39,46),(37,44),(49,45),(55,45),
                  (60,43),(59,46),(56,48),(50,50),(43,51),(40,51),
                  (37,48),(40,49)], CREAM)
    tail.polygon([(54,45),(60,43),(59,46),(56,48),(52,49),(55,46)], DARK)
    tail.line([(59,45),(55,48)], INK)
    stamp(tuft)
    return fox


if __name__ == '__main__':
    sheet = Image.new('RGBA', (8*SIZE[0], SIZE[1]))
    for i in range(8):
        pic = frame(i)
        assert pic.getbbox()[3] == 53
        sheet.alpha_composite(pic, (i*SIZE[0], 0))
    sheet.save(ROOT/'assets'/'nap.png')
    (ROOT/'out').mkdir(exist_ok=True)
    frame(0).resize((640,560), Image.Resampling.NEAREST).save(ROOT/'out'/'nap-preview.png')
