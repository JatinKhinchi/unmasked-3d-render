import bpy,sys
a=sys.argv[sys.argv.index('--')+1:];f0,f1,samples=int(a[0]),int(a[1]),int(a[2])
sc=bpy.context.scene
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=samples
cy.use_adaptive_sampling=True;cy.adaptive_threshold=0.04
cy.use_denoising=True
try: cy.denoiser='OPENIMAGEDENOISE'
except Exception: pass
cy.max_bounces=4;cy.diffuse_bounces=2;cy.glossy_bounces=2;cy.transmission_bounces=2;cy.volume_bounces=0
cy.caustics_reflective=False;cy.caustics_refractive=False;cy.sample_clamp_indirect=6
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100
sc.render.fps=24
sc.frame_start=f0;sc.frame_end=f1
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.compression=3
sc.render.filepath='out/f_'
bpy.ops.render.render(animation=True)
