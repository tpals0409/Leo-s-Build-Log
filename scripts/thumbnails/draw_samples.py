from iso import *
import math
# 캐시와 배치: 디스크 묶음 + 시계
s=Scene(cx=700,cy=650,k=1.6)
s.shadow(40,40,330,120)
for i,c in enumerate(['steel','sand','steel']):
    s.cyl(0,0,i*58,170,44,c,order=i)
cx_,cy_ = s.p(330,-60,0)
r=95; rx,ry=r*C*math.sqrt(2)*s.k,r*S*math.sqrt(2)*s.k
tx,ty=s.p(330,-60,70)
hands=f'<line x1="{tx:.1f}" y1="{ty:.1f}" x2="{tx-rx*.45:.1f}" y2="{ty-ry*.15:.1f}" stroke="#3A3734" stroke-width="20" stroke-linecap="round"/><line x1="{tx:.1f}" y1="{ty:.1f}" x2="{tx+rx*.62:.1f}" y2="{ty-ry*.55:.1f}" stroke="#F28A3A" stroke-width="17" stroke-linecap="round"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="16" fill="#3A3734"/>'
s.shadow(330,-60,150,55)
s.cyl(330,-60,0,r,70,'cream',top='#FFFFFF',order=10,extra=hands)
open('thumbs-svg/finch-llm-cost-cache-batch.svg','w').write(s.svg())
# CI 가드레일: 컨베이어 + 차단봉
s=Scene(cx=740,cy=440,k=1.45)
s.shadow(260,120,470,140)
s.box(-60,40,0,620,170,46,'charcoal',order=0)
s.box(-60,40,46,620,170,6,'#5A5754',order=1)
s.box(40,85,52,90,90,90,'sand',order=2)
s.box(200,85,52,90,90,90,'sand',order=3)
s.box(470,-40,0,46,46,230,'cream',order=4)
s.box(470+8,-40+60,200,34,230,24,'paper',order=5)
s.box(470+8,-40+60+230,200,34,70,24,'brand',order=6)
open('thumbs-svg/cicd-ai-guardrails.svg','w').write(s.svg())
# 플랫폼 이전: 옛 판에서 새 판으로 옮기는 블록
s=Scene(cx=690,cy=560,k=1.3)
s.shadow(-180,120,250,90); s.shadow(220,-100,280,100)
s.box(-320,40,0,260,240,30,'sand',order=0)
s.box(-290,80,30,80,80,80,'cream',order=1)
s.box(100,-260,0,280,260,30,'steel',order=2)
for i,(x,y,z) in enumerate([(130,-220,30),(230,-220,30),(130,-120,30),(230,-120,30),(180,-170,110)]):
    s.box(x,y,z,80,80,80,'cream' if i<4 else 'sage',order=3+i)
s.box(-60,-60,150,80,80,80,'brand',order=20)
open('thumbs-svg/baekjoon-gone.svg','w').write(s.svg())
