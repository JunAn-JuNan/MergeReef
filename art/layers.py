"""Save small-palette scenery without quantizing any colour or alpha."""
from PIL import Image


def save_layer(image, path):
    colors = image.getcolors(256) if image.mode == 'RGBA' else None
    if colors:
        palette = [color for count, color in sorted(colors, reverse=True)]
        lookup = {color: i for i, color in enumerate(palette)}
        pixels = image.get_flattened_data() if hasattr(image, 'get_flattened_data') else image.getdata()
        indexed = Image.frombytes('P', image.size, bytes(lookup[c] for c in pixels))
        indexed.putpalette(bytes(channel for c in palette for channel in c), rawmode='RGBA')
        assert indexed.convert('RGBA').tobytes() == image.tobytes()
        image = indexed
    image.save(path, optimize=True)
