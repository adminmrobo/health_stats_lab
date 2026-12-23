# -*- coding: utf-8 -*-
"""본문 목차 대시보드와 단계별 도식(한국어). 숫자는 페이지 모형·분포표와 같은 값."""
import math
import scenes as SC
IC={
'gate':'<path d="M4 21V5l8-3 8 3v16M9 21v-9h6v9M2 21h20"/>','scale':'<path d="M12 3v18M7 21h10M4 7h16M4 7l-2.5 7h5zM20 7l-2.5 7h5z"/>',
'ruler':'<path d="M2 16 16 2l6 6L8 22zM6 12l2 2M9 9l3 3M12 6l2 2"/>','dart':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
'seal':'<path d="M3 6h18v13H3zM3 6l9 7 9-7"/><circle cx="12" cy="14" r="2.5"/>','q':'<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.8.4-1 .9-1 1.7M12 17v.1"/>',
'tool':'<path d="M4 20 14 10M13 5a4.5 4.5 0 0 0 6 6l2-2-4-1-1-4z"/>','num':'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
'cell':'<path d="M9 2v6L4 19a2 2 0 0 0 2 3h12a2 2 0 0 0 2-3L15 8V2M7 2h10M7 15h10"/>','person':'<circle cx="12" cy="7" r="4"/><path d="M4 22c0-5 3.500-8 8-8s8 3 8 8"/>',
'people':'<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.500"/><path d="M2 20c0-4 2.500-6 6-6s6 2 6 6M15 14.500c4-.5 7 1.500 7 5.500"/>',
'stamp':'<path d="M8 3h8l-2 8h4v5H6v-5h4zM5 20h14"/>','search':'<circle cx="10" cy="10" r="7"/><path d="m15 15 7 7"/>','clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l4 2"/>',
'lock':'<path d="M5 11h14v10H5zM8 11V7a4 4 0 0 1 8 0v4M12 15v2"/>','open':'<path d="M5 11h14v10H5zM8 11V7a4 4 0 0 1 7.500-2M12 15v2"/>',
'ok':'<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>','no':'<circle cx="12" cy="12" r="9"/><path d="m9 9 6 6M15 9l-6 6"/>',
'data':'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.700 3.600 3 8 3s8-1.300 8-3V5M4 12c0 1.700 3.600 3 8 3s8-1.300 8-3"/>',
'flash':'<path d="M3 9h8l5-4v14l-5-4H3zM19 9l3-2M19 12h3M19 15l3 2"/>','ring':'<ellipse cx="12" cy="14" rx="9" ry="4"/><path d="M12 3v14"/>',
'dots':'<circle cx="6" cy="7" r="1.500"/><circle cx="9" cy="10" r="1.500"/><circle cx="5" cy="11" r="1.500"/><circle cx="17" cy="16" r="1.500"/><circle cx="20" cy="18" r="1.500"/><circle cx="16" cy="19.500" r="1.500"/><circle cx="19" cy="4" r="1.500"/>',
'shield':'<path d="M12 2 4 5v6c0 5 3.500 9 8 11 4.500-2 8-6 8-11V5z"/>','link':'<path d="M9 15l6-6M10 6l2-2a5 5 0 0 1 7 7l-2 2M14 18l-2 2a5 5 0 0 1-7-7l2-2"/>',
'heart':'<path d="M12 21C5 16 2 12 2 8a5 5 0 0 1 10-1 5 5 0 0 1 10 1c0 4-3 8-10 13z"/>','box':'<path d="M3 7l9-4 9 4v10l-9 4-9-4zM3 7l9 4 9-4M12 11v10"/>',
'map':'<path d="M3 5l6-2 6 2 6-2v16l-6 2-6-2-6 2zM9 3v16M15 5v16"/>','book':'<path d="M4 3h13a3 3 0 0 1 3 3v15H7a3 3 0 0 1-3-3zM8 8h8M8 12h8"/>','cube':'<path d="M12 2 3 7v10l9 5 9-5V7zM3 7l9 5 9-5M12 12v10"/>'}
def ic(n): return '<svg class="vz-ic" viewBox="0 0 24 24" aria-hidden="true">%s</svg>'%IC[n]
A,R,G,M,AM,B='#4a6a96','#c9302c','#13733a','#5b6874','#a35c00','#1e55c8'
T='#16212b'
def t(x,y,s,c=M,z=14,a='middle',w=400): return f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}" font-size="{z}" text-anchor="{a}" font-weight="{w}" stroke="#fff" stroke-width="{0 if c=="#fff" else 3}" paint-order="stroke">{s}</text>'
def ln(a,b,c,d,col='#d5dbe2',w=1.2,ex=''): return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{col}" stroke-width="{w}" {ex}/>'
def svg(h,label,body): return f'<svg class="ch" viewBox="0 0 420 {h}" role="img" aria-label="{label}">{body}</svg>'
def hbars(rows,label,mx,lw=112,fmt=str,rh=36,ref=None):
    """rows: (이름, 값, 색, 표시글[, 아래끝, 위끝])"""
    W=420-lw-62; y=6+(20 if ref else 0); b=''
    H=y+rh*len(rows)+4
    for r in rows:
        w=W*r[1]/mx; b+=t(lw-8,y+rh/2+5,r[0],T,13.5,'end')+f'<rect x="{lw}" y="{y+7}" width="{max(w,1.5):.1f}" height="{rh-14}" rx="3" fill="{r[2]}"/>'
        end=lw+w
        if len(r)>4:
            a,c=lw+W*r[4]/mx,lw+W*r[5]/mx; m=y+rh/2; b+=ln(a,m,c,m,T,1.6)+ln(a,m-5,a,m+5,T,1.6)+ln(c,m-5,c,m+5,T,1.6); end=c
        if ref and end<lw+W*ref[0]/mx+4: end=lw+W*ref[0]/mx+3
        b+=t(end+7,y+rh/2+5,r[3],T,14,'start',700); y+=rh
    if ref: x=lw+W*ref[0]/mx; b+=ln(x,22,x,H-2,R,2,'stroke-dasharray="5 4"')+t(x,15,ref[1],R,13,'middle',700)
    return svg(H,label,b)
