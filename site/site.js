{
const FLEUR=["M 172.33 243.39 C 174.5 236.78 181.3 232.53 187.44 233.95 C 184 238.52 177.95 242.3 172.33 243.39 Z M 172.33 243.39 ", "M 173.78 198.07 C 169.42 190.8 170.88 180.63 178.14 178.21 C 184.45 176.75 195.11 187.41 193.65 193.71 C 191.23 200.98 181.05 202.44 173.78 198.07 Z M 173.78 198.07 ", "M 170.88 200.98 C 175.24 208.25 173.78 218.43 166.52 220.85 C 160.21 222.3 149.55 211.64 151.01 205.34 C 153.43 198.07 163.61 196.62 170.88 200.98 Z M 170.88 200.98 ", "M 173.78 200.98 C 181.05 196.62 191.23 198.07 193.65 205.34 C 195.11 211.64 184.45 222.3 178.14 220.85 C 170.88 218.43 169.42 208.25 173.78 200.98 Z M 173.78 200.98 ", "M 170.88 198.07 C 163.61 202.44 153.43 200.98 151.01 193.71 C 149.55 187.41 160.21 176.75 166.52 178.21 C 173.78 180.63 175.24 190.8 170.88 198.07 Z M 170.88 198.07 ", "M 178.5 199.53 C 178.5 199.93 178.46 200.34 178.38 200.73 C 178.3 201.13 178.18 201.52 178.03 201.89 C 177.87 202.26 177.68 202.62 177.46 202.96 C 177.23 203.29 176.98 203.61 176.69 203.89 C 176.41 204.18 176.09 204.43 175.76 204.66 C 175.42 204.88 175.06 205.07 174.69 205.23 C 174.32 205.38 173.93 205.5 173.53 205.58 C 173.14 205.66 172.73 205.7 172.33 205.7 C 171.93 205.7 171.52 205.66 171.12 205.58 C 170.73 205.5 170.34 205.38 169.97 205.23 C 169.59 205.07 169.24 204.88 168.9 204.66 C 168.57 204.43 168.25 204.18 167.97 203.89 C 167.68 203.61 167.43 203.29 167.2 202.96 C 166.98 202.62 166.79 202.26 166.63 201.89 C 166.48 201.52 166.36 201.13 166.28 200.73 C 166.2 200.34 166.16 199.93 166.16 199.53 C 166.16 199.12 166.2 198.72 166.28 198.32 C 166.36 197.93 166.48 197.54 166.63 197.17 C 166.79 196.79 166.98 196.44 167.2 196.1 C 167.43 195.77 167.68 195.45 167.97 195.17 C 168.25 194.88 168.57 194.62 168.9 194.4 C 169.24 194.18 169.59 193.98 169.97 193.83 C 170.34 193.68 170.73 193.56 171.12 193.48 C 171.52 193.4 171.93 193.36 172.33 193.36 C 172.73 193.36 173.14 193.4 173.53 193.48 C 173.93 193.56 174.32 193.68 174.69 193.83 C 175.06 193.98 175.42 194.18 175.76 194.4 C 176.09 194.62 176.41 194.88 176.69 195.17 C 176.98 195.45 177.23 195.77 177.46 196.1 C 177.68 196.44 177.87 196.79 178.03 197.17 C 178.18 197.54 178.3 197.93 178.38 198.32 C 178.46 198.72 178.5 199.12 178.5 199.53 Z M 178.5 199.53 "];
const doux=!matchMedia('(prefers-reduced-motion:reduce)').matches;

// Tout démarre ici. Les textes existent en français et en anglais, selon la langue de la page.
function demarrer(){
const en=document.documentElement.lang==='en', fr=n=>en?n.toLocaleString('en-US'):n.toLocaleString('fr-FR').replace(/\s/g,'\u00a0');


// Frise : l'année suit la lecture
document.querySelectorAll('.frise').forEach(f=>{
  const chap=[...f.querySelectorAll('.frise-chap li')], axe=f.querySelector('.frise-axe'), pts=[...axe.querySelectorAll('li')], an=f.querySelector('.frise-annee');
  let cur=-1;
  const activer=i=>{if(i===cur)return;const bas=i>cur;cur=i;
    pts.forEach((p,k)=>{p.classList.toggle('actif',k===i);p.classList.toggle('passe',k<i)});
    axe.style.setProperty('--remplir',(pts.length>1?i/(pts.length-1)*100:0)+'%');
    const b=pts[i].querySelector('button');if(getComputedStyle(axe).display==='flex')axe.scrollTo({left:b.parentNode.offsetLeft-20,behavior:doux?'smooth':'auto'});
    if(an){const v=an.querySelector('span:not(.sort)'),n=document.createElement('span');n.textContent=b.textContent;
      if(!doux){an.textContent='';an.appendChild(n);return}
      n.className='entre';if(!bas)n.style.transform='translateY(-105%)';an.appendChild(n);
      requestAnimationFrame(()=>requestAnimationFrame(()=>{n.className='';n.style.transform='';if(v){v.classList.add('sort');if(!bas)v.style.transform='translateY(105%)';setTimeout(()=>v.remove(),650)}}))}};
  const vu=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)e.target.classList.add('vu')}),{rootMargin:'0px 0px -15% 0px'});
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting)activer(+e.target.dataset.i)})},{rootMargin:'-45% 0px -50% 0px'});
  chap.forEach(c=>{vu.observe(c);io.observe(c)});
  pts.forEach((p,k)=>p.querySelector('button').addEventListener('click',()=>{const r=chap[k].getBoundingClientRect();window.scrollTo({top:scrollY+r.top-innerHeight*.3,behavior:doux?'smooth':'auto'})}));
  activer(0);
});

