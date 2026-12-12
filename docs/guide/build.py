from pathlib import Path
import math,json
import numpy as np
from data import scenes,acts
here=Path(__file__).resolve().parent
out=here.parent
def encoded(p):
 return 'guide/'+p.name if p.suffix=='.jpg' else '../work/'+p.name
def im(i):
 return encoded(here/('cover.jpg' if not i else f'f{i:02d}.jpg'))
def time(s):
 i=round(s*100);return f'{i//6000:02d}:{(i%6000)/100:05.2f}'
def tc(b):return time(b*60/99.3)
def frame(b):return math.ceil(b*3600/99.3)
def picture(i):
 return f'<img src="{im(i)}" alt="{scenes[i-1][2] if i else "Lost and Found 工程封面"}">'
def shot(i):
 return f'<button type="button" class="frame" data-jump="{i-1}" aria-label="播放第 {i} 段 {scenes[i-1][2]}">{picture(i)}</button>'
def page(id,header,body,night=False):
 n=len(pages)+1
 pages.append(f'<section id="{id}" class="page {"night" if night else ""}"><header class="ruler"><strong>ASTRA　/　LOST &amp; FOUND</strong><span>{header}</span></header><div class="content">{body}</div><footer class="pageno"><span>制作手册　 /　 ASTRA　 +　 06.3</span><b>{n:02d}　/　12</b></footer></section>')
def head(sub,title,hint=''):
 return f'<div class="kicker">{sub}</div><h2 class="head">{title}</h2>'+ (f'<p class="note">{hint}</p>' if hint else '')
def table(rows,kind='credits'):
 return f'<dl class="{kind}">'+''.join(f'<div><dt>{role}</dt><dd>{txt}</dd></div>' for role,txt in rows)+'</dl>'
pages=[]
page('top','PRODUCTION NOTES　 /　 2026.12',f"""
<div class="between frontk"><span>动画音乐短片　 /　 制作手册</span><span>4K　·　60 FPS</span></div>
<div class="front">{picture(0)}</div>
<h1 class="head">在 Codex 里，找回一颗星</h1>
<p class="intro">“我弄丢了一颗星。能帮我找回来吗？”</p>
<p class="intro" style="margin-top:6px">银白发的 Astra 检查代码、比对音轨，甚至跳进一场像素游戏。直到最后，观众才看见她怎样把漫天星光装进一个叫 <code>lost.star</code> 的小文件，交还给屏幕另一端的人。</p>
<div class="frontspec"><div><b>3840 × 2160</b><span>画面分辨率</span></div><div><b>03:15.80</b><span>视频时长</span></div><div><b>11,748</b><span>总帧数</span></div><div><b>99.3</b><span>节奏 / BPM</span></div></div>
<div class="toc"><a href="#team">02　制作分工</a><a href="#act1">03　分镜时间轴</a><a href="#design">09　角色设定</a><a href="#music">10　音乐与卡点</a><a href="#tools">11　工具</a><a href="#delivery">12　成片</a></div>
<div class="caution">观看提示　片中含快速明暗变化、强光与故障闪烁。</div>""",True)
page('team','01　 /　 CREDITS',head('CREATIVE TEAM','制作分工与参考来源')+f"""
<div class="creditpic"><figure>{picture(2)}<figcaption>开场　委托人用光标发送请求。</figcaption></figure><figure>{picture(22)}<figcaption>结尾　同一个光标接收星星。</figcaption></figure></div>
"""+table([
('创意发起与视觉指导','<b>Capman（capman78）</b><p>提供音乐、ChatGPT 娘立绘库、四张剪影样图和五段式分镜设想。确定银白发、四肢比例、Codex 界面与 4K 输出要求。</p>'),
('编剧、分镜与动画制作','<b>OpenAI Codex（AI 助手）</b><p>将原始设想改编成寻星故事，编写对白、镜头调度与绘制程序，完成音频分析、角色编排、画面合成、视频编码和检查。</p>'),
('角色画稿与美术执行','<b>OpenAI 图像生成工具（ImageGen）与 Codex</b><p>根据参考图生成银白发角色的分姿态画稿。Codex 选取姿态、安排动作时序，并绘制像素跑者、光标、图形界面和星图。</p>'),
('音乐','<b>《Lost and Found》　XdrianGM</b><p>歌曲及录音署名 © 2023 XdrianGM，℗ 2023 XdrianGM。公开工程仅附频谱，原曲需自行准备。</p>'),
('角色与素材参考','<b>AI 娘立绘库　／　B站冰姓苦力怕、ZipZipPipe</b><p>原立绘、角色形象与相关设计的著作权归两位作者各自所有。Astra 的演出图集结合 ChatGPT 娘立绘与四张剪影参考重新绘制。</p>'),
('形式参考','<a href="https://github.com/Nyankomintsu/world-execute-me-lyric-mv">Nyankomintsu / world.execute(me) 歌词 MV</a><p>借鉴人物剪影、程序界面与屏幕外用户的对话关系。片中的 <a href="https://openai.com/index/introducing-the-codex-app/">Codex 界面</a> 按剧情重新绘制，消息和测试结果均为虚构。</p>')])+"""<p class="footnote">“GPT-6.3 Astra”是片中角色与概念标牌的名称。项目代码沿用 MIT 许可，音乐、原立绘和相关角色设计另行署名，未随代码授权。</p>""")
for j,(at,hint) in enumerate(acts):
 start=j*4;end=start+4
 t0=tc(scenes[start][0]);t1=tc(scenes[end][0]) if end<len(scenes) else time(195.8)
 bar='<div class="bar">'+''.join(f'<i class="{"on" if start<=n<end else ""}" style="flex:{(scenes[n+1][0] if n<23 else 324.05)-v[0]}"></i>' for n,v in enumerate(scenes))+'</div>'
 txt=head(f'TIMELINE　 /　 {j+1:02d} 　 {t0} — {t1}',at,hint)+bar+'<div class="cutlist">'
 for i in range(start,end):
  b,still,title,note,src=scenes[i];stop=tc(scenes[i+1][0]) if i<23 else '03:15.80'
  txt+=f'<article class="shot">{shot(i+1)}<div><div class="between"><time>{tc(b)} – {stop}</time><span class="f">B{b:03d}　F{frame(b):05d}</span></div><h3><span>{i+1:02d}</span>{title}</h3><p>{note}</p><small>{src}</small></div></article>'
 txt+='</div>'
 page(f'act{j+1}',f'02　 /　 分镜时间轴　 {j+1:02d} — 06',txt,j in [0,3,5])
