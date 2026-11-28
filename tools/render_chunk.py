import bpy,sys
a=sys.argv[sys.argv.index('--')+1:];f0,f1,samples=int(a[0]),int(a[1]),int(a[2])
sc=bpy.context.scene
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=samples
sc.cycles.use_denoising=True
try: sc.cycles.denoiser='OPENIMAGEDENOISE'
except Exception: pass
sc.render.resolution_x=1280;sc.render.resolution_y=720;sc.render.resolution_percentage=100
sc.render.threads_mode='AUTO'
sc.frame_start=f0;sc.frame_end=f1
sc.render.image_settings.file_format='PNG'
sc.render.filepath='out/f_'
bpy.ops.render.render(animation=True)
