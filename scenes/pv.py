import bpy,sys,time
bpy.ops.wm.open_mainfile(filepath='part01.blend')
sc=bpy.context.scene
for f in [30,100,200]:
    sc.frame_set(f);sc.render.filepath='/tmp/claude-0/-home-claude/3ead122e-1d5f-5df0-bbd4-755e105d1155/scratchpad/farm/pv_%04d.png'%f
    bpy.ops.render.render(write_still=True)
