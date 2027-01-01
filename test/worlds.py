"""Offline Fork worlds smoke tests. Run npm run build, then python test/worlds.py."""
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import expect, sync_playwright

SITE = (Path(__file__).resolve().parents[1] / 'out/site/index.html').as_uri()
STAMP = '2026-06-09T10:00:00Z'
HOME, PARENT = 'orchard/reef', 'garden/original'
SLOW, MIRROR, LIMITED = 'slow/lagoon', 'mirror/' + 'coral' * 15, 'limited/tides'
CORS = {'Access-Control-Allow-Origin': '*'}


def repo(name, branch='main'):
    return dict(full_name=name, owner={'login': name.split('/')[0]}, private=False,
                fork=True, default_branch=branch, created_at=STAMP)


def commit(n, login):
    return dict(sha=f'{n:040x}', author={'login': login},
                commit={'author': {'date': STAMP, 'name': login}, 'message': 'Tide'})


def comparison(base_tip, head_only, behind):
    return dict(base_commit=base_tip, merge_base_commit=common, commits=head_only,
                ahead_by=len(head_only), behind_by=behind)


common = commit(1, 'shared')
left = [commit(2, 'upstream-only')]
right = [commit(3, 'coral'), commit(4, 'coral')]
replies = {
    HOME + '/commits': [right[-1]],
    HOME: dict(repo(HOME, 'work/reef'), parent=repo(PARENT), forks_count=3),
    HOME + '/forks': [repo(SLOW), repo(MIRROR), repo(LIMITED)],
    PARENT + '/compare/main...orchard:work/reef': comparison(left[-1], right, 1),
    HOME + '/compare/work/reef...garden:main': comparison(right[-1], left, 2),
    HOME + '/compare/work/reef...mirror:main': dict(comparison(right[-1], [], 0), merge_base_commit=right[-1]),
}


def check_layout(page):
    expect(page.locator('.worldPair .world')).to_have_count(2)
    for side in page.locator('.worldPair .world').all():
        expect(side.locator('.worldArt')).to_be_visible()
    assert page.evaluate('document.body.scrollWidth <= innerWidth')
    assert page.locator('#dialog').evaluate('d => d.scrollWidth <= d.clientWidth')


def check(browser, width, locale):
    context = browser.new_context(viewport={'width': width, 'height': 900},
                                  has_touch=width < 600, locale=locale, reduced_motion='reduce',
                                  offline=True, service_workers='block')
    errors, calls, delayed = [], [], []

    def intercept(route):
        request = route.request
        url = urlsplit(request.url)
        path = unquote(url.path).removeprefix('/repos/')
        if (url.netloc != 'api.github.com' or url.scheme != 'https' or request.method != 'GET'
                or 'authorization' in request.headers):
            errors.append(request.url)
            return route.abort()
        calls.append(path)
        if path == 'pending/reef/pulls':
            delayed.append(route)
            return
        if path.endswith('...slow:main'):
            # Hold this response until the user has already chosen another fork.
            delayed.append(route)
            return
        if path.endswith('...limited:main'):
            return route.fulfill(status=403, json={}, headers=CORS)
        if path not in replies:
            errors.append(request.url)
            return route.abort()
        return route.fulfill(json=replies[path], headers=CORS)

    context.route(re.compile('^https?://'), intercept)
    page = context.new_page()
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.set_default_timeout(5000)
    page.goto(SITE + '?demo=1')
    page.click('#worlds')
    check_layout(page)
    assert not page.locator('#dialog a[href^="https://github.com/"]').count()
    for i, expected in [(1, [0, 0]), (2, [5, 0])]:
        page.select_option('#worldPick', index=i)
        assert [int(re.search(r'\d+', s)[0]) for s in page.locator('.worldCount').all_text_contents()] == expected
    page.keyboard.press('Escape')
    snapshot = {'repo': 'private/local', 'format': 'mergereef/commits/1', 'commits': [
        {'sha': 'a' * 40, 'author': 'local-editor', 'committedAt': STAMP}]}
    page.set_input_files('#json', {'name': 'sample.json', 'mimeType': 'application/json',
                                   'buffer': json.dumps(snapshot).encode()})
    expect(page.locator('#repoLabel')).to_have_text('private/local')
    expect(page.locator('#worlds')).to_be_hidden()
    assert not calls and not errors, (calls, errors)

    # A demo dialog opened during a pending load must not inherit real links.
    page.click('#demo')
    page.fill('#repo', 'pending/reef')
    with page.expect_request(lambda req: 'pending/reef/pulls' in req.url):
        page.click('#load')
    page.click('#shelf')
    delayed.pop().fulfill(json=[dict(number=128, state='closed', user=dict(login='author'),
                                   title='Real record', merged_at=STAMP)], headers=CORS)
    expect(page.locator('#repoLabel')).to_have_text('pending/reef')
    expect(page.locator('#dialog')).to_be_hidden()
    calls.clear()

    # No metadata or compare requests while the main canvas is loading.
    page.goto(SITE + '?repo=orchard%2Freef&mode=commits&theme=lagoon')
    residents = page.locator('#sea [role=option]')
    expect(residents).to_have_text(['@coral'])
    assert calls == [HOME + '/commits'], calls
    page.click('#worlds')
    pick = page.locator('#worldPick')
    counts = page.locator('.worldPair .worldCount')
    casts = page.locator('.worldPair .worldCast')
    expect(pick).to_have_value(PARENT)
    expect(counts).to_have_text([re.compile(r'(?<!\d)1(?!\d)'), re.compile(r'(?<!\d)2(?!\d)')])
    expect(casts).to_have_text([re.compile('upstream-only'), re.compile('coral')])
    assert not any('shared' in text for text in casts.all_text_contents())
    check_layout(page)
    links = page.locator('#dialog a[href^="https:"]').all()
    assert links
    for link in links:
        assert urlsplit(link.get_attribute('href')).netloc == 'github.com'
        assert 'noopener' in link.get_attribute('rel').split()

    with page.expect_request(lambda req: '...slow:main' in unquote(req.url)):
        pick.select_option(SLOW)
    pick.select_option(MIRROR)
    expect(counts).to_have_text([re.compile('0'), re.compile('0')])
    stale = comparison(right[-1], [commit(5, 'too-late')], 0)
    delayed.pop().fulfill(json=dict(stale, merge_base_commit=right[-1]), headers=CORS)
    page.evaluate('() => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))')
    expect(pick).to_have_value(MIRROR)
    expect(counts).to_have_text([re.compile('0'), re.compile('0')])
    assert 'too-late' not in page.inner_text('#dialog')
    check_layout(page)

    pick.select_option(LIMITED)
    expect(page.locator('#worldStatus')).to_contain_text(re.compile('limit|限制', re.I))
    page.click('#close')
    expect(page.locator('#repoLabel')).to_have_text(HOME)
    expect(residents).to_have_text(['@coral'])
    assert not errors, errors
    context.close()
    print(width, locale, 'offline worlds, two-way comparison and selection changes OK')


if __name__ == '__main__':
    with sync_playwright() as pw:
        chromium = pw.chromium.launch()
        for viewport, language in [(1366, 'en-US'), (320, 'zh-CN')]:
            check(chromium, viewport, language)
        chromium.close()
