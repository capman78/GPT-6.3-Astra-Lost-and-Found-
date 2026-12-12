def drift():
 global ink,glow,glitch,fade
 q=b-128;fade=sm(q*.6);glow=.4
 space(2,0x648bfd,960,683,0,.033*sin(q*.29))
 motes(W,75,.73,.32)
 if q<8:
  h=572-20*q
  x=834+26*q;y=558+58*sin(q/3)+8*cos(q*1.23)
  sprite(7,x,y,h,9-3.9*q,rim=C,edge=1.8)
  for i in range(6):oval(x,898,252+q*18+i*58,15+i*7,C,.35-i*.043,1,.5)
  if q>=2:
   typein(1398,434,(q-2)/2.6,'还在吗？',55,I,'v')
   cursor(1398,459+sin(q)*9,44)
 else:
  q-=8
  x=617-21*q;y=676+6*sin(q*2)
  cv.drawRect(s.Rect.MakeWH(1920,1080),grad(0,0,1920,0,K,K,.75,.14))
  tails(434,441,723,224,0,5,C,.42,-1)
  sprite(2 if q<4 else 3,x,y,1387+q*12,5-q,True,rim=I,edge=2)
  if q>1:
   typein(1456,532,(q-1)*.74,'在。',95,W,'v',.5,q<4)
   star(1593,486,21+9*pulse,C,q*6,1,4)
  if q>4:typein(1404,648,(q-4)/2.22,'我还有三个办法。',43,I,'v')
  if q>7.5:glitch=sm((q-7.5)*2)*.34
def sunburst(x,y,c,rot,amt=25,alpha=1):
 save(x,y,1,rot)
 for j in range(amt):
  a=j*tau/amt
  poly([(0,0),(2360*cos(a),2360*sin(a)),(2360*cos(a+2.7/amt),2360*sin(a+2.7/amt))],c,alpha)
 end()
def shout(x,y,s1,z,col=I,fg=K,rot=0,sh=K):
 save(x,y,1,rot)
 w=font('z',z).measureText(s1)+z*.94
 h=z*1.59
 for d,co in [(12,sh),(0,col)]:
  box(d-w/2,d-h/2,w,h,co)
  box(d-w/2,d-h/2,w,h,K,1,4)
 txt(s1,0,z*.325,z,fg,'z',.5);end()
def gags():
 global ink,glitch,glow,flash
 q=b-144;glow=.06;ink=.74
 if q<8:
  space(7,I);grid(960,540,90,.16,K)
  for j in range(8):
   xx=(j*437-160*q)%2520-650
   y=60+132*j
   txt(('?    /   +   !    '*6),xx-1450,y,107,C if j%2 else K,'i',0,.22)
  circle(916,566,460,R);dial(916,566,485,1,K,q*4,42)
  idx=11 if q<2 else 10 if q<4 else 12
  sprite(idx,931+24*sin(q*1.57),675+35*cos(q*pi),1238+81*pulse,3*sin(q*3),False,rim=K,edge=8)
  for j,label in enumerate(['A    工程师','B    脱口秀','C    小游戏']):
   t=q-j*2-.3
   if t>0:
    save([360,1540,1482][j],[291,471,769][j],pop(t*1.5),[-9,7,-7][j])
    shout(0,0,label,62,[C,Y,W][j]);end()
  if q>4:star(662,490,40+27*pulse,W,q*11,1,4)
  if q>6:cursor(1277-839*sm(q-6),786-477*sm(q-6),113,I)
  glitch=.36*ease(7.76,8,q)
 elif q<16:
  q-=8;space(7,0x003c54)
  grid(976,520,72,.25)
  printmarks(W,'PLAN A   /   PROTOTYPE','01      02      03')
  save(523,546,eo(1.8*q),-4)
  dial(0,0,326,.9,C,tm*12,72)
  for j in range(3):orbit(0,0,315,.27,W,q*8+j*60,1,.87,3)
  star(0,0,114+28*flick,I,q*14,1,3)
  for j in [-1,1]:
   line(j*383,-348,j*383,348,C,2)
   for m in [1,-1]:line(j*362,350*m,j*405,350*m,C,3)
  end()
  txt('01',156,209,125,C,'n');hl('引力捕星器',527,993,56,W,'z',11)
  sprite(13,1454-15*q,649+19*cos(q*3),1153+65*pulse,-4*sin(q*1.6),False,rim=K,edge=8)
  if q>3:
   save(584,518,pop((q-3)*2.2),-10)
   shout(0,-49,'预算',57,K,W,0,R)
   shout(0,63,'三个太阳系',85,Y,K,0,R)
   end()
  if q>5.55:
   save(594,673,pop((q-5.55)*3),14)
   shout(0,0,'经费不足',74,R,W)
   end()
   cursor(806,702+18*pulse,100,I)
 elif q<24:
  q-=16
  space(7,Y);sunburst(462,564,I,q*4,23,.8)
  rain(.6,K,alpha=.29)
  printmarks(K,'PLAN B   /   OPEN MIC','01      02      03')
  idx=12 if q<3.84 else 14
  sprite(idx,549-10*q,678+38*cos(q*3.14),1146+52*pulse+96*int(q>3.84),5*sin(q*2),True,rim=K,edge=9)
  save(1416,456,pop((q+.01)*1.87),-5)
  shout(0,-83,'客服让我先给',61,I,K)
  for j in range(5):
   star((j-2)*109,53,(52+8*pulse)*pop((q-.4-.25*j)*3),K,11)
  shout(0,196,'五星好评。',87,K,I,3,R)
  end()
  if q>=3.84:
   box(0,0,1920,1080,R,.31)
   save(1302,753,pop((q-3.84)*2.5),6)
   shout(0,0,'我连一颗都没有！',84,R,W)
   end()
   for j in range(3):
    txt('!',154+j*86,358+24*sin(q*4+j),182+24*pulse,K,'i')
   glitch=.26*exp(-4*(q-3.84))
 else:
  q-=24
  space(7,C);grid(960,540,68,.22,K)
  rain(1,K,alpha=.75)
  printmarks(K,'PLAN C   /   ARCADE','01      02      03')
  save(610,535,1+.05*hit,4*sin(q))
  box(-448,-348,896,716,K)
  box(-422,-323,844,665,C,1,3)
  fit('STAR',-345,-29,693,337,I,'h')
  fit('DASH',-345,222,693,297,R,'h')
  if q%1>.15:hl('PRESS START',0,298,26,C,'b',6)
  end()
  sprite(15,1498+27*cos(q*2),662+27*sin(q*pi),1145+55*pulse,4*sin(q*1.5),False,rim=K,edge=8)
  if q>3.8:shout(1280,801,'那就自己捡！',62,Y,K,-8)
  cursor(830-159*sm((q-3)/3.5),926-81*sm((q-3)/3.5),99,I)
  glitch=.49*ease(7.5,8,q)
  flash=.71*ease(7.88,8,q)