def curve(pts,label,xs,ys,xl,series_col=A,extra=None,marks=(),H=250):
    L,Rr,Tp,Bt=46,14,14,44; x0,x1=xs[0],xs[-1]; y0,y1=ys[0][0],ys[-1][0]
    X=lambda v:L+(420-L-Rr)*(v-x0)/(x1-x0); Y=lambda v:H-Bt-(H-Tp-Bt)*(v-y0)/(y1-y0)
    b=''.join(ln(L,Y(v),420-Rr,Y(v))+t(L-7,Y(v)+5,s,M,13,'end') for v,s in ys)+''.join(t(X(v),H-Bt+19,str(v),M,13) for v in xs)+t((L+420-Rr)/2,H-5,xl,M,13.5)
    if extra: b+=extra(X,Y)
    b+='<polyline fill="none" stroke="%s" stroke-width="3" points="%s"/>'%(series_col,' '.join(f'{X(a):.1f},{Y(c):.1f}' for a,c in pts))
    for a,c,s,col,dx,dy,an in marks: b+=f'<circle cx="{X(a):.1f}" cy="{Y(c):.1f}" r="5.5" fill="{col}" stroke="#fff" stroke-width="2"/>'+t(X(a)+dx,Y(c)+dy,s,col,14,an,700)
    return svg(H,label,b)
def box(b,em='',sp='',i=None,cls=''): return f'<div class="vz-box {cls}">'+(ic(i) if i else '')+f'<b>{b}</b>'+(f'<em>{em}</em>' if em else '')+(f'<span>{sp}</span>' if sp else '')+'</div>'
def row(*x,op=False): return '<div class="vz-row%s">'%(' op' if op else '')+''.join(x)+'</div>'
def fig(k,h,ds,body,ft=''): return f'<div class="vz-fig s{k}"><h4>{h}</h4><p class="ds">{ds}</p>{body}'+(f'<p class="ft">{ft}</p>' if ft else '')+'</div>'
def two(a,ac,b,bc): return f'<div class="vz-two"><div><h5>{a}</h5>{ac}</div><div><h5>{b}</h5>{bc}</div></div>'
def glance(k,q,how,num): return f'<div class="vz-glance s{k}">'+''.join(f'<div>{ic(i)}<div><small>{s}</small><b>{x}</b></div></div>' for i,s,x in (('q','질문',q),('tool','푸는 방법',how),('num','기억할 숫자',num)))+'</div>'

