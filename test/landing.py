"""Build a temporary site with synthetic contributions, without a GitHub request."""
import json
from pathlib import Path
import subprocess
import tempfile
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
repo = json.loads((root/'reef.config.json').read_text(encoding='utf8'))['repo']
stamp = '2026-09-04T14:05:00Z'


def mixed_input(page):
    # Inspect the current centers, not a fixed pixel that only works at one size.
    page.evaluate("""() => {
        const draw=ReefTank.Tank.prototype.draw;
        ReefTank.Tank.prototype.draw=function(){window.tankForTest=this;draw.call(this)};
    }""")
    sea=page.locator('#sea')
    page.locator('#expand').focus()
    page.keyboard.press('Tab')
    box=sea.bounding_box()
    points=page.evaluate('tankForTest.scene.fish.map(f=>[f.x,f.y])')
    xy=[(box['x']+x,box['y']+y) for x,y in points]
    page.mouse.move(*xy[1])
    assert page.inner_text('#credit strong')=='@other'
    assert sea.locator('[aria-selected=true]').text_content()=='@other'
    page.keyboard.press('Enter')
    assert page.evaluate('window.destination')=='https://github.com/other'
    page.keyboard.press('ArrowLeft')
    assert page.inner_text('#credit strong')=='@ExampleA'
    assert page.locator('#credit:visible').count()==1
    page.keyboard.press('Enter')
    assert page.evaluate('window.destination')=='https://github.com/ExampleA'
    page.mouse.click(*xy[1])
    assert page.evaluate('window.destination')=='https://github.com/other'
    page.mouse.move(0,0)

    # Press and hold is a preview. A subsequent normal tap still opens the profile.
    page.evaluate('window.destination=null')
    cdp=page.context.new_cdp_session(page)
    x,y=xy[0]
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    page.wait_for_selector('#credit:visible')
    assert page.inner_text('#credit strong')=='@ExampleA'
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    assert page.evaluate('window.destination') is None
    assert '#91 #65' in page.inner_text('#credit b')
    page.touchscreen.tap(*xy[0])
    assert page.evaluate('window.destination')=='https://github.com/ExampleA'
    cdp.detach()


