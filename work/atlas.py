import sys, os, time, re, math, subprocess, random
from pathlib import Path
from functools import lru_cache as cache
from math import sin,cos,exp,pi,sqrt,tau,log,atan2
import numpy as np
import moderngl as gl
import skia as s
from sound import ff,f,check_audio
Pth=Path(__file__).parent
out=Pth.parent/'outputs'
out.mkdir(exist_ok=True)
env=np.load(Pth/'env.npy')
duration=195.802875
bps=99.3/60
BLACK=0x05070e; K=0x080c16; C=0x32f6fa; I=0xfff5dc; W=0xf0fcff; R=0xff267a; B=0x3665fc; Y=0xffdf55
def cl(x):return min(1,max(0,x))
def sm(x):
 x=cl(x);return x*x*(3-2*x)
def eo(x,d=3):return 1-(1-cl(x))**d
def mix(x,y,t):return x+(y-x)*t
def ease(a,b,t):return sm((t-a)/(b-a))
def rem(a,b,t):return cl((t-a)/(b-a))
def pop(x):
 x=cl(x)-1;return 1+2.70158*x**3+1.70158*x*x
def rgba(col,a=1):return (int(255*cl(a))<<24)|int(col)
def paint(col,a=1,w=0):
 p=s.Paint(Color=rgba(col,a), AntiAlias=True)
 if w:p.setStyle(s.Paint.kStroke_Style);p.setStrokeWidth(w)
 return p
def save(x=0,y=0,j=1,r=0,sY=None):
 cv.save()
 if x or y:cv.translate(x,y)
 if r:cv.rotate(r)
 if j!=1 or sY!=None:cv.scale(j,j if sY==None else sY)
def end():cv.restore()
def clip(x,y,w,h):cv.clipRect(s.Rect.MakeXYWH(x,y,w,h))
def box(x,y,w,h,col=W,a=1,l=0):
 if a>0:cv.drawRect(s.Rect.MakeXYWH(x,y,w,h),paint(col,a,l))
def line(x,y,x1,y1,col=C,l=1,a=1):
 if a>0:cv.drawLine(x,y,x1,y1,paint(col,a,l))
def circle(x,y,r,col=W,a=1,l=0):
 if r>0 and a>0:cv.drawCircle(x,y,r,paint(col,a,l))
def oval(x,y,w,h,col=W,a=1,l=0,r=0):
 if r:save(x,y,1,r);x=y=0
 cv.drawOval(s.Rect.MakeXYWH(x-w,y-h,2*w,2*h),paint(col,a,l))
 if r:end()
def arc(x,y,r,start,ang,col=C,l=2,a=1):cv.drawArc(s.Rect.MakeXYWH(x-r,y-r,2*r,2*r),start,ang,False,paint(col,a,l))
def poly(pts,col=W,a=1,l=0,close=True):
 if a<=0:return
 cv.drawPath(s.Path().addPoly(pts,close),paint(col,a,l))
def path(d,col=W,a=1,w=0):
 if a>0:cv.drawPath(parse(d) if isinstance(d,str) else d,paint(col,a,w))
@cache(800)
def parse(d):
 p=s.Path();ts=iter(re.findall(r'[MLCQZ]|-?\d+(?:\.\d+)?',d))
 for t in ts:
  if t=='Z':p.close();continue
  method,n={'M':(p.moveTo,2),'L':(p.lineTo,2),'C':(p.cubicTo,6),'Q':(p.quadTo,4)}[t]
  method(*[float(next(ts)) for _ in range(n)])
 return p
def grad(x,y,xx,yy,c1,c2,a1,a2):
 p=s.Paint(AntiAlias=True);p.setShader(s.GradientShader.MakeLinear([(x,y),(xx,yy)],[rgba(c1,a1),rgba(c2,a2)]));return p
def halo(x,y,r,col=C,a=.4):
 if a<.002 or r<1:return
 p=s.Paint();p.setShader(s.GradientShader.MakeRadial((x,y),r,[rgba(col,a),rgba(col,a*.43),rgba(col,a*.106),rgba(col,0)],[0,.21,.57,1.]));p.setBlendMode(s.BlendMode.kPlus);cv.drawCircle(x,y,r,p)
fonts={'m':'consola.ttf','b':'consolab.ttf','n':'AGENCYB.TTF','e':'BOD_I.TTF','i':'FRAHVIT.TTF','s':'arialbd.ttf','h':'impact.ttf','z':'msyhbd.ttc','v':'Source Han Serif SC Heavy (TrueType).ttf','f':'BOD_CB.TTF','x':'GOTHIC.TTF','a':'arial.ttf','l':'msyh.ttc','g':'BOD_BLAI.TTF','j':'bahnschrift.ttf'}
faces={k:s.Typeface.MakeFromFile('C:/Windows/Fonts/'+v) for k,v in fonts.items()}
for key,face in list(faces.items()):
 if face is None:
  faces[key]=faces['z'] if key in ['v','l'] else faces['s']
  print('字体替代',key,fonts[key])
