"""Local interaction and contribution timeline checks, using only demo data."""
from pathlib import Path
from playwright.sync_api import sync_playwright

SITE = Path('out/site/index.html').resolve().as_uri()


def check(browser, width):
    page = browser.new_page(viewport=dict(width=width,height=900),locale='zh-CN',reduced_motion='reduce')
    errors = []
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.route('https://**/*',lambda route:route.abort())
    page.set_default_timeout(5000)
    for theme,animal,work in [('wetland','beaver','筑坝'),('rainforest','leafcutter','筑巢'),
                              ('savanna','elephant','种树'),('lotus','koi','种水草')]:
        page.goto(f'{SITE}?theme={theme}&pool={animal}')
        page.wait_for_selector('#work')
        assert work in page.inner_text('#work')
        page.evaluate("""() => {
          const draw=ReefTank.Tank.prototype.draw;
          ReefTank.Tank.prototype.draw=function(){window.tank=this;draw.call(this)};
        }""")
        page.locator('.timeline').press('Home')
        assert page.evaluate('tank.works.count===1 && tank.paused')
        page.locator('.timeline').press('End')
        page.wait_for_function("tank.growth.naturalWidth===576")
        assert page.evaluate('tank.works.count===36 && tank.works.site.actor.id')==animal
        # Drive real motion steps without relying on machine frame rate.
        assert page.evaluate("""()=>{
          const s=tank.scene;
          for(let i=0;i<1200;i++){
            ReefEncounters.tick(s,.05);
            tank.engine.tick(s,.05);
            if(s.pair){
              tank.draw();
              return s.pair.members.every(m=>!m.actor.hidden && m.actor.meeting);
            }
          }
          return false;
        }"""),theme
        page.click('[data-mode=commits]')
        assert not page.locator('#work').count()
        assert page.evaluate('!tank.works && !tank.scene.pair')
    assert not errors,errors
    print(width,'construction and encounters OK')
    page.close()


if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for width in (1366,320):
            check(browser,width)
        browser.close()