// Une année dans les vignes : la grappe change avec les saisons
document.querySelectorAll('.saisons:not(.chemin)').forEach(sec=>{
  const ph=[...sec.querySelectorAll('.s-photo')], tx=[...sec.querySelectorAll('.s-textes li')], bt=[...sec.querySelectorAll('.s-nav button')],
    barre=sec.querySelector('.s-barre span'), place=sec.querySelector('.g-place'), grains=[...sec.querySelectorAll('.g-b')],
    feuille=sec.querySelector('.g-f'), N=ph.length-1;
  const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)), mix=(a,b,t)=>'rgb('+a.map((v,i)=>Math.round(v+(b[i]-v)*t)).join(',')+')';
  const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
  // états de la grappe : taille des grains, couleur des grains, taille et couleur de la feuille
  const K=[{r:.16,c:'#7a5a3c',f:0,fc:'#7a8a3c'},{r:.3,c:'#c9d77a',f:.7,fc:'#9cc35a'},{r:.72,c:'#86ad3d',f:1,fc:'#5f8f2e'},{r:1,c:'#4a1f52',f:1,fc:'#6f8a2c'},{r:1,c:'#3b1542',f:1,fc:'#c4552b'}];
  const vert=hx('#86ad3d'), violet=hx('#4a1f52'), off=grains.map((_,i)=>((i*0.618)%1));
  let tick=false;
  const rendre=()=>{tick=false;
    const r=sec.getBoundingClientRect(), tot=r.height-innerHeight, p=cl(-r.top/tot), s=p*N, k=Math.min(N-1,Math.floor(s)), f=ease(s-k);
    const a=K[k], b=K[k+1];
    ph.forEach((e,i)=>{const o=cl(1-Math.abs(s-i)*1.4);e.style.opacity=o;e.style.transform=doux?'scale('+(1.1-.1*cl(s-i+.5))+')':''});
    tx.forEach((e,i)=>{const d=s-i, o=cl(1-Math.abs(d)*2.2);e.style.opacity=o;e.style.transform=doux?'translateY('+(-d*50)+'px)':''});
    const cur=Math.round(s);bt.forEach((e,i)=>e.classList.toggle('actif',i===cur));barre.style.width=(p*100)+'%';
    grains.forEach((g,i)=>{let rr=a.r+(b.r-a.r)*f, col;
      if(k===2){const t=ease(cl((s-2-off[i]*.55)/.45));col=mix(vert,violet,t);}
      else col=mix(hx(a.c),hx(b.c),f);
      rr*=1-.08*off[i]*(1-cl(s-2.5));
      g.style.transform='scale('+rr.toFixed(3)+')';g.firstChild.style.fill=col;});
    feuille.style.transform='scale('+(a.f+(b.f-a.f)*f).toFixed(3)+')';feuille.firstChild.style.fill=mix(hx(a.fc),hx(b.fc),f);
    const mob=innerWidth<=760, x=mob?(innerWidth*(.52-.04*Math.sin(p*Math.PI))):(innerWidth*(.8-.12*p)-place.offsetWidth*.5), y=mob?0:(-.5*place.offsetHeight+Math.sin(p*Math.PI*2)*40);
    place.style.transform='translate('+x+'px,'+y+'px) rotate('+(doux?Math.sin(p*Math.PI*3)*6:0)+'deg)';
  };
  const go=()=>{if(!tick){tick=true;requestAnimationFrame(rendre)}};
  addEventListener('scroll',go,{passive:true});addEventListener('resize',go);rendre();
  bt.forEach((e,i)=>e.addEventListener('click',()=>{const r=sec.getBoundingClientRect(),tot=r.height-innerHeight;scrollTo({top:scrollY+r.top+tot*i/N+2,behavior:doux?'smooth':'auto'})}));
});