@cache(256)
def font(f,sz):
 a=s.Font(faces[f],sz)
 a.setSubpixel(True);a.setHinting(s.FontHinting.kNone);a.setLinearMetrics(True)
 return a
def txt(s1,x,y,z=24,col=W,face='m',al=0,a=1,stretch=1,l=0):
 if not s1 or a<=0:return 0
 if face=='v' and any(x==0 for x in font('v',z).textToGlyphs(s1)):
  adv=0
  for ch in s1:
   adv+=txt(ch,x+adv-z*len(s1)*al,y,z,col,'v' if font('v',z).textToGlyphs(ch)[0] else 'z',0,a,stretch,l)
  return adv
 fo=font(face,z)
 w=fo.measureText(s1)
 if stretch!=1:
  save(x,y,stretch,0,1);x=y=0
 cv.drawString(s1,x-w*al,y,fo,paint(col,a,l))
 if stretch!=1:end()
 return w*stretch
def fit(s1,x,y,width,height,col=W,face='h',al=0,a=1,l=0):
 return txt(s1,x,y,height,col,face,al,a,width/max(1,font(face,height).measureText(s1)),l)
def hl(s1,x,y,size=20,col=W,face='m',gap=5,al=.5,a=1):
 fo=font(face,size)
 x-=(fo.measureText(s1)+(len(s1)-1)*gap)*al
 for ch in s1:x+=txt(ch,x,y,size,col,face,0,a)+gap
def cross(x,y,h,col=C,a=1,w=1.6):
 line(x-h,y,x+h,y,col,w,a);line(x,y-h,x,y+h,col,w,a)
