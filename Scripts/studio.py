from geometry import *
def studio(scene):
    scene.unit_settings.system='METRIC'
    scene.render.engine='CYCLES';scene.cycles.samples=32;scene.cycles.max_bounces=4
    scene.cycles.use_denoising=True;scene.cycles.use_adaptive_sampling=True
    scene.render.resolution_percentage=100;scene.render.resolution_x=2560;scene.render.resolution_y=1440
    scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
    world=bpy.data.worlds.new('Slate');scene.world=world;world.use_nodes=True
    nt=world.node_tree;bg=nt.nodes.get('Background')
    bg.inputs[0].default_value=(.51,.58,.7,1);bg.inputs[1].default_value=.48
    lp=nt.nodes.new('ShaderNodeLightPath');mix=nt.nodes.new('ShaderNodeMixRGB')
    mix.inputs[1].default_value=(.51,.58,.7,1);mix.inputs[2].default_value=(.03,.051,.085,1)
    nt.links.new(lp.outputs[0],mix.inputs[0]);nt.links.new(mix.outputs[0],bg.inputs[0])
    st=bpy.data.collections.new('STUDIO');scene.collection.children.link(st)
    def aim(obj,loc):
        st.objects.link(obj);obj.location=loc;obj.rotation_euler=(-V(loc)).to_track_quat('-Z','Y').to_euler()
    for name,loc,w,h,power,c in [('Key',(-2,-3,4),5,2,400,(1,.93,.83)),('Rim',(1,2,2.5),4,.8,480,(.68,.83,1)),('Fill',(-3,1,-1),3,1.2,125,(.88,.96,1)),('Strip',(3,-2,-3),4,.4,155,(1,.82,.64))]:
        data=bpy.data.lights.new(name,'AREA');data.shape='RECTANGLE';data.size=w;data.size_y=h;data.energy=power;data.color=c
        aim(bpy.data.objects.new(name,data),loc)
    cam=bpy.data.cameras.new('Review');o=bpy.data.objects.new('Review',cam);aim(o,(-3,-7,3))
    cam.type='ORTHO';cam.ortho_scale=4.45;scene.camera=o
    scene.render.filepath='//Review.png'
    return o
def gpu(scene):
    cp=bpy.context.preferences.addons['cycles'].preferences
    for tp in ['OPTIX','CUDA','HIP','METAL']:
        try:
            ds=cp.get_devices_for_type(tp)
            if not any(d.type==tp for d in ds):continue
            cp.compute_device_type=tp
            for d in cp.devices:d.use=d.type==tp
            scene.cycles.device='GPU';return
        except Exception:pass
def instance(c,scene,p=(0,0,0)):
    i=bpy.data.objects.new(c.name+'_view',None);i.instance_type='COLLECTION';i.instance_collection=c;i.location=p;i.empty_display_size=.03;scene.collection.objects.link(i)
    return i