// De la grappe à l'étiquette : les grains tombent dans la bouteille
document.querySelectorAll('.chemin').forEach(sec=>{
  const ph=[...sec.querySelectorAll('.s-photo')], tx=[...sec.querySelectorAll('.s-textes li')], bt=[...sec.querySelectorAll('.s-nav button')],
    barre=sec.querySelector('.s-barre span'), place=sec.querySelector('.c-place'), gr=[...sec.querySelectorAll('.c-b')], tige=sec.querySelector('.c-tige'),
    bout=sec.querySelector('.c-bouteille'), vin=sec.querySelector('.c-vin'), carton=sec.querySelector('.c-carton'), verre=sec.querySelector('.c-verre'), vin2=sec.querySelector('.c-vin2'), cap=sec.querySelector('.c-capsule'), eti=sec.querySelector('.c-etiq'), den=sec.querySelector('.c-densi'), N=ph.length-1;
  const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2, off=gr.map((_,i)=>((i*0.618)%1));
  let tick=false;
  const rendre=()=>{tick=false;
    const r=sec.getBoundingClientRect(), tot=r.height-innerHeight, p=cl(-r.top/tot), s=p*N;
    ph.forEach((e,i)=>{const o=cl(1-Math.abs(s-i)*1.4);e.style.opacity=o;e.style.transform=doux?'scale('+(1.1-.1*cl(s-i+.5))+')':''});
    tx.forEach((e,i)=>{const d=s-i,o=cl(1-Math.abs(d)*2.2);e.style.opacity=o;e.style.transform=doux?'translateY('+(-d*50)+'px)':''});
    const cur=Math.round(s);bt.forEach((e,i)=>e.classList.toggle('actif',i===cur));barre.style.width=(p*100)+'%';
    // les grains tombent dans le goulot entre « vider » et « cuver »
    gr.forEach((g,i)=>{const x=+g.dataset.x,y=+g.dataset.y,t=ease(cl((s-.7-off[i]*2.8)/.7));
      g.setAttribute('transform','translate('+(x+(150-x)*t)+' '+(y+(236-y)*t*t)+') scale('+(1-.55*t)+')');g.style.opacity=1-cl((t-.85)/.15)});
    tige.style.opacity=1-cl((s-3.2)/.6);
    // le vin monte, le densimètre flotte, la capsule arrive
    const verse=ease(cl((s-9.45)/.45)), vide=ease(cl((s-9.7)/.3)), lvl=ease(cl((s-1.2)/4.6))*(1-vide);vin.setAttribute('y',412-lvl*150);
    const ca=ease(cl((s-8.35)/.4))*(1-ease(cl((s-9.15)/.3)));carton.style.opacity=ca;carton.setAttribute('transform','translate(0 '+(60*(1-ca))+')');
    verre.style.opacity=ease(cl((s-9.2)/.3));vin2.setAttribute('y',400-30*vide);
    den.style.opacity=cl(1-Math.abs(s-5)*1.6);den.setAttribute('transform','translate(0 '+(Math.sin(s*7)*4)+')');
    const c=ease(cl((s-5.6)/.6));cap.setAttribute('transform','translate(0 '+(-30*(1-c))+')');cap.style.opacity=c;
    // couchée, puis relevée avec son étiquette
    const a=ease(cl((s-6.4)/.6))-ease(cl((s-7.5)/.6));bout.setAttribute('transform','rotate('+(-90*a+100*verse)+' 150 330)');
    const e=ease(cl((s-7.7)/.5));eti.style.opacity=e;eti.setAttribute('transform','translate(150 368) scale('+(.6+.4*e)+') translate(-150 -368)');
    const mob=innerWidth<=760, x=mob?innerWidth*.6:innerWidth*.76-place.offsetWidth*.5, y=mob?0:-.5*place.offsetHeight;
    place.style.transform='translate('+x+'px,'+y+'px)';
  };
  const go=()=>{if(!tick){tick=true;requestAnimationFrame(rendre)}};
  addEventListener('scroll',go,{passive:true});addEventListener('resize',go);rendre();
  bt.forEach((e,i)=>e.addEventListener('click',()=>{const r=sec.getBoundingClientRect(),tot=r.height-innerHeight;scrollTo({top:scrollY+r.top+tot*i/N+2,behavior:doux?'smooth':'auto'})}));
});
// Menu sur téléphone
const menu=document.querySelector('.menu'), nav=document.getElementById('nav');
const fermer=()=>{nav.classList.remove('ouvert');menu.setAttribute('aria-expanded','false')};
menu.addEventListener('click',()=>menu.setAttribute('aria-expanded',String(nav.classList.toggle('ouvert'))));