STEPS=[('lv1','① 관문','다섯 문을 지나는 후보'),('lv2a','②-1 가설검정','우연인지 가르는 규칙'),('lv2b','②-2 검정력','몇 명이 필요한가'),('lv3a','③-1 예시 풀이','10명의 평균을 구간으로'),('lv3b','③-2 구간 읽기','95%는 무엇의 95%인가'),('lv4a','④-1 쪼개 보기','스무 번 보면 하나는 걸린다'),('lv4b','④-2 바탕 비율','양성이면 정말 환자일까'),('lv4c','④-3 라벨 없이','정답표 없이 무리 찾기'),('lv5a','⑤-1 봉인 채점','답을 모르는 채로 채점'),('lv5b','⑤-2 AI 분석','줄어드는 곳, 남는 곳')]
STG=[(1,'gate','① 과정','약은 몇 개의 문을 지나야 하나?',['lv1']),(2,'scale','② 판정','차이가 진짜인지 어떻게 가르나?',['lv2a','lv2b']),(3,'ruler','③ 추정','그래서 얼마인가? 범위로 답하기',['lv3a','lv3b']),(4,'dart','④ 탐색','여러 번 들여다보면 무엇이 틀어지나?',['lv4a','lv4b','lv4c']),(5,'seal','⑤ AI 분석','AI는 어디를 줄이고 어디를 못 줄이나?',['lv5a','lv5b'])]
def toc(modebar):
    d={a:(b,c) for a,b,c in STEPS}
    s=''.join(f'<div class="vz-stage s{k}"><img class="pic" src="assets/img/stage_{k}.webp" width="560" height="560" loading="lazy" alt="{SC.STAGE[k-1]}"><div class="hd">{ic(i)}{n}</div><p class="qs">{q}</p>'+''.join(f'<a href="#{l}"><b>{d[l][0]}</b><span>{d[l][1]}</span></a>' for l in ls)+'</div>' for k,i,n,q,ls in STG)
    m=''.join(f'<a href="#{h}">{ic(i)}{n}</a>' for h,i,n in (('first','book','처음 오신 분께'),('why','q','왜 이 주제'),('map','map','큰 그림'),('duel','scale','대결'),('sum','ok','정리'),('kg','link','지식 색인'),('export','box','꾸러미')))
    return f'<section class="level" id="toc" aria-label="페이지 목차"><div class="wrap"><h2>한눈에 보는 목차</h2><p class="lede">화살표를 따라 다섯 단계가 이어집니다. 궁금한 상자를 누르면 그 자리로 갑니다. 다 읽은 단계에는 ✓가 붙습니다.</p><nav class="vz-flow" aria-label="다섯 단계">{s}</nav><nav class="vz-more" aria-label="그 밖의 자리">{m}</nav>{modebar}</div></section>\n'
def stepnav(i,names,toc_label):
    a=f'<a href="#{STEPS[i-1][0]}">← {names[i-1]}</a>' if i else ''
    b=f'<a href="#{STEPS[i+1][0]}">{names[i+1]} →</a>' if i<9 else f'<a href="#duel">{names[10]} →</a>'
    return f'\n<nav class="vz-step">{a}<a href="#toc">☰ {toc_label}</a>{b}</nav>'

