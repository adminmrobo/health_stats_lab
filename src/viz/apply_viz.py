#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""조립·번역이 끝난 페이지에 본문 목차 대시보드와 단계별 도식을 넣는다.
쓰는 법: python3 src/viz/apply_viz.py   (저장소 맨 위에서. 이미 넣은 페이지는 건너뛴다)
한국어판에는 도식 전체, 번역판에는 본문 목차·이동 단추·그림 보강까지 들어간다."""
import os, re, sys
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(H)); sys.path.insert(0,H)
import content as C, scenes as SC
MARK='<!-- viz:v1 -->'
rd=lambda p: open(p,encoding='utf-8').read()
def one(s,a,b,what):
    n=s.count(a); assert n==1,(what,n); return s.replace(a,b)
TOC={'ko':'목차','en':'Contents','zh':'目录','ja':'目次','uz':'Mundarija','ru':'Содержание','vi':'Mục lục'}
FIX={ # 전임상 0.35가 2상 0.40보다 낮으므로 "어떤 단계보다"는 사람 대상 단계로 한정해야 맞다
'ko':('다른 어떤 단계보다 전체 숫자를 많이 바꿉니다','사람을 대상으로 하는 단계(1상~허가) 가운데 전체 숫자를 가장 많이 바꿉니다'),
'en':('it changes the overall number more than any other stage','it changes the overall number more than any other stage from Phase 1 to approval'),
'ja':('ほかのどの段階よりも全体の数字を大きく変えます','第1相から承認までのどの段階よりも全体の数字を大きく変えます'),
'zh':('它比其他任何阶段都更能改变整体数字','在 1 期到获批的各阶段中，它最能改变整体数字'),
'ru':('чем любой другой этап','чем любой другой этап от фазы 1 до одобрения'),
'uz':('boshqa bosqichdan koʻra umumiy raqamni koʻproq oʻzgartiradi','1-fazadan ruxsatgacha boʻlgan boshqa bosqichlardan koʻra umumiy raqamni koʻproq oʻzgartiradi'),
'vi':('nhiều hơn bất kỳ giai đoạn nào khác','nhiều hơn bất kỳ giai đoạn nào khác từ pha 1 đến cấp phép')}
HELP={'ko':('오른쪽 아래 도우미','왼쪽 아래 도우미'),'en':('helper at the lower right','helper at the lower left'),'ja':('右下のヘルパー','左下のヘルパー'),'zh':('右下角的小助手','左下角的小助手'),'ru':('в правом нижнем углу','в левом нижнем углу'),'uz':('Pastki oʻng yordamchida','Pastki chap yordamchida'),'vi':('góc dưới bên phải','góc dưới bên trái')}
COMIC='''function initComics(){
  /* 만화 그림은 한 장(2x2)으로 받아 CSS로 잘라 쓴다. 가까워지면 먼저, 나머지는 페이지가 다 열린 뒤 받는다.
     못 받으면 두 번 더 시도한다. */
  Array.prototype.forEach.call(document.querySelectorAll('.comic[data-src]'),function(c){
    var im=new Image(),tries=0,on=false;
    function go(){if(on)return;on=true;im.src=c.dataset.src;}
    im.onload=function(){
      Array.prototype.forEach.call(c.querySelectorAll('.art'),function(a){a.style.backgroundImage='url("'+im.src+'")';});
      c.classList.add('has-img');
    };
    im.onerror=function(){if(tries++<2)setTimeout(function(){im.src=c.dataset.src+'?r='+tries;},900*tries);};
    if('IntersectionObserver' in window){
      var io=new IntersectionObserver(function(es){
        es.forEach(function(e){ if(e.isIntersecting){ go(); io.disconnect(); } });
      },{rootMargin:'1200px'});
      io.observe(c);
      if(document.readyState==='complete')setTimeout(go,300);else window.addEventListener('load',function(){setTimeout(go,300);});
    } else go();
  });
}'''
BELT='''    if(!play&&!parts.length){ /* 누르기 전에도 남은 후보가 보이게 */
      var cs0=counts();
      gx.forEach(function(px,i){
        var m=Math.max(1,Math.round(24*cs0[i]/cs0[0]));
        for(var j=0;j<m;j++){x.fillStyle='rgba(19,115,58,.8)';x.fillRect(px-19+(j%4)*10,H/2-10-Math.floor(j/4)*10,8,8);}
      });
    }
    parts.forEach(function(q){
      var px=40+(W-80)*q.p'''
def court(s):
    a=s.index("    var W=fit(c,190),x=c.getContext('2d'),H=190,cx=W/2,cy=72;"); e=s.index("    var sig=obs!==null",a); old=s[a:e]
    lab=re.findall(r"txt\(x,('(?:[^'\\]|\\.)*'),cx[-+]70",old); assert len(lab)==2,lab
    new='''    var W=fit(c,190),x=c.getContext('2d'),H=190,cx=W/2,cy=40,AR=Math.min(150,W*0.3);
    var k=zc(),target=obs===null?0:Math.max(-1,Math.min(1,(Math.abs(obs)-k)/k));
    tilt+=(target-tilt)*Math.min(1,dt*4||1);
    var dy=Math.sin(tilt*0.16)*AR;
    line(x,cx,cy-8,cx,cy+104,'#8e99a6',5);line(x,cx-52,cy+104,cx+52,cy+104,'#8e99a6',5);
    line(x,cx-AR,cy-dy,cx+AR,cy+dy,'#8e99a6',5);
    [[-1,ACC,'rgba(74,106,150,.25)',4],[1,AMB,'rgba(163,92,0,.25)',obs===null?0:Math.min(8,Math.round(Math.abs(obs)*2))]].forEach(function(p){
      var px=cx+p[0]*AR,py=cy+p[0]*dy,by=py+44;
      line(x,px,py,px-32,by,p[1],1.5);line(x,px,py,px+32,by,p[1],1.5);
      for(var j=0;j<p[3];j++){x.fillStyle=p[1];x.fillRect(px-22+(j%%4)*11,by-10-Math.floor(j/4)*11,10,10);}
      x.fillStyle=p[2];x.strokeStyle=p[1];x.lineWidth=2;x.beginPath();x.moveTo(px-34,by);x.quadraticCurveTo(px,by+34,px+34,by);x.closePath();x.fill();x.stroke();
    });
    txt(x,%s,cx-AR,cy+76-dy,ACC,12.5,'center',true);
    txt(x,%s,cx+AR,cy+76+dy,AMB,12.5,'center',true);
'''%tuple(lab)
    return s[:a]+new+s[e:]
css,js=rd(H+'/viz.css'),rd(H+'/viz.js')
def run(path,lang):
    s=rd(path)
    if MARK in s: print('건너뜀',os.path.basename(path)); return
    nav=re.search(r'<nav class="top".*?</nav>\s*',s,re.S); mb=re.search(r'<div id="modebar">.*?</div>\s*</div>\s*',s[nav.end():],re.S)
    navt,mbt=nav.group(0),mb.group(0); s=s.replace(navt,'',1).replace(mbt,'',1)
    lk=dict((h,re.sub(r'<[^>]+>','',x).strip()) for h,x in re.findall(r'<a href="#(\w+)">(.*?)</a>',navt))
    names=[lk[x[0]] for x in C.STEPS]+[lk['duel']]
    if lang=='ko': toc=C.toc(mbt.replace('</span>\n  </div>','</span>\n    <span id="langSw"></span>\n  </div>').strip())
    else: toc='<section class="level" id="toc"><div class="wrap">'+navt+mbt+'</div></section>\n'
    s=one(s,'<section class="level" id="cast"',MARK+'\n'+toc+'\n<section class="level" id="cast"','cast')
    for i,(k,_,_) in enumerate(C.STEPS):
        q=f'<div class="quiz" data-quiz="{k}"></div>'; s=one(s,q,q+C.stepnav(i,names,TOC[lang]),q)
        if lang=='ko':
            c=f'<div class="comic" data-src="assets/img/comic_{k}.webp">'; s=one(s,c,C.GL[k]+'\n'+c,c)
            p=s.index('<div class="threeline">',s.index(c)); p=s.index('</ol></div>',p)+len('</ol></div>'); s=s[:p]+'\n'+C.FG[k]+s[p:]
    if lang=='ko':
        def fold(m): return m.group(1)+f'<details class="vz-fold"><summary>{m.group(2)}</summary>{m.group(3)}</details>'
        s,n=re.subn(r'(<div class="explain[^"]*">\s*)<h4>(.*?)</h4>\s*(<ol>.*?</ol>)',fold,s,flags=re.S); print('  접은 풀이',n)
        a=s.index('id="lv5b"'); b=s.index('<div class="tw">',a); e=s.index('</table></div>',b)+len('</table></div>')
        s=s[:b]+'<details class="more"><summary>표로 자세히 — 단계마다 무엇이 줄고 무엇이 남나</summary><div class="min">'+s[b:e]+'</div></details>'+s[e:]
    for k,cap in zip(SC.K,SC.T[lang]):  # 개념 장면 — 첫 모형 바로 앞
        p=s.index('<section class="panel">',s.index(f'<section class="level" id="{k}"'))
        s=s[:p]+f'<figure class="vz-scene"><img src="assets/img/scene_{k}.webp" width="1200" height="675" loading="lazy" alt="{cap}"><figcaption>{cap}</figcaption></figure>\n    '+s[p:]
    a=s.index('<div class="comic" data-src="assets/img/comic_lv1.webp">'); e=s.index('<div class="cap">',a)  # ① 말풍선을 받은 그림에 맞춤
    s=s[:a]+s[a:e].replace('bub robo tl','bub robo bl').replace('bub fly tr','bub fly tl').replace('bub doc bl','bub doc br')+s[e:]
    s=one(s,*FIX[lang],'fix'); s=one(s,*HELP[lang],'help')
    a=s.index('function initComics(){'); e=s.index('\n}\n',a)+2; s=s[:a]+COMIC+s[e:]
    s=one(s,'''    parts.forEach(function(q){
      var px=40+(W-80)*q.p''',BELT,'belt'); s=court(s)
    s=one(s,'<button class="gb" id="stGloss"',f'<a class="gb toc" href="#toc">☰ {TOC[lang]}</a>\n  <button class="gb" id="stGloss"','study')
    s=one(s,'</head>','<style id="viz-css">\n'+css+'</style>\n</head>','head')
    p=s.rindex('</body>'); s=s[:p]+'<script id="viz-js">\n'+js+'</script>\n'+s[p:]
    open(path,'w',encoding='utf-8').write(s); print('완료',os.path.basename(path),len(s))
for l in TOC: run(os.path.join(ROOT,'01_clinical_stats_ai'+('' if l=='ko' else '.'+l)+'.html'),l)