// Flèches des bandes de photos
document.querySelectorAll('.etapes').forEach(s=>{const r=s.querySelector('.rail');
  s.querySelectorAll('[data-dir]').forEach(b=>b.addEventListener('click',()=>r.scrollBy({left:b.dataset.dir*(r.children[0].offsetWidth+24),behavior:doux?'smooth':'auto'})))});

// Beaujolais Nouveau : troisième jeudi de novembre, et le week-end qui suit
{const troisieme=a=>{const p=new Date(a,10,1).getDay();return 1+(4-p+7)%7+14};
 const n=new Date();let a=n.getFullYear();if(n>new Date(a,10,troisieme(a)+4))a++;const j=troisieme(a);
 document.querySelectorAll('[data-date]').forEach(e=>e.textContent=e.dataset.date==='jeudi'?(en?`Thursday, November ${j}, ${a}`:`Jeudi ${j} novembre ${a}`):(en?`November ${j+2} and ${j+3}, ${a}`:`${j+2} et ${j+3} novembre ${a}`))}

// Le champ : 2 000 coquelicots, un par bouteille. Derrière, la photo de famille.
// La toile cache la photo ; chaque fleur qui s'ouvre y découpe une fenêtre en forme de coquelicot.
const TOTAL=2000, toile=document.getElementById('deuxmille');
if(toile){
  const c=toile.getContext('2d'), compte=document.getElementById('compte'), six=document.getElementById('six'), tout=document.getElementById('tout');
  const t=new Float64Array(TOTAL).fill(-1); // moment d'ouverture, -1 = fermé
  const ECLOT=420, FOND=700; // la fleur s'ouvre, puis ses pétales deviennent transparents
  let col=1,pas=1,haut=1,L=0,H=0,D=1,ouvertes=0,tourne=false,fini=0,bouton,fleur,trou;
  const [,p1,p2,p3,p4,coeur]=FLEUR.map(d=>new Path2D(d));
  const dessin=(w,h,f)=>{const k=document.createElement('canvas'),d=Math.min(devicePixelRatio||1,2);k.width=Math.ceil(w*d);k.height=Math.ceil(h*d);const x=k.getContext('2d');x.scale(d,d);f(x);return k};
  const sprites=()=>{
    D=Math.max(pas*2.6,haut*1.55);
    const petales=(x,a,b,k)=>{const s=D/47;x.translate(D/2,D/2);x.scale(s,s);x.translate(-172.3,-199.5);x.fillStyle=a;x.fill(p1);x.fill(p2);x.fillStyle=b;x.fill(p3);x.fill(p4);x.fillStyle=k;x.fill(coeur)};
    fleur=dessin(D,D,x=>petales(x,'#C42A3A','#E8403F','#231A28'));
    trou=dessin(D,D,x=>petales(x,'#000','#000','#000'));
    bouton=dessin(pas,haut,x=>{const s=Math.min(haut*.86/90,pas*.95/26);x.translate(pas/2-16*s,(haut-90*s)/2);x.scale(s,s);x.globalAlpha=.8;x.strokeStyle=x.fillStyle='#fff';x.lineWidth=3.4;x.lineCap='round';
      x.beginPath();x.moveTo(20,88);x.bezierCurveTo(18,60,24,40,22,24);x.bezierCurveTo(21,16,16,12,12,12);x.stroke();x.beginPath();x.ellipse(9.5,15,5.5,8,.35,0,7);x.fill()});
  };
  const trace=m=>{let vif=false;const vives=[];
    c.globalCompositeOperation='source-over';c.globalAlpha=1;c.clearRect(0,0,L,H);
    if(fini&&m>fini+900){tourne=false;return} // tout est ouvert : la photo entière
    if(fini){c.globalAlpha=Math.max(0,Math.min(1,1-(m-fini)/900));vif=true}
    c.fillStyle='#6C3579';c.fillRect(0,0,L,H);
    c.globalCompositeOperation='destination-out';c.globalAlpha=1;
    for(let i=0;i<TOTAL;i++){if(t[i]<0)continue;const a=doux?(m-t[i])/ECLOT:9;if(a<=0){vif=true;continue}
      const x=((i%col)+.5)*pas,y=(((i/col)|0)+.5)*haut;
      if(a>=1)c.drawImage(trou,x-D/2,y-D/2,D,D);
      if(a<1+FOND/ECLOT){vif=true;vives.push(i,x,y,a)}}
    c.globalCompositeOperation='source-over';
    for(let i=0;i<TOTAL;i++)if(t[i]<0||m<t[i])c.drawImage(bouton,(i%col)*pas,((i/col)|0)*haut,pas,haut);
    for(let k=0;k<vives.length;k+=4){const a=vives[k+3],e=1-(1-Math.min(1,a))**3,s=D*(.2+.8*e);c.globalAlpha=a<1?1:Math.max(0,1-(a-1)*ECLOT/FOND);c.drawImage(fleur,vives[k+1]-s/2,vives[k+2]-s/2,s,s)}
    c.globalAlpha=1;
    if(vif)requestAnimationFrame(trace);else tourne=false};
  const lancer=()=>{if(!tourne){tourne=true;requestAnimationFrame(trace)}};
  const dire=()=>{const r=TOTAL-ouvertes;
    compte.textContent=r?(en?`${fr(ouvertes)} open, ${fr(r)} to go`:`${fr(ouvertes)} ouverte${ouvertes>1?'s':''}, il en reste ${fr(r)}`):(en?'That’s all 2,000. And behind them, us.':'Les deux mille sont ouvertes. Et derrière, c’est nous.');
    six.hidden=!r;tout.textContent=r?(en?'Open them all':'Tout ouvrir'):(en?'Start again':'Recommencer');
    if(!r){if(!fini)fini=Math.max(...t)+(doux?ECLOT+FOND:0)}else fini=0};
  const ouvrir=(i,d=0)=>{if(i>=0&&i<TOTAL&&t[i]<0){t[i]=performance.now()+(doux?d:0);ouvertes++}};
  const bouquet=(x,y,r)=>{const R=Math.ceil(r/pas)+1,a=Math.floor(x/pas),o=Math.floor(y/haut),n=ouvertes;
    for(let j=-R;j<=R;j++)for(let k=-R;k<=R;k++){const X=a+k,Y=o+j;if(X<0||X>=col||Y<0)continue;const q=Math.hypot((X+.5)*pas-x,(Y+.5)*haut-y);if(q<r)ouvrir(Y*col+X,q*2.5)}
    if(ouvertes!==n){dire();lancer()}};
  const taille=()=>{const l=toile.clientWidth;if(!l||l===L)return;L=l;
    col=l<760?50:80;const rangs=TOTAL/col;pas=l/col; // diviseurs de 2 000 : les rangs tombent juste
    haut=Math.max(pas*1.3,Math.min(pas*1.9,innerHeight*.92/rangs));H=rangs*haut;
    const d=Math.min(devicePixelRatio||1,2);toile.style.height=H+'px';toile.width=l*d;toile.height=H*d;c.setTransform(d,0,0,d,0,0);sprites();lancer()};
  const geste=(e,r)=>{const b=toile.getBoundingClientRect();bouquet(e.clientX-b.left,e.clientY-b.top,r)};
  toile.addEventListener('pointermove',e=>geste(e,Math.max(34,pas*2.6)));
  toile.addEventListener('pointerdown',e=>geste(e,Math.max(44,pas*5)));
  six.addEventListener('click',()=>{const f=[];for(let i=0;i<TOTAL;i++)if(t[i]<0)f.push(i);for(let k=0;k<6&&f.length;k++)ouvrir(f.splice(Math.random()*f.length|0,1)[0],k*90);dire();lancer()});
  tout.addEventListener('click',()=>{if(ouvertes===TOTAL){t.fill(-1);ouvertes=0}else{const o=Math.random()*col;for(let i=0;i<TOTAL;i++)ouvrir(i,Math.hypot((i%col)-o,((i/col)|0)*1.6)*26)}dire();lancer()});
  taille();new ResizeObserver(taille).observe(toile);dire();
  // Une première trouée quand on arrive dessus, pour donner envie
  const vu=new IntersectionObserver(e=>{if(e[0].isIntersecting){vu.disconnect();(L<760?[[.23,.45],[.55,.47],[.76,.45]]:[[.305,.37],[.54,.35],[.675,.36]]).forEach(([x,y],k)=>setTimeout(()=>bouquet(x*L,y*H,Math.max(30,pas*3.4)),doux?250+k*260:0))}},{threshold:.35});vu.observe(toile);
}