def published_roster(browser, folder, width):
    # One old account, a recent namesake with a local Git signature, an
    # unlinked author and two types of bot. No extra request may be made.
    old='early-contributor-'+'x'*21
    rows=[[n,1788530700000+n*1000,'user'+str(n),0] for n in range(1,110)]
    rows[0][2]=old
    rows[1][2]='user109'
    rows[2][2]=None
    rows[3][2]='test-bot'
    rows[3][3]=1
    rows[4][2]='test[bot]'
    rows[5][2]='48'
    rows[-1][2]='USER109'
    history={'format':'mergereef/history/1','repo':repo,'rows':rows}
    commits={'format':'mergereef/commits/1','repo':repo,'commits':[
        {'sha':'a'*40,'author':old,'local':True,'committedAt':stamp},
        {'sha':'f'*40,'author':'user109','committedAt':stamp}]}
    (folder/'archive.json').write_text(json.dumps(history))
    (folder/'commits.json').write_text(json.dumps([{'visibility':'public','data':commits}]))
    subprocess.run(['node','-e',"""const out=process.argv[1];
        require('./scripts/build.js').build({out,archive:out+'/archive.json',samples:out+'/commits.json'})""",
        str(folder)],cwd=root,check=True)
    url=(folder/'index.html').as_uri()
    page=browser.new_page(viewport={'width':width,'height':900},
                          locale='zh-CN' if width!=390 else 'en-US',reduced_motion='reduce')
    page.set_default_timeout(5000)
    errors=[]; calls=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    page.route('https://**/*',lambda r:(calls.append(r.request.url),r.abort()))
    page.goto(url+'?home=1')
    page.click('#people')
    search=page.locator('#dialog input[type=search]')
    search.fill('#2')
    assert page.locator('.list button').all_text_contents()==['@user109']
    search.fill('@'+old)
    assert not page.locator('.list button').count()
    page.click('#allAuthors')
    cards=page.locator('.list .residentLink')
    assert '105' in page.inner_text('#allAuthors')
    assert cards.count()==1 and old in cards.first.inner_text()
    href=cards.first.get_attribute('href')
    assert 'archive=1' in href and 'mode=pulls' in href
    assert page.locator('#dialog').evaluate('el=>el.scrollWidth<=el.clientWidth')
    search.fill('@48')
    assert cards.count()==1 and '@48' in cards.first.inner_text()
    search.fill('#48')
    assert cards.count()==1 and '@user48' in cards.first.inner_text()
    search.fill('bot')
    assert not cards.count()
    search.fill('')
    assert cards.count()==60
    page.click('#dialogBody > button.pale')
    assert cards.count()==105
    recent=cards.first.get_attribute('href')
    page.goto(url+'?'+urlsplit(recent).query)
    assert page.inner_text('#credit strong')=='@USER109'
    assert '#109 #2' in page.inner_text('#credit b')
    assert '@USER109' in page.inner_text('#note')
    page.click('#note a')
    assert page.locator('#note a').count()==0 and '100' in page.inner_text('#stats')
    # A numeric login in the archive must stay distinct from a recent PR
    # with the same number. Search never loads new records from GitHub.
    page.click('#shelf')
    lookup=page.locator('.shelfFind input')
    lookup.fill('48')
    assert '@' in page.inner_text('.shelfFind small')
    lookup.press('Enter')
    assert page.locator('.shelfGrid .found:focus').get_attribute('data-pr')=='48'
    lookup.fill('@48')
    lookup.press('Enter')
    assert not page.locator('.shelfMatches button').count()
    assert page.inner_text('.shelfFind small')
    page.locator('#dialogBody > button.pale').last.click()
    lookup.fill('@48')
    lookup.press('Enter')
    assert page.locator('.shelfMatches button:focus').inner_text().startswith('#6 · ')
    page.keyboard.press('Enter')
    assert page.locator('.shelfGrid .found:focus').get_attribute('data-pr')=='6'
    page.keyboard.press('Enter')
    assert page.locator('#dialog a').get_attribute('href')=='https://github.com/'+repo+'/pull/6'
    page.click('#close')
    for path in ['?'+urlsplit(href).query,'?home=1&mode=pulls&author='+old,'?home=1&author='+old]:
        page.goto(url+path)
        assert page.inner_text('#credit strong')=='@'+old
        assert '#1' in page.inner_text('#credit b')
        assert page.locator('#sea [role=option]').count()==1
        assert page.evaluate('document.body.scrollWidth<=innerWidth')
        assert page.locator('#credit').evaluate('c=>c.scrollWidth<=c.clientWidth')
        assert page.locator('#animals').is_hidden()
        page.evaluate('window.open=href=>{window.destination=href}')
        page.locator('#expand').focus()
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        assert page.evaluate('window.destination')=='https://github.com/'+old
    page.goto(url+'?home=1&author=test-bot')
    assert page.locator('#credit').is_hidden() and page.locator('#note a').count()==0
    page.goto(url+'?demo=1')
    page.click('#people')
    assert not page.locator('#allAuthors').count()
    assert not errors and not calls,(errors,calls)
    page.close()
    print(width,'full PR roster, recent view, numeric users and old authors OK')


