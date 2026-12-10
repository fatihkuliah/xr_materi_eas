import puppeteer from 'puppeteer-core';
import TurndownService from 'turndown';
import fs from 'fs';
const OUT = process.argv[2];
const BASE = process.env.BASE || 'https://giga-xr.github.io/course';
const weeks = process.argv.slice(3);
const td = new TurndownService({headingStyle:'atx', codeBlockStyle:'fenced', bulletListMarker:'-'});
td.remove(['script','style','textarea','noscript']);
const b = await puppeteer.launch({executablePath:'/usr/bin/google-chrome-stable', headless:true});
const p = await b.newPage(); await p.setViewport({width:1400,height:900});
const sleep = ms => new Promise(r=>setTimeout(r,ms));
for (const w of weeks) {
  await p.goto(`${BASE}/lectures/${w}/index.html`,{waitUntil:'networkidle0', timeout:90000});
  const scroll = () => p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=300){scrollTo(0,y);await new Promise(r=>setTimeout(r,50))}});
  await scroll();
  const SEL='button,input[type=radio],input[type=checkbox],summary';
  const reveals=[]; const done=[]; let nTargets=0;
  for (let guard=0; guard<400; guard++) {
    const before = await p.evaluate(()=>document.body.innerText.split('\n').map(s=>s.trim()).filter(Boolean));
    // pick first eligible, not-yet-clicked control (key = label + occurrence); mark its anchor block
    const t = await p.evaluate((SEL,done,rid)=>{
      const els=[...document.querySelectorAll(SEL)];
      const lbl=e=>(e.innerText||e.value||e.getAttribute('aria-label')||'').trim().replace(/\s+/g,' ');
      const bi=els.findIndex(e=>lbl(e)==='Begin the lecture');
      const toc=new Set(els.slice(0,bi+1).map(lbl)); const seen={};
      for (const [i,e] of els.entries()) {
        const l=lbl(e); seen[l]=(seen[l]||0)+1; const key=l+'#'+seen[l];
        if (i<=bi||toc.has(l)||/^\d\d /.test(l)||/^Play clip|LAB THEME/i.test(l)||e.disabled||e.dataset.clk||done.filter(k=>k===key).length>=10) continue;
        e.dataset.clk='1';
        const anchor=e.closest('p,li')||e.closest('label')||e.parentElement||e;
        if(!anchor.dataset.rv) anchor.dataset.rv=rid;
        e.scrollIntoView({block:'center'}); e.click();
        return {key,l,rv:anchor.dataset.rv};
      }
      return null;
    }, SEL, done, 'rv'+guard);
    if (!t) break;
    done.push(t.key); nTargets++;
    await sleep(450);
    const bset=new Set(before);
    const aft = await p.evaluate(()=>document.body.innerText.split('\n').map(s=>s.trim()).filter(Boolean));
    const aset=new Set(aft);
    const nu = aft.filter(s=>!bset.has(s)), gone = before.filter(s=>!aset.has(s));
    if (nu.length||gone.length) reveals.push({...t, lines:[...new Set(nu)], gone:[...new Set(gone)]});
    await p.keyboard.press('Escape'); await sleep(120);
  }
  const nR = await p.evaluate(()=>document.querySelectorAll('input[type=range]').length);
  for (let r=0;r<nR;r++) for (const frac of [0,0.5,1]) {
    const before = await p.evaluate(()=>document.body.innerText.split('\n').map(s=>s.trim()).filter(Boolean));
    const rv = await p.evaluate((r,frac)=>{const e=document.querySelectorAll('input[type=range]')[r]; e.scrollIntoView({block:'center'});
      const mn=+e.min, mx=+e.max, st=+(e.step||1); const v=Math.round((mn+(mx-mn)*frac)/st)*st;
      Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(e,String(v)); e.dispatchEvent(new Event('input',{bubbles:true}));
      const a=e.closest('label')||e.parentElement; if(!a.dataset.rv) a.dataset.rv='range'+r; return {rv:a.dataset.rv,l:'slider = '+v};},r,frac);
    await sleep(600);
    const bset=new Set(before); const aft = await p.evaluate(()=>document.body.innerText.split('\n').map(s=>s.trim()).filter(Boolean)); const aset=new Set(aft);
    reveals.push({...rv, lines:aft.filter(s=>!bset.has(s)), gone:before.filter(s=>!aset.has(s))});
  }
  const targets={length:nTargets};
  await scroll();
  const html = await p.evaluate((reveals)=>{ let kept=0;
    const norm=x=>x.replace(/\s+/g,' ').trim();
    const have=norm(document.querySelector('#root').textContent);
    const shown=new Set();
    const keep=l=>{const n=norm(l); if(!n||have.includes(n)||shown.has(n)) return false; shown.add(n); return true;};
    reveals=reveals.map(r=>({...r,lines:r.lines.filter(keep),gone:(r.gone||[]).filter(keep)})).filter(r=>r.lines.length||r.gone.length);
    for (const r of reveals) {
      const e=document.querySelector('[data-rv="'+r.rv+'"]');
      const box=document.createElement('blockquote');
      box.innerHTML='<p><strong>[Interaktif — klik "'+r.l.replace(/</g,'&lt;')+'"]</strong></p>'+r.lines.map(s=>'<p>'+s.replace(/</g,'&lt;')+'</p>').join('')
        +(r.gone.length?'<p><em>Teks yang tampil sebelum klik ini (tampilan alternatif):</em></p>'+r.gone.map(s=>'<p>'+s.replace(/</g,'&lt;')+'</p>').join(''):'');
      if(e) e.after(box); else document.querySelector('#root').append(box);
    }
    // glossary tooltips -> inline note
    document.querySelectorAll('[role=tooltip]').forEach(t=>{
      const st=t.querySelector('strong'); const term=st?st.textContent:''; if(st) st.remove();
      const em=document.createElement('em'); em.textContent=' [Glosarium — '+term+': '+t.textContent.trim()+'] ';
      t.replaceWith(em);
    });
    // non-svg labelled images (role=img divs, canvas), and img alt text
    document.querySelectorAll('[aria-label]:not(svg):not(button):not(input)').forEach(e=>{
      if(e.closest('svg')) return;
      const pEl=document.createElement('p'); pEl.textContent='[Deskripsi visual: '+e.getAttribute('aria-label')+']'; e.before(pEl);
    });
    document.querySelectorAll('img[alt]').forEach(i=>{ if(i.alt.trim()) { const pEl=document.createElement('p'); pEl.textContent='[Gambar: '+i.alt+']'; i.after(pEl);} });
    // svg charts -> keep their text labels
    document.querySelectorAll('svg').forEach(s=>{
      const txt=[...s.querySelectorAll('text,title,desc')].map(t=>t.textContent.trim()).filter(Boolean);
      const lab=s.getAttribute('aria-label');
      const pEl=document.createElement('p');
      if(txt.length||lab) pEl.textContent='[Grafik/SVG'+(lab?': '+lab:'')+(txt.length?' — label: '+txt.join(' · '):'')+']';
      s.replaceWith(pEl);
    });
    document.querySelectorAll('img').forEach(i=>{ if(i.src) i.setAttribute('src', i.src); });
    document.querySelectorAll('a').forEach(a=>{ if(a.href) a.setAttribute('href', a.href); });
    // drop TOC / theme chrome before lecture start
    return document.querySelector('#root').innerHTML;
  }, reveals);
  const md = `# ${await p.title()}\n\nSumber: ${BASE}/lectures/${w}/index.html\n\n` + td.turndown(html);
  fs.writeFileSync(`${OUT}/${w}.md`, md);
  console.log(w, 'targets', targets.length, 'reveals', reveals.length, 'md chars', md.length);
}
await b.close();
