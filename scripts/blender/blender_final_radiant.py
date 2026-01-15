import bpy
import os

file_path = "/Users/kevinwoods/Desktop/white tara/3d_model/GreenTaraRevReverse.fbx"
output_path = "/Users/kevinwoods/Desktop/white tara/renders/FINAL_RADIANT_TARA.png"

def create_final_radiant_render():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    bpy.ops.import_scene.fbx(filepath=file_path)
    
    total_height = 0.054
    U = total_height / 5.0 
    
    white_mat = bpy.data.materials.new(name="Final_White_Radiance")
    white_mat.use_nodes = True
    bsdf = white_mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs['Base Color'].default_value = (1.0, 1.0, 1.0, 1.0)
    bsdf.inputs['Roughness'].default_value = 0.05
    bsdf.inputs['Subsurface Weight'].default_value = 0.2
    
    gold_mat = bpy.data.materials.new(name="Final_Radiant_Gold")
    gold_mat.use_nodes = True
    bsdf = gold_mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs['Base Color'].default_value = (1.0, 0.7, 0.1, 1.0)
    bsdf.inputs['Metallic'].default_value = 1.0
    bsdf.inputs['Roughness'].default_value = 0.1
    bsdf.inputs['Emission Color'].default_value = (1.0, 0.6, 0.1, 1.0)
    bsdf.inputs['Emission Strength'].default_value = 0.5

    seed_mat = bpy.data.materials.new(name="Final_TAM_Green")
    seed_mat.use_nodes = True
    bsdf = seed_mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs['Base Color'].default_value = (0.0, 1.0, 0.3, 1.0)
    bsdf.inputs['Emission Color'].default_value = (0.0, 1.0, 0.4, 1.0)
    bsdf.inputs['Emission Strength'].default_value = 10.0 

    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            name = obj.name.lower()
            obj.data.materials.clear()
            if "mantra" in name:
                obj.data.materials.append(gold_mat)
            elif "seed" in name:
                obj.data.materials.append(seed_mat)
            else:
                obj.data.materials.append(white_mat)

    seed_meshes = [obj for obj in bpy.context.scene.objects if "planartrimmedsurface" in obj.name.lower() and obj.type == 'MESH']
    if seed_meshes:
        bpy.ops.object.select_all(action='DESELECT')
        for m in seed_meshes: m.select_set(True)
        bpy.context.view_layer.objects.active = seed_meshes[0]
        bpy.ops.object.join()
        master_seed = bpy.context.active_object
        
        placement_map = {
            "Heart": ([0, 0, 2.6*U], [0,0,0], 0.4),
            "Brow": ([0, -0.1*U, 4.4*U], [1.57,0,0], 0.2),
            "Palm_R": ([1.6*U, -0.6*U, 1.0*U], [1.57, 0.5, 0], 0.25),
            "Palm_L": ([-0.6*U, 0.6*U, 2.1*U], [-1.57, -0.5, 0], 0.25),
            "Sole_R": ([0.7*U, -1.0*U, 0.6*U], [0, 0, 0], 0.25),
            "Sole_L": ([-0.7*U, -1.0*U, 0.6*U], [0, 0, 0], 0.25),
        }
        
        for name, (loc, rot, sca) in placement_map.items():
            copy = master_seed.copy()
            copy.data = master_seed.data.copy()
            copy.name = f"TAM_{name}"
            bpy.context.collection.objects.link(copy)
            copy.location = loc
            copy.rotation_euler = rot
            copy.scale = (sca, sca, sca)
            copy.data.materials.clear()
            copy.data.materials.append(seed_mat)
        
        master_seed.hide_render = True

    scene = bpy.context.scene
    scene.render.engine = 'CYCLES' 
    bpy.ops.object.camera_add(location=(0.4, -0.4, 0.25), rotation=(1.2, 0, 0.8))
    scene.camera = bpy.context.object
    bpy.ops.object.light_add(type='AREA', location=(1, -1, 3))
    bpy.context.object.data.energy = 500
    scene.render.filepath = output_path
    bpy.ops.render.render(write_still=True)

if __name__ == "__main__":
    create_final_radiant_render()
