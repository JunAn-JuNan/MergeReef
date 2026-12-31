"""Optional UI smoke tests. Install playwright and its Chromium, then npm run build."""
import json
import sys
import tempfile
import zipfile
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
url = sys.argv[1] if len(sys.argv) > 1 else (root / 'out/site/index.html').as_uri()
url = url.split('?')[0]+'?demo=1'


def fake_api(route):
    path = route.request.url.split('?')[0]
    repo = 'example/clams'
    if 'bad/' in path:
        return route.fulfill(status=404, json={'message':'Not Found'})
    if 'limited/' in path:
        return route.fulfill(status=403, json={'message':'Rate limited'})
    if path.endswith('/pulls'):
        rows = [{'number':i+1,'state':'closed','user':{'login':f'fin{i+1}'},
                 'merged_at':'2026-02-23T00:00:00Z','title':'A <b>literal</b> title & emojis 🐚'}
                for i in range(51)]
        if 'empty/' in path:
            rows = []
    elif path.endswith('/commits'):
        rows = [{'sha':'a'*40,'author':{'login':'kelp'},'commit':{
            'author':{'date':'2026-01-01T01:00:00Z','name':'kelp'},'message':'Make it swim'}}]
    elif path.endswith('/forks'):
        rows = [{'owner':{'login':'example'},'full_name':repo,'created_at':'2026-02-03T00:00:00Z'}]
    else:
        rows = {'stargazers_count':829}
    return route.fulfill(json=rows, headers={'Access-Control-Allow-Origin':'*'})


def check_bundle(page,count,credit,profile):
    assert page.locator('.portraits a').count()==count
    first=page.locator('.portraits a').first
    assert first.get_attribute('href')==profile
    assert credit in first.get_attribute('title')
    assert first.locator('img').evaluate('async img=>{await img.decode();return img.naturalWidth}')==80
    assert page.eval_on_selector('#dialog','d=>d.scrollWidth<=d.clientWidth')
    markdown=page.input_value('textarea.code')
    assert credit in markdown and profile in markdown
    scene,portraits=markdown.split('\n\n')
    assert credit.replace(' · ',' ') in scene and '](mergewild/reef.svg)' in scene
    assert f'.svg "{credit}"' in portraits
    with page.expect_download() as download:
        page.get_by_role('button',name=re.compile('ZIP')).click()
    assert download.value.suggested_filename=='mergewild.zip'
    with zipfile.ZipFile(download.value.path()) as pack:
        assert pack.testzip() is None
        assert pack.read('mergewild-snippet.md').decode('utf8')==markdown+'\n'
        assert b'MIT License' in pack.read('mergewild/LICENSE.txt')
        paths=set(re.findall(r'\((mergewild/[^ )]+\.svg)(?= "|\))',markdown))
        assert set(pack.namelist())==paths|{'mergewild-snippet.md','mergewild/LICENSE.txt'}
        picture=pack.read('mergewild/reef.svg').decode('utf8')
        assert 'class="nickname"' in picture and '>'+credit.split()[0]+'</tspan>' in picture
        for file in paths:
            assert b'<svg ' in pack.read(file)
            assert b'<script' not in pack.read(file)
            if '/animals/' in file:
                assert b'class="nickname"' not in pack.read(file)
    page.locator('#dialog .choice button').last.click()
    single=page.input_value('textarea.code')
    assert single==scene.replace('(mergewild/reef.svg)','(reef.svg)')
    assert not page.locator('.portraits').is_visible()
    assert page.get_by_role('button',name='reef.svg',exact=True).is_visible()