def brackets(x,y,w,h,t=22,col=W,a=1,l=2):
 for i in range(4):
  u=x+(i%2)*w;v=y+(i//2)*h
  line(u,v,u+t*(1-2*(i%2)),v,col,l,a);line(u,v,u,v+t*(1-2*(i//2)),col,l,a)
def cursor(x,y,r=60,col=W,rot=0):
 save(x,y,r/80,rot)
 d="M0 0 L68 49 L36 50 L53 84 L37 92 L20 57 L0 80 Z"
 path(d,K,1,7);path(d,col);end()
def star(x,y,r,col=W,rot=0,a=1,light=0):
 if light:halo(x,y,r*light,col,.38*a)
 save(x,y,r/100,rot)
 path('M0 -110 C8 -20 17 -10 87 0 C17 10 8 20 0 110 C-8 20 -17 10 -87 0 C-17 -10 -8 -20 0 -110Z',col,a);end()
def seed(n):return random.Random(403+n)
def beat(t):
 global tm,b,kick,sn,pulse,bar,power,band,fizz,hit,tilt,glitch,flash,fade,ink,scene,bc,bx,by,vel,glow,flick
 tm=t;b=t*bps;bar=b%4; pulse=exp(-5*(b%1));sn=exp(-5*((b-1)%2))
 p=min(int(t*200),len(env)-1);band=env[max(0,p-3):p+3].mean(0)
 kick=cl(float(band[0]));fizz=cl(float(band[9:].mean()));power=cl(float(band.mean())*1.65)
 hit=exp(-3*bar);flick=exp(-6*(b%.5))
 tilt=0;glitch=0;flash=0;fade=1;ink=0;scene=0;bc=C;bx=960;by=540;vel=.3;glow=.34
def space(mode=0,color=C,x=960,y=540,sp=.3,rot=0):
 global scene,bc,bx,by,vel,tilt
 scene=mode;bc=color;bx=x;by=y;vel=sp;tilt=rot
ctx=gl.create_standalone_context(require=430)
gc=s.GrDirectContext.MakeGL()
VS='''#version 430
out vec2 uv;
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2-1,0,1);uv=p;}'''
def init(width):
 global Wd,Hd,F,lt,bt,sfc,cv
 Wd=width;Hd=width*9//16
 lt=ctx.texture((Wd,Hd),4)
 bt=s.GrBackendTexture(Wd,Hd,s.GrMipmapped.kNo,s.GrGLTextureInfo(3553,lt.glo,32856))
 sfc=s.Surface.MakeFromBackendTexture(gc,bt,s.kTopLeft_GrSurfaceOrigin,4,s.kRGBA_8888_ColorType,None)
 cv=sfc.getCanvas()
 F=[]
 for name,size,n in [('bg',(Wd,Hd),4),('post',(Wd,Hd),4),('yuv',(Wd,Hd*3//2),1)]:
  prog=ctx.program(vertex_shader=VS,fragment_shader='#version 430\nin vec2 uv;out vec4 result;uniform sampler2D src;\n'+(Pth/(name+'.glsl')).read_text())
  tex=ctx.texture(size,n);tex.repeat_x=tex.repeat_y=False
  F.append((prog,ctx.vertex_array(prog,[]),tex,ctx.framebuffer([tex])))
 lt.repeat_x=lt.repeat_y=False
def render(t,rgb=False):
 beat(t)
 gc.resetContext()
 cv.clear(0);save(0,0,Wd/1920)
 direct()
 end()
 assert cv.getSaveCount()==1
 sfc.flushAndSubmit()
 ctx.enable_only(0)
 tex=lt
 for i,(prog,vao,tx,fbo) in enumerate(F):
  fbo.use();ctx.viewport=(0,0,*tx.size);tex.use(0)
  if i==0:
   prog['data'].value=(tm,b,vel,tilt)
   prog['ctr'].value=(bx/1920,by/1080)
   prog['tint'].value=((bc>>16)/255,((bc>>8)&255)/255,(bc&255)/255)
   prog['sound'].value=(pulse,kick,fizz,power)
   prog['mode'].value=int(scene)
  if i==1:prog['d'].value=(tm,glitch,flash,fade);prog['e'].value=(glow,ink)
  vao.render(vertices=3)
  if i==0:tx.build_mipmaps(0,6)
  if rgb and i==1:return fbo.read(components=3,alignment=1)
  tex=tx
 return fbo.read(components=1,alignment=1)
def still(t,name):
 raw=render(t,True)
 from PIL import Image
 Image.frombytes('RGB',(Wd,Hd),raw).save(Pth/(name+'.png'))
def video(start,stop,fps,dest,mux):
 st=time.time()
 args=[ff,'-y','-loglevel','warning','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{Wd}x{Hd}','-r',str(fps),'-i','-']
 if mux:args+=['-i',f,'-map','0:v','-map','1:a','-c:a','aac','-b:a','320k']
 args+=['-c:v','h264_nvenc','-preset','p5','-tune','hq','-rc','vbr','-b:v','0','-cq','17','-maxrate',('128M' if Wd>2500 else '54M'),'-bufsize',('192M' if Wd>2500 else '72M'),'-g',str(fps*2),'-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(dest)]
 if os.getenv('ASTRA_ENCODER') == 'libx264':
  args[args.index('-c:v'):args.index('-g')]=['-c:v','libx264','-preset','fast','-crf','17']
 sub=subprocess.Popen(args,stdin=subprocess.PIPE)
 from concurrent.futures import ThreadPoolExecutor
 thread=ThreadPoolExecutor(1)
 last=None
 try:
  for i in range(start,stop):
   data=render(i/fps)
   if last is not None:last.result()
   last=thread.submit(sub.stdin.write,data)
   if (i+1-start)%240==0 or i==stop-1:
    took=time.time()-st
    print(f'{i+1}/{stop}  {took:.2f} s  {(i+1-start)/took:.2f} fps',flush=True)
  if last is not None:last.result()
 finally:
  thread.shutdown()
  sub.stdin.close()
 assert sub.wait()==0
def go():
 a=sys.argv
 if len(a)<3 or a[1] not in ('full','silent','test','still','reel'):
  raise SystemExit("Usage: python work/atlas.py {full|silent|test|still|reel} WIDTH [args]")
 if a[1]=='full': check_audio()
 init(int(a[2]))
 if a[1]=='still':
  for q in a[3:]:still(float(q)/bps,'s'+q)
 elif a[1] in ('full','silent'):
  name='ASTRA - Lost and Found' + (' - 4K60' if Wd==3840 else '' if Wd==1920 else f' - {Hd}p')
  if a[1]=='silent': name+=' - Silent'
  video(0,round(duration*60),60,out/(name+'.mp4'),a[1]=='full')
 elif a[1]=='test':video(int(a[3]),int(a[4]),60,out/'test.mp4',False)
 elif a[1]=='reel':
  from PIL import Image
  n=int(a[3]);ncol=int(a[4]);ts=[float(v) for v in a[5:]] or np.arange(.7,324,n)
  sheet=Image.new('RGB',(Wd*ncol,Hd*math.ceil(len(ts)/ncol)))
  for i,q in enumerate(ts):
   sheet.paste(Image.frombytes('RGB',(Wd,Hd),render(q/bps,True)),(Wd*(i%ncol),Hd*(i//ncol)))
  sheet.save(Pth/'reel.jpg',quality=93)
for filename in ['art','part1','part2','part3','desktop','concert']:
 if (Pth/(filename+'.py')).exists():exec(compile((Pth/(filename+'.py')).read_text(encoding='utf8'),filename+'.py','exec'))
go()
