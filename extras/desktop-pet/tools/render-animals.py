"""Pillow rasterizer for the offline import. Desktop runtime only needs the PNGs."""
from pathlib import Path
import json
import math
import sys

from PIL import Image, ImageDraw

SIZE = (64, 56)
SHEET = (1024, 112)


def paint(layers):
    sheet = Image.new('RGBA', SHEET)
    pieces = []
    pixels = {}
    for index, layer in enumerate(layers):
        piece = Image.new('RGBA', (20, 14))
        pen = ImageDraw.Draw(piece)
        for x, y, width, ink in layer['runs']:
            pen.rectangle((x, y, x + width - 1, y), fill=ink)
            for col in range(x, x + width):
                pixels[col, y] = (index, ink)
        pieces.append((piece, layer['frames']))

    # Keep the seams between moving parts closed, especially on bellies and
    # articulated fins. Only join cells that actually touched in the source.
    seams = []
    for (x, y), (index, ink) in pixels.items():
        for dx, dy in ((1, 0), (0, 1)):
            other = pixels.get((x+dx, y+dy))
            if other and other[0] != index:
                edge = [(x + dx, y + dy), (x + 1, y + 1)]
                seams.append((index, other[0], ink, edge))

    # A few long fins extend beyond the 20 × 14 source. Fit the most
    # outstretched pose once per species, never rescale midway through a beat.
    for scale in (3, 2.875, 2.75, 2.625, 2.5, 2.375):
        for i in range(32):
            frame = Image.new('RGBA', SIZE)
            bob = round((1 if i >= 16 else 2) * math.sin(i * math.tau / 16))
            forwards = []
            for piece, frames in pieces:
                x, y, angle, sx, sy = frames[i]
                cos, sin = math.cos(math.radians(angle)), math.sin(math.radians(angle))
                # Pillow needs the inverse of the original Canvas joint transform.
                a, b, d, e = cos/(scale*sx), sin/(scale*sx), -sin/(scale*sy), cos/(scale*sy)
                px, py = 32 + (x-10)*scale, 28 + bob + (y-7)*scale
                forwards.append((px, py, x, y, cos*scale, sin*scale, sx, sy))
                matrix = (a, b, x-a*px-b*py, d, e, y-d*px-e*py)
                frame.alpha_composite(piece.transform(SIZE, Image.Transform.AFFINE, matrix,
                                                      resample=Image.Resampling.NEAREST))
            under = Image.new('RGBA', SIZE)
            pen = ImageDraw.Draw(under)
            for start, end, ink, edge in seams:
                points = []
                for j, ends in ((start, edge), (end, reversed(edge))):
                    px, py, x, y, c, s, sx, sy = forwards[j]
                    for vx, vy in ends:
                        u, v = (vx-x)*sx, (vy-y)*sy
                        points.append((px+c*u-s*v, py+s*u+c*v))
                pen.polygon(points, fill=ink)
            frame = Image.alpha_composite(under, frame)
            x0, y0, x1, y1 = frame.getbbox()
            if x0 == 0 or y0 == 0 or x1 == 64 or y1 == 56:
                break
            sheet.paste(frame, ((i % 16) * 64, (i // 16) * 56))
        else:
            return sheet
    raise ValueError('No fitting scale')


def check(path):
    with Image.open(path) as source:
        image = source.convert('RGBA')
    if image.size != SHEET:
        raise ValueError(f'{path.name} has wrong sheet dimensions')
    for y in (0, 56):
        variants = set()
        for x in range(0, 1024, 64):
            frame = image.crop((x, y, x+64, y+56))
            if not frame.getbbox() or frame.getchannel('A').getextrema() != (0, 255):
                raise ValueError(f'{path.name} at ({x}, {y}) is blank or lacks transparency')
            variants.add(frame.tobytes())
        if len(variants) < 2:
            raise ValueError(f'{path.name} has no movement in row {y}')


if __name__ == '__main__':
    data = json.load(sys.stdin.buffer)
    output = Path(sys.argv[1])
    for key, parts in data['aquatic'].items():
        paint(parts).save(output / (key + '.png'), optimize=True)
    for key in data['names']:
        directory = output if key in data['aquatic'] else Path(sys.argv[2])
        check(directory / (key + '.png'))
    print('Validated', len(data['names']), 'sheets and', len(data['names']) * 32, 'frames')