Phi=lambda z:.5*(1+math.erf(z/math.sqrt(2)))
GL={
'lv1':glance(1,'후보 물질 중 몇 개가 약이 될까?','문마다 통과율을 구해 차례로 곱한다','1,000개 → 약 42개 (설명용 값)'),
'lv2a':glance(2,'두 집단의 차이, 진짜일까 우연일까?','‘차이 없다’에서 출발해 얼마나 드문 일인지 센다','기준 0.05 = 스무 번에 한 번'),
'lv2b':glance(2,'몇 명을 봐야 효과를 놓치지 않을까?','효과의 크기에 맞춰 필요한 수를 먼저 계산한다','보통 크기의 효과라면 집단마다 약 63명'),
'lv3a':glance(3,'10명만 재고 전체 평균을 말할 수 있을까?','숫자 하나 대신 범위로 답한다','32.59 ~ 42.73 µg/L'),
'lv3b':glance(3,'‘95%’는 무엇이 95%라는 뜻일까?','같은 방법을 100번 되풀이한다고 상상한다','100번 중 약 95번이 참값을 품는다'),
'lv4a':glance(4,'집단을 잘게 나눠 보면 왜 위험할까?','몇 번 들여다봤는지 세고 기준을 좁힌다','20번 보면 64%는 우연한 ‘발견’'),
'lv4b':glance(4,'검사가 양성이면 정말 환자일까?','1,000명을 줄 세워 사람 수로 센다','양성 100명 중 실제 환자는 약 17명'),
'lv4c':glance(4,'정답표가 없는데 새 변이를 어떻게 찾을까?','비슷한 것끼리 묶고, 멀리 떨어진 무리를 본다','두 자리만 바뀌어도 7,256,100가지'),
'lv5a':glance(5,'AI가 ‘미리 맞혔다’는 말, 믿어도 될까?','그때까지의 자료만 주고 뒤의 답은 봉인한다','무작위로 골라도 10%는 맞는다'),
'lv5b':glance(5,'AI를 넣으면 개발 기간이 얼마나 줄까?','단계마다 줄어드는 몫을 따로 센다','128개월 → 106개월 (설명용 값)')}
FG={}
FG['lv1']=fig(1,'다섯 문을 지나는 후보 1,000개','문 하나를 지날 때마다 남는 수가 줄어듭니다.',
 row(box('후보','1,000','출발','box','pl'),box('전임상','350','35% 통과 · 세포와 동물','cell'),box('임상 1상','193','55% · 안전한가','person'),box('임상 2상','77','40% · 듣는 신호가 있나','search','no'),box('임상 3상','46','60% · 많은 환자에서도 듣나','people'),box('허가','42','90% · 심사','stamp','ok'))
 +'<h5 class="vz-sub">어느 문을 똑같이 10%포인트 넓히면 가장 많이 늘까</h5>'
 +hbars([('지금',41.58,'#aab4c0','42개'),('전임상 +10',53.46,A,'53개'),('1상 +10',49.14,A,'49개'),('2상 +10',51.98,R,'52개'),('3상 +10',48.51,A,'49개'),('허가 +10',46.2,A,'46개')],'문마다 통과율을 10%포인트 올렸을 때 허가까지 가는 후보 수. 전임상 53개, 2상 52개, 1상 49개, 3상 49개, 허가 46개',62),
 '통과율이 낮은 문일수록 넓혔을 때 효과가 큽니다. 사람을 대상으로 하는 단계 중에서는 2상이 그 자리입니다. 통과율은 설명용 값입니다.')
FG['lv2a']=fig(2,'판정은 네 걸음입니다','재판과 순서가 같습니다. 무죄(차이 없음)에서 출발해 증거를 봅니다.',
 row(box('‘차이 없다’고 놓기','','출발점','scale'),box('자료 모으기','','두 집단을 잰다','data'),box('얼마나 드문가','','이 드문 정도가 p값','search'),box('0.05와 비교','','미리 정한 기준','ruler'))
 +'<div class="vz-two">'+box('0.05보다 작다','','‘차이 없다’를 버린다','ok','ok')+box('0.05보다 크다','','판단을 미룬다. ‘차이가 없다’는 증명은 아니다','q','pl')+'</div>'
 +'<h5 class="vz-sub" style="margin-top:18px">평균에서 멀어질수록 p값은 빠르게 작아진다</h5>'
 +hbars([('1.0배',.3173,'#aab4c0','0.317'),('1.5배',.1336,'#aab4c0','0.134'),('1.96배',.05,B,'0.050'),('2.2배',.0278,B,'0.028'),('3.0배',.0027,B,'0.003')],'표준오차의 몇 배 떨어졌는지에 따른 양쪽 p값',.34,lw=70,ref=(.05,'기준 0.05')),
 '왼쪽 숫자는 관측값이 ‘차이 없음’에서 표준오차의 몇 배만큼 떨어졌는지입니다. 정규분포, 양쪽 꼬리 기준으로 계산했습니다.')
