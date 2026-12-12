def runner(x,y,h,phase,ink=-1,rim=C):
 f=int(phase*8)%8
 p=[10,13,13,-6,-16,14,13,-6][f]
 u=[-2,1,1,1,-14,-3,-1,2][f]
 sprite(20+f,x+u*h/432,y+(p/432-.5)*h,h,rim=rim,edge=3*h/700,ink=ink)
def road(t,col,black):
 a=970
 box(-320,a,2580,450,K)
 line(-480,a,2540,a,col,5)
 for j in range(-3,18):
  x=j*181-(t*1246)%181
  poly([(x,a+14),(x+56,a+14),(x-79,a+154),(x-272,a+154)],col,.44)
 if black:line(-450,a+53,2350,a+53,C,3,.74)
def chase():
 global ink,glow,glitch,flash
 q=b-208
 phase=q*1.25
 if q<16:
  if q<8:
   space(4,C,960,596,q*2+.4,-.055)
   glow=.22
   x=302+q*103;h=572+31*q
   save(960,540,1+hit*.07,-3.1);cv.translate(-960,-540)
   circle(1454,448,355,C,.93)
   for j in range(7):arc(1454,448,371+j*17,-q*32+j*20,186-14*j,W,2)
   for j in range(4):
    xx=(j*790-q*460)%3160-861
    txt(str(4-j).zfill(2),xx,804,713,C,'n',0,.15)
   road(q,C,False)
   for i in range(2,0,-1):runner(x-i*244,969,h,phase-.14*i,BLACK,[C,R][i-1])
   tails(x+60,951-.83*h,1021,214,-3,5,C,1.22,-1)
   runner(x,969,h,phase)
   end()
   trails(1920,479,1,W,62,-1)
   printmarks(I,'UNLOCK    /    REALTIME','1P  >  ASTRA')
  else:
   u=q-8;ink=.65;glow=.038
   space(7,I if u<4 else C);sunburst(1908,479,K,0,61,.12)
   save(960,540,1,-8);cv.translate(-960,-540)
   box(-160,133,2250,747,K)
   for i in range(4):
    fit(['FIND','THAT','ONE','STAR'][i],(i*1650-u*848+182)%6600-1430,804,1580,779,R if u>=4 else C,'h')
   road(q,K,True)
   h=787+47*pulse
   x=933+231*sin(q*.88)
   tails(x+139,240,1144,245,9,8,K,1.2,-1)
   runner(x-26,969,h,phase,K,R)
   runner(x,969,h,phase,-1,K)
   end()
   trails(1815,540,.79,I,72,-1)
   if u>=4:
    for i in range(3):star(1622+i*72,640-41*i,48+16*pulse,K,q*12)
  if q>15.5:glitch=.35*ease(15.5,16,q)
 elif q<24:
  u=q-16
  space(6,C,1725,236,u*5,-.31)
  p=sm(u/8);x=313+1380*p;y=786-554*p-62*sin(pi*p)
  for j in range(9):orbit(1700,224,170+j*61,.65,C,-u*8+j*13,1,.28)
  star(1700,224,148+29*flick,W,12*q,1,5);streak(1700,224,694)
  trails(1985,509,1,C,112,-1)
  save(x,y,.58+.38*sin(p*pi),-26+27*p)
  tails(128,-173,1490,286,1,6,C,1.5,-1)
  for j in range(3,0,-1):sprite(6,-95*j,3*j,776,flip=True,ink=BLACK,rim=C,edge=3,a=.68/j)
  sprite(6,0,0,776,flip=True,rim=W,edge=4);end()
  motes(C,145,.84,-4,True)
  flash=ease(6.1,8,u)*.78
 else:
  u=q-24
  space(5,0x536eff,960,540,tm*3)
  glow=.47
  if u<4:
   save(960,540,1+hit*.18,-14*u)
   for j in range(7):
    p=(j+u*1.6)%7/7
    r=155+1176*p*p
    a=j*2.398+u
    save(0,0,1,a*57);box(-r,-r,r*2,r*2,C,.85,3);end()
   sprite(7,0,0,516+u*141,36,rim=C,edge=3)
   end()
  else:
   a=u-4;z=1+eo(a/4)
   for j in range(6):sigline(0,551+j*11,1920,204+(5-j)*45,C,.55*j,.62)
   sprite(1,1226+11*a,559+9*sin(a*2),1156+19*a,-4,rim=C)
   star(709,659-87*a,75+42*pulse,I,b*11,1,4)
   cursor(91+579*sm(a/3.9),999-614*sm(a/3.9),118,W)
   streak(709,659-87*a,519,C,.81)
   glitch=.32*ease(2,4,a);flash=.84*ease(3.67,4,a)
