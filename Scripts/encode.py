import bpy,sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shots import *
if not bpy.app.background:raise RuntimeError('Use a clean background process')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
seq=Path(os.getenv('AS_CACHE',ROOT.parent.parent/'work')).resolve()/'frames'
n=sum(a[3] for a in shots)*fps
files=[seq/f'{i:04}.jpg' for i in range(n)]
assert all(p.is_file() for p in files)
r=sc.render;r.resolution_x=1920;r.resolution_y=1080;r.resolution_percentage=100;r.fps=fps
sc.frame_start=1;sc.frame_end=n;sc.view_settings.view_transform='Standard';sc.view_settings.look='None'
sc.sequencer_colorspace_settings.name='sRGB'
strip=sc.sequence_editor_create().strips.new_image('AeroStores',str(files[0]),channel=1,frame_start=1)
for p in files[1:]:strip.elements.append(p.name)
strip.frame_final_duration=n
r.image_settings.file_format='FFMPEG';r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264';r.ffmpeg.audio_codec='NONE'
r.ffmpeg.constant_rate_factor='PERC_LOSSLESS';r.ffmpeg.ffmpeg_preset='GOOD';r.ffmpeg.gopsize=fps
r.filepath=str(ROOT/'Renders'/'AeroStores.mp4')
bpy.ops.render.render(animation=True)

