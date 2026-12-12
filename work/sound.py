from pathlib import Path
import os,shutil
import numpy as np,subprocess
here=Path(__file__).resolve().parent
f=str(here.parent/'Lost and Found_XdrianGM.mp3')
ff=os.getenv('ASTRA_FFMPEG') or shutil.which('ffmpeg') or 'ffmpeg'
def check_audio():
 if not Path(f).is_file():
  raise SystemExit("找不到原声。请将自备的 Lost and Found_XdrianGM.mp3 放在项目根目录，或使用 silent 模式。")
if __name__=='__main__':
 check_audio()
 a=np.frombuffer(subprocess.check_output([ff,'-loglevel','error','-i',f,'-ac','1','-ar','24000','-f','f32le','-']),'f4')
 print(len(a)/24000)
 hop=120
 h=np.hanning(1920)
 spec=np.concatenate([abs(np.fft.rfft(y*h,axis=1)) for y in np.array_split(np.lib.stride_tricks.sliding_window_view(np.pad(a,960),1920)[::hop],100)])
 br=np.array([3,6,10,16,25,40,64,95,160,240,380,660,930])
 b=np.stack([np.sqrt((spec[:,l:r]**2).sum(1)) for l,r in zip(br[:-1],br[1:])],1)
 b=np.clip(b/np.percentile(b,99,axis=0),0,1.2)
 np.save(here/'env.npy',b.astype('f'))