def keyboard(browser, width, lang):
    page = browser.new_page(viewport={'width':width,'height':900},locale=lang,reduced_motion='reduce')
    page.set_default_timeout(5000)
    page.route('https://api.github.com/**',fake_api)
    errors = []
    page.on('pageerror',lambda event:errors.append(str(event)))
    page.goto(url)
    sea = page.locator('#sea')
    # Canvas fallback children participate in the accessibility tree without CSS boxes.
    options = sea.locator('[role="option"]')
    selected = sea.locator('[role="option"][aria-selected="true"]')
    page.locator('#expand').focus()
    page.keyboard.press('Tab')
    assert sea.evaluate("el => el.matches(':focus-visible')")
    assert page.locator('#pause').get_attribute('aria-pressed')=='true'
    first = selected.text_content()
    assert page.locator('#credit strong').inner_text()==first
    assert '#' in page.locator('#credit b').inner_text()
    assert page.locator('#credit').is_visible()
    page.keyboard.press('ArrowRight')
    second = selected.text_content()
    assert page.locator('#credit strong').inner_text()==second
    box=page.locator('#credit').bounding_box()
    canvas=sea.bounding_box()
    assert box['x']>=canvas['x'] and box['x']+box['width']<=canvas['x']+canvas['width']
    assert box['y']>=canvas['y'] and box['y']+box['height']<=canvas['y']+canvas['height']
    assert second != first
    assert sea.evaluate("el => document.getElementById(el.getAttribute('aria-activedescendant')).textContent") == second
    page.keyboard.press('Enter')
    assert page.text_content('#dialogTitle') == second
    page.keyboard.press('ArrowLeft')
    page.keyboard.press('Escape')
    assert sea.evaluate("el => el === document.activeElement")
    assert selected.text_content() == second
    page.keyboard.press('ArrowLeft')
    assert selected.text_content() == first
    page.locator('#repo').press('ArrowRight')
    assert selected.text_content() == first
    assert page.locator('#credit').is_hidden()

    # Reveal just the first record, then bring everyone back.
    page.locator('.timeline').press('Home')
    assert options.count() == 1
    only = selected.text_content()
    assert only in page.text_content('#memento')
    page.set_viewport_size({'width':width-8,'height':900})
    page.evaluate("new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => resolve(true))))")
    sea.press('ArrowRight')
    assert selected.text_content() == only
    page.locator('.timeline').press('ArrowRight')
    assert page.locator('.timeline').input_value() == '1'
    page.locator('.timeline').press('End')
    assert page.locator('#pause').get_attribute('aria-pressed')=='true'

    base = url.split('?')[0]
    page.goto(base+'?repo=example%2Fclams&mode=pulls&theme=lagoon')
    page.wait_for_selector('#pageControls')
    names = options.all_text_contents()
    assert len(names) == (24 if width>670 else 12)
    sea.press('ArrowLeft')
    assert selected.text_content() == names[-1]
    # Crossing the page-size breakpoint keeps the keyboard on the same animal.
    for size in [390 if width>670 else 1366, width]:
        page.set_viewport_size({'width':size,'height':900})
        page.wait_for_function("n=>document.querySelectorAll('#sea [role=option]').length===n",
                               arg=24 if size>670 else 12)
        assert selected.text_content() == names[-1]
    sea.press('ArrowRight')
    assert selected.text_content() == names[0]
    page.click('#next')
    assert selected.text_content() not in names
    page.evaluate("window.open = href => { window.profile = href; }")
    sea.press('Enter')
    assert page.evaluate('window.profile') == 'https://github.com/'+selected.text_content()[1:]
    page.click('[data-mode="commits"]')
    page.wait_for_selector('[data-mode="commits"][aria-pressed="true"]')
    assert selected.text_content() == '@kelp'
    sea.focus()
    sea.press('ArrowRight')
    assert 'aaaaaaa' in page.locator('#credit b').inner_text()
    page.goto(base+'?repo=empty%2Freef&mode=pulls')
    page.wait_for_selector('#empty')
    sea.press('ArrowRight')
    sea.press('Enter')
    assert not options.count()
    assert not sea.get_attribute('aria-activedescendant')
    assert not page.locator('#dialog').is_visible()
    assert not errors, errors
    print(width,lang,'keyboard OK')
    page.close()


