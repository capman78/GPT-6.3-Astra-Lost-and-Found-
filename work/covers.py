import sys
from pathlib import Path
base=Path(__file__).parent
exec(compile((base/'atlas.py').read_text(encoding='utf8').rsplit('\ngo()',1)[0],'atlas.py','exec'))
def direct():
 global ink,glow
 if tm==1:
  glow=.12;ink=.53
  space(7,I)
  save(960,540,1,-6);cv.translate(-960,-540)
  box(-240,106,2450,873,K)
  spacecol=C
  circle(1525,467,512,C)
  for j in range(6):arc(1525,467,526+10*j,113,145,C,2)
  barwave(0,554,1966,567,C,189,.24)
  fit('LOST',88,490,697,455,I,'h')
  fit('FOUND',86,878,862,452,C,'h')
  fit('&',810,485,177,260,R,'g')
  end()
  tails(1446,310,816,222,-11,6,C,1.1,1)
  sprite(31,1451,566,1304,-2,rim=BLACK,edge=8)
  save(1468,874,1,-6)
  box(-346,-76,692,143,K);box(-351,-82,692,143,R)
  fit('GPT-6.3  ASTRA',-309,26,611,99,K,'i')
  end()
  hl('XdrianGM',101,104,32,K,'s',4,0)
  star(910,176,68,C,22);star(1018,229,32,W,22)
 elif tm==2:
  glow=.3;ink=.18
  space(1,0x63b8ff,1400,490,1)
  dial(1466,535,499,1,C,-33,96,True)
  for j in range(5):orbit(1433,572,1021-j*111,.245,C,-28-j*4,.44,.47)
  cv.drawRect(s.Rect.MakeWH(1920,1080),grad(0,0,1056,0,K,K,.97,.0))
  tails(1272,483,817,256,-11,6,C,1.1,1)
  sprite(31,1479,616,1231,0,rim=C,edge=4)
  hl('G P T - 6 . 3    /    A S T R A',527,170,27,C,'m',5)
  line(143,212,911,212,C,1.6)
  fit('Lost',113,512,586,396,I,'e')
  fit('&',695,507,204,243,C,'e')
  fit('Found',78,836,854,401,I,'e')
  line(143,904,911,904,C,1.6)
  hl('MUSIC    /    XdrianGM',527,965,26,W,'m',4)
  star(821,271,58,I,5,1,5)
 else:
  beat(315/bps);home()
init(int(sys.argv[1]))
for i in sys.argv[2:]:still(int(i),'cover'+i)

