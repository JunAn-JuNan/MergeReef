"""Local encounters and static contribution checks, using only demo data."""
from pathlib import Path
from playwright.sync_api import sync_playwright

SITE = Path('out/site/index.html').resolve().as_uri()


def check(browser, width):
    page = browser.new_page(viewport=dict(width=width,height=900),locale='zh-CN',reduced_motion='reduce')
    errors = []
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.route('https://**/*',lambda route:route.abort())
    page.set_default_timeout(5000)
    for theme,animal in [('wetland','beaver'),('rainforest','leafcutter'),
                         ('savanna','elephant'),('lotus','koi')]:
        page.goto(f'{SITE}?theme={theme}&pool={animal}')
        page.wait_for_selector('#shelf')
        assert not page.locator('.timeline,#replay,#work,#memento').count()
        page.evaluate("""() => {
          const draw=ReefTank.Tank.prototype.draw;
          ReefTank.Tank.prototype.draw=function(){window.tank=this;draw.call(this)};
        }""")
        page.locator('#sea').focus()
        assert page.evaluate('tank.paused && tank.scene.fish.length>1')
        assert page.evaluate('id=>tank.scene.fish.every(f=>!f.hidden && f.item.id===id)',animal)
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
        assert page.locator('#shelf').is_hidden()
        assert not page.locator('.timeline,#replay,#work,#memento').count()
        assert page.evaluate('tank.paused && !tank.scene.pair')
    for theme,animal in [('desert','fennec'),('rainforest','redpanda'),('wetland','capybara')]:
        page.goto(f'{SITE}?demo=1&theme={theme}&pool={animal}')
        page.wait_for_selector('#shelf')
        page.evaluate("""() => {
          const draw=ReefTank.Tank.prototype.draw;
          ReefTank.Tank.prototype.draw=function(){window.tank=this;draw.call(this)};
        }""")
        page.locator('#sea').focus()
        page.wait_for_function("""() => window.tank && tank.scene.fish.length &&
          Object.values(tank.planes).every(img=>img.naturalWidth) &&
          ReefTank.atlas(tank.scene.fish[0].item,null,true).naturalWidth""")
        assert page.evaluate("""() => {
          const s=tank.scene;
          if(!tank.paused || !s.stack || s.time!==0)return false;
          tank.navigating=false;
          const painted=[], draw=tank.actor.bind(tank);
          tank.actor=(f,active)=>{painted.push(f);draw(f,active)};
          tank.draw();
          if(painted.length!==s.fish.length || painted.some((f,i)=>s.stack[i]!==f))return false;
          const front=s.stack.at(-1), back=s.stack[0];
          const old=[back.x,back.y];
          back.x=front.x; back.y=front.y;
          const hit=tank.engine.hit(s,front.x,front.y);
          [back.x,back.y]=old;
          if(hit!==front)return false;
          const napFrames=new Set(), pen=tank.ctx, image=pen.drawImage.bind(pen);
          pen.drawImage=(img,...args)=>{
            if(img.naturalWidth===512 && img.naturalHeight===56)napFrames.add(args[0]);
            image(img,...args);
          };
          for(let i=0;i<800;i++){
            ReefEncounters.tick(s,.05);
            tank.engine.tick(s,.05);
            if(s.fish.some(f=>f.nap!=null)){
              tank.draw();
              if(napFrames.size===8)return true;
            }
          }
          return false;
        }"""),animal
    assert not errors,errors
    print(width,'static records, encounters, PR stacking and sleeping poses OK')
    page.close()


if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for width in (1366,320):
            check(browser,width)
        browser.close()
