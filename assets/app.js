const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const savedTheme=localStorage.getItem('auto-theme');if(savedTheme)document.documentElement.dataset.theme=savedTheme;
$('#themeBtn')?.addEventListener('click',()=>{const n=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=n;localStorage.setItem('auto-theme',n)});
$('#burger')?.addEventListener('click',()=>$('.menu')?.classList.toggle('open'));
const overlay=$('#searchOverlay');$('#searchBtn')?.addEventListener('click',()=>{overlay.classList.add('open');$('#globalSearch').focus();renderRecent()});
$('#closeSearch')?.addEventListener('click',()=>overlay.classList.remove('open'));
document.addEventListener('keydown',e=>{if(e.key==='Escape')overlay?.classList.remove('open')});
let INDEX=[];fetch('/assets/search-index.json').then(r=>r.json()).then(d=>INDEX=d).catch(()=>{});
function searchHTML(q,type='all'){q=q.trim().toLowerCase();if(!q)return '<p>Try EV charging, brake maintenance, Toyota, horsepower or car loan.</p>';
 const hits=INDEX.filter(x=>(type==='all'||x.type===type)&&(x.title+' '+x.desc+' '+x.type).toLowerCase().includes(q)).slice(0,30);
 if(!hits.length)return '<p>No results found. Try a broader term, a brand, or browse the category hubs.</p>';
 return hits.map(x=>`<p><span class="mono">${x.type}</span><br><a href="${x.url}"><strong>${x.title}</strong></a><br>${x.desc}</p>`).join('')}
function bindSearch(input,out,filter){if(!input)return;input.addEventListener('input',()=>{out.innerHTML=searchHTML(input.value,filter?filter.value:'all')});
 input.addEventListener('change',()=>{let r=JSON.parse(localStorage.getItem('auto-recent')||'[]');r=[input.value,...r.filter(x=>x!==input.value)].slice(0,6);localStorage.setItem('auto-recent',JSON.stringify(r))});
 filter?.addEventListener('change',()=>out.innerHTML=searchHTML(input.value,filter.value))}
bindSearch($('#globalSearch'),$('#searchResults'),$('#searchType'));bindSearch($('#pageSearch'),$('#pageResults'),$('#pageType'));
function renderRecent(){const el=$('#recentSearches');if(!el)return;const r=JSON.parse(localStorage.getItem('auto-recent')||'[]');
 el.innerHTML='<strong>Recent:</strong> '+(r.length?r.map(x=>`<button class="chip" onclick="document.querySelector('#globalSearch').value='${x.replace(/'/g,'')}';document.querySelector('#globalSearch').dispatchEvent(new Event('input'))">${x}</button>`).join(' '):'none yet')+'<br><strong>Popular:</strong> EV charging, used car inspection, warning lights, Toyota, horsepower';}
$$('.filter-row button').forEach(b=>b.addEventListener('click',()=>{$$('.filter-row button').forEach(x=>x.classList.remove('active'));b.classList.add('active');
 $$('[data-filter-item]').forEach(c=>c.style.display=(b.dataset.f==='all'||c.dataset.filterItem===b.dataset.f)?'':'none')}));
$$('.newsletter-form').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const em=f.querySelector('input').value;
 f.querySelector('.form-msg').textContent=/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)?'Saved locally on this device. Email delivery is not connected yet, so no subscription has been sent.':'Please enter a valid email address.';
 if(/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em))localStorage.setItem('auto-newsletter',em)}));
window.addEventListener('scroll',()=>{const h=document.documentElement;const p=h.scrollTop/(h.scrollHeight-h.clientHeight)*100;const bar=$('#progress');if(bar)bar.style.width=p+'%'});
const num=id=>parseFloat(document.getElementById(id)?.value||0);const money=v=>v.toLocaleString(undefined,{maximumFractionDigits:2});
function out(html){const el=$('#toolResult');if(el)el.innerHTML=html}
window.calcLoan=()=>{const p=num('price')-num('down')+num('fees'),r=num('rate')/100/12,n=num('term');if(p<=0||n<=0)return out('Enter a positive amount and term.');
 const m=r? p*r/(1-Math.pow(1+r,-n)):p/n;out(`<p>Estimated monthly payment</p><strong>${money(m)}</strong><p>Principal ${money(p)}<br>Total interest ${money(m*n-p)}<br>Total repayment ${money(m*n)}</p><p>Estimate only. Taxes, insurance and lender fees may differ.</p>`)};
