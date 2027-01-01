"""Rebuild the capybara's eight-frame sleeping loop with Pillow."""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'wildlife'))
from studio import FRAMES, H, W, Frame, save_layer
from wetland import capybara


if __name__ == '__main__':
    count = 8
    sheet = Image.new('RGBA', (count * W, H))
    for i in range(count):
        frame = Frame(i * FRAMES // count, idle=True)
        capybara(frame, sleeping=True)
        sheet.paste(frame.finish(), (i * W, 0))
    save_layer(sheet, Path(__file__).with_suffix('.png'))