mx='<div class="vz-mx"><div class="h"></div><div class="h">실제로 효과 없음</div><div class="h">실제로 효과 있음</div><div class="h">‘있다’고<br>판정</div>'+box('헛발견','5%','제1종 오류','no','no')+box('제대로 찾음','80%','이것이 검정력','ok','ok')+'<div class="h">‘모르겠다’<br>고 판정</div>'+box('제대로 지나감','95%','','ok','ok')+box('놓침','20%','제2종 오류','no','no')+'</div>'
FG['lv2b']=fig(2,'판정이 틀리는 두 가지 길','없는 것을 있다고 하거나, 있는 것을 놓칩니다. 아래는 흔히 쓰는 설계값입니다.',mx
 +'<div style="height:18px"></div>'+two('사람이 많을수록 덜 놓친다',curve([(n,1-Phi(1.95996-.5*math.sqrt(n/2))) for n in range(10,131,4)],'집단별 인원에 따른 검정력 곡선. 63명에서 80%에 닿는다',[10,40,70,100,130],[(0,'0%'),(.2,'20%'),(.4,'40%'),(.6,'60%'),(.8,'80%'),(1,'100%')],'집단마다 인원 (효과 크기 0.5)',B,lambda X,Y:ln(X(10),Y(.8),X(130),Y(.8),G,1.6,'stroke-dasharray="5 4"'),[(20,1-Phi(1.95996-.5*math.sqrt(10)),'20명 35%',R,10,18,'start'),(63,1-Phi(1.95996-.5*math.sqrt(31.5)),'63명 80%',G,8,22,'start')]),
 '효과가 작을수록 훨씬 많이 필요하다',hbars([('큰 효과 0.8',25,B,'25명'),('보통 0.5',63,B,'63명'),('작은 0.2',393,R,'393명')],'검정력 80%에 필요한 집단별 인원. 큰 효과 25명, 보통 63명, 작은 효과 393명',400,lw=100,rh=52)),
 '유의수준 0.05(양쪽), 정규근사로 계산했습니다. 효과가 절반 아래로 작아지면 필요한 인원은 여섯 배 넘게 늘어납니다.')
def nl():
    X=lambda v:20+380*v/50; b=ln(20,120,400,120,M,1.5)+''.join(ln(X(v),115,X(v),125,M)+t(X(v),143,str(v),M,13) for v in range(0,51,10))
    b+=f'<rect x="{X(32.59):.1f}" y="70" width="{X(42.73)-X(32.59):.1f}" height="26" rx="5" fill="{G}" opacity=".25"/>'+ln(X(37.66),62,X(37.66),104,G,3)+t(X(37.66),50,'평균 37.66',G,14.5,'middle',700)+t(X(32.59)-4,89,'32.59',T,13.5,'end')+t(X(42.73)+4,89,'42.73',T,13.5,'start')
    b+=f'<circle cx="{X(4.13):.1f}" cy="120" r="7" fill="{R}"/>'+t(X(4.13)-12,92,'제산제를 안 받은',R,13.5,'start',700)+t(X(4.13)-12,108,'집단 4.13',R,13.5,'start',700)
    return svg(165,'눈금 위의 신뢰구간 32.59에서 42.73. 제산제를 받지 않은 집단의 평균 4.13은 구간 밖 왼쪽 멀리에 있다',b+t(210,161,'혈장 알루미늄 (µg/L)',M,13))
def ivs():
    X=lambda v:104+300*(v-28)/20; b=''; y=24
    for n,a,c,col in (('90% (t)',33.55,41.77,A),('95% (t)',32.59,42.73,G),('99% (t)',30.37,44.95,A),('95% (z)',33.27,42.05,'#8a95a1')):
        b+=t(94,y+5,n,T,13.5,'end')+ln(X(a),y,X(c),y,col,9,'stroke-linecap="round"')+t(X((a+c)/2),y+23,f'폭 {c-a:.2f}' if n!='99% (t)' else '폭 14.57',M,13); y+=42
    return svg(180,'신뢰수준별 구간의 폭. 90% 8.22, 95% 10.14, 99% 14.57, 정규분포를 쓴 95%는 8.79',ln(X(37.66),8,X(37.66),172,'#aab4c0',1.2,'stroke-dasharray="4 4"')+b).replace('폭 8.78','폭 8.79')