# Hand-keyed pixel character with a six-pose stepping cycle
pxhead=[
'...b.........b...',
'...bb..bbb..bb...',
'..bibbbwwwbbbbi..',
'..bibbwwwwwwbib..',
'..bbwwwwwwwwwbb..',
'..bwwwwwwwwwwwb..',
'.bwwwsswwwwwwwb..',
'.bwswwwswbwwwswb.',
'.bwbcbwsbiiwbiib.',
'.bwbcbsbiibibib..',
'..bsbwsiiibibib..',
'.bwwbsbiiiiiiib..',
'.bbbwbbbiiiiib...',
'...bb..bbbbbb....']
pxstep=[
['..bbb.bbb.','..bwb..bsb','bbbib..bib','bwwb...bwb','bbbb...bbb'],
['..bbbbb...','.bssbib...','bwwbbwb...','bbb.bwb...','....bbb...'],
['...bbbb...','...bsib...','..bbbib...','..bwbwb...','..bbbbbb..'],
['..bbbbb...','..bibbib..','..bwb.bwb.','..bwb..bbb','..bbb.....'],
['..bbbbbb..','..bsbbwb..','.bwb.bbb..','bwb.......','bbb.......'],
['..bbbbbb..','..bsbbibb.','.bsb..bwb.','bwb...bbb.','bbb.......']]
@cache(90)
def pixpath(pic,c):
 p=s.Path()
 for j,row in enumerate(pic):
  for i,ch in enumerate(row):
   if ch==c:p.addRect(s.Rect.MakeXYWH(i,j,1.03,1.03))
 return p
def pixels(pic,x,y,px,palette):
 save(x,y,px)
 for k,co in palette.items():cv.drawPath(pixpath(tuple(pic),k),s.Paint(Color=rgba(co)))
 end()
def pixhero(x,y,p,ph,jump):
 pal={'b':K,'w':W,'i':I,'c':C,'s':0x77a6c3}
 j=int(ph*6)%6
 if jump:j=0
 yo=int(1.4*cos(j*2.095)) if not jump else 0
 save(x,y,p)
 for i in range(13):
  v=.24*i+sin(i*.65+ph*10)
  box(-3-i,int(-8-v),1.1,1.4,C)
  if i>3:box(-6-i,int(-11+v),1.1,1.2,W)
 pixels(pxstep[j],-5,-5,1,pal)
 pixels(['...bbibiibbb.','..bwbbcbwwbib','.bibbwibbbbb.','.bbbbiibb....','..bbwbbwwb...', '.bwbbssbbwb..','bbbwbbbbbbbb.'],-6,-11+yo,1,pal)
 pixels(pxhead,-8,-23+yo,1,pal);end()
