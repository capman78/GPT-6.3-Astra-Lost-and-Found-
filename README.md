# GPT-6.3 Astra · Lost and Found

> 我弄丢了一颗星。能帮我找回来吗？

[![银白发的 Astra 回眸，左侧是 Lost and Found 片名](docs/guide/cover.jpg)](docs/cover-4k.png)

**[下载公开工程 ZIP](https://github.com/capman78/GPT-6.3-Astra-Lost-and-Found-/archive/refs/heads/main.zip) · [12 页制作手册](docs/production-guide.pdf) · [4K 封面](docs/cover-4k.png) · [版权与署名](COPYRIGHT.md)**

这支 3 分 15.8 秒的非官方动画 MV 始于一句委托：“GPT，你去做一个视频，最大程度体现你（GPT-6.3 Astra）的能力。” 片中的 Astra 在 Codex 收到寻星请求，尝试分析频谱、修复代码，又跳进一款像素游戏。最后，屏幕上多了一份名为 `lost.star` 的附件。

**3840 × 2160 · 60 fps · 11,748 帧 · 99.3 BPM · 7 张角色图集 · 32 个姿态**

> [!WARNING]
> 片中含快速明暗切换、强光与故障闪烁。对闪光敏感的观众请谨慎观看。

## 音乐与美术署名

| 内容 | 作者及权利说明 |
| --- | --- |
| 配乐《Lost and Found》 | **XdrianGM** · © 2023 XdrianGM · ℗ 2023 XdrianGM。见 [Spotify 发行信息](https://open.spotify.com/track/7Hco4BS8XTZRM9IqqGMPEr) |
| AI 娘立绘库及角色设计 | **B站冰姓苦力怕、ZipZipPipe**。原立绘和相关角色设计著作权归相应作者各自所有 |
| 创意与视觉指导 | [Capman / capman78](https://github.com/capman78) |
| 制作 | OpenAI Codex 辅助编剧、分镜、动画编程与合成，ImageGen 生成演出画稿 |
| 形式参考 | [Nyankomintsu 的 world.execute(me) 歌词 MV](https://github.com/Nyankomintsu/world-execute-me-lyric-mv) |

本项目软件沿用 [MIT 许可证](LICENSE)。第三方音乐、原始立绘和角色设计不随代码授权。详见 [COPYRIGHT.md](COPYRIGHT.md)。片中 Codex 界面为剧情重绘，GPT-6.3 Astra 是角色名称。

**公开版包含渲染程序、7 张演出图集、12 频带能量数据、封面、分镜剧照和手册。** 不含原曲 MP3、带原声成片、原始 AI 娘立绘库或本地完整包。没有原曲也可以渲染静帧或完整无声版。

## 从请求到回眸

| 分屏搜索 | 三个办法 | 光翼展开 |
| --- | --- | --- |
| ![分屏](docs/guide/f04.jpg) | ![像素墨镜](docs/guide/f10.jpg) | ![光翼](docs/guide/f20.jpg) |

| 起始时间 | 节拍 | 演出 |
| --- | ---: | --- |
| 00:00.00 | 0 | 冷启动，背影与扫描线 |
| 00:09.67 | 16 | Codex 收到请求，Astra 伸手接下委托 |
| 00:19.34 | 32 | 音频、代码、星图三路搜索 |
| 00:38.67 | 64 | 片名切入，审查代码并对齐资料 |
| 01:02.84 | 104 | 分身矩阵解体，信号中断 |
| 01:17.34 | 128 | 月光下的“还在吗？” |
| 01:27.01 | 144 | 工程师、脱口秀、小游戏三种方案 |
| 01:46.34 | 176 | STAR DASH，像素跑者跳跃六次 |
| 02:05.68 | 208 | 八姿态奔跑与跃迁 |
| 02:25.02 | 240 | 从一行代码拉远至球形星图 |
| 02:34.68 | 256 | 抬臂、光翼、分身汇聚 |
| 03:03.69 | 304 | 归还 lost.star，回眸与片尾署名 |

下载并解压后，在浏览器里打开 [docs/index.html](docs/index.html) 即可阅读本地互动手册。24 个分镜节点附有起始帧号、时间码和函数名。渲染完成后点击剧照可定位本地视频，播放器可切换无声版和有声版，也支持手动选择本机成片。

## 在 Windows 上运行

已测试 Python 3.12、OpenGL 4.3 和 FFmpeg 7.1。图形部分需要支持 OpenGL 的显卡和驱动。FFmpeg 默认从 PATH 查找，也可通过环境变量 `ASTRA_FFMPEG` 指定可执行文件。字体取自 Windows 字体目录，缺少微软雅黑、思源宋体、Bodoni MT、Impact、Agency FB 等字体时排版可能变化。

在工程根目录打开 PowerShell，建立独立 Python 环境。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe work/atlas.py still 1920 274 315
```

最后一条命令使用音乐拍号，输出 `work/s274.png` 和 `work/s315.png`。导出全片用以下命令，参数为视频宽度。输出写入 `outputs/`，同名文件会被覆盖。

```powershell
# 利用内置频谱渲染 1080p 无声版
.\.venv\Scripts\python.exe -u work/atlas.py silent 1920

# 生成 4K 封面，保存到 work/cover2.png
.\.venv\Scripts\python.exe work/covers.py 3840 2
```

默认使用 NVIDIA NVENC。没有 NVENC 时，在渲染前设置 `$env:ASTRA_ENCODER = "libx264"`，让 FFmpeg 用 CPU 编码。画面合成仍需 OpenGL。

### 带音乐重渲染

自行准备有权使用的原曲版本，文件名为 `Lost and Found_XdrianGM.mp3`，放在与 `README.md` 同级的目录。原版长约 195.803 秒，第 0 拍与音频起点对齐。

```powershell
.\.venv\Scripts\python.exe -u work/atlas.py full 3840
```

如需更新音频分析，可执行 `python work/sound.py`（使用已安装依赖的环境）。这会覆盖 `work/env.npy`。更换曲目时，还需调整 `work/atlas.py` 的时长、速度及 `work/concert.py` 的分镜拍号。

## 工程结构

| 文件 | 作用 |
| --- | --- |
| [work/atlas.py](work/atlas.py) · [work/concert.py](work/concert.py) | 离屏渲染、节拍分派、输出编码 |
| [work/desktop.py](work/desktop.py) · [work/art.py](work/art.py) | Codex 界面、片尾署名、角色与图形绘制 |
| [part1](work/part1.py) · [part2](work/part2.py) · [part3](work/part3.py) | 搜索、喜剧与像素跑酷、追逐和光翼 |
| [work/sound.py](work/sound.py) · `work/env.npy` | 原曲每 5 毫秒一组的 12 频带能量数据 |
| `work/cel2.png` 至 `work/cel8.png` | 演出所用的透明角色图集 |
| [bg](work/bg.glsl) · [post](work/post.glsl) · [yuv](work/yuv.glsl) | 场景着色、后期效果与 BT.709 转换 |
| [docs/guide](docs/guide) | 手册生成脚本、样式和剧照。运行 `python docs/guide/build.py` 可重建 HTML，浏览器打印即可保存 PDF |

公开工程已在片尾补充歌曲与 AI 娘立绘库署名。制作手册中的码率和音轨参数来自原始本地母版。

