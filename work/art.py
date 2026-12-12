atl={}
for k in range(2,10):
 fn=Pth/f'cel{k}.png'
 if fn.exists():
  atl[k]=s.Image.MakeFromEncoded(s.Data.MakeWithCopy(fn.read_bytes()))
  print(k,atl[k].width(),atl[k].height(),flush=True)
regions={2:[(46,2,598,617),(624,2,1200,620),(22,629,625,1244),(645,629,1233,1244)]}
samp=s.SamplingOptions(s.CubicResampler.CatmullRom())
@cache(32)
def filtercel(mode):
 if mode<0:return s.ColorFilters.Matrix([1.19,0,0,0,-.088,0,1.18,0,0,-.084,0,0,1.16,0,-.069,0,0,0,1.38,-.25])
 return s.ColorFilters.Blend(rgba(mode),s.BlendMode.kSrcIn)
def sprite(k,x,y,h,rot=0,flip=False,ink=-1,a=1,rim=0,edge=3):
 if h<1 or a<=.001:return
 n=7 if 20<=k<28 else 8 if k>=28 else 2+k//4
 if n not in atl:n=2
 im=atl[n];w=im.width();hh=im.height()
 i=k-20 if n==7 else k%4
 if n in regions:l,t,r,d=regions[n][i]
 else:l=(i%2)*w//2;t=(i//2)*hh//2;r=l+w//2;d=t+hh//2
 save(x,y,1,rot)
 if flip:cv.scale(-1,1)
 wide=h*(r-l)/(d-t)
 src=s.Rect.MakeLTRB(l,t,r,d)
 p=paint(W,a)
 def draw(dx,dy,f):
  p.setColorFilter(filtercel(int(f)));cv.drawImageRect(im,src,s.Rect.MakeXYWH(dx-wide*.5,dy-h*.5,wide,h),samp,p)
 if rim:draw(edge,-edge*.42,rim);draw(-edge,edge*.42,rim)
 draw(0,0,ink);end()
def tails(x,y,span,amp,ang=0,n=5,col=C,spd=1,away=1):
 save(x,y,away,ang,1)
 # attached cloth paths, delayed phase increases towards the free end
 for j in range(n):
  d=j/(max(1,n-1))-.5;ph=b*1.71*spd+j*.98
  L=span*(1.-.18*(j%3));z=j%4
  c=[col,W,col,R][z]
  wid=(.018 if z==0 else .005 if z==1 else .0018)*span*(1+.21*kick)
  pts=[];opp=[];linepts=[]
  for i in range(35):
   u=i/34
   q=ph-u*(6.3+sin(j))
   xx=L*(u+.06*u*sin(q))
   yy=amp*(1.35*d*u+(.24+.24*u)*sin(q)*sqrt(u)+.14*u*cos(q*2+j))
   dw=wid*(.24+.9*u)*cos(q*.72+1)
   pts.append((xx,yy+dw));opp.append((xx,yy-dw))
   linepts.append((xx,yy))
  poly(pts+opp[::-1],c,.78 if z==0 else .94)
  poly(linepts,c,.9,1.4,False)
  f=int((b*11+j*8)%31)+1
  poly(linepts[f:f+3],W,1,3,False)
 end()
def dial(x,y,r,amount=1,col=C,roll=0,ticks=72,text=False):
 if r<=1:return
 save(x,y,r/400,roll)
 circle(0,0,400,col,.52*amount,1.5);circle(0,0,377,col,.3*amount,1.2)
 for j in range(3):
  arc(0,0,388,tm*(j*3+3)+120*j,60+25*sin(j*2+b*.51),col,3 if j else 7,.98*amount)
  arc(0,0,421,-tm*6+120*j,38,W,1.8,.7*amount)
 for j in range(ticks):
  a=tau*j/ticks;cx=cos(a);cy=sin(a);s0=441 if j%6==0 else 417 if j%3==0 else 411
  line(cx*402,cy*402,cx*s0,cy*s0,col,2.4 if j%3==0 else 1.6,.8*amount)
 for j in range(4):
  q=tau*j/4;star(400*cos(q),400*sin(q),16,W,0,amount)
 if text:
  for j,ch in enumerate(' A S T R A    /    L O S T   +   F O U N D    /   '*3):
   save(0,0,1,360*j/150-tm*6);txt(ch,0,-350,17,W,'m',.5,.98*amount);end()
 end()
