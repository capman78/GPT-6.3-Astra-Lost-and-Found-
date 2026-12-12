def wake():
 global glitch,glow,ink,fade,flash
 # bars 1-4. a single slit opens and the current travels up the cloak
 t=b;fade=sm(t*3);glow=.56
 z=.58+.036*t+.45*ease(11,16,t)
 h=1300*z;y=540+80*z+7*sin(t*1.23)
 space(0,C,960,530,.32*ease(1,10,t))
 box(0,0,1920,1080,0,1-.89*ease(1,6,t))
 save();hh=1+610*ease(1.6,4.7,t)
 clip(0,540-hh,1920,2*hh)
 grid(960,510,123*z,.145*ease(1,8,t))
 for j in range(16):
  q=j*tau/16-pi*.5+t*.026
  X=960+cos(q)*470*z;Y=540+sin(q)*470*z
  line(X,Y,960+cos(q)*930*z,540+sin(q)*930*z,C,1,.18)
  if t>j:pin(X,Y,4+10*exp(-4*(t-j)),C)
 dial(960,540,446*z,.8*ease(2,7,t),C,-tm*4,48)
 if t>6:barwave(0,540,1920,370,C,192,.52*ease(6,8,t))
 for j in [-1,1]:tails(960+j*104*z,540-105*z,1010*z,350*z,68*j,5,C,.47,j)
 # back portrait rises out of shadow 
 sprite(8,960,y,h,ink=BLACK,rim=C,edge=2+2*pulse)
 save();clip(0,0,1920,1080*ease(8,13,t));sprite(8,960,y,h,a=.82);end()
 if 8<t<13:streak(960,1080*ease(8,13,t),740,C,.65)
 end()
 if t<4:streak(mix(-260,2180,sm(t/3.7)),540,1390,C,1-ease(2.3,4,t))
 line(960-960*eo(t/2),540,960+960*eo(t/2),540,C,2,1-ease(2,6,t))
 if t>=1:
  typein(78,88,(t-1)/3,'ASTRAL KERNEL // 6.3 READY',25,C,'b',0)
  for j in range(16):box(81+j*24,117,18,5,C,1 if t>j else .22)
  txt('A  /  '+str(int(t*4)).zfill(3),1834,91,24,W,'m',1,.7)
  if t>4:
   for j in [-1,1]:
    xx=960+876*j;line(xx,228,xx,916,C,1,.42)
    for k in range(9):box(xx-(2+2*j),228+k*86,6,2,W,.7)
    box(xx-3,228+688*(t/8%1),6,28,C)
  if t>=8:
   hl('L I S T E N I N G',960,984,21,W,'m',3,.5,sm((t-8)*3))
   for j in range(16):
    q=(j-7.5)*23;box(960+q,1005,12,6,C,.27+band[j%12]*.88)
 if t>=14:glitch=.6*(exp(-7*(t-14))+exp(-7*(t-15)))
 if t>15.55:flash=.46*ease(15.55,16,t)
def request():
 q=b-16
 global ink,glow,glitch
 if q>=8:
  y=660+12*sin(tm*1.8)
  q-=8;x=520-24*q
  space(7,I);ink=.79;glow=.055
  circle(480,558,489,K)
  for i in range(3):orbit(516,540,640+i*27,.21,C,-29-i*2,.7,.72,3)
  tails(x+87,448,980,260,3,6,K,.6,-1)
  if q>3.5:sprite(1,573+17*(q-4),536+8*cos(q*2),1117+8*q,-3,True,rim=K,edge=6)
  else:sprite(3,x+120,y,1260+q*35,-3,True,rim=K,edge=6)
  if q<4:
   txt('ASTRA    /    01',1160,347,23,K,'m')
   typein(1156,529,q/1.4,'交给我。',111,K,'v',0)
   star(1610,379,67*pop(q*1.9),R,q*18)
   line(1160,602,1670,602,K,2)
   txt('query   =   lost.star',1160,664,32,K,'m')
  else:
   m=q-4
   star(1390,538,177+25*sin(m*2),K,m*13)
   star(1390,538,103+19*pulse,C,m*13,1,2)
   brackets(1152,301,476,474,36,K,1,6)
   arc(1390,538,291,-90,360*cl(m/3.8),K,6)
   txt('SEARCH    //    '+str(int(cl(m/3.72)*100)).zfill(3)+'%',1380,894,26,K,'b',.5)
   cursor(1640-208*sm(m/3),800-225*sm(m/3),84,K)
   glitch=.35*ease(3,4,m)
  printmarks(K)
