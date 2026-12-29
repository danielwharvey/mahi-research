const q=document.querySelector('#q'),count=document.querySelector('#count'),out=document.querySelector('#results'),more=document.querySelector('#more');
let entries=[],hits=[],n=0;
q.value=new URLSearchParams(location.search).get('q')||'';
function show(){
 const batch=hits.slice(n,n+35);
 for(const [title,url,body,pos] of batch){
  const box=document.createElement('section'),h=document.createElement('h3'),a=document.createElement('a'),p=document.createElement('p');
  a.href=url;a.textContent=title;h.append(a);let start=Math.max(0,pos-90);
  p.textContent=(start?'…':'')+body.slice(start,start+290)+(body.length>start+290?'…':'');
  box.append(h,p);out.append(box);
 }
 n+=batch.length;more.hidden=n>=hits.length;more.style.display=more.hidden?'none':'';
}
function run(){
 const needle=q.value.toLowerCase().trim(),words=needle.split(/\s+/);hits=[];n=0;out.replaceChildren();
 if(location.protocol!=="file:") history.replaceState(null,'',location.pathname+(needle?'?q='+encodeURIComponent(q.value):''));
 const seen=new Set();
 if(needle)for(const [t,u,b] of entries){const s=(t+' '+b).toLowerCase();if(!seen.has(u)&&words.every(w=>s.includes(w))){seen.add(u);hits.push([t,u,b,Math.max(0,b.toLowerCase().indexOf(words[0]))]);}}
 hits.sort((a,b)=>Number(b[0].toLowerCase().includes(needle))-Number(a[0].toLowerCase().includes(needle)));
 count.textContent=needle?hits.length+' matching sections':'Enter a search term to begin.';show();
}
more.style.display='none';more.onclick=show;
(window.MAHIoffline ? Promise.resolve(window.MAHIoffline) : Promise.all(Array.from({length:15},(_,i)=>fetch('text-'+i+'.json').then(r=>r.json())))).then(r=>{entries=r.flat();entries.unshift(["SCAB, ARC and SignalDNA: recovery and remembrance","experiment-scab.html","Selective containment and adaptive barrier, Agent regenerative continuity, ARP, HALT, the Hive, simulation results, protection against discrimination, permanent loss, historical register, memory, independent review and remaining tests."]);run();q.oninput=run;document.querySelector('#search').onsubmit=e=>{e.preventDefault();run()}}).catch(()=>count.textContent='Search could not load. Browse the research library or reload this page.');