// Où nous trouver : une plongée dans la carte, du Beaujolais entier jusqu'au cuvage
const plongee=document.getElementById('plongee');
if(plongee){
  const bloc=plongee.parentNode, x=plongee.getContext('2d'), pas4=[...bloc.querySelectorAll('li')], petales=FLEUR.map(d=>new Path2D(d));
  // Repère : carte générale ramenée à 1624 de large. La seconde carte y est calée (échelle et décalage mesurés sur les images).
  const K=.30746, DX=584.5, DY=1444, CIBLE=[814*K+DX,588*K+DY];
  const images=plongee.dataset.cartes.split(' ').map(n=>{const i=new Image();i.decoding='async';i.dataset.n=n;return i});
  // Pour chaque étape : hauteur visible, rayon du repère
  const VUES=[[2330,13],[700,20],[250,34],[92,52]], AU=1500, VA=2500;
  let L=0,H=0,de=0,vers=0,t0=0,auto=false,image=0,attente=0;
  const large=()=>L>900, doux3=u=>u<.5?4*u*u*u:1-(2-2*u)**3/2;
  const place=e=>large()?[[.66,.705],[.68,.52],[.69,.5],[.69,.56]][e]:[[.51,.705],[.55,.5],[.5,.52],[.5,.62]][e];
  const peindre=m=>{image=0;if(!plongee.isConnected)return;
    const u=doux?Math.min(1,Math.max(0,(m-t0)/(VA*Math.max(1,Math.abs(vers-de)*.7)))):1,e=doux3(u),a=VUES[de],b=VUES[vers],pa=place(de),pb=place(vers);
    const h=Math.exp(Math.log(a[0])*(1-e)+Math.log(b[0])*e),s=H/h,r=(a[1]+(b[1]-a[1])*e)*(large()?1:.72),cx=(pa[0]+(pb[0]-pa[0])*e)*L,cy=(pa[1]+(pb[1]-pa[1])*e)*H;
    const ox=cx-CIBLE[0]*s,oy=cy-CIBLE[1]*s;
    x.fillStyle='#fff';x.fillRect(0,0,L,H);x.imageSmoothingQuality='high';
    const [g,d]=images;
    if(g.naturalWidth)x.drawImage(g,ox+6*s,oy+6*s,1612*s,1612*s*g.naturalHeight/g.naturalWidth);
    const f=x.createLinearGradient(ox+5*s,0,ox+135*s,0);f.addColorStop(0,'#fff');f.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=f;x.fillRect(ox+4*s,0,132*s,H); // bord gauche adouci
    if(d.naturalWidth){x.globalAlpha=Math.max(0,Math.min(1,(690-h)/330));if(x.globalAlpha>0)x.drawImage(d,ox+(330*K+DX)*s,oy+(150*K+DY)*s,1000*K*s,1000*K*s);x.globalAlpha=1}
    // Le repère : un coquelicot dans une bulle, la pointe sur le cuvage
    const py=cy-r*1.5;x.save();x.shadowColor='rgba(35,26,40,.45)';x.shadowBlur=r*.5;x.shadowOffsetY=r*.12;x.fillStyle='#E8403F';x.beginPath();x.arc(cx,py,r*1.12,Math.PI*.82,Math.PI*.18);x.lineTo(cx,cy);x.closePath();x.fill();x.restore();
    x.fillStyle='#fff';x.beginPath();x.arc(cx,py,r*.95,0,7);x.fill();
    x.save();x.translate(cx,py);x.scale(r/52,r/52);x.translate(-172.3,-217);x.strokeStyle='#7A7A45';x.lineWidth=3;x.lineCap='round';x.beginPath();x.moveTo(172.3,216);x.bezierCurveTo(173,234,170,247,172.3,260);x.stroke();
    ['#7A7A45','#C42A3A','#C42A3A','#E8403F','#E8403F','#6C3579'].forEach((q,k)=>{x.fillStyle=q;x.fill(petales[k])});x.restore();
    if(u<1)demander();else if(auto&&vers<3){clearTimeout(attente);attente=setTimeout(()=>aller(vers+1,true),AU)}else auto=false};
  const demander=()=>{if(!image)image=requestAnimationFrame(peindre)};
  const aller=(n,suite)=>{clearTimeout(attente);de=vers;vers=n;auto=!!suite;t0=performance.now();pas4.forEach((l,k)=>{l.classList.toggle('ici',k===n);l.firstElementChild.setAttribute('aria-expanded',String(k===n))});demander()};
  const depart=()=>{vers=0;aller(0,true);t0=-1e9;demander()};
  bloc.classList.add('vivant');pas4[0].classList.add('ici');
  pas4.forEach((l,k)=>l.firstElementChild.addEventListener('click',()=>{aller(k);if(!large()&&plongee.getBoundingClientRect().bottom<H*.75)bloc.scrollIntoView({behavior:doux?'smooth':'auto'})}));
  bloc.querySelector('.rejouer').addEventListener('click',()=>{depart();if(!large())bloc.scrollIntoView({behavior:doux?'smooth':'auto'})});
  const cadre=()=>{const l=plongee.clientWidth,h=plongee.clientHeight;if(!l||(l===L&&h===H))return;L=l;H=h;const d=Math.min(devicePixelRatio||1,2);plongee.width=l*d;plongee.height=h*d;x.setTransform(d,0,0,d,0,0);demander()};
  cadre();new ResizeObserver(cadre).observe(plongee);
  const ouvre=new IntersectionObserver(e=>{if(!e[0].isIntersecting)return;ouvre.disconnect();
    Promise.all(images.map(i=>{i.src=i.dataset.n+(L*(devicePixelRatio||1)<900?'-s':'')+'.webp';return i.decode().catch(()=>{})})).then(()=>doux?depart():aller(3))},{threshold:.3});ouvre.observe(plongee);
}

