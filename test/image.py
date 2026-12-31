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


def export(file, theme, animal, authors):
    source=file.with_suffix('.json')
    source.write_text(json.dumps({'format':'mergereef/1','repo':'example/test','pulls':[
        {'number':7+i,'author':name,'mergedAt':'2026-01-01T00:00:00Z'}
        for i,name in enumerate(reversed(authors))]}))
    subprocess.run(['node','scripts/export.js','--from',str(source),
                    '--theme',theme,'--animals',animal,'--out',str(file)], check=True)


def check(page, file, theme, animal, box):
    # Exercise genuine profile links separately from the fictional fixture.
    export(file, theme, animal, ['octocat'])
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
    # Both the pale plate and dark lettering must paint without mouse input.
    for frame in [first,second]:
        colors=dict((rgb,n) for n,rgb in frame.getcolors(960*408))
        assert colors.get((255,249,228),0)>1200 and colors.get((22,57,74),0)>100, theme
    # A phone-sized README should give more of the image to the nameplate.
    page.locator('img').evaluate('img=>img.width=324')
    small=capture(page).crop((0,0,324,138))
    palette={rgb:n for n,rgb in small.getcolors(324*138)}
    assert palette.get((255,249,228),0)>colors[(255,249,228)]*(324/960)**2*1.2,theme
    # Opening the SVG directly adds a profile, credit and highlight.
    page.goto(file.as_uri())
    assert page.locator('parsererror').count()==0
    page.emulate_media(reduced_motion='reduce')
    assert page.evaluate('document.getAnimations().length')==0
    target=page.locator('.resident').first
    tag=page.locator('#n0 .nickname')
    assert tag.text_content()=='@octocat' and tag.evaluate('n=>getComputedStyle(n).opacity')=='1'
    assert target.locator('title').text_content()=='@octocat · PR #7'
    assert target.get_attribute('href')=='https://github.com/octocat'
    hit=target.locator('ellipse[fill=transparent],use').last
    paper=page.locator('#n0 .paper')
    normal=paper.evaluate('n=>getComputedStyle(n).fill')
    hit.hover()
    assert paper.evaluate('n=>getComputedStyle(n).fill')!=normal
    page.mouse.move(0,0)
    page.emulate_media(reduced_motion='no-preference')
    target.focus()
    assert page.locator('#r0 .track,#n0 .track').evaluate_all(
        'els=>els.every(n=>getComputedStyle(n).animationPlayState==="paused")')
    target.blur()


def crowd(page,file,theme,animal,count,small=False):
    # These logins differ only at the end. Never clip or abbreviate them.
    names=[('river' if small else 'x'*37)+str(10+i) for i in range(count)]
    page.set_viewport_size({'width':390 if small else 960,'height':408})
    export(file,theme,animal,names)
    page.goto(file.as_uri())
    assert page.locator('.nickname').all_text_contents()==['@'+s for s in names]
    result=page.evaluate("""() => {
        const animations=document.getAnimations();
        animations.forEach(a=>a.pause());
        const labels=Array.from(document.querySelectorAll('.paper'));
        for(let t=0;t<=24000;t+=375) {
            animations.forEach(a=>a.currentTime=t);
            const boxes=[];
            for(const [i,plate] of labels.entries()) {
                const b=plate.getBoundingClientRect(), m=plate.getCTM();
                const artist=document.querySelector('#r'+i+' .track').getCTM();
                if(b.left<2 || b.right>958 || b.top<2 || b.bottom>406)return ['clipped',i,t];
                if(m.a<1 || m.d!==m.a || m.b || m.c || Math.abs(m.e-artist.e)>.1)
                    return ['detached or tilted',i,t];
                if(boxes.some(r=>b.left<r.right && b.right>r.left && b.top<r.bottom && b.bottom>r.top))
                    return ['overlap',i,t];
                boxes.push(b);
            }
        }
        return 'ok';
    }""")
    assert result=='ok',(theme,result)


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        browser=pw.chromium.launch()
        page=browser.new_page(viewport={'width':960,'height':408})
        page.set_default_timeout(4000)
        for theme,animal,box in [('desert','fennec',(200,248,760,380)),
                                ('desert','hedgehog',(200,248,760,380)),
                                ('desert','scarab',(200,248,760,380)),
                                ('rainforest','squirrelmonkey',(200,235,760,380)),
                                ('rainforest','flyingfox',(200,24,760,265)),
                                ('rainforest','macaw',(200,24,760,265)),
                                ('savanna','elephant',(200,244,760,383)),
                                ('savanna','secretarybird',(200,244,760,383)),
                                ('savanna','pangolin',(200,244,760,383)),
                                ('wetland','alligator',(200,215,760,372)),
                                ('wetland','pelican',(200,215,760,372)),
                                ('wetland','capybara',(200,215,760,372)),
                                ('lagoon','mandarin',(200,100,760,285))]:
            check(page,Path(tmp)/(theme+'.svg'),theme,animal,box)
        for theme,animal,count in [('rainforest','macaw',6),('wetland','swan,egret',6),
                                   ('abyss','orchid',15),('desert','fennec,falcon',2)]:
            for small in (False,True):
                crowd(page,Path(tmp)/(theme+'-many.svg'),theme,animal,count,small)
        browser.close()
        print('Embedded nameplates, motion, crowd layout, reduced motion and direct hover passed.')
