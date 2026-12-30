"""Verify the same SVG as a browser image and as a standalone document.
Run from the project root with Playwright + Chromium and Pillow installed.
"""
import base64
import json
from io import BytesIO
from pathlib import Path
import subprocess
import tempfile

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright


def capture(page):
    return Image.open(BytesIO(page.screenshot())).convert('RGB')


def check(page, file, theme, animal, box):
    # Exercise genuine profile links separately from the fictional fixture.
    source=file.with_suffix('.json')
    source.write_text(json.dumps({'format':'mergereef/1','repo':'example/test','pulls':[
        {'number':7,'author':'octocat','mergedAt':'2026-01-01T00:00:00Z'}]}))
    subprocess.run(['node','scripts/export.js','--from',str(source),
                    '--theme',theme,'--animals',animal,'--out',str(file)], check=True)
    # A README uses an image sandbox. Embedded pixels and CSS must work here.
    raw = base64.b64encode(file.read_bytes()).decode('ascii')
    page.goto('about:blank')
    page.set_content('<style>body{margin:0}</style><img src="data:image/svg+xml;base64,'+raw+'">')
    page.locator('img').evaluate('img => img.decode()')
    first = capture(page)
    page.wait_for_timeout(375)
    second = capture(page)
    diff = ImageChops.difference(first.crop(box),second.crop(box)).convert('L')
    assert sum(diff.histogram()[64:]) > 300, (theme,'frozen')
    # Opening the SVG directly adds profiles and hover names.
    page.goto(file.as_uri())
    assert page.locator('parsererror').count()==0
    page.emulate_media(reduced_motion='reduce')
    assert page.evaluate('document.getAnimations().length')==0
    target=page.locator('.resident').first
    tag=target.locator('.nickname')
    assert tag.evaluate('n=>getComputedStyle(n).opacity')=='0'
    assert target.get_attribute('href')=='https://github.com/octocat'
    hit=target.locator('ellipse[fill=transparent]').first
    hit.hover()
    assert tag.evaluate('n=>getComputedStyle(n).opacity')=='1'
    page.mouse.move(0,0)
    page.emulate_media(reduced_motion='no-preference')


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        browser=pw.chromium.launch()
        page=browser.new_page(viewport={'width':960,'height':408})
        page.set_default_timeout(4000)
        for theme,animal,box in [('desert','fennec',(200,248,760,380)),
                                ('rainforest','macaw',(200,24,760,265)),
                                ('savanna','elephant',(200,244,760,383)),
                                ('wetland','capybara',(200,215,760,372))]:
            check(page,Path(tmp)/(theme+'.svg'),theme,animal,box)
        browser.close()
        print('Embedded motion, reduced motion and direct hover passed.')