def sigline(x,y,w,amp,col,ph=0,a=1):
 p=[]
 for j in range(196):
  v=j/195;u=v*38+ph-tm*4
  q=amp*(.58*sin(u)+.24*cos(u*2.5)+.14*sin(u*5.3-b))*sin(pi*v)**2*(1+.43*sin(b*5+j*.04))
  p.append((x+v*w,y+q))
 poly(p,col,a,2,False)
def scan():
 global glitch,ink,glow,flash
 q=b-32
 if q<8:
  space(0,C,960,540,.45)
  grid(960,540,85+q*3,.13)
  printmarks(C,'02   /   SIGNAL','FFT   12 CH')
  for j in range(3):
   v=j-1
   if j<q+1:sigline(80,540+v*125*ease(1,5,q),1760,314*(.7+power),[R,W,C][j],j,.7)
  barwave(75,540,1770,465,C,212,.52)
  dial(960,540,218+21*pulse,.96,C,-b*4)
  circle(960,540,161,K)
  star(960,540,111+36*flick,C,q*17,1,3)
  for i in range(12):
   v=i*pi/6+q*.06
   r=244+band[i]*145
   pin(960+r*cos(v),540+r*sin(v),5+band[i]*6,W)
  if q>4:
   brackets(594,150,732,780,41,W,.87)
   txt('MATCH  /  %.2f'%power,960,989,24,C,'b',.5)
  cursor(1060+586*(1-eo(q/4)),630+174*(1-eo(q/4)),61)
 elif q<20:
  q-=8
  space(7,K);ink=.4;glow=.12
  for i in range(3):
   r=q-2*i
   if r<0:continue
   save(i*644,(1-eo(r*1.4))*1080)
   clip(0,0,632,1080)
   co=[C,I,R][i]
   box(0,0,632,1080,co)
   tx=['CODE','WAVE','MAP'][i]
   fit(tx,30,320,570,321,K)
   if i==0:rain(2,K,0,0,640,1080,.78)
   if i==1:barwave(0,450,640,550,K,96,.9)
   if i==2:dial(330,490,272,.82,K,-q*5)
   circle(312,742,392,K)
   idx=[9,2,11][i]
   sprite(idx,316+30*sin(tm+i),799+74*cos(i*3+tm),997+9*q+106*(1-eo((r%4)*1.6)),flip=i==0,rim=co,edge=5)
   box(34,40,118,49,K);txt('0'+str(i+1)+' /',52,76,36,co,'n')
   if q>6:box(0,916,632,89,K);hl(['运行','采样','定位'][i],316,978,45,co,'z',20)
   end()
  if q<4:
   typein(1580,527,q*.39,'FORK ( 3 )',48,W,'m')
   star(1580,362,59,R,q*32)
  glitch=.48*hit
 else:
  q-=20
  space(3,C,960,540,tm*3+q*q*.21,.085*q)
  grid(960,540,97+q*q,.075);glow=.38
  dial(960,540,431+83*pulse,1,C,-12*q)
  for j in range(8):
   a=j*pi*.25+.36*q
   r=(430+78*sin(j*2.7))*(1-ease(4,9,q))
   star(960+r*cos(a),540+r*sin(a),17+15*pulse,W,q*30)
  for j in range(3):
   dx=(j-1)*525*(1-ease(2*j,7.2,q))
   sprite(16,960+dx,538+25*sin(q+j),697+9*q,0,False,BLACK if j!=1 else -1,1-ease(6,8,q) if j!=1 else 1,C,3)
  if q>=8:
   box(0,0,1920,1080,BLACK,ease(8,10,q)*.84)
   if q<11:
    fit(str(11-int(q)),960,740,310+73*pulse,520,W,'n',.5)
    arc(960,540,327,-90,360*(q%1),C,8)
   else:star(960,540,86+744*(q-11)**6,W,q*22,1,5)
  glow=.47;glitch=hit*.32;flash=.88*ease(11.79,12,q)