FG['lv3a']=fig(3,'계산은 네 번이면 끝납니다','10명, 평균 37.66, 표준편차 7.09에서 출발합니다.',
 row(box('흔들림 재기','2.24','7.09 ÷ √10','ruler'),box('t 분포표에서 찾기','2.262','10명일 때의 기준값','book'),box('둘을 곱하기','5.07','2.262 × 2.24','tool'),box('빼고 더하기','32.59~42.73','37.66 ∓ 5.07','ok','ok'))
 +two('눈금 위에 올려 보면',nl(),'더 확실하게 말하려면 더 넓어진다',ivs()),
 '맨 아래 회색 막대는 표준편차를 이미 안다고 가정했을 때(z)입니다. 모르는 것을 안다고 둔 만큼 좁게 나옵니다.')
FG['lv3b']=fig(3,'같은 95%, 다르게 읽는 두 사람','움직이는 것은 참값이 아니라 구간입니다.',
 '<div class="vz-two">'+box('“참값이 이 구간에 있을 확률이 95%”','','참값은 이미 정해져 있어 움직이지 않는다','no','no')+box('“이 방법을 100번 쓰면 약 95번은 참값을 품는다”','','구간을 만드는 방법에 붙은 숫자다','ok','ok')+'</div><div style="height:18px"></div>'
 +two('사람을 네 배로 늘리면 폭은 절반쯤',curve([(n,w) for n,w in ((5,17.61),(6,14.88),(8,11.85),(10,10.14),(15,7.85),(20,6.64),(30,5.29),(40,4.53),(60,3.66),(80,3.16))],'표본 수에 따른 95% 구간의 폭. 10명 10.14, 40명 4.53',[5,20,40,60,80],[(0,'0'),(5,'5'),(10,'10'),(15,'15'),(20,'20')],'표본 수 (명)',G,None,[(10,10.14,'10명 10.14',G,10,-6,'start'),(40,4.53,'40명 4.53',G,0,-14,'middle')]),
 '좁히는 방법은 세 가지',row(box('사람을 더 모은다','','폭은 √n에 반비례','people'),box('더 정밀하게 잰다','','흔들림이 줄어든다','ruler'),box('덜 확실하게 말한다','','99% → 90%','scale','pl')).replace('vz-row','vz-row na')),
 '표준편차 7.09를 그대로 두고 t 분포로 계산한 95% 구간의 폭입니다.')
def dots20():
    b=''.join(f'<circle cx="{40+(i%10)*37.5:.1f}" cy="{36+(i//10)*46}" r="14" fill="{R if i==13 else "#dbe2ea"}"/>' for i in range(20)); return svg(130,'하위집단 20개를 나타내는 점 중 하나가 빨갛다',b+t(210,122,'효과가 전혀 없어도 평균 하나는 빨갛게 뜬다',M,14))
FG['lv4a']=fig(4,'들여다볼수록 헛발견이 늘어난다','효과가 하나도 없는 자료를 여러 집단으로 쪼개 본 경우입니다.',
 two('집단 수에 따른 ‘하나 이상 걸릴’ 확률',curve([(k,1-.95**k) for k in range(1,41)],'들여다본 집단 수에 따라 하나 이상 유의할 확률. 5개 23%, 20개 64%, 40개 87%. 보정하면 5% 아래로 유지된다',[1,10,20,30,40],[(0,'0%'),(.25,'25%'),(.5,'50%'),(.75,'75%'),(1,'100%')],'들여다본 집단 수',R,lambda X,Y:ln(X(1),Y(.049),X(40),Y(.049),G,3)+t(X(40),Y(.049)-9,'보정하면 5% 아래',G,14,'end',700),[(5,.226,'5개 23%',R,12,8,'start'),(20,.6415,'20개 64%',R,12,16,'start')]),
 '20개를 보면 벌어지는 일',dots20()+'<div style="height:12px"></div>'+row(box('던지고 나서 과녁 그리기','','결과를 보고 집단을 고름','no','no'),box('과녁 먼저 그리기','','볼 집단을 미리 정함','ok','ok')).replace('vz-row','vz-two')),
 '한 번에 헛발견할 확률을 0.05로 두고, 집단끼리 서로 무관하다고 가정해 계산했습니다. 보정은 기준을 집단 수로 나누는 본페로니 방법입니다.')
