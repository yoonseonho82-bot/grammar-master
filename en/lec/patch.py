"""앱 사본에 새 강의 화면을 입힌다: python3 en/lec/patch.py 앱폴더"""
import sys,subprocess
d=sys.argv[1];subprocess.run([sys.executable,'en/lec/gen.py',d+'/book-pic.js'],check=True)
def ed(p,L):
    s=open(p,encoding='utf8').read()
    for a,b in L:
        assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s)
FIT='''// 기차와 표가 칠판보다 넓으면 한 줄에 들어갈 만큼만 줄인다
const fitLec=bd=>{const its=[...bd.querySelectorAll('.it')],P=bd.querySelector('.paper');its.forEach(e=>e.style.display='block');
  // 글씨 크기: 넓은 화면에서는 칠판에 다 들어가는 가장 큰 크기
  const f0=parseFloat(getComputedStyle(P).fontSize);if(bd.clientWidth>560)for(let k=1.2;k>=.7;k-=.04){P.style.fontSize=f0*k+'px';if(bd.scrollHeight<=bd.clientHeight)break}
  const wide=e=>{if(e.tagName==='TABLE')return e.offsetWidth-e.closest('.it').clientWidth;return Math.max(...(e.matches('.cars')?[e]:[...e.querySelectorAll('.rc')]).map(r=>r.lastElementChild.getBoundingClientRect().right-r.getBoundingClientRect().right))};
  bd.querySelectorAll('.cars,.rows,.paper table').forEach(e=>{const f=parseFloat(getComputedStyle(e).fontSize);for(let k=1;k>.55&&wide(e)>1;k-=.04)e.style.fontSize=f*k+'px';if(e.tagName==='TABLE'&&wide(e)>1){e.style.fontSize='';e.classList.add('long')}});
  its.forEach(e=>e.style.display='')};
'''
BG='<svg class="bg" viewBox="0 0 1000 600" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g class="sky"><circle cx="870" cy="90" r="50" fill="#ffc53d"/><g fill="#fff"><path d="M700 130a24 24 0 0 1 6-47 34 34 0 0 1 64-10 28 28 0 0 1 42 22 18 18 0 0 1 0 35zM905 175a16 16 0 0 1 4-31 23 23 0 0 1 43-7 19 19 0 0 1 28 15 12 12 0 0 1 0 23z"/></g></g><path d="M0 470Q180 400 420 450T1000 420V600H0Z" fill="#9bd5c3"/><path d="M0 520Q300 470 600 505T1000 480V600H0Z" fill="#0c8f6f"/><path d="M0 566H1000" stroke="#26304a" stroke-width="4"/><g stroke="#26304a" stroke-width="3"><path d="M20 566v9M70 566v9M120 566v9M170 566v9M220 566v9M270 566v9M320 566v9M370 566v9M420 566v9M470 566v9M520 566v9M570 566v9M620 566v9M670 566v9M720 566v9M770 566v9M820 566v9M870 566v9M920 566v9M970 566v9"/></g><g stroke="#26304a" stroke-width="4" font-family="Jua" font-size="25" text-anchor="middle"><path d="M190 545H470"/>'+''.join(f'<rect x="{x}" y="497" width="104" height="50" rx="10" fill="{c}"/><g fill="#fff" stroke-width="5"><circle cx="{x+22}" cy="554" r="8.500"/><circle cx="{x+82}" cy="554" r="8.500"/></g><text x="{x+52}" y="531" fill="#26304a" stroke="none">{t}</text>' for x,c,t in((95,'#dbe8ff','누가'),(214,'#ffd0c4','한다'),(333,'#d3f2dd','무엇을')))+'<path d="M452 490H502V547H452ZM502 512H556V547H502ZM532 512V492H548V512ZM556 547L572 547 556 525Z" fill="#ff7a5c" stroke-linejoin="round"/><path d="M463 501H490V518H463Z" fill="#dff1fb"/><g fill="#fff" stroke-width="5"><circle cx="470" cy="553" r="10"/><circle cx="514" cy="555" r="8"/><circle cx="542" cy="555" r="8"/></g></g><g fill="#fff"><circle cx="556" cy="474" r="10"/><circle cx="576" cy="455" r="14"/><circle cx="604" cy="434" r="19"/></g></svg>'
ed(d+'/pic.js',[("const owl=(k,c='')=>","const owl=(k,c='')=>k==='face'?OWLK.replace('\"owl\"','\"owl '+c+'\"'):")])
ed(d+'/app.js',[("const TEACHER=owl('point','tch');","const TEACHER=OWL;"),
("""`<button class="cv" id="cv">${owl('point','tch')}<span class="grb"><small>${n}단원</small><b>${esc(U_(n).title)}</b><span class="pill">${PLAY}${esc(t)}</span></span></button>`""","""`<button class="cv" id="cv">"""+BG+"""${OWLK.replace('"owl"','"owl tch"')}<span class="tx"><span class="un"><em>UNIT</em>${String(n).padStart(2,'0')}</span><b>${esc(U_(n).title)}</b><span class="pill">${PLAY}${esc(t)}</span></span></button>`"""),
("""`<div class="mem"><small>외우는 방법</small><p class="w">${hand(v)}</p></div>`""","""`<div class="mem">${OWLK}<div><small>이렇게 외워요</small><p class="w">${hand(v)}</p></div></div>`"""),
("""k==='p'?`<figure class="art">${ART[v]}</figure>`:k==='s'?`<div class="blk">${v.map(([a,b])=>`<span><b>${hand(a)}</b><small>${hand(b)}</small></span>`).join('')}</div>`""","""k==='p'?BK[v]:k==='s'?`<div class="cars">${v.map(([a,b],j)=>`<span class="car t-${(BR[v.map(x=>x[0]).join(' ')]||'')[j]||'m'}"><b>${hand(a)}</b><small>${hand(b)}</small></span>`).join('')}</div>`"""),
("""<div class="paper"><h2>${esc(s.t)}</h2>""","""<div class="paper"><div class="hd">${(q=>q?`<i class="${q[1]}">${q[0]}</i><h2>${esc(s.t)}</h2>${q[2]}`:`<h2>${esc(s.t)}</h2>`)(BH[n][d.s.slice(0,k+1).findLast(x=>x.p)?.p])}</div>"""),
("""join('')}</div>`;bd.scrollTop=0;""","""join('')}</div>`;bd.scrollTop=0;fitLec(bd);"""),
("async function lecture(n){",FIT+"async function lecture(n){")])
s=open(d+'/index.html',encoding='utf8').read();assert s.count('<script src="pic.js')==1 or 'pic.js' in s
s=s.replace('&family=Jua&','&family=Jua&family=Poppins:wght@400;500;600;700;800&',1).replace('</head>','<style>'+open('en/lec/lec.css',encoding='utf8').read()+'</style></head>',1)
i=s.index('<script src="pic.js');s=s[:i]+'<script src="book-pic.js"></script>'+s[i:];open(d+'/index.html','w',encoding='utf8').write(s)
