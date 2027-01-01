const {chromium} = require('playwright-core');
const axe = require('axe-core');
const origin = 'https://vivekp088.github.io';
const pages = [
  ['/?view=site', 'Vivek Patel'],
  ['/apps/', 'Projects'],
  ['/work/tools/queue.html', 'Service desk queue'],
  ['/work/soc/shift.html', 'Work the incident']
];
(async () => {
  const browser = await chromium.launch({channel:'chrome', chromiumSandbox:true});
  let failures = 0;
  try {
    console.log('\n## Public browser checks\n\n| Page | Width | Issues | Axe serious/critical rules |\n|---|---|---|---|');
    for (const width of [390, 1440]) {
      const mobile = width === 390;
      const context = await browser.newContext({viewport:{width,height:900},isMobile:mobile,hasTouch:mobile,serviceWorkers:'block',acceptDownloads:false});
      // Load the test harness before navigation. Keep production CSP intact.
      await context.addInitScript({content:axe.source});
      await context.route('**/*', r => new URL(r.request().url()).origin===origin && r.request().method()==='GET' ? r.continue() : r.abort());
      for (const [path, title] of pages) {
        const page = await context.newPage();
        const issues = new Set();
        let rules = 'unavailable', phase = 'navigation';
        page.on('pageerror',()=>issues.add('script error'));
        page.on('response', r=>{if(r.status()>=400 && new URL(r.url()).origin===origin) issues.add('HTTP '+r.status())});
        try {
          const res = await page.goto(origin+path,{timeout:20000});
          if (!res.ok() || new URL(page.url()).origin!==origin) throw Error();
          phase = 'document readiness';
          await page.evaluate(()=>document.fonts.ready);
          if (!(await page.locator('h1').first().innerText({timeout:4000})).includes(title)) issues.add('heading');
          if (await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2)) issues.add('overflow');
          if (path.startsWith('/?')) {
            phase = 'keyboard skip link';
            const link = page.locator('a.skip[href="#selected"]').first();
            await link.focus({timeout:3000});
            await page.keyboard.press('Enter');
            await page.waitForURL(url=>url.hash==='#selected',{timeout:2000}).catch(()=>{if(new URL(page.url()).hash!=='#selected') issues.add('skip link')});
          }
          phase = 'axe audit';
          const ids = await page.evaluate(async()=> (await window.axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa']}})).violations.filter(v=>['serious','critical'].includes(v.impact)).map(v=>v.id));
          rules = ids.filter(id=>/^[a-z0-9-]+$/.test(id)).join(', ') || 'none';
          if(ids.length)issues.add('accessibility');
        } catch {issues.add(phase+' incomplete')}
        finally {await page.close()}
        if (issues.size) failures++;
        console.log('| '+title+' | '+width+' | '+([...issues].join(', ')||'pass')+' | '+rules+' |');
      }
      await context.close();
    }
  } finally {await browser.close()}
  if (failures) process.exitCode=1;
})().catch(()=>{console.error('Browser setup failed');process.exitCode=1});