FG['lv4b']=fig(4,'1,000명을 줄 세워 보면','병이 100명 중 1명꼴이고, 검사는 꽤 정확한 경우입니다.',
 row(box('검사받은 사람','1,000명','','people','pl'))+'<div class="vz-two"><div>'+row(box('실제 환자','10명','유병률 1%','heart'))+'<div class="vz-two">'+box('양성','9.9명','제대로 잡음',None,'ok')+box('음성','0.1명','놓침',None,'pl')+'</div></div><div>'+row(box('환자가 아닌 사람','990명','','person'))+'<div class="vz-two">'+box('양성','49.5명','거짓 양성',None,'no')+box('음성','940.5명','제대로 통과',None,'pl')+'</div></div></div><div style="height:18px"></div>'
 +'<h5 class="vz-sub">같은 검사라도 병이 흔할수록 양성을 믿을 수 있다</h5>'+hbars([('1,000명 중 1명',1.94,R,'2%'),('100명 중 1명',16.67,R,'17%'),('10명 중 1명',68.75,'#9b3fb5','69%'),('10명 중 3명',89.46,'#9b3fb5','89%')],'병이 얼마나 흔한지에 따른, 양성일 때 실제 환자일 확률. 2%, 17%, 69%, 89%',100),
 '막대는 양성이 나온 사람 가운데 실제 환자의 비율입니다. 민감도 99%, 특이도 95%로 두고 계산했습니다.')
def mini(k):
    P=[(70,45),(95,62),(60,75),(100,35),(80,85)];Q=[(250,95),(280,110),(265,75),(300,85),(240,115)];N=[(350,30),(370,42)]
    c=lambda p,col,s='':''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{col}" {s}/>' for x,y in p)
    if k==0: return c(P,B)+c(Q,G)+c(N,R)+t(85,125,'이름표 A',B,16)+t(270,148,'이름표 B',G,16)+t(355,72,'이름표 C',R,16)
    if k==1: return c(P+Q,'#9aa6b3')+c(N,R)+f'<ellipse cx="82" cy="60" rx="46" ry="46" fill="none" stroke="{M}" stroke-width="2" stroke-dasharray="6 5"/><ellipse cx="268" cy="96" rx="52" ry="42" fill="none" stroke="{M}" stroke-width="2" stroke-dasharray="6 5"/>'+t(340,16,'멀리 떨어진 무리',R,16)
    s='MKVLA?TSRE'; return ''.join(f'<rect x="{12+i*40}" y="55" width="36" height="42" rx="5" fill="{"#fdf3e1" if ch=="?" else "#eef2f6"}" stroke="{AM if ch=="?" else "#d5dbe2"}" stroke-width="2"/>'+t(30+i*40,83,ch,AM if ch=='?' else T,20,'middle',700) for i,ch in enumerate(s))+t(210,130,'가린 글자를 앞뒤로 맞힌다',AM,16)
def lrn(k,n,s): return '<div><h5>'+n+'</h5>'+svg(155,n+' 그림',mini(k))+f'<p class="ft" style="margin-top:4px;font-size:13.5px">{s}</p></div>'
FG['lv4c']=fig(4,'배우는 방식 세 가지','이름표가 있느냐 없느냐가 다릅니다.','<div class="vz-row" style="align-items:start">'+lrn(0,'이름표를 보고 배운다 (지도)','사람이 정답을 달아 줘야 한다. 실험으로 잰 것만 쓸 수 있어 양이 적다.')+lrn(1,'가까운 것끼리 묶는다 (비지도)','정답 없이도 따로 떨어진 무리가 눈에 띈다.')+lrn(2,'가리고 맞힌다 (자기지도)','가려진 글자가 곧 정답이라 사람이 달 필요가 없다.')+'</div>'
 +'<h5 class="vz-sub">정답표를 미리 만들 수 없는 이유</h5>'+row(box('바뀔 수 있는 자리','201곳','','ruler','pl'),box('한 자리만 바뀌면','3,819가지','201 × 19','dots'),box('두 자리가 함께 바뀌면','7,256,100가지','약 1,900배','dots','no')),
 '무리를 찾았다는 것은 “다르다”까지입니다. 위험한지는 실험으로 따로 확인합니다.')
