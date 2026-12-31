"""Check the release caption against the space above the first row of animals."""
import runpy
from pathlib import Path

from PIL import Image

renderer = runpy.run_path(str(Path(__file__).resolve().parents[1]/'scripts/release-photo.py'))
data = {'theme':'savanna','repo':'coral-lab/tidepool','tag':'v1.0.0','people':[],'demo':True}
empty = renderer['photo'](data,1,1,[])
assert empty.size == (1440,648)
assert empty.getpixel((0,0)) != (16,45,62)

for repo in ['coral-lab/tidepool','a/b','W'*39+'/'+'W'*100]:
    for compact, limit in [(True,132),(False,172)]:
        layer = Image.new('RGBA',(1440,220))
        renderer['caption'](layer,{**data,'repo':repo,'tag':'v1.0-'+'W'*240},2,3,compact)
        x0,y0,x1,y1 = layer.getbbox()
        assert x0>20 and x1<1420 and y0>0 and y1<limit, (repo,layer.getbbox())
        assert abs(1440-x0-x1)<8

print('Release captions fit above land and water rows. Empty releases render.')