// Aperçu : une seule page, plusieurs vues (n'existe pas sur le site en ligne)
const vues=[...document.querySelectorAll('.vue')];
if(vues.length){
  const voir=()=>{const h=location.hash.slice(1);if(h==='contenu')return;const cible=h&&!document.getElementById('v-'+h)&&document.getElementById(h);
    const v=document.getElementById('v-'+h)||(cible&&cible.closest('.vue'))||vues[0];
    vues.forEach(x=>x.hidden=x!==v);const id='#'+v.id.slice(2);
    nav.querySelectorAll('a').forEach(a=>a.getAttribute('href')===id?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
    fermer();if(cible&&cible!==v)cible.scrollIntoView();else scrollTo(0,0)};
  window.onhashchange=voir;voir();
  const f=document.querySelector('form');
  document.querySelector('.langue').addEventListener('click',e=>{e.preventDefault();monter(en?'fr':'en')});
  f.addEventListener('submit',e=>{e.preventDefault();f.querySelector('.retour').textContent=en?'This is a mock-up: nothing was sent. On the real site, your message will reach our inbox.':'Ceci est une maquette : rien n’a été envoyé. Sur le vrai site, votre message arrivera dans notre boîte.'});
}
}
}
// Dans l'aperçu, les deux langues sont dans la même page
function monter(l){document.documentElement.lang=l;document.getElementById('racine').innerHTML=document.getElementById('page-'+l).innerHTML;demarrer()}
document.getElementById('racine')?monter('fr'):demarrer();