FG['lv5a']=fig(5,'봉인 채점은 이렇게 합니다','시계를 과거로 돌려, 그때 알 수 있던 것만 AI에게 줍니다.',
 row(box('그때까지의 자료','','예: 2020년 2월까지','data'),box('AI가 예측','','위험해 보이는 순서로 줄 세우기','search'),box('답은 봉인','','그 뒤에 실제로 퍼진 변이','lock'),box('봉인 열고 채점','','상위 10%에 몇 개가 들었나','open','ok'))
 +'<div class="vz-two">'+box('답을 보고 채점','','학습한 자료로 다시 시험 → 점수가 부풀려진다','no','no')+box('봉인하고 채점','','처음 보는 자료로 시험 → 진짜 실력이 남는다','ok','ok')+'</div>'
 +'<h5 class="vz-sub" style="margin-top:20px">무엇을 보고 줄을 세우나 — 세 가지를 곱한 점수</h5>'
 +row(box('제 기능을 하나','','서열 적합도','heart'),box('항체가 닿는 자리인가','','항체 접근 자리','shield'),box('붙는 힘을 깨나','','결합 교란','link'),box('위험 점수','','셋 다 높아야 높다','num','ok'),op=True)
 +'<h5 class="vz-sub">기준을 더할수록 적중률이 오른다</h5>'
 +hbars([('① 하나만',18,'#d9a35c','18%',10,25),('① × ②',35,'#c17d20','35%',25,44),('① × ② × ③',55,AM,'55%',46,65)],'상위 10퍼센트 적중률. 하나만 쓰면 18퍼센트, 둘 35퍼센트, 셋 55퍼센트. 무작위 기준선은 10퍼센트',72,ref=(10,'무작위 10%')),
 '막대의 가는 선은 95% 구간입니다. 아래 모형의 처음 자료에서 나온 값이며, 어떤 연구의 성적도 아닙니다.')
LV=[('후보 찾기','search',3,'크게 줄어듦'),('구조 확보','cube',3,'크게 줄어듦'),('설계·최적화','tool',3,'크게 줄어듦'),('자료 정리·감시','data',3,'사람이 못 하던 일이 가능'),('임상 설계','map',2,'일부 줄어듦'),('임상 1상','person',2,'통과율이 높게 보고됨'),('임상 2·3상','people',0,'거의 그대로'),('제조·품질','box',3,'크게 줄어듦')]
def stack():
    names=['발굴','전임상','1상','2상','3상','허가'];cols=['#7f9cc4','#5f82b0','#7fbf9a','#d9a35c','#c9302c','#9aa6b3']
    b='';y=24
    for lab,v in (('지금 128개월',[18,24,14,24,36,12]),('AI 도입 106개월',[6,16,12,24,36,12])):
        x=10;b+=t(10,y-8,lab,T,14.5,'start',700)
        for n,m,c in zip(names,v,cols):
            w=400*m/128;b+=f'<rect x="{x:.1f}" y="{y}" width="{w-1.5:.1f}" height="34" fill="{c}"/>'+t(x+w/2,y+22,str(m),'#fff' if c in('#c9302c','#5f82b0') else T,13,'middle',700);x+=w
        y+=72
    x=10
    for n,c in zip(names,cols): b+=f'<rect x="{x}" y="{y-20}" width="12" height="12" fill="{c}"/>'+t(x+16,y-9,n,T,13,'start');x+=36+len(n)*13
    return svg(y,'개발 기간 막대. 지금 128개월에서 AI 도입 뒤 106개월. 2상 24개월과 3상 36개월은 그대로다',b)
FG['lv5b']=fig(5,'AI가 줄이는 자리 현황판','초록 막대가 많을수록 많이 줄어드는 단계입니다.',
 '<div class="vz-grid4">'+''.join(f'<div class="vz-box {"no" if l==0 else "pl"}">{ic(i)}<b>{n}</b><div class="vz-lv" aria-hidden="true">'+''.join(f'<i class="{"on" if j<l else ""}"></i>' for j in range(3))+f'</div><span>{s}</span></div>' for n,i,l,s in LV)+'</div>'
 +'<h5 class="vz-sub" style="margin-top:20px">앞쪽이 줄어도 2상·3상은 그대로다</h5>'+stack(),
 '숫자는 개월입니다. 22개월(약 17%)이 줄고, 가장 긴 3상 36개월은 남습니다. 아래 기간 모형과 같은 설명용 값입니다. 초록 막대는 아래 표의 내용을 세 등급으로 옮긴 것이고 측정값이 아닙니다.')