window.calcDep=()=>{const p=num('price'),age=num('age'),rate=num('rate')/100,years=num('years');if(p<=0||rate<0||rate>=1)return out('Enter valid price and depreciation rate below 100 percent.');
 const now=p*Math.pow(1-rate,age),future=now*Math.pow(1-rate,years);out(`<p>Estimated current value</p><strong>${money(now)}</strong><p>Estimated future value ${money(future)}<br>Estimated depreciation from purchase ${money(p-future)}</p><p>Generic estimate, not a market valuation.</p>`)};
window.calcFuel=()=>{const d=num('distance'),eff=num('efficiency'),price=num('price'),freq=num('frequency'),unit=$('#unit').value;if(d<=0||eff<=0)return out('Enter positive distance and efficiency.');
 let fuel;if(unit==='metric')fuel=d/eff*100;else fuel=d/eff;const cost=fuel*price;out(`<p>Estimated trip cost</p><strong>${money(cost)}</strong><p>Fuel required ${money(fuel)} ${unit==='metric'?'litres':'gallons'}<br>Period cost at selected frequency ${money(cost*freq)}</p>`)};
window.calcEV=()=>{const cap=num('capacity'),from=num('from'),to=num('to'),kw=num('power'),eff=num('efficiency')/100,price=num('price');
 if(cap<=0||kw<=0||to<=from||eff<=0||eff>1)return out('Enter valid capacity, charger power, efficiency and a target above current charge.');
 const energy=cap*(to-from)/100/eff,hours=energy/kw;out(`<p>Estimated charging time</p><strong>${money(hours)} hours</strong><p>Energy from charger ${money(energy)} kWh<br>Estimated cost ${money(energy*price)}</p><p>Actual time varies with vehicle, temperature and charging curve.</p>`)};
window.calcRunning=()=>{const total=num('energy')+num('maintenance')+num('insurance')+num('tax')+num('finance')+num('depreciation');
 out(`<p>Estimated annual running cost</p><strong>${money(total)}</strong><p>Estimated monthly equivalent ${money(total/12)}</p><p>Based only on your inputs. Country taxes and insurance vary.</p>`)};
window.explainTire=()=>{const v=$('#tireCode').value.trim().toUpperCase();const m=v.match(/^(\d{3})\/(\d{2})R(\d{2})/);
 if(!m)return out('Enter a code like 205/55R16.');const width=+m[1],ratio=+m[2],rim=+m[3],side=width*ratio/100,diam=rim*25.4+2*side;
 out(`<p>Tire code decoded</p><strong>${width} / ${ratio} R${rim}</strong><p>Width ${width} mm<br>Sidewall height about ${money(side)} mm<br>Rim diameter ${rim} inches<br>Overall diameter about ${money(diam)} mm</p><p>Always follow the vehicle placard and manufacturer approved sizes. This tool does not recommend substitutes.</p>`)};
window.compareCars=()=>{const a=$('#carA').value||'Car A',b=$('#carB').value||'Car B';const rows=[['Price',num('priceA'),num('priceB')],['Power',num('powerA'),num('powerB')],['Economy or range',num('ecoA'),num('ecoB')],['Cargo',num('cargoA'),num('cargoB')]];
 out(`<p>Your entered comparison</p><strong>${a} vs ${b}</strong>`+rows.map(r=>`<p>${r[0]}: ${money(r[1])} vs ${money(r[2])} (difference ${money(Math.abs(r[1]-r[2]))})</p>`).join('')+'<p>Verify every value for exact model year, trim and market before deciding.</p>')};
window.addMaintenance=()=>{const rec={vehicle:$('#vehicle').value,service:$('#service').value,date:$('#date').value,mileage:$('#mileage').value,next:$('#next').value};
 if(!rec.vehicle||!rec.service||!rec.date)return out('Add vehicle, service and date.');
 const all=JSON.parse(localStorage.getItem('auto-maintenance')||'[]');all.push(rec);localStorage.setItem('auto-maintenance',JSON.stringify(all));renderMaintenance()};
function renderMaintenance(){const el=$('#toolResult');if(!el||!$('#vehicle'))return;const all=JSON.parse(localStorage.getItem('auto-maintenance')||'[]');
 el.innerHTML='<p>Local maintenance history</p><strong>'+all.length+' records</strong>'+(all.length?all.map(r=>`<p>${r.vehicle}: ${r.service} on ${r.date} at ${r.mileage||'mileage not set'}. Next due ${r.next||'not set'}.</p>`).join(''):'<p>No records yet. Data stays in this browser.</p>')}
renderMaintenance();
$$('[data-save]').forEach(b=>b.addEventListener('click',()=>{let s=JSON.parse(localStorage.getItem('auto-saved')||'[]');const item=b.dataset.save;
 s=s.includes(item)?s.filter(x=>x!==item):[...s,item];localStorage.setItem('auto-saved',JSON.stringify(s));b.textContent=s.includes(item)?'Saved':'Save guide'}));
