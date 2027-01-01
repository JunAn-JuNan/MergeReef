"""Exercise activity weather in the offline build, including a stubbed live source."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

SITE = Path('out/site/index.html').resolve().as_uri()


def check(browser, width):
    page=browser.new_page(viewport=dict(width=width,height=900),reduced_motion='reduce',
                          locale='zh-CN' if width==320 else 'en-US')
    page.set_default_timeout(5000)
    errors=[]
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.route('https://**/*',lambda route:route.abort())
    # A clock before the demo's fictional activity still shows all its skies.
    page.add_init_script('Date.now=()=>Date.UTC(2026,7,1)')
    page.goto(SITE+'?theme=desert')
    weather=page.locator('#weather')
    page.wait_for_selector('#weather[data-kind=rain][data-days="7"]')
    assert page.evaluate('document.body.scrollWidth<=innerWidth')
    assert page.locator('#pause').get_attribute('aria-pressed')=='true'
    # Compare actual canvas pixels. The clock stays frozen throughout.
    frames=set()
    for sky in ('night','dawn','sun','off','auto'):
        weather.click()
        assert page.locator('#dialog').evaluate('d=>d.scrollWidth<=d.clientWidth')
        page.click(f'[data-sky={sky}]')
        assert page.locator('#dialog').is_hidden()
        assert weather.get_attribute('data-kind')==('rain' if sky=='auto' else sky)
        frames.add(page.locator('#sea').evaluate('c=>c.toDataURL()'))
    assert len(frames)==5
    page.click('#ocean')
    page.click('[data-scene=arctic]')
    page.click('[data-mode=commits]')
    assert weather.get_attribute('data-kind')=='rain'
    assert page.locator('#pause').get_attribute('aria-pressed')=='true'

    # Compare the same old contribution in a snapshot and a live response.
    stamp='2009-02-05T00:00:00Z'
    file=dict(format='mergereef/1',repo='example/reef',
              pulls=[dict(number=1,author='wren',mergedAt=stamp)])
    page.set_input_files('#json',dict(name='reef.json',mimeType='application/json',
                                      buffer=json.dumps(file).encode()))
    page.wait_for_selector('#weather[data-kind=dawn][data-days="1"]')
    page.route('https://api.github.com/repos/example/reef/pulls**',lambda r:r.fulfill(
        json=[dict(number=1,user=dict(login='wren'),state='closed',merged_at=stamp)],
        headers={'Access-Control-Allow-Origin':'*'}))
    page.goto(SITE+'?repo=example%2Freef&mode=pulls')
    page.wait_for_selector('#weather[data-kind=night][data-days="0"]')
    file['pulls']=[]
    page.set_input_files('#json',dict(name='empty.json',mimeType='application/json',
                                      buffer=json.dumps(file).encode()))
    page.wait_for_selector('#empty')
    assert weather.is_hidden()
    assert not errors,errors
    print(width,'weather OK')
    page.close()


if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for width in (1366,320):
            check(browser,width)
        browser.close()
