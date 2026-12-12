# Stylised Codex desktop set. The project and all the threads are fictional.
MUTE=0xaeafb4;TEAL=0x59e2c2;PN=0x17181b;EDGE=0x414349
def rr(x,y,w,h,r,c,a=1,l=0):
 cv.drawRoundRect(s.Rect.MakeXYWH(x,y,w,h),r,r,paint(c,a,l))
def codex(x,y,sz=46,noir=False):
 save(x,y,sz/64)
 path('M18 55 C-2 55 -5 29 8 23 C9 8 25 3 36 9 C49 6 59 16 58 28 C70 42 58 56 47 55 Z',W if noir else 0x77c3ff)
 path('M20 21 L30 31 L20 41 M33 41 L45 41',K,1,4.4)
 end()
def tick(x,y,a=1,col=TEAL):
 line(x,y,x+5,y+6,col,2.8,a);line(x+5,y+6,x+17,y-8,col,2.8,a)
def foldericon(x,y,c):
 save(x,y);path('M0 2 L8 2 L12 6 L25 6 L25 22 L0 22 Z',c,1,2);end()
def shellui(t,mode):
 rr(0,0,1610,893,28,PN)
 rr(0,0,1610,893,28,EDGE,1,2)
 rr(1,1,323,891,27,0x202124)
 box(287,1,36,891,0x202124);line(324,0,324,893,EDGE,1)
 codex(24,17,49)
 txt('Codex',85,53,33,W,'s')
 rr(256,27,28,22,5,MUTE,1,2);line(267,27,267,48,MUTE,2)
 # toolbar
 save(35,108)
 rr(0,0,22,22,4,I,1,2);line(9,13,27,-4,W,3);end()
 circle(46,178,10,W,1,2.2);line(53,185,61,192,W,2.6)
 circle(46,241,12,W,1,2.2);line(46,232,46,241,W,2);line(46,241,52,245,W,2)
 for i in range(4):rr(34+14*(i%2),295+14*(i//2),10,10,2,W,1,1.8)
 for j,label in enumerate(['新建对话','搜索','自动化','技能']):txt(label,82,128+j*63,24,W,'l')
 txt('项目',34,395,21,MUTE,'l');cross(276,388,9,MUTE,1,2)
 foldericon(35,430,I);txt('lost-and-found',78,452,24,W,'s')
 rr(22,474,279,57,13,0x383a3f)
 for j,(st,age) in enumerate([('找回一颗星','现在'),('解析音频','3m'),('绘制星图','7m')]):
  txt(st,65,512+58*j,22,W if not j else MUTE,'l')
  txt(age,282,511+58*j,18,MUTE,'l',1)
  if j==0:
   if mode<2:arc(44,505,8,b*260,252,C,2.4)
   else:tick(34,504)
 circle(45,847,13,MUTE,1,2);circle(45,847,4,MUTE)
 txt('设置',81,856,22,I,'l')
 txt('找回一颗星',367,53,26,W,'z')
 txt('lost-and-found',550,51,21,MUTE,'m')
 txt('...',747,49,24,MUTE,'s')
 rr(1247,20,111,46,10,EDGE,1,1.5);txt('打开',1266,51,21,W,'l');path('M1325 39 L1331 45 L1337 39',W,1,2)
 rr(1382,29,30,22,4,MUTE,1,2);txt('>_',1387,44,16,W,'b')
 line(1450,40,1466,40,W,1.5);box(1503,32,15,15,W,1,1.5)
 line(1555,33,1570,48,W,1.5);line(1555,48,1570,33,W,1.5)
 line(325,86,1608,86,EDGE,1)
def composebar(x,y,w,h,q='',f=1,typing=False):
 rr(x,y,w,h,28,0x242529);rr(x,y,w,h,28,0x54565c,1,1.5)
 if typing:
  typein(x+39,y+62,f,q,39,W,'l',0,f<1.65)
 else:txt('询问后续问题',x+31,y+49,24,MUTE,'l')
 cross(x+47,y+h-42,12,I,1,2)
 txt('GPT-6.3 Astra',x+89,y+h-33,24,W,'j')
 txt('高',x+269,y+h-34,22,MUTE,'l')
 save(x+312,y+h-43);path('M0 0 L7 7 L14 0',MUTE,1,2);end()
 for i in range(5):line(x+w-144+i*7,y+h-42-15*sin(.63*i),x+w-144+i*7,y+h-42+15*sin(.63*i),W,3)
 circle(x+w-54,y+h-45,26,W)
 save(x+w-54,y+h-45)
 if typing:path('M0 13 L0 -12 M-11 -1 L0 -12 L11 -1',K,1,3)
 else:rr(-9,-9,18,18,3,K)
 end()
 line(x+3,y+h+34,x+18,y+h+34,MUTE,1.6)
 rr(x+1,y+h+16,19,13,2,MUTE,1,1.5)
 txt('本地',x+32,y+h+34,19,MUTE,'l')
 txt('main',x+w-19,y+h+34,21,MUTE,'m',1)
def firstui(q):
 global glow,glitch,ink
 space(1,C,960,540,.72);glow=.092
 if q<5.15:
  zoom=.81+.19*eo(q*1.53)+.101*sm(q/5.15)
  save(960,540,zoom);cv.translate(-805,-446)
  shellui(q,0)
  codex(906,177,104)
  txt('我们来做点什么？',965,371,54,W,'z',.5)
  composebar(436,443,1054,207,'我弄丢了一颗星。能帮我找回来吗？',(q-.28)/3.5,True)
  if q>2:
   x=mix(1046,1436,sm((q-2.1)/2.6));y=mix(803,607,sm((q-2.1)/2.6))
   cursor(x,y,63)
   if q>4.5:circle(1436,606,(q-4.5)*171,C,1-cl((q-4.5)*1.54),3.5)
  end()
 else:
  m=q-5.15
  space(0,C,1371,500,.49);ink=.42
  grid(1360,520,110,.11)
  x=1446-87*sm(m/2.9);y=649
  circle(x,540,477,C)
  tails(x,430,930,330,16,6,C,.65,1)
  sprite(2,x+302*(1-eo(m*2)),y,1212+44*m,1.7*sin(m*1.6),rim=BLACK,edge=6)
  printmarks(W,'01    /    INCOMING','')
  cursor(180,363,64,C)
  txt('我弄丢了一颗星。',180,537,61,I,'v')
  txt('能帮我找回来吗？',180,645,61,I,'v')
  line(180,709,180+493*eo(m),709,C,2);star(678,709,24+9*pulse,C,m*16,1,6)
  motes(W,35,.72,1.4)
def patchui(t):
 global ink,glitch,glow
 space(0,C,1032,510,.32)
 rain(1.1,C,alpha=.58);glow=.09
 save(886,536,.91+.04*sm(t/5));cv.translate(-805,-447)
 shellui(t,1)
 line(1023,87,1023,890,EDGE,1)
 rr(533,130,448,70,22,0x2d2e30)
 txt('能帮我找回来吗？',946,177,30,W,'l',1)
 codex(381,248,42);txt('Codex',434,280,26,I,'s')
 typein(385,343,(t-.37)/2.2,'我去查一下搜索半径。',31,I,'l',0,False)
 for i,text0 in enumerate(['已读取 3 个文件','已编辑  find.ts','运行  npm test']):
  if t<=i*1.6+.6:continue
  y=422+i*70
  if t>i*1.6+1.68:tick(393,y-8)
  else:arc(401,y-8,10,tm*256,267,C,2)
  txt(text0,432,y,24,MUTE,'l')
  if i==1:txt('+1',728,y,22,TEAL,'m');txt('-1',770,y,22,0xff7b85,'m')
 if t>=5.2:txt('1 test passed',433,612,26,TEAL,'m')
 composebar(369,672,613,148)
 txt('审查',1060,142,25,W,'z');txt('1 个文件',1210,143,22,MUTE,'l')
 foldericon(1062,187,W);txt('src / find.ts',1104,209,25,W,'m')
 for i,lab in enumerate(['const map = sky.read()', 'const r = orbit.radius','', '- range.expand(-r)','+ range.expand(r)','','return scan(map, range)']):
  z=287+i*46
  if i==4 and t<3.24:continue
  if i in [3,4]:box(1026,z-32,581,46,0x4b202a if i==3 else 0x143c2a)
  txt(str(i+24),1053,z,21,MUTE,'m')
  txt(lab,1110,z,26,0xff99a5 if i==3 else TEAL if i==4 else I,'m')
 cursor(1454-171*sm(t/4),646-172*sm(t/4),64,I)
 end()
 if t>2.9:
  ty=532*(1-eo(t-2.9))
  tails(1570,814+ty,744,188,4,4,C)
  sprite(9,1637,808+ty+4*sin(b*14),528,0,rim=C,edge=4)
  if t>4.4:streak(1450,1020,365,C,pulse)
 if t>7.6:glitch=.32*ease(7.6,8,t)
def homeui(q):
 global glow,flash
 flash=.91*exp(-3*q)
 glow=.11;space(1,C,960,540,.8)
 save(960,540,.98+.098*sm(q/6));cv.translate(-805,-446)
 shellui(q,2)
 rr(749,149,749,78,27,0x303134)
 txt('我弄丢了一颗星。能帮我找回来吗？',1461,201,33,I,'l',1)
 codex(454,290,55);txt('Codex',519,329,30,W,'s')
 if q>.32:tick(464,399);txt('已完成',505,408,24,MUTE,'l')
 typein(459,500,(q-.5)/1.68,'找到了。接好！',54,W,'v',0,False)
 if q>1.5:
  rr(458,536,494,85,17,0x25262a);rr(458,536,494,85,17,EDGE,1,1.5)
  star(509,578,27,C,9*q,1,2)
  txt('lost.star',560,590,32,I,'m')
  txt('1 / 1',921,587,21,MUTE,'m',1)
 composebar(452,682,1033,145)
 cursor(1403-869*ease(1.45,4.14,q),638-50*sm(q/4),64)
 if q>4:
  z=sm((q-4)/2)
  star(509+296*z,578-131*z,28+896*z*z,C,24*q,1,6)
  flash+=.86*ease(5.26,6,q)
 end()
def home():
 global glow,fade,flash,ink
 q=b-304
 if q<6:homeui(q);return
 t=q-6
 space(1,0x3177aa,1315,519,.47,-.12)
 glow=.24;flash=.56*exp(-3*t)
 for j in range(7):orbit(1363,539,577+39*j,.32,C,-28+.47*t+j*3,.12+.03*j,.3,1.6)
 for j in range(7):arc(1401,585,375+28*j,136+tm*(1.05+j*.06),158,C if j%3 else W,2,.23)
 halo(1381,495,745,C,.3)
 motes(I,102,.64,.31)
 if t<9:
  pose=28+int(t>1.09)+int(t>1.57)+int(t>2.25)
  h=1314-25*t+14*sin(t)
  x=1462+31*sin(t*.42)
  tails(x-82,391,763,175,4,5,C,.43,1)
  sprite(pose,x,h*.49+52+6*sin(t*1.3),h,0,rim=C,edge=2)
  if t>2:
   p=eo((t-2)/2)
   hl('GPT-6.3',498,418,33,C,'j',13,.5,p)
   fit('ASTRA',496,630,689,239,I,'f',.5,p)
   line(150,682,150+692*p,682,I,1.6,p*.82)
   star(500,682,23,C,0,p,5)
   hl('L O S T   &   F O U N D',502,768,21,W,'m',4,.5,p)
  if t>7.85:box(0,0,1920,1080,0,ease(7.85,9,t))
 else:
  space(8)
  box(0,0,1920,1080,0,.7)
  star(960,419,56+11*sin(t),I,0,1,5)
  hl('LOST & FOUND',960,583,49,I,'x',13)
  hl('MUSIC   /   XdrianGM',960,663,25,C,'m',4)
  txt('歌曲及录音版权　© 2023 XdrianGM',960,728,27,W,'l',.5,.92)
  txt('AI 娘立绘库及角色设计　© B站冰姓苦力怕、ZipZipPipe',960,782,27,W,'l',.5,.92)
  fade=1-ease(11.3,13.36,t)