def run(folder):
    history = {'format':'mergereef/history/1','repo':repo,
               'rows':[[65,1788530700000,'exampleA',0],[91,1788530800000,'exampleA',0]]}
    sample = {'format':'mergereef/commits/1','repo':repo,'commits':[
        {'sha':'f'*40,'author':'ExampleA','committedAt':stamp},
        {'sha':'a'*40,'author':'other','committedAt':stamp}]}
    (folder/'archive.json').write_text(json.dumps(history))
    (folder/'commits.json').write_text(json.dumps([{'visibility':'public','data':sample}]))
    subprocess.run(['node','-e',"""const d=process.argv[1];
        require('./scripts/build.js').build({out:d,archive:d+'/archive.json',samples:d+'/commits.json'})""",
        str(folder)],cwd=root,check=True)
    url=(folder/'index.html').as_uri()
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for width in [1366,390,320]:
            calls=[]
            errors=[]
            page=browser.new_page(viewport={'width':width,'height':900},locale='zh-CN',
                                  reduced_motion='reduce',has_touch=True)
            page.set_default_timeout(5000)
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.route('https://api.github.com/**',lambda r:(calls.append(r.request.url),r.abort()))
            for path in ['', '?home=1','?home=1&mode=pulls']:
                page.goto(url+path)
                page.wait_for_selector('#sea')
                assert page.text_content('#source')=='快照'
                assert page.locator('#animals').is_visible()==(path=='')
                assert page.locator('[data-mode=pulls]').is_visible()
                assert page.evaluate('document.body.scrollWidth<=innerWidth')
                if not path:
                    page.click('#export')
                    links=page.locator('.portraits a')
                    assert links.count()==2
                    assert links.first.get_attribute('title')=='@exampleA · PR #91 #65'
                    assert links.last.get_attribute('title')=='@other · Commit aaaaaaa'
                    assert links.last.get_attribute('href')=='https://github.com/other'
                    page.click('#close')
                assert '长按' in page.inner_text('#hint')
                if width<=390:
                    for selector in ['[data-mode=pulls]','[data-mode=commits]','#people','#pause','#photo','#expand']:
                        box=page.locator(selector).bounding_box()
                        assert box['width']>=44 and box['height']>=44 and box['x']+box['width']<=width,(selector,box)
                    page.tap('#pause')
                    assert '长按' in page.inner_text('#hint') and '悬停' not in page.inner_text('#hint')
                    page.tap('#pause')
                    page.tap('#expand')
                    assert page.locator('#expand').bounding_box()['y']+44<=page.locator('#sea').bounding_box()['y']
                    page.tap('#expand')
                page.locator('#expand').focus()
                page.keyboard.press('Tab')
                assert 'examplea' in page.inner_text('#credit strong').lower()
                assert '2 个 PR' in page.inner_text('#credit b')
                assert '#91 #65' in page.inner_text('#credit b')
                page.evaluate('window.open=url=>{window.destination=url}')
                page.keyboard.press('Enter')
                assert page.evaluate('window.destination.toLowerCase()')=='https://github.com/examplea'
                if path=='?home=1':
                    mixed_input(page)
                page.click('[data-mode=pulls]')
                assert page.text_content('#stats')=='2 次合并  ·  1 位作者'
                page.click('#shelf')
                assert page.locator('[data-pr="91"]').count()==1
                page.click('#close')
                page.click('[data-mode=commits]')
                assert page.text_content('#stats')=='2 次提交  ·  2 位作者'
                assert not calls and not errors,(calls,errors)
            page.goto(url+'?home=1&mode=pulls&author=EXAMPLEA')
            assert page.inner_text('#credit strong')=='@exampleA'
            assert '#91 #65' in page.inner_text('#credit b')
            page.click('#people')
            page.locator('.list button').first.click()
            page.evaluate("Object.defineProperty(navigator,'clipboard',{value:undefined})")
            page.click('#copyAnimal')
            assert page.input_value('textarea.code').endswith('?home=1&mode=pulls&author=exampleA')
            assert page.locator('#dialog').evaluate('el=>el.scrollWidth<=el.clientWidth')
            page.goto(url+'?home=1&author=does-not-exist')
            assert page.locator('#credit').is_hidden()
            assert page.locator('#toast').is_visible()
            assert not calls and not errors,(calls,errors)
            print(width,'offline PR credits + commit cast OK')
            page.close()
        for width in [1366,390,320]:
            published_roster(browser,folder,width)
        browser.close()


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        run(Path(tmp))