// L'histoire, en film : photos, année et texte suivent le défilement
document.querySelectorAll('.hfilm').forEach(sec=>{const doux=!matchMedia('(prefers-reduced-motion:reduce)').matches;
  const ph=[...sec.querySelectorAll('.h-ph')], tx=[...sec.querySelectorAll('.h-chap li')], bt=[...sec.querySelectorAll('.h-nav button')],
    barre=sec.querySelector('.h-barre span'), an=sec.querySelector('.h-annee'), N=ph.length-1, cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
  let cur=-1, tick=false;
  const annee=i=>{if(i===cur)return;const bas=i>cur;cur=i;const v=an.querySelector('span:not(.sort)'),n=document.createElement('span');n.textContent=bt[i].textContent;
    if(!doux){an.textContent='';an.appendChild(n);return}
    n.className='entre';if(!bas)n.style.transform='translateY(-105%)';an.appendChild(n);
    requestAnimationFrame(()=>requestAnimationFrame(()=>{n.className='';n.style.transform='';if(v){v.classList.add('sort');if(!bas)v.style.transform='translateY(105%)';setTimeout(()=>v.remove(),650)}}))};
  const rendre=()=>{tick=false;
    const r=sec.getBoundingClientRect(), tot=r.height-innerHeight, p=cl(-r.top/tot), s=p*N, k=Math.round(s);
    ph.forEach((e,i)=>{const d=s-i;e.style.opacity=cl(1.6-Math.abs(d)*2.2);e.style.transform=doux?'scale('+(1.08-.08*cl(d+.5))+')':''});
    tx.forEach((e,i)=>{const d=s-i, o=cl(1.4-Math.abs(d)*2.6);e.style.opacity=o;e.style.visibility=o>0?'visible':'hidden';e.style.transform=doux?'translateY('+(-d*40)+'px)':''});
    bt.forEach((e,i)=>{e.classList.toggle('actif',i===k);e.classList.toggle('passe',i<k)});
    barre.style.width=(p*100)+'%';annee(k);
    if(innerWidth<=760){const b=bt[k];b.parentNode.parentNode.scrollTo({left:b.parentNode.offsetLeft-20,behavior:'auto'})}};
  addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(rendre)}},{passive:true});addEventListener('resize',rendre);
  bt.forEach((b,i)=>b.addEventListener('click',()=>{const r=sec.getBoundingClientRect(), tot=r.height-innerHeight;window.scrollTo({top:scrollY+r.top+tot*i/N+2,behavior:doux?'smooth':'auto'})}));
  rendre();
});