def run(browser, folder, width, lang):
    page = browser.new_page(viewport={'width':width,'height':900},locale=lang,accept_downloads=True)
    page.set_default_timeout(5000)
    errors = []
    page.on('pageerror',lambda event:errors.append(str(event)))
    page.route('https://api.github.com/**',fake_api)
    page.goto(url)
    page.wait_for_function("document.getElementById('sea').width > 200")
    assert page.locator('#sea').bounding_box()['width'] < width
    assert page.evaluate('document.body.scrollWidth === innerWidth')
    page.click('#pause')
    page.click('#shelf')
    lookup=page.locator('.shelfFind input')
    matches=page.locator('.shelfMatches button')
    slot=page.locator('.shelfGrid .found:focus')
    for author in ('@SoDa','soda'):
        lookup.fill(author)
        lookup.press('Enter')
        assert matches.all_text_contents()==['#106 · 2026-11-10','#128 · 2026-11-27']
        assert page.eval_on_selector('#dialog','d=>d.scrollWidth<=d.clientWidth')
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        assert slot.get_attribute('data-pr')=='128'
    page.keyboard.press('Enter')
    assert '#128' in page.text_content('#dialogTitle')
    assert 'Draw a citrus clownfish' in page.text_content('#dialogBody')
    page.click('#dialog .actions .pale')
    lookup.fill('99')
    lookup.press('Enter')
    assert slot.get_attribute('data-pr')=='99'
    lookup.fill('missing-author')
    lookup.press('Enter')
    assert page.text_content('.shelfFind small') and not matches.count()
    assert not page.locator('.shelfGrid .found').count()
    lookup.fill('')
    assert not page.text_content('.shelfFind small') and page.locator('.shelfGrid button').count()
    page.fill('.shelfFind input','#99')
    page.press('.shelfFind input','Enter')
    assert page.locator('.shelfGrid .found').get_attribute('data-pr')=='99'
    page.click('.shelfGrid .found')
    assert '#99' in page.text_content('#dialogTitle')
    with page.expect_download() as download:
        page.click('#dialog .actions .primary')
    dest=folder/'postcard.png'
    download.value.save_as(dest)
    head=dest.read_bytes()[:24]
    assert head[:4]==b'\x89PNG' and int.from_bytes(head[16:20],'big')==1200
    assert int.from_bytes(head[20:24],'big')==800
    page.click('#close')
    page.locator('.timeline').press('Home')
    assert '#93' in page.text_content('#memento')
    page.click('#replay')
    page.wait_for_function("!document.getElementById('memento').textContent.includes('#93')")
    page.click('#replay')
    page.locator('.timeline').press('End')
    assert '#128' in page.text_content('#memento')
    page.click('#pause')
    page.click('#expand')
    assert 'solo' in page.locator('#tankBox').get_attribute('class')
    page.keyboard.press('Escape')
    page.click('#pause')
    assert page.locator('#scenes .caption').count()==5
    assert page.locator('#scenes .landmark .pixel').count()==5
    assert page.locator('#zones').is_hidden()
    page.click('#ocean')
    assert page.locator('#zoneList button:visible').count()==6
    assert page.locator('#zoneList [aria-pressed=true]').get_attribute('data-scene')=='lagoon'
    page.click('[data-scene=lotus]')
    page.click('[data-scene=desert]')
    assert page.locator('#zones').is_hidden()
    page.click('#ocean')
    assert page.locator('#zoneList [aria-pressed=true]').get_attribute('data-scene')=='lotus'
    assert page.locator('#scenes [aria-pressed=true]').count()==1
    for scene in ['abyss','arctic','ruins','lotus','twilight','rainforest','savanna','desert','wetland','lagoon']:
        if scene=='lagoon':
            page.click('#ocean')
        page.click(f'[data-scene="{scene}"]')
        assert page.locator(f'[data-scene="{scene}"]').get_attribute('aria-pressed')=='true'
        if scene in ['rainforest','savanna','desert','wetland']:
            page.click('#animals')
            assert page.locator('.gallery canvas').count()==int(page.text_content('#animalCount'))>=20
            page.click('[data-pool=special]')
            selected=page.locator('.gallery button[aria-pressed=true]')
            assert selected.count()==int(page.text_content('#animalCount'))-8
            assert selected.count()==page.locator('.gallery button.special').count()
            page.click('#close')
        else:
            assert page.locator('#sea [role=option]').count()==7
    for mode in ['commits','pulls']:
        page.click(f'[data-mode="{mode}"]')
        assert page.locator(f'[data-mode="{mode}"]').get_attribute('aria-pressed')=='true'
    page.click('#animals')
    assert page.locator('.gallery button').count() >= 24
    page.click('[data-pool="special"]')
    assert page.locator('.gallery button[aria-pressed=true]').count()==3
    assert page.locator('.gallery button.special').count()==3
    page.click('#oneAnimal')
    assert page.locator('.animalActions .primary').is_disabled()
    page.click('#oneAnimal')
    assert page.locator('.gallery button[aria-pressed=true]').count()==3
    page.click('#oneAnimal')
    for q in ['DOLPHIN','宽吻海豚','dolphin']:
        page.fill('#findAnimal',q)
        assert page.locator('.gallery button:visible').count()==1
        assert page.locator('.gallery button:visible').get_attribute('data-id')=='dolphin'
    page.locator('.gallery button:visible').focus()
    assert page.locator('.gallery .tile img:visible').count()==1
    page.keyboard.press('Enter')
    assert page.locator('.gallery button[aria-pressed=true]').count()==1
    page.click('.animalActions .primary')
    assert page.text_content('#animalCount')=='1'
    page.click('#animals')
    page.click('[data-pool="polar"]')
    page.click('#dialog .primary')
    assert int(page.text_content('#animalCount'))==page.evaluate('ReefSpecies.POOLS.polar.length')
    page.click('#people')
    page.fill('input[type="search"]','soda')
    page.click('.list button')
    assert '@soda' in page.text_content('#dialogTitle')
    assert not page.locator('.records a').count()
    assert not page.locator('#copyAnimal').count()
    page.click('#close')
    page.click('#lang')
    page.click('#guide')
    page.click('#close')
    page.click('#lang')
    page.fill('#repo','example/clams')
    page.click('#load')
    page.wait_for_selector('#pageControls')
    page.click('#next')
    assert ('2 / 3' if width>670 else '2 / 5') in page.text_content('#pageNumber')
    page.click('#people')
    page.locator('.list button').first.click()
    assert page.locator('.records b').count()==0
    assert '<b>literal</b>' in page.text_content('.records')
    assert page.locator('.records a').first.get_attribute('href').startswith('https://github.com/example/clams/pull/')
    page.click('#close')
    for mode, count in [('commits',1)]:
        page.click(f'[data-mode="{mode}"]')
        page.wait_for_selector(f'[data-mode="{mode}"][aria-pressed="true"]')
        assert str(count) in page.text_content('#stats')
    page.click('#export')
    check_bundle(page,1,'@kelp · Commit aaaaaaa','https://github.com/kelp')
    snippet=page.input_value('textarea.code')
    assert 'repo=example%2Fclams' in snippet and 'mode=commits' in snippet and 'pool=polar' in snippet
    for name in ['reef.svg','reef.json','reef.config.json']:
        with page.expect_download() as download:
            page.get_by_role('button',name=name,exact=True).click()
        dest = folder / name
        download.value.save_as(dest)
        if name=='reef.svg':
            assert '1 COMMIT AUTHOR' in dest.read_text(encoding='utf-8')
        else:
            assert json.loads(dest.read_text(encoding='utf-8'))['repo']=='example/clams'
    page.click('#close')
    page.click('#demo')
    assert page.locator('[data-scene=rainforest]').get_attribute('aria-pressed')=='true'
    assert int(page.text_content('#animalCount'))==page.evaluate('ReefHabitats.LAND.rainforest.length')
    page.set_input_files('#json',folder/'reef.json')
    page.wait_for_function("document.getElementById('repoLabel').textContent==='example/clams'")
    page.click('#people')
    page.locator('.list button').first.click()
    assert not page.locator('#copyAnimal').count()
    page.click('#close')
    with page.expect_download() as download:
        page.click('#photo')
    download.value.save_as(folder/'photo.png')
    assert (folder/'photo.png').stat().st_size>5000
    for repo in ['bad/repo','limited/repo','http://invalid.dev/test']:
        page.fill('#repo',repo)
        page.click('#load')
        page.wait_for_selector('#feedback')
        assert page.text_content('#repoLabel')=='example/clams'
    page.fill('#repo','empty/reef')
    page.click('#load')
    page.wait_for_function("document.getElementById('repoLabel').textContent==='empty/reef'")
    assert page.locator('[data-mode="commits"]').get_attribute('aria-pressed')=='true'
    page.goto(url.split('?')[0]+'?repo=example%2Fclams&mode=stars&theme=ruins&pool=ice,tux')
    page.wait_for_function("document.getElementById('stats').textContent.includes('829')")
    assert page.locator('[data-scene="ruins"]').get_attribute('aria-pressed')=='true'
    assert page.text_content('#animalCount')=='2'
    page.goto(url.split('?')[0]+'?repo=example%2Fclams&mode=pulls&theme=desert')
    page.wait_for_function("document.getElementById('repoLabel').textContent==='example/clams'")
    assert int(page.text_content('#animalCount'))>=8
    assert ('1 / 9' if width>670 else '1 / 11') in page.text_content('#pageNumber')
    page.evaluate('''()=>{const draw=ReefTank.Tank.prototype.draw;
      ReefTank.Tank.prototype.draw=function(){window.visibleCast=this.scene.fish.filter(f=>!f.hidden).length;draw.call(this)}}''')
    page.locator('.timeline').press('Home')
    assert page.evaluate('window.visibleCast')==1
    page.set_viewport_size({'width':390 if width>670 else 1366,'height':900})
    page.wait_for_function("n=>document.getElementById('pageNumber').textContent===n",
                           arg='11 / 11' if width>670 else '9 / 9')
    assert page.evaluate('window.visibleCast')==1
    page.set_viewport_size({'width':width,'height':900})
    page.locator('.timeline').press('End')
    page.wait_for_function("n=>window.visibleCast===n",arg=6 if width>670 else 5)
    page.click('#export')
    assert 'seed=0' in page.input_value('textarea.code')
    page.click('#close')
    page.click('#people')
    page.locator('.list button').first.click()
    page.click('#pin')
    page.click('[data-id=fennec]')
    page.click('#animals')
    page.click('#shuffle')
    page.click('#surprise')
    assert page.locator('[data-scene=desert]').get_attribute('aria-pressed')=='false'
    page.click('[data-scene=desert]')
    page.click('#export')
    snippet=page.input_value('textarea.code')
    assert 'pin=fin51%7Efennec' in snippet and 'seed=' in snippet
    with page.expect_download() as download:
        page.get_by_role('button',name='reef.config.json',exact=True).click()
    config=json.loads(download.value.path().read_text(encoding='utf-8'))
    assert config['assign']=={'fin51':'fennec'} and str(config['seed']) in snippet
    check_bundle(page,12,'@fin51 · PR #51','https://github.com/fin51')
    query=page.input_value('textarea.code').split('?')[-1].rstrip(')')
    page.goto(url.split('?')[0]+'?'+query)
    page.wait_for_function("document.getElementById('repoLabel').textContent==='example/clams'")
    page.click('#people')
    page.locator('.list button').first.click()
    assert page.locator('.detail strong').text_content() in ['耳廓狐','Fennec fox']
    assert not page.locator('#pin').count()
    page.evaluate("""Object.defineProperty(navigator,'clipboard',{
        value:{writeText:async text=>{window.animalLink=text}}
    })""")
    page.click('#copyAnimal')
    animal_link=page.evaluate('window.animalLink')
    assert 'author=fin51' in animal_link and 'pin=fin51%7Efennec' in animal_link
    page.click('#close')
    assert not page.locator('#animals').is_visible()
    assert not page.locator('#surprise').is_visible()
    assert not page.locator('#export').is_visible()
    assert page.locator('#viewTitle').is_visible()
    # A link to the last resident picks the right page at either breakpoint.
    page.goto(url.split('?')[0]+'?'+animal_link.split('?')[1].replace('author=fin51','author=FiN1'))
    page.wait_for_selector('#credit strong')
    assert page.inner_text('#credit strong')=='@fin1'
    assert page.inner_text('#pageNumber')==('9 / 9' if width>670 else '11 / 11')
    assert page.locator('#sea [aria-selected=true]').text_content()=='@fin1'
    assert not page.locator('#sea').evaluate('c=>c===document.activeElement')
    page.set_viewport_size({'width':390 if width>670 else 1366,'height':900})
    page.wait_for_function("n=>document.getElementById('pageNumber').textContent===n",
                           arg='11 / 11' if width>670 else '9 / 9')
    assert page.inner_text('#credit strong')=='@fin1'
    page.set_viewport_size({'width':width,'height':900})
    page.click('#people')
    assert page.locator('#credit').is_hidden()
    page.click('#close')
    page.goto(url.split('?')[0]+'?'+query.replace('view=1','view=0'))
    page.wait_for_function("document.getElementById('repoLabel').textContent==='example/clams'")
    page.click('#export')
    page.locator('#dialog .choice button').last.click()
    with page.expect_download() as download:
        page.get_by_role('button',name='reef.svg',exact=True).click()
    card=download.value.path().read_text(encoding='utf-8')
    assert 's-fennec' in card and 's-koi' not in card
    assert 'href="https://github.com/fin51"' in card
    page.click('#close')
    # Table settings and the owner's theme must not replace the existing cast
    # until the corresponding public sample arrives.
    if not page.evaluate('ReefAssets.published.length'):
        page.click('[data-scene=wetland]')
        page.route('https://api.github.com/**',lambda r:r.abort())
        page.click('#ours')
        page.wait_for_selector('#feedback')
        assert page.text_content('#repoLabel')=='example/clams'
        page.click('#lang')
        assert page.locator('[data-scene=wetland]').get_attribute('aria-pressed')=='true'
        page.click('#export')
        assert 'theme=wetland' in page.input_value('textarea.code')
        assert 'pin=' not in page.input_value('textarea.code')
        page.click('#close')
    page.goto(url.split('?')[0]+'?theme=ruins&pool=native')
    assert page.text_content('#animalCount')=='11'
    assert page.locator('#ocean').get_attribute('aria-pressed')=='true'
    page.click('#animals')
    assert page.locator('[data-pool=native]').get_attribute('aria-pressed')=='true'
    page.click('[data-pool=regional]')
    page.click('.animalActions .primary')
    assert page.text_content('#animalCount')=='7'
    page.goto(url.split('?')[0]+'?theme=rainforest&seed=0')
    page.click('#export')
    assert 'seed=0' in page.input_value('textarea.code')
    assert not page.locator('.portraits a').count() and not page.locator('#dialog .choice').is_visible()
    with page.expect_download() as download:
        page.get_by_role('button',name='reef.json',exact=True).click()
    fixture=download.value.path()
    assert json.loads(fixture.read_text(encoding='utf-8'))['demo'] is True
    page.click('#close')
    page.set_input_files('#json',fixture)
    page.click('#export')
    assert page.input_value('textarea.code')=='![MergeWild · Demo](reef.svg)'
    assert not page.locator('.portraits a').count()
    page.click('#close')
    page.click('#people')
    page.locator('.list button').first.click()
    assert not page.locator('#dialog a').count()
    assert not errors, errors
    print(width,lang,'OK')
    page.close()


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width,lang in [(1366,'zh-CN'),(390,'en-US'),(320,'zh-CN')]:
            keyboard(browser, width, lang)
            run(browser, Path(tmp), width,lang)
        browser.close()