def cosmos(x,y,r,t,col=C,load=1,chaos=0):
 # fibonacci lattice on a rotating sphere, pinhole projection
 save(x,y,1,t*12)
 n=139;points=[]
 a=.43*t
 for j in range(n):
  h=1-2*(j+.5)/n
  q=j*2.39996323
  w=sqrt(1-h*h)
  px=w*cos(q+t);pz=w*sin(q+t);py=h*cos(a)-pz*sin(a);pz=pz*cos(a)+h*sin(a)
  d=3.1/(3.3+pz)
  r0=r*d*(1+chaos*.19*cos(7*q+t*3))
  points.append((r0*px,r0*py,d))
 nmax=int(n*cl(load))
 for j in range(nmax):
  px,py,d=points[j]
  for dk in [8,13]:
   if j>=dk:
    u,v,_=points[j-dk];line(px,py,u,v,col,max(.75,1.6*d),.38*d*d)
  if j%13==0:star(px,py,10*d+7*pulse,col,0,.84,4)
  elif j%7==0:circle(px,py,6*d,W,.8,1.5)
  else:circle(px,py,2.72*d,W,cl(d))
 end()
def rewind():
 global ink,glow,flash,fade
 q=b-240;fade=.14+.86*ease(0,1,q)
 space(1,C,960,540,.26)
 # One line dissolves into a vertex on a rotating celestial globe.
 d=sm(q/9.5)
 z=exp(3.55*(1-d))
 grid(960,540,97*z,.095)
 box(0,0,1920,1080,K,.94*(1-sm(q/7.5)))
 if q<10:
  save(960,540,z/10)
  box(-208,-54,416,109,K,.84)
  txt('return',-174,13,35,C,'m')
  txt('lost.star',-32,13,35,I,'m')
  if b%1<.58:box(147,-16,17,33,C)
  line(-187,39,184,39,C,.96)
  if q>1:
   for j in range(-4,5):
    if j:
     txt(['let key = null','const sky = await listen()','while (signal) {','  if (match) {','', '  }','  step()','}','retry()'][j+4],-172,13+j*57,30,C,'m',0,sm((q-1.6)/2)*.29)
  end()
 if q>2:
  cosmos(960,540,371*z,q*.21,C,sm((q-2)/7))
  star(960,540,14+12*sm((q-6)/3),I,10*q,sm((q-3)/7),6)
 if q>6:
  for j in range(3):orbit(960,540,466+j*67,.18+j*.075,C,q*(j+2)+j*54,.62,.66*sm((q-6)/3))
 if q>9.5:
  t=q-9.5
  sprite(16,960,540,524*eo(t/1.5)+32*sin(t),rim=C)
  for j,(tx,ty,tx1) in enumerate([(348,324,'推理收敛'),(1516,524,'工具调用'),(431,770,'上下文对齐')]):
   if t>1.1*j:
    pin(tx,ty,13+4*pulse,C)
    typein(tx+35,ty+11,(t-j*1.1)*1.46,tx1,32,W,'z',0,False)
    line(tx,ty+30,tx+201,ty+30,C,1)
    line(tx,ty+30,960,540,C,1,.24)
 if q>13:
  r=sm((q-13)/3)
  for j in range(21):
   x=960+(j-10)*409*(1-r)
   line(x,0,960,540,C,1+5*r,r)
   line(x,1080,960,540,C,1+5*r,r)
  halo(960,540,785*r,C,.8*r)
  flash=.94*ease(15.45,16,q)