def row(n,cols,title,desc):
 px=encoded(here.parent/f'cel{n}.png')
 style=f'<style>.cel{n} span{{background-image:url("{px}");background-size:{cols*100}% 200%}}</style>'
 div=style+f'<div class="art"><div class="arthead"><b>{title}</b><small>cel{n}.png　 /　 {cols*2:02d} POSES</small></div><div class="action cel{n} {"eight" if cols==4 else ""}">'
 for i in range(cols*2):div+=f'<span style="background-position:{(i%cols)*100/(cols-1):.2f}% {i//cols*100}%"></span>'
 return div+'</div><p class="rowtext">'+desc+'</p></div>'
page('design','03　 /　 CHARACTER',head('ASTRA　 /　 7 SHEETS　 +　 32 POSES','从背影到回眸','参考样图中的橙色发束改成银白短发。黑色勾出角和衣裙的轮廓，象牙白留给皮肤与披肩。电光青强调虹膜、丝带和节点，品红负责报错与笑点。')+
 row(6,2,'张臂　 /　 第 256 拍起','保持肩线、腰线和靴尖的位置接近，让手臂从自然垂下逐步抬到肩高。四个姿态各停留两拍，最后一格叠加程序绘制的光翼。')+
 row(7,4,'奔跑　 /　 第 208 拍起','八个姿态组成一个循环。程序逐格补偿横向位置和落脚高度，每拍推进 1.25 个循环。主角与残影采用不同相位，让速度更容易被看见。')+
 row(8,2,'回眸　 /　 第 310 拍起','镜头从后脑移向侧脸，最后露出青色的眼睛。程序依次调用四格，停在最后一格的时间最长，给片名与眼神留出空间。')+
 '<p class="footnote">其余四张图集各含四格，分别是半身特写、腾跃与失重、工作姿态、喜剧表情。32 个姿态是图集内的画稿数量。像素跑者另用代码绘制，镜头、丝带和星图按 60 帧每秒更新。</p>',True)
