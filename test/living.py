"""Local encounters and static contribution checks, using only demo data."""
from pathlib import Path
from playwright.sync_api import sync_playwright

SITE = Path('out/site/index.html').resolve().as_uri()


def check_joints(page):
    # Draw actual frames at gallery scale. Ignore specks below two source
    # pixels, but a loose leaf, feeler or fin should fail the test.
    page.evaluate("""() => {
      const canvas=document.createElement('canvas');
      const z=3, w=canvas.width=24*z, h=canvas.height=18*z;
      const ctx=canvas.getContext('2d',{willReadFrequently:true});
      ctx.imageSmoothingEnabled=false;
      ctx.translate(w/2,h/2);
      ctx.scale(z,z);
      for(const id of ['idol','seadragon','cuttlefish','prawn','oarfish','lobster','sailfish']){
        const item=ReefAssets.animals.find(a=>a.id===id);
        for(let i=0;i<32;i++){
          ctx.clearRect(-12,-9,24,18);
          ReefTank.body(ctx,item,i/10);
          const pixels=ctx.getImageData(0,0,w,h).data;
          // A clear margin around the 20 by 14 sprite keeps the flood fill
          // within the canvas even with the fins fully extended.
          const opaque=k=>pixels[4*k+3]>127;
          let pieces=0;
          for(let k=0;k<w*h;k++){
            if(!opaque(k))continue;
            const stack=[k];
            let size=0;
            while(stack.length){
              const p=stack.pop();
              if(!opaque(p))continue;
              pixels[4*p+3]=0;
              size++;
              stack.push(p-1,p+1,p-w,p+w,p-w-1,p-w+1,p+w-1,p+w+1);
            }
            if(size>=2*z*z)pieces++;
          }
          if(pieces!==1)throw Error(id+' frame '+i+' has '+pieces+' pieces');
        }
      }
    }""")


def check_sleep(page):
    page.click('#animals')
    chosen = page.locator('.gallery [aria-pressed=true]')
    before = chosen.count()
    page.click('#sleepPoses')
    tile = page.locator('.gallery .tile').first
    assert tile.evaluate("t=>getComputedStyle(t).backgroundImage.includes('data:image/png')")
    assert tile.evaluate('t=>t.getAnimations().length') == 0
    page.emulate_media(reduced_motion='no-preference')
    assert tile.evaluate('t=>t.getAnimations()[0].effect.getTiming().duration') == 2880
    page.emulate_media(reduced_motion='reduce')
    page.click('#sleepPoses')
    assert tile.evaluate("t=>getComputedStyle(t).backgroundImage==='none'")
    assert chosen.count() == before
    assert page.evaluate('dialogBody.scrollWidth<=dialogBody.clientWidth')
    page.click('#close')

    # Use real scene updates, the actual PNGs and the Canvas painter. A clock
    # alone would still pass if a sprite read outside its sheet or disappeared.
    results = page.evaluate("""async () => {
      const people=tank.people.slice(0,1), s=tank.scene, pen=tank.ctx;
      const {width:w,height:h}=s;
      tank.navigating=false;
      const draw=pen.drawImage.bind(pen);
      const tiles=document.createElement('canvas');
      tiles.width=64;tiles.height=56;
      const tile=tiles.getContext('2d',{willReadFrequently:true});
      let count=0;
      for(const theme of ReefHabitats.THEMES){
        for(const item of ReefHabitats.pool(ReefAssets.animals,theme)){
          const {id}=item;
          tank.update({theme,people,items:[item],repo:tank.repo,seed:0,assign:{}});
          const sheet=ReefTank.atlas(item,null,true);
          await sheet.decode();
          if(item.gait)await ReefTank.atlas(item).decode();
          const f=s.fish[0];
          f.napAt=.35;
          const frames=new Set(), distinct=new Set();
          for(let i=0;i<220 && frames.size<8;i++){
            tank.engine.tick(s,.04);
            if(f.nap==null)continue;
            const source=Math.floor(f.nap/.36)%8*64;
            if(frames.has(source))continue;
            pen.clearRect(0,0,w,h);
            pen.drawImage=(img,...args)=>{
              if(img===sheet && args[0]===source){
                frames.add(source);
                tile.clearRect(0,0,64,56);
                tile.drawImage(img,source,0,64,56,0,0,64,56);
                if(!tile.getImageData(0,0,64,56).data.some((v,j)=>j%4===3 && v))
                  throw Error(id+' empty sleep frame '+source);
                distinct.add(tiles.toDataURL());
              }
              draw(img,...args);
            };
            tank.actor(f,false);
            pen.drawImage=draw;
            if(!frames.has(source))throw Error(id+' missed sleep frame '+source);
            const pixels=pen.getImageData(f.x-20,f.y-20,40,40).data;
            if(!pixels.some((v,j)=>j%4===3 && v))throw Error(id+' invisible at hit target');
          }
          if(frames.size!==8 || distinct.size<4)throw Error(id+' incomplete sleep cycle');
          if(item.gait){
            const url=ReefAssets.naps[id];
            delete ReefAssets.naps[id];
            pen.clearRect(0,0,w,h);
            tank.actor(f,false);
            ReefAssets.naps[id]=url;
            if(!pen.getImageData(f.x-18,f.y-18,36,30).data.some((v,j)=>j%4===3 && v))
              throw Error(id+' invisible idle fallback');
          }
          tank.pointAt(f);
          tank.engine.tick(s,.04);
          if(f.nap!=null)throw Error(id+' did not wake');
          count++;
        }
      }
      return count;
    }""")
    assert results == 122, results


def check_hover(page):
    # Hover halfway through a walk, then while already standing. Repeated
    # pointer events over the same actor must not restart its animation.
    frames = page.evaluate("""async () => {
      const item=ReefHabitats.LAND.savanna.find(a=>a.id==='meerkat');
      const sheet=ReefTank.atlas(item);
      await sheet.decode();
      tank.update({theme:'savanna',people:tank.people.slice(0,1),items:[item],repo:tank.repo,seed:0,assign:{}});
      const s=tank.scene, f=s.fish[0], ctx=tank.ctx, draw=ctx.drawImage;
      const frames=[];
      ctx.drawImage=(img,x,y)=>{if(img===sheet && y===56)frames.push(x/64)};
      s.time=9;
      f.frame=8;
      f.idle=false;
      const hover=()=>{tank.pointAt(f);tank.wildActor(f,true)};
      hover();
      s.time+=.5;
      hover();
      tank.release();
      f.idle=true;
      hover();
      ctx.drawImage=draw;
      tank.release();
      return frames;
    }""")
    assert frames == [0,4,8], frames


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
    check_joints(page)
    check_sleep(page)
    check_hover(page)
    assert not errors,errors
    print(width,'static records, encounters, PR stacking, sleep preview and 122 sleeping poses OK')
    page.close()


if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for width in (1366,320):
            check(browser,width)
        browser.close()