def wing(x,y,t,k=1,col=C,op=1):
 # each feather pivots from the shoulder and responds with a phase delay
 for sign in [-1,1]:
  save(x,y,sign*k,0,k)
  for j in range(24):
   p=j/23
   l=(1025-354*p+81*sin(9*p+tm*1.9))*op
   v=(.34+.66*op)
   aa=-.53+1.26*p+.21*sin(t*1.9-1.7*p)+.09*kick+.8*(1-op)
   save(0,0,1,aa*57)
   w=(114+127*p)*v
   pa=s.Path().moveTo(0,0).cubicTo(l*.32,-w*.95,l*.65,w*.48,l,(-.65+.92*p)*w).quadTo(l*.52,w*.38,0,0).close()
   color=[col,W,col,B,col,R][j%6]
   path(pa,color,op*(.26 if j%3 else .62))
   path(pa,color,.98,1.85)
   z=(t*.35+j*.241)%1
   if j%2==0:star(l,(-.65+.92*p)*w,13+12*pulse,color,j*6,op,4)
   end()
  end()
def collapse(t,q,fall=False):
 rng=seed(93)
 for j in range(164):
  ph=j*2.399-t*.41
  s=(rng.random()+t*.27)%1
  if fall:s=1-s
  r=45+1130*s*s
  u=ph+r*.002
  x=960+r*cos(u);y=540+r*.65*sin(u)
  if not -30<x<1940 or not -40<y<1120:continue
  w=2+10*s
  if j%10==0:star(x,y,w*2,W,ph*22,.86,3)
  else:line(x,y,x+(s+.1)*cos(u+.45)*w*(4+q),y+(s+.1)*sin(u+.45)*w*(4+q),[C,R,I][j%3],2.6*s+1,cl(.28+s))