def chart():
 data=np.load(here.parents[1]/'work'/'env.npy')
 y=np.array([s.mean() for s in np.array_split(data,330)])
 svg=['<svg viewBox="0 0 704 196" role="img" aria-label="全曲 12 个频带的平均相对能量"><rect width="704" height="196" fill="#0b1821"/>']
 for a in [55,105,155]:svg.append(f'<path stroke="#2b4452" d="M19 {a}H685"/>')
 for i,en in enumerate(y):
  h=103*en/y.max()
  svg.append(f'<rect x="{21+i*2}" y="{155-h:.2f}" width="1.55" height="{h:.2f}" fill="#4bdedb"/>')
 for num,beat in enumerate([64,176,256],1):
  x=21+660*(beat/1.655)/195.8
  svg.append(f'<path stroke="#fc608d" stroke-width="2" d="M{x} 42V158"/><text x="{x-22}" y="31" font-family="Consolas" font-size="14" fill="#ff87a9">{tc(beat)}</text>')
 for t in [0,30,60,90,120,150,180]:
  svg.append(f'<text x="{21+660*t/195.8}" y="179" font-family="Consolas" font-size="12" fill="#cfdfed">{time(t)[:5]}</text>')
 return ''.join(svg)+'</svg>'
page('music','04　 /　 SOUND &amp; EDIT',head('XDRIANGM　 /　 LOST AND FOUND','三次重拍，三种用途','剪辑先沿原曲铺出每分钟 99.3 拍的节拍网格，再用逐时刻的频带能量控制光强、波形和部分动作。')+f"""
<figure class="sound">{chart()}<figcaption>青色柱表示 12 个归一化频带的平均相对能量。粉色竖线是三处剪辑落点。数据取自 env.npy。</figcaption></figure>
<div class="measure"><div><h3>0.604 s</h3><p>一拍约 36.25 帧，四拍约 2.42 秒。渲染器根据每帧的时间算拍号，避免把每一拍固定取整到 36 帧而逐渐失去同步。</p></div>
<div><h3>5 ms</h3><p>分析用的单声道副本采样率为 24 kHz。每次取 1,920 个样本加汉宁窗，向前移动 120 个样本再计算频谱，每秒得到 200 组数据。</p></div></div>
<h3 class="sectiontitle">三处音乐落点</h3>
{table([('00:38.67　 /　 64 拍','第一次进入主节奏。倒计时结束，黑、白、青三色大字压进画面，四个角色近景随拍切换。'),('01:46.34　 /　 176 拍','第二次重拍用于起跑。跳跃和计分跟着四拍循环，让音乐节拍变成观众能预判的动作。'),('02:34.68　 /　 256 拍','第三次重拍让人物从星图里显露。先张臂，再分屏，最后展开完整光翼，把同一段旋律推向最大景别。')])}
<h3 class="sectiontitle">怎样读分镜页</h3>
<p class="bodytext">段落时间按音乐拍点显示，精确到百分之一秒。B 从第 0 拍开始，F 从第 0 帧开始，代表进入这段的首个成片帧。第 64 拍在 38.6707 秒附近，因此画面从 F02321 切换。剧照选取段落内最有代表性的一帧。</p>
<p class="footnote">例如，光翼跟随低频能量改变角度。片中的频率数字、代码执行与测试提示属于美术设计。</p>""")
page('tools','05　 /　 PRODUCTION',head('TOOLS　 /　 RENDERING','每一帧是怎样合成的','工程在 Windows 环境运行。Python 以同一条时间轴安排角色、文字和场景，GPU 完成背景与后期合成，最后由 FFmpeg 接收画面并加入音乐。')+
 '<div class="flow">AUDIO　→　PYTHON　→　SKIA　→　GLSL　→　NVENC　→　MP4</div>'+
 table([
 ('角色与脚本<small>Codex / ImageGen</small>','Codex 编排镜头和界面，图像生成工具按参考画风生成角色图集。<code>art.py</code> 负责逐格取图、描边、星芒、轨道和拖尾。'),
 ('时间轴与音频<small>Python 3.12 / NumPy 2.2.6</small>','<code>sound.py</code> 计算频谱并保存到 <code>env.npy</code>。<code>atlas.py</code> 把帧号换成秒数和拍号。<code>concert.py</code> 按拍号分派场景。'),
 ('二维绘制<small>skia-python 144.1</small>','Skia 在 GPU 画布上绘制文字、矢量路径、图集与蒙版。<code>desktop.py</code> 重绘 Codex 窗口。<code>part1.py</code> 至 <code>part3.py</code> 分别编排搜索、喜剧和高潮。'),
 ('图形合成<small>ModernGL 5.13.0<br>glcontext 3.2.0</small>','OpenGL 4.3 和 GLSL 负责着色。<code>bg.glsl</code> 生成星云、月海、城市和隧道，<code>post.glsl</code> 叠加光晕、颗粒、网点和色差，<code>yuv.glsl</code> 输出 BT.709 色彩。'),
 ('封面和试片<small>Pillow 13.0.0</small>','<code>covers.py</code> 调用角色和图形绘制程序排版封面，Pillow 把渲染后的像素保存为静帧和多镜头预览图。'),
 ('编码与检查<small>FFmpeg 7.1 / FFprobe</small>','使用 GeForce RTX 4060 Laptop GPU 的 NVENC 编码 H.264，音轨转为双声道 AAC。FFprobe 读取帧数、尺寸和时长。最终还对 4K 文件做了全片解码。')],'tools')+
 """<div class="bigshot">"""+shot(20)+"""<div><h3>为什么双翼能随音乐变化？</h3><p>光翼独立于角色画稿。程序从肩后画出左右两组曲线，依次改变长度和角度。低频增强时，羽片的偏转量跟着改变，星点沿翅缘亮起。</p></div></div>""",True)