pstar=['....w....','...wyw...','...wyw...','.wwyyyww.','wyyyiyyyw','.wwyyyww.','...wyw...','...wyw...','....w....']
def pickup(x,y,p):
 halo(x,y,p*10,Y,.5)
 pixels(pstar,x-4.5*p,y-4.5*p,p,{'w':W,'y':Y,'i':I})
def arcade():
 global ink,glow,glitch,flash
 q=b-176;ink=.25;glow=.23
 if q<24:
  space(4,C if q<12 else R,960,674,q*.78)
  r=q%4
  jump=cl((r-.78)/2.35)
  height=4*jump*(1-jump)*(331+44*(int(q/4)%2))
  x=427+46*sin(q*.61)+ease(19,24,q)*463
  y=858-height
  # the scrolling track and parallax stripe
  circle(1395,363,171,Y)
  for j in range(9):box(1214,372+j*20,360,6+j,0x181131)
  motes(W,70,.7,1.6)
  trails(1890,504,.54,C,27,-1)
  for i in range(3):
   xx=2050-(q*(204+i*51)+812*i)%2590
   box(xx,739,216,78,BLACK);box(xx,739,216,78,R if i%2 else C,1,3)
   txt(['+1','>>>','RUN'][i],xx+108,800,59,C,'b',.5)
  box(0,858,1920,222,0x0a0825)
  for i in range(21):
   xx=i*102-(q*525)%102
   box(xx,858,98,34,0x4156bd);box(xx,858,98,9,C)
   box(xx+8,871,86,8,0x836ad3)
   box(xx,907,8,113,C,.24)
  barwave(0,1050,1920,152,C,180,.54,0)
  for i in range(6):
   dt=q-(4*i+2)
   xx=x-dt*510
   if -450<xx<2250:
    for j in range(3):
     xp=xx-138+92*j
     for l in range(6):box(xp+l*7,858-19*(l+1),88-14*l,19*(l+1),R);box(xp+l*7,855-19*(l+1),88-14*l,8,I)
    yy=414-44*(i%2)
    if dt<0:pickup(xx,yy,11+pulse*2)
    elif dt<1.3:
     txt('+ 100',xx+440*dt+136,yy-159*dt-86,66,Y,'b',.5,1-sm(dt/1.28))
     for j in range(13):
      a=tau*j/13
      box(xx+425*dt+cos(a)*dt*268,yy+sin(a)*dt*268,13,13,W,1-sm(dt/1.3))
  pixhero(x,y,10,q,jump>0 and jump<1)
  # score HUD
  box(51,51,494,80,K);box(51,51,494,80,C,1,3)
  txt('P1  ASTRA',80,107,43,I,'b')
  for i in range(3):star(378+i*56,91,22,R)
  txt(('%06d'%(int((q+2)//4)*100)),1834,111,63,W,'b',1)
  if q<2:fit('GO!',960,536,502+88*pulse,421,W,'i',.5,1-sm(q/2))
  elif 10<q<12 or 18<q<20:
   save(985,297,1+.07*pulse,-7);shout(0,0,str(int((q+2)//4))+'  COMBO',64,Y,K);end()
  if q>22:glitch=.25*ease(22,24,q)
 elif q<28:
  q-=24;space(7,R)
  sunburst(1324,552,K,q*4,29,.95)
  sprite(14,1381,668+22*sin(8*q),1264+99*pulse,4*sin(q*6),rim=W,edge=8)
  save(492,518,pop((q+.01)*2.6),-6)
  box(-398,-295,796,590,BLACK);box(-377,-275,754,547,I,1,4)
  fit('ERROR',-324,-24,640,235,R,'h');txt('捡到的全是像素',0,103,68,I,'z',.5)
  txt('STAR  !=  PIXEL',0,209,32,C,'m',.5)
  end()
  glitch=.4*hit
 else:
  q-=28;space(6,C,960,540,tm*5)
  star(956,540,204*(1-sm(q/3)),C,q*90,1,5)
  for j in range(33):
   a=j*2.398
   rr=(240+23*j)*sm(q/3)
   box(960+rr*cos(a),521+rr*sin(a),24+16*pulse,24+16*pulse,W,1-sm(q/4))
  if q<2:shout(960,556,'换我上。',88,I,K,-5,R)
  else:
   save();clip(0,205,1920,670)
   sprite(3,910,844,2870+329*(q-2),5,True,rim=C,edge=11);end()
   trails(1840,534,.58,C,33,-1)
  flash=ease(3.76,4,q)*.9

