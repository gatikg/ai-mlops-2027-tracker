"""Browser test. Needs: pip install playwright, and Chrome."""
import json,os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright as P
U='file://'+str(Path(__file__).resolve().parents[1]/'quest/index.html');S=os.environ.get('SHOTS');bad=[]
def ok(c,m):
    if not c: bad.append(m)
with P() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for w,h in((1280,860),(820,1100),(390,800)):
      for scheme in('light','dark'):
        c=b.new_context(viewport={'width':w,'height':h},color_scheme=scheme,accept_downloads=True);g=c.new_page();g.on('pageerror',lambda e:bad.append(f'{w} js: {e}'))
        g.clock.install(time='2027-02-03T10:00:00');g.goto(U);g.clock.run_for(1500)
        shot=lambda n:S and g.screenshot(path=f'{S}/{w}-{scheme}-{n}.png',full_page=n[0]=='F')
        go=lambda r:(g.evaluate(f"location.hash='{r}'"),g.wait_for_timeout(50))
        ok('behind' in g.inner_text('#pace'),'pace');shot('home')
        views=['climb']+[f'level-{i}' for i in range(1,13)]+['cards','bosses','ready','slots','applications','hackathons','backup','library']+g.eval_on_selector_all('[data-p]','e=>e.map(x=>x.dataset.p)')
        for v in views:
            go(v);ok(not g.evaluate('document.documentElement.scrollWidth>innerWidth'),f'{w} wide {v}')
            ok(g.evaluate("[...document.querySelectorAll('main>*')].filter(x=>!x.hidden).length")==1,f'view {v}')
        go('climb');g.clock.run_for(4000);shot('map');go('level-5');shot('Flevel5')
        go('level-1');g.locator('[data-v=level] input[type=checkbox]').first.check();ok(g.evaluate('document.activeElement.type')=='checkbox','focus')
        for e in g.locator('[data-v=level] input[type=checkbox]').all():
            e.check()
        ok('Cleared' not in '' and g.locator('.row.on').count()>5,'ticks');go('climb');g.clock.run_for(1500);a=g.inner_text('#alt');ok(int(a.replace(',',''))>300,'altitude '+a);shot('home2');shot('Fhome')
        ok(g.locator('.camp.clear').count()==1 and g.locator('.badges .got').count()==1,'badge')
        g.reload();g.clock.run_for(500);ok(g.inner_text('#alt')==a,'persist')
        g.click('#log');ok(g.inner_text('#weekt').startswith('0.5'),'log');g.click('[data-t="25"]');g.click('#go');g.clock.run_for(26*60*1000);ok(g.inner_text('#weekt').startswith('0.9'),'timer '+g.inner_text('#weekt'))
        go('cards');shot('cards')
        for i in range(10): g.click('[data-g=show]');i==0 and shot('answer');g.click(f'[data-g="{i%3}"]')
        ok('10 answered' in g.inner_text('#cardn'),'cards')
        go('bosses');shot('bosses');go('ready');shot('Fready');go('library');shot('library');go('rag');shot('rag')
        go('applications');g.fill('[name=c]','<img src=x onerror=boom()>');g.fill('[name=r]','ML engineer');g.click('#addapp button');ok(g.locator('#apps img').count()==0 and g.locator('#apps .row').count()==1,'app row')
        go('hackathons');ok(g.locator('#events .row').count()>=3 and 'IST' in g.inner_text('#events'),'events');shot('Fevents');g.fill('#addev [name=n]','<b>Cup');g.click('#addev button');g.select_option('#myev select','Submitted');shot('hack');go('climb');ok('160 m' in g.inner_text('#rank'),'event metres '+g.inner_text('#rank'))
        go('backup');shot('backup')
        with g.expect_download() as d: g.click('#save')
        f='/tmp/b.json';d.value.save_as(f);g.click('#wipe');g.click('#wipe');go('climb');ok(g.inner_text('#alt')=='0','wipe')
        go('backup');g.set_input_files('#load',f);g.wait_for_timeout(200);go('climb');ok(g.inner_text('#alt')==a,'restore')
        go('backup');Path('/tmp/x.json').write_text('{"a":1}');g.set_input_files('#load','/tmp/x.json');g.wait_for_timeout(100);go('climb');ok(g.inner_text('#alt')==a,'bad file kept')
        g.fill('#q','drift');g.clock.run_for(300);ok('result' in g.inner_text('#results h1'),'search');shot('search');g.locator('.hit').first.click();g.wait_for_timeout(100);ok(not g.is_visible('#results'),'hit')
        g.evaluate("""localStorage.setItem('ai_mlops_2027_3yoe_v2',JSON.stringify({certs:{c2:{status:'Passed',date:'2027-04-01'}},jobs:[{company:'Acme',role:'MLOps',status:'Referral Sent'}]}))""");g.goto(U+'#backup');g.reload();g.click('#old');s=json.loads(g.evaluate("localStorage.getItem('climb2027_v1')"));ok('c1' in s['done'] and any(a['s']=='Referral asked' for a in s['apps']),'import')
        c.close()
print('\n'.join(sorted(set(bad))) or 'All checks passed');sys.exit(bool(bad))