page('delivery','06　 /　 MASTER FILES',head('MASTER　 /　 QUALITY CONTROL','成片规格与工程交付')+
 """<table class="files"><thead><tr><th>文件</th><th>内容</th><th>大小</th></tr></thead><tbody>
<tr><td>4K 主片</td><td>3840 × 2160　·　60 fps　·　MP4</td><td>3.09 GB</td></tr>
<tr><td>1080p 预览</td><td>1920 × 1080　·　60 fps　·　MP4</td><td>1.30 GB</td></tr>
<tr><td>横版封面</td><td>3840 × 2160　·　PNG</td><td>12.39 MB</td></tr>
<tr><td>工程源文件</td><td>本地原版含原声，GitHub 版附频谱与制作手册</td><td>20.68 MB</td></tr>
</tbody></table>
<h3 class="sectiontitle">输出与核验</h3>"""+
 table([('画面','H.264 High，BT.709，YUV 4:2:0。4K 版实测平均视频码率约 125.74 Mb/s。画面在 4K 画布重新渲染，部分角色近景的细节受源图集像素限制。'),('原声','AAC 立体声，44.1 kHz，实测平均码率约 332 kb/s。分析时采用的单声道副本只用于计算频谱，成片保留了原曲的左右声道。'),('音画同步','视频时长 195.800 秒，音轨时长约 195.803 秒。两个版本各在第 0、39、106、155、190 秒起抽取四秒，与原曲比较，五处均未检出采样偏移。')])+
 """<p class="footnote">工程包提供 Python 依赖版本和重渲染说明，字体、显卡驱动和 FFmpeg 需使用本机环境。若要更换音乐，还要重新分析频谱，并按新曲调整拍号与镜头长度。</p>
<figure class="endpic">"""+picture(23)+"""<figcaption>03:07.31 起　开场看到的是她的背影。交回星星以后，她才回头看向屏幕外。</figcaption></figure>""")
top='''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ASTRA · Lost and Found｜制作手册</title><style>'''+(here/'book.css').read_text(encoding='utf8')+'''</style></head><body>
<nav><b>ASTRA</b><div><a href="#team">制作分工</a><a href="#act1">时间轴</a><a href="#design">角色</a><a href="#music">音乐</a><a href="#tools">工具</a></div><button data-jump="0">播放全片</button></nav>
<p class="webhint">公开版不含原声或成片。用工程生成视频后可点击剧照跳转，也可选择本地视频。片中含强光与闪烁。</p>'''
metadata=[dict(title=s[2],t=frame(s[0])/60,show=tc(s[0])) for s in scenes]
end=(here/'player.txt').read_text(encoding='utf8').replace('INSERT_SCENES',json.dumps(metadata,ensure_ascii=False))
s=top+''.join(pages)+end
dest=out/'index.html'
dest.write_text(s,encoding='utf8')
print(len(pages),dest.stat().st_size)