def bigtitle(q):
 global ink,glow,glitch
 ink=.66;glow=.075
 space(7,I)
 x=960+22*sin(q);y=595+25*sin(q*1.6)
 save(960,540,1+hit*.102+.044*(q%4),-6)
 box(-1380,-330,2760,660,BLACK)
 for j in range(11):line(-1370,341+j*10,1300,341+j*10,BLACK,1+j*.35)
 for j in (-1,1):star(720*j,-392,61,K,34*q)
 if q<4:
  fit('LOST',-865-120*(1-eo(2*q)),298,1720,750,C,'h')
 else:
  fit('FOUND',-875+190*(1-eo(2*(q-4))),298,1750,750,C,'h')
 end()
 tails(x,445,1220,394,-5,8,K,1.4)
 idx=2 if q<2 else 0 if q<4 else 1 if q<6 else 3
 sprite(idx,x,y+31,1430+119*pulse,-6+4*sin(.8*q),q>=4,rim=K,edge=7)
 save(1294,876,1,-6)
 box(-16,-57,506,90,R);fit('LOST & FOUND',7,12,459,75,K,'i');end()
 txt('XdrianGM    /    MUSIC',115,1005,27,BLACK,'b')
 txt('ASTRA    +    06.3',1811,103,26,BLACK,'b',1)
 glitch=hit*.28
