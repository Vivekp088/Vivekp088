// Offline approximation of the profile README. Node 22.13+.
// npm install --prefix quality --no-save --ignore-scripts marked@17.0.5 mermaid@11.12.3 playwright@1.56.1
// quality/node_modules/.bin/playwright install chromium
// node quality/profile-preview.cjs [--browser PATH] [--out DIR] [--baseline EXTRACTED_PROFILE_DIR]
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
const assert = require('node:assert/strict');
const {parseArgs} = require('node:util');
const {marked} = require('marked');
const {chromium} = require('playwright');
const {values} = parseArgs({options: {
  browser: {type:'string'}, out: {type:'string'}, baseline: {type:'string'}
}});
const root = path.resolve(__dirname, '..');
const out = values.out ? path.resolve(values.out) : fs.mkdtempSync(path.join(os.tmpdir(),'profile-preview-'));
const stages = values.baseline ? [['before',path.resolve(values.baseline)],['after',root]] : [['after',root]];
const style = `
*{box-sizing:border-box}
body{background:#fff;color:#1f2328;--line:#d1d9e0;--link:#0969da;--muted:#59636e;margin:0;font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}
@media(prefers-color-scheme:dark){body{background:#0d1117;color:#f0f6fc;--line:#3d444d;--link:#4493f8;--muted:#9198a1}}
main{max-width:896px;margin:32px auto;padding:24px;border:1px solid var(--line);border-radius:8px;overflow-wrap:anywhere}
header{display:flex;justify-content:space-between;gap:8px;font:12px/20px monospace;margin-bottom:20px;color:var(--muted)}
a{color:var(--link);text-decoration:underline;text-underline-offset:3px}
p,ul{margin:0 0 16px}li+li{margin-top:6px}ul{padding-left:1.6em}
h2,h3{line-height:1.25;margin:24px 0 16px}h2{font-size:24px;border-bottom:1px solid var(--line);padding-bottom:7px}h3{font-size:20px}
strong,h2,h3{font-weight:600}img,svg{max-width:100%;height:auto}img{display:block}summary{cursor:pointer;padding:10px 0}details{margin:12px 0}
figure{margin:16px 0;text-align:center;background:#fff;border-radius:8px;padding:8px}
@media(max-width:940px){main{margin:12px;padding:16px}}@media(max-width:480px){main{margin:0;border:0}header{font-size:11px}}
`;
async function build() {
  fs.mkdirSync(out,{recursive:true});
  console.log('Preview directory',out);
  const browser = await chromium.launch({executablePath:values.browser});
  try {
    const context = await browser.newContext({offline:true,serviceWorkers:'block'});
    const requests = [];
    await context.route('**/*',route=>{
      requests.push(route.request().resourceType());
      return route.abort();
    });
    // Keep the renderer isolated from README HTML. Neither page loads a remote URL.
    const renderer = await context.newPage();
    await renderer.addScriptTag({path:require.resolve('mermaid/dist/mermaid.min.js')});
    await renderer.evaluate(()=>mermaid.initialize({startOnLoad:false,securityLevel:'strict',htmlLabels:false}));
    const page = await context.newPage();
    for(const [stage,dir] of stages){
      const read = file => fs.readFileSync(path.join(dir,file));
      const localHref = (_,file)=>{
        const target = path.join(dir,file);
        assert(fs.statSync(target).isFile(),file);
        return 'href="'+path.relative(out,target).split(path.sep).map(encodeURIComponent).join('/')+'"';
      };
      const md = read('README.md').toString();
      const diagrams = [...md.matchAll(/^```mermaid\r?\n([\s\S]*?)^```\s*$/gm)];
      assert.equal(diagrams.length,1,'Expected one DNS diagram');
      const svg = await renderer.evaluate(async source=>{
        await mermaid.parse(source);
        return (await mermaid.render('dns',source)).svg;
      },diagrams[0][1].trim());
      const body = marked.parse(md).replace(/<pre><code class="language-mermaid">[\s\S]*?<\/code><\/pre>/,()=>'<figure>'+svg+'</figure>')
        .replace(/(srcset|src)="(assets\/[\w./-]+\.svg)"/g,(_,attr,file)=>attr+'="data:image/svg+xml;base64,'+read(file).toString('base64')+'"')
        .replace('src="assets/studio/restore.gif"',()=> 'src="data:image/gif;base64,'+read('assets/studio/restore.gif').toString('base64')+'"')
        .replace(/href="((?:docs|work)\/[\w./-]+\.md)"/g,localHref);
      const html = `<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><title>Vivek Patel · Private profile preview · ${stage}</title><style>${style}</style><main><header><span>Vivekp088 / README.md</span><span>Local preview</span></header>${body}</main></html>`;
      fs.writeFileSync(path.join(out,stage+'.html'),html);
      for(const colorScheme of ['light','dark']){
        await page.emulateMedia({colorScheme,reducedMotion:'no-preference'});
        await page.setContent(html);
        assert.equal(await page.locator('figure svg').count(),1);
        assert.equal(await page.locator('main a[href]').count(),(md.match(/\]\(|<a href=/g)||[]).length);
        const banner=page.locator('img').first();
        const checkBanner = async file=>{
          await page.waitForFunction(src=>{
            const img=document.querySelector('picture img');
            return img.complete && img.naturalWidth>0 && img.currentSrc.endsWith(src);
          },read(file).toString('base64'),{timeout:5000});
          await banner.evaluate(img=>img.decode());
        };
        await checkBanner('assets/studio/console.svg');
        assert(await page.locator('img').evaluateAll(images=>images.every(i=>i.naturalWidth && i.alt)));
        for(const [width,height] of [[1366,844],[390,844],[320,844],[375,812],[430,932],[844,390],[768,1024],[1440,900],[1920,1080]]){
          await page.setViewportSize({width,height});
          assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
          if([1366,390].includes(width))await page.screenshot({path:path.join(out,`${stage}-${colorScheme}-${width}.png`),fullPage:true,animations:'disabled'});
          if(stage==='after'){
            const summary=page.locator('summary');
            assert.equal(await summary.count(),1);
            await summary.focus();
            await page.keyboard.press('Enter');
            assert(await page.locator('figure svg').isVisible());
            assert.match(await page.locator('figure svg').textContent(),/NXDOMAIN/);
            assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
            await page.keyboard.press('Enter');
            assert(!(await page.locator('figure svg').isVisible()));
            await summary.evaluate(el=>el.blur());
          }
        }
        await page.emulateMedia({reducedMotion:'reduce'});
        await checkBanner('assets/studio/console-still.svg');
        assert.deepEqual(requests,[],'Unexpected network request');
        console.log(stage,colorScheme,'passed');
      }
    }
  } finally {await browser.close()}
}
build().catch(e=>{console.error(e);process.exitCode=1});