// Fil d'Ariane : la page, puis la section en cours de lecture
(()=>{const ar=document.querySelector('.ariane');if(!ar)return;const pg=ar.querySelector('.a-page'),sec=ar.querySelector('.a-sec');let tick=false;
  const zone=()=>document.querySelector('.vue:not([hidden])')||document.querySelector('main');
  const maj=()=>{tick=false;const z=zone(),v=z.classList&&z.classList.contains('vue');
    if(v){const accueil=z.id==='v-accueil'||z===document.querySelector('.vue');ar.classList.toggle('cache',accueil);pg.textContent=z.dataset.titre||''}
    let t='';const lim=(ar.getBoundingClientRect().bottom||100)+40;
    z.querySelectorAll('h2').forEach(h=>{if(h.getBoundingClientRect().top<lim&&h.offsetParent)t=h.textContent.replace(/[.!]$/,'')});
    if(t&&t!==pg.textContent){sec.textContent=t;sec.hidden=false}else sec.hidden=true};
  addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(maj)}},{passive:true});addEventListener('hashchange',()=>setTimeout(maj,60));maj();})();

// Verrou d'âge : une seule fois par navigateur
(()=>{let ok=false;try{ok=localStorage.getItem('mano-majeur')==='1'}catch(e){}if(ok)return;
  const en=document.documentElement.lang==='en', T=en?{h:'Welcome to Les Vins de Mano.',p:'This website is about wine. To come in, you must be of legal drinking age in your country (18 in France).',o:'I am 18 or over',n:'Not yet',nh:'Come back a little later.',np:'This website is for adults only. Until then, there is always grape juice.',e:'Alcohol abuse is dangerous for your health. Drink responsibly.'}:{h:'Bienvenue chez les Vins de Mano.',p:"Ce site parle de vin. Pour entrer, il faut avoir l'âge légal pour boire de l'alcool dans votre pays (18 ans en France).",o:"J'ai 18 ans ou plus",n:'Pas encore',nh:'Revenez un peu plus tard.',np:"Ce site est réservé aux adultes. En attendant, il y a le jus de raisin.",e:"L'abus d'alcool est dangereux pour la santé, à consommer avec modération."};
  const logo=(document.querySelector('.marque img')||{}).src||'img/logo.svg';
  const d=document.createElement('div');d.className='age';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-labelledby','age-t');
  d.innerHTML=`<div class="age-boite"><img src="${logo}" alt="" width="180" height="67"><h2 id="age-t">${T.h}</h2><p>${T.p}</p><div class="age-choix"><button type="button" class="oui">${T.o}</button><button type="button" class="non">${T.n}</button></div><p class="age-evin">${T.e}</p></div>`;
  document.body.appendChild(d);document.documentElement.classList.add('age-ouvert');
  const b=d.querySelector('.oui');setTimeout(()=>b.focus(),50);
  b.addEventListener('click',()=>{try{localStorage.setItem('mano-majeur','1')}catch(e){}d.remove();document.documentElement.classList.remove('age-ouvert')});
  d.querySelector('.non').addEventListener('click',()=>{d.querySelector('h2').textContent=T.nh;d.querySelector('p').textContent=T.np;d.querySelector('.age-choix').remove()});
})();