def supernova():
 global glow,ink,glitch,flash
 q=b-256;sec=int(q/8);t=q%8
 co=[C,0x7b55ff,C,R,C,I][sec]
 glow=.4
 if sec==0:
  space(5,C,960,540,q*3,.2*q)
  r=478+93*pulse
  cosmos(960,540,r,tm*1.2,C,1,.95)
  for j in range(6):orbit(960,540,460+71*j,.32+.11*sin(t),W,j*30+tm*22,.7,.62)
  collapse(q,5,True)
  h=1011-263*eo(t/6)+49*pulse
  a=min(3,int(t/2))
  if t>4:wing(960,540-h*.24,t,.77,C,sm((t-4)/3.9))
  sprite(16+a,965,539+12*cos(b),h,rim=I,edge=3)
  streak(960,540-.142*h,873,C,.78)
  flash=.64*hit
 elif sec==1:
  if t<4:
   space(6,0x665eff,960,487,t*4)
   for j in range(2):
    sign=(-1,1)[j]
    save();clip(960+(-960 if j==0 else 0),0,960,1080)
    tails(960+sign*390,743,1062,370,12*sign,7,[R,C][j],1.26,sign)
    sprite(2 if t<2 else 3,960+sign*(485-34*t),650,1516+60*pulse,0,j==0,rim=[R,C][j],edge=7)
    end()
   line(960,30,960,1050,I,7)
   for j in range(7):star(960,110+144*j,30+15*sin(q*4+j),C if j%2 else W,t*13,1,5)
  else:
   u=t-4;space(7,K);ink=.69;glow=.09
   for j in range(4):
    save();clip(0,j*270+5,1920,260)
    box(0,j*270,1920,270,[R,C,I,B][j])
    x=960+(-1)**j*(u-2)*196
    sprite([9,0,2,3][j],x,j*270+231,1551,3*(j-1),j%2,rim=K,edge=10)
    end()
   glitch=.22*pulse
 elif sec==2:
  space(5,C,960,542,tm*5,.17*t)
  h=851+55*pulse+120*sin(t*.73)
  wing(960,535-.239*h,t,.98,C,1)
  dial(960,540,420+91*sin(q),.68,I,tm*11,96)
  tails(949,539,1231,416,5,6,C,1.4,1);tails(964,521,1231,416,-5,6,C,1.4,-1)
  sprite(19,957,540+18*sin(t*1.32),h,rim=C,edge=3)
  collapse(q,6)
  star(960,540-h*.148,49+12*kick,I,t*31,1,4)
  streak(960,540-h*.25,1245,C,.51)
  flash=.43*hit
 elif sec==3:
  space(7,K);glow=.105;ink=.61
  if t<4:
   for i in range(3):
    y=210+i*354
    co=[C,I,R][i]
    fit('FIND ME',960+(-1)**i*(t-2)*124,y+117,2061,413,co,'h',.5,.93,0 if int(t)%3==i else 4)
   for j in range(3,0,-1):sprite(6,849-129*j,608,1028,12,True,K,1,[I,R,C][j-1],5)
   sprite(6,849,608,1028,12,True,rim=K,edge=5)
   trails(1920,578,.66,C,42,-1)
  else:
   u=t-4;space(7,C if u<2 else I)
   circle(653,540,590,K)
   tails(564,356,1202,345,9,9,R,1.2,-1)
   sprite(10 if u<2 else 1,685,681,1241+62*pulse,0,True,rim=K,edge=8)
   star(1340,448,153+37*pulse,K,b*13);star(1340,448,87,R,b*13)
   cursor(1771-eo(u/4)*321,848-255*sm(u/4),99,K)
   brackets(1102,221,476,470,39,K,1,8)
   txt('01  /  01',1339,796,38,K,'b',.5)
 elif sec==4:
  space(3,C,960,540,q*7,t*.48)
  save(960,540,1+.12*hit,13*sin(t))
  for j in range(9):
   r=150+((j*119+t*245)%1071)
   circle(0,0,r,I,.55,2)
   if j%3==0:arc(0,0,r,j*35+t*18,84,C,11)
  for j in range(4):
   a=q*.68+pi*.5*j
   r=530*(1-ease(1,7,t))
   if t<7:sprite(16+j,r*cos(a),r*sin(a),392,57*a+90,ink=K,rim=I,edge=3)
  sprite(19,0,0,373+688*ease(1,8,t)+73*pulse,rim=C,edge=4);end()
  collapse(q,7,True)
  if t>6:
   streak(960,509,1147,C);flash=.68*ease(7.43,8,t)
 else:
  space(5,0x3b65ff,960,530,q*2,.12*t)
  if t<4:
   save(960,539,1,-7);cv.translate(-960,-540)
   wing(960,405+34*t,t,.98,W)
   sprite(19,960,733+70*t,1412+132*t,rim=C)
   end()
   collapse(q,3)
   if t>2:
    glitch=.19*pulse
    barwave(0,936,1920,264,I,101,.89)
  else:
   u=t-4
   space(1,C,960,540,1)
   for j in range(7):orbit(960,540,312+59*j,.28+sin(j+u)*.15,I,j*37+u*22,.8,.47)
   collapse(q,8,True)
   star(960,540,138+57*kick,C,u*44,1,5)
   cursor(1721-761*sm(u/3),983-443*sm(u/3),128,W)
   halo(960,540,945*sm(u/4),I,.68)
   if u>2.8:streak(960,540,1400,I);flash=.97*ease(3.18,4,u)