def graph(x,y,r,t,co=C,ratio=.78):
 rng=seed(33);pts=[]
 for j in range(31):
  a=j*2.4+t*.36
  w=r*sqrt(j/31)
  u=w*cos(a);v=w*sin(a);z=rng.uniform(-1,1)
  pts.append((x+u,y+(v*ratio+z*40)*cos(t*.21)+r*z*.43*sin(t*.21)))
 for j,(u,v) in enumerate(pts):
  if j:
   xx,yy=pts[(j-1)//2];line(u,v,xx,yy,co,1,.51)
   if j>3:
    xx,yy=pts[j-3];line(u,v,xx,yy,co,1,.25)
 for j,(u,v) in enumerate(pts):
  if j%6==1:pin(u,v,10+6*pulse,R if j==19 else co,hex(j+12))
  else:circle(u,v,4,W)
 k=int(b*2)%28;u,v=pts[k]
 star(u,v,32,I,b*8,1,6)
def systems():
 global ink,glow,glitch,flash
 q=b-72;seg=int(q/8);t=q%8
 glow=.31;glitch=.14*hit
 lco=[C,R,C,I][seg]
 space(0,lco,1050,540,.29)
 grid(960+18*sin(tm),540,102,.133,lco)
 if seg==1:
  barwave(0,540,1920,690,R,186,.59)
  for j in range(5):sigline(0,530+40*j,1920,371,R,j,.52)
  for j in [-1,1]:
   save();clip(0 if j<0 else 964,0,956,1080)
   sprite(2,895+522*j+j*56*sin(t*.5),636,1314+t*14,0,j==-1,rim=R,edge=7)
   end()
  box(902,0,116,1080,R,.31)
  dial(960,528,236,1,I,b*2)
  for j in range(12):
   deg=j*pi/6;v=166+float(band[j])*125
   line(960+136*cos(deg),528+136*sin(deg),960+v*cos(deg),528+v*sin(deg),W,9)
  star(960,528,79+35*kick,W,q*17,1,6)
  txt('%.2f Hz'%(float(band.argmax()+1)*12.5),960,877,26,W,'m',.5)
  printmarks(W,'02    AUDIO','12 BANDS   /   STEREO')
 elif seg==2:
  w=444
  for i in range(3):
   x=113+i*593;y=210+36*cos(t*1.25+i)-87*(1-eo((t-i*.29)*1.6))
   box(x,y,w,606,K,.94);box(x,y,w,606,C,.95,2)
   textbar(x,y,w,'03  /  '+['NOTE_01.md','TRACE_02.wav','SKY_03.svg'][i])
   for j in range(6):
    box(x+36,y+72+j*17,seed(j+i*3).randint(130,358),6,W,.32)
   if i==0:
    sprite(11,x+227,y+362,344,rim=C)
   elif i==1:barwave(x+17,y+331,410,232,C,61,.9)
   else:graph(x+213,y+352,191,t)
   line(x+28,y+544,x+414,y+544,C,1,.65)
   txt(['STAR','440 Hz','x: 06   y: 03'][i],x+38,y+584,25,I,'m')
   if i<2:
    line(x+w,y+343,x+w+149,y+343,C,3)
    star(x+w+149*((b*.63)%1),y+343,18,W,0,1,4)
  if t>3.9:
   x=101+1453*sm((t-4)/3)
   box(x,124,5,826,C);streak(x,512,305)
   txt('ALIGN  /  '+str(int(cl((t-4)/3)*100)).zfill(3)+'%',960,972,29,C,'b',.5)
  printmarks(W,'03    CONTEXT','CROSS-REFERENCE')
 else:
  graph(1283,538,555,t*.7)
  tails(630,607,1200,210,-14,5,C,.8,-1)
  sprite(11,448+28*t,647+15*sin(t),1266+t*27,-3,True,rim=C,edge=4)
  if t>2:
   box(1180,842,529,85,C);fit('TRACE  /  STAR',1208,905,464,69,K,'n')
  printmarks(W,'04    ROUTE','GRAPH   /   31')
  if t>6:glitch=.4*pulse
def dive():
 global ink,glitch,glow,flash,fade
 q=b-104
 if q<8:
  space(7,BLACK);glow=.1;ink=.56
  n=3 if q<2 or q>=6 else 5
  m=1 if q<2 else 2 if q<4 or q>=6 else 3
  for j in range(n*m):
   x0=j%n*1920/n;y0=j//n*1080/m
   save(x0,y0)
   w=1920/n;h=1080/m;clip(4,4,w-8,h-8)
   co=[C,R,I,K][(j+int(b/2))%4];box(0,0,w,h,co)
   h1=max(h*1.26,w*1.22)*(1+.13*pulse)
   sprite([0,1,3,2,10,9,11][(j+int(q))%7],w*.5+32*sin(q+j),h*.61,h1,-5*sin(j+q),j%2==0,BLACK if (j+int(q))%4==0 else -1,rim=K)
   end()
  glitch=.23*hit
 elif q<16:
  q-=8
  space(3,R if q>4 else C,960,540,3*q+q*q,-q*.4)
  for j in range(6):
   a=j*pi/3+tm*.9;r=880*(1-sm(q/6))
   if r>12:sprite(16,960+r*cos(a),540+r*sin(a),386+j*26,30*sin(a),ink=BLACK,rim=C)
  sprite(16,960,540,241+q**2*18,0,rim=I)
  star(960,540-(241+q**2*18)*.11,52+q*3,C,b*11,1,5)
  glitch=hit*.33;flash=.6*ease(7.7,8,q)
 else:
  q-=16
  space(8);ink=.47;glow=.18
  rain(1.4,R,alpha=.25)
  if q<4:
   save();clip(0,145,1920,790)
   sprite(3,963,750,2556+q*135,-6,rim=R,edge=10)
   end()
   box(0,134,1920,12,R);box(0,935,1920,12,R)
   star(940,498,38+44*pulse,R,tm*18,1,6)
   printmarks(R,'SIGNAL   /   404','!   LOST')
  else:
   fit('LOST',960,759,1450-59*q,650,R,'h',.5,1-sm((q-5)/2))
   star(960,540,110*(1-sm((q-4)/3.2)),I,b*33)
   line(0,540,1920,540,C,4,1-ease(6,8,q))
  glitch=.42*pulse+.12+.39*ease(4,7,q)
  fade=1-ease(6,7.8,q)

