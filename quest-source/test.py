"""Browser test. Needs: pip install playwright, and Chrome."""
import json,os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright as P
LES=[l.split()[1] for f in sorted((Path(__file__).parent/'lessons').glob('*.md')) for l in f.read_text().splitlines() if __import__('re').match(r'## [tnx]\d+(-\d+)?$',l)]
U='file://'+str(Path(__file__).resolve().parents[1]/'quest/index.html');S=os.environ.get('SHOTS');bad=[]
def ok(c,m):
    if not c: bad.append(m)
with P() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for w,h in[x for x in((1280,860),(820,1100),(390,800)) if os.environ.get('W',str(x[0]))==str(x[0])]:
      for scheme in('dark',):
        c=b.new_context(viewport={'width':w,'height':h},color_scheme=scheme,accept_downloads=True);g=c.new_page();g.on('pageerror',lambda e:bad.append(f'{w} js: {e}'))
        g.clock.install(time='2027-02-03T10:00:00');g.goto(U);g.clock.run_for(1500)
        shot=lambda n:S and g.screenshot(path=f'{S}/{w}-{scheme}-{n}.png',full_page=n[0]=='F')
        go=lambda r:(g.evaluate(f"location.hash='{r}'"),g.wait_for_timeout(50))
        ok('behind' in g.inner_text('#pace'),'pace');shot('home')
        views=['climb']+[f'level-{i}' for i in range(1,13)]+['quests','radar','cards','bosses','certs','ready','slots','applications','hackathons','backup','library','more']+LES+g.eval_on_selector_all('[data-p]','e=>e.map(x=>x.dataset.p)')
        for v in views:
            go(v);ok(not g.evaluate('document.documentElement.scrollWidth>innerWidth'),f'{w} wide {v}')
            ok(g.evaluate("[...document.querySelectorAll('main>*')].filter(x=>!x.hidden).length")==1,f'view {v}')
        ok(g.locator('nav a:visible').count()==(9 if w>900 else 6) and all(g.locator(f'nav a[href="#{x}"]').is_visible() for x in('radar','hackathons')),'main tabs')
        go('climb');g.clock.run_for(4000);shot('Fclimb');go('level-5');shot('Flevel5');go('quests');shot('Fquests');go('radar');ok(g.locator('#rad a').count()==12 and g.locator('#radl a').count()==12,'radar');shot('Fradar')
        # play a lesson from first step to last, with the keyboard focus kept
        go('t5-1');ok(g.locator('.steps button').count()==5,'steps');shot('Flesson')
        for i in range(4): g.click('.lesb .hot');i==0 and shot('Flesson-do');i==2 and (g.locator('.les summary').first.click(),shot('Flesson-prove'))
        ok('Go deeper' in g.inner_text('.les') and g.locator('.src a').count()==2,'last step');shot('Flesson-end');g.click('[data-fin]');ok('Next lesson' in g.inner_text('.lesb'),'finish');ok(g.inner_text('#hx')!='0 XP','xp')
        g.click('[data-one]');ok(g.locator('.les section').count()==5,'one page');g.click('[data-one]');g.click('[data-undo]');ok(g.inner_text('#hx')=='0 XP','undo')
        go('n1');g.click('.steps button >> nth=4');g.click('[data-fin]');go('radar');ok(g.locator('#rad a.ok').count()==1,'radar done');go('n1');g.click('[data-undo]')
        go('level-1');g.locator('[data-v=level] input[type=checkbox]').first.check();ok(g.evaluate('document.activeElement.type')=='checkbox','focus')
        for e in g.locator('[data-v=level] input[type=checkbox]:not([data-id=s1])').all():
            e.check()
        ok(g.is_visible('#win') and 'Level 1' in g.inner_text('#wt'),'level dialog');g.clock.run_for(4000);shot('win');g.click('#win .hot');ok(g.locator('.row.on').count()>5,'ticks');go('climb');g.clock.run_for(1500);a=g.inner_text('#alt');ok(int(a.replace(',',''))>300,'altitude '+a);shot('home2');shot('Fhome')
        ok(g.locator('.camp.clear').count()==1 and g.locator('.badges .got').count()==1,'badge')
        g.reload();g.clock.run_for(500);ok(g.inner_text('#alt')==a,'persist')
        g.click('#log');ok(g.inner_text('#weekt').startswith('0.5'),'log');g.click('[data-t="25"]');g.click('#go');g.clock.run_for(26*60*1000);ok(g.inner_text('#weekt').startswith('0.9'),'timer '+g.inner_text('#weekt'))
        go('cards');shot('cards')
        for i in range(10): g.click('[data-g=show]');i==0 and shot('answer');g.click(f'[data-g="{i%3}"]')
        ok('10 answered' in g.inner_text('#cardn'),'cards');go('climb');ok(g.locator('.dq.ok').count()>=2,'daily');shot('Fclimb2');a2=g.inner_text('#alt');go('bosses');g.locator('[data-hit]').first.click();ok('59 of 60' in g.inner_text('#bossp'),'boss hit');go('certs');ok((g.locator('#cplan .row').count(),g.locator('#cskill .boss').count())==(2,7),'certs');g.locator('#cskill [data-hit]').first.click();ok('15 of 16' in g.inner_text('#cskill'),'cert hit');shot('Fcerts');go('x7');shot('Fbonus');ok(g.get_attribute('nav a[href="#quests"]','aria-current')=='page','bonus tab');g.click('.steps button >> nth=3');g.click('[data-fin]');go('quests');ok(g.locator('#bonus .row.on').count()==1,'bonus done');shot('Fquests2');go('level-8');shot('Flevel8');go('x7');g.click('[data-undo]')
        go('bosses');shot('Fbosses');go('ready');shot('Fready');go('library');shot('library');go('rag');shot('rag')
        go('applications');g.fill('[name=c]','<img src=x onerror=boom()>');g.fill('[name=r]','ML engineer');g.click('#addapp button');ok(g.locator('#apps img').count()==0 and g.locator('#apps .row').count()==1,'app row')
        go('hackathons');ok(g.locator('#events .ev').count()==4 and 'IST' in g.inner_text('#events'),'events');shot('Fevents');g.fill('#addev [name=n]','<b>Cup');g.click('#addev button');g.select_option('#myev select','Submitted');go('climb');b2=int(g.inner_text('#alt').replace(',',''))-int(a2.replace(',',''));ok(b2 in(120,140),f'event xp {b2}');a=g.inner_text('#alt')
        go('backup');shot('backup')
        with g.expect_download() as d: g.click('#save')
        f=f'/tmp/b{w}.json';d.value.save_as(f);g.click('#wipe');g.click('#wipe');go('climb');ok(g.inner_text('#alt')=='0','wipe')
        go('backup');g.set_input_files('#load',f);g.wait_for_timeout(200);go('climb');ok(g.inner_text('#alt')==a,'restore')
        go('backup');Path(f'/tmp/x{w}.json').write_text('{"a":1}');g.set_input_files('#load',f'/tmp/x{w}.json');g.wait_for_timeout(100);go('climb');ok(g.inner_text('#alt')==a,'bad file kept')
        g.fill('#q','drift');g.clock.run_for(300);ok('result' in g.inner_text('#results h1'),'search');shot('search');g.locator('.hit').first.click();g.wait_for_timeout(100);ok(not g.is_visible('#results'),'hit')
        g.evaluate("""localStorage.setItem('ai_mlops_2027_3yoe_v2',JSON.stringify({certs:{c2:{status:'Passed',date:'2027-04-01'}},jobs:[{company:'Acme',role:'MLOps',status:'Referral Sent'}]}))""");g.goto(U+'#backup');g.reload();g.click('#old');s=json.loads(g.evaluate("localStorage.getItem('climb2027_v1')"));ok('c1' in s['done'] and any(a['s']=='Referral asked' for a in s['apps']),'import')
        c.close()
print('\n'.join(sorted(set(bad))) or 'All checks passed');sys.exit(bool(bad))