def rain(q=1,col=C,x=0,y=0,w=1920,h=1080,alpha=.5):
 rng=seed(213);letters='.:\\[+]/!?{ }1-0*~%#@()='
 for j in range(int(w/28*q)):
  xx=x+rng.random()*w;yy=y+(rng.random()*h+tm*(rng.random()*280+125))%(h+360)-30
  z=rng.choice([14,19,21,26]);a=rng.uniform(.24,1)*alpha
  save(xx,yy,1,-90)
  txt(''.join(rng.choices(letters,k=23)),0,0,z,col,'b',0,a*.45)
  txt(letters[(j+int(b*5))%len(letters)],0,0,z,col,'b',0,a)
  end()
def grid(x=960,y=540,step=100,a=.2,c=C):
 x=x%step;y=y%step
 for i in range(0,int(1920/step)+1):line(x+i*step,0,x+i*step,1080,c,1,a)
 for i in range(0,int(1080/step)+1):line(0,y+i*step,1920,y+i*step,c,1,a)
def printmarks(col=W,txt1='',txt2='',light=1):
 for x0 in [62,1858]:
  for y0 in [58,1022]:cross(x0,y0,9,col,.9*light,1.5)
 if txt1:txt(txt1,92,65,21,col,'m',a=light)
 if txt2:txt(txt2,1828,65,21,col,'m',1,light)
def streak(x,y,r=600,col=C,a=1):
 halo(x,y,r*.3,col,.54*a)
 for j in range(2):
  z=1 if j else -1
  poly([(x,y-2),(x+z*r,y),(x,y+2)],col,a)
  poly([(x,y-10),(x+z*r*.61,y),(x,y+10)],col,.15*a)
 star(x,y,r*.06,W,0,a)
def trails(x,y,amp=1,col=C,amt=48,orient=1):
 rng=seed(33)
 for j in range(amt):
  x0=((rng.random()+b*rng.uniform(.11,.28))%1.4-.2)*1920
  y0=y+rng.uniform(-720,720)*amp
  line(x+x0*orient,y0,x+x0*orient+rng.uniform(40,520)*orient,y0+rng.uniform(-2,2),col,rng.uniform(.5,5),rng.uniform(.12,.85))
def barwave(x,y,w,h,col=C,count=112,alpha=1,both=1):
 for i in range(count):
  xx=x+(i+.5)*w/count
  d=abs(i/count-.5)*1.96
  z=int(min(11,d*12))
  k=env[max(0,min(len(env)-1,int(tm*200-d*47-6*sin(i*.9)))),z]
  dy=h*(.03+k*.91)*(.55+.4*cos(i*2.38+b*1.1))*(1.-d*.48)
  line(xx,y-dy,xx,y+dy*both,col,w/count*.56,alpha)
def motes(col=W,num=85,a=1,speed=1,flat=False):
 rng=seed(2)
 for j in range(num):
  z=rng.uniform(.25,1);x=(rng.uniform(0,2120)+145*speed*tm*z)%2120-100
  y=(rng.uniform(0,1280)-67*speed*tm*z)%1280-100
  if flat:poly([(x,y),(x+16*z,y-8*z),(x+51*z,y-9*z),(x+19*z,y-5*z)],col,a*z)
  elif j%9:circle(x,y,z*2.6,col,a*z)
  else:star(x,y,(9+9*sin(2*tm+j))*z+2,col,j*5+tm*15,z*a)
def orbit(x,y,r,ratio,col,deg,speed=1,a=1,ww=2):
 save(x,y,1,deg)
 oval(0,0,r,r*ratio,col,.63*a,ww)
 for i in range(3):
  u=tm*speed+2*pi*i/3
  star(r*cos(u),r*ratio*sin(u),9+6*sin(u),col,0,a,3)
 end()
def textbar(x,y,w,tag,col=C):
 box(x,y,w,42,col);txt(tag,x+11,y+29,23,K,'b')
 for j in range(3):box(x+w-23-j*21,y+14,12,12,K,1,2)
def typein(x,y,q,txt1,sz=48,col=W,face='l',al=.5,curs=True):
 n=int(len(txt1)*cl(q))
 w=font(face,sz).measureText(txt1);x-=w*al
 adv=txt(txt1[:n],x,y,sz,col,face)
 if curs and (n<len(txt1) or b%1<.57):box(x+adv+8,y-sz*.78,sz*.42,sz*.86,col)
def dbl(q):return eo((q%4)*1.7)
def dashes(x,y,N,w,h,col,ang=0):
 save(x,y,1,ang)
 for j in range(N):poly([(j*w,0),(j*w+w*.52,0),((j+.52)*w-h*.38,h),(j*w-h*.38,h)],col)
 end()
def pin(x,y,r,c=C,txt1=''):
 circle(x,y,r,c,.2);circle(x,y,r,c,.97,2);circle(x,y,r*.3,c);cross(x,y,r*1.4,c,.6,1)
 if txt1:txt(txt1,x+r*1.3,y-r*.5,21,c,'m')
