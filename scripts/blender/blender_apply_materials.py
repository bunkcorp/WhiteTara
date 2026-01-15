import bpy

def apply_sacred_materials():
    # 1. Create Sacred White (Body)
    white_mat = bpy.data.materials.new(name="Sacred_White_Radiance")
    white_mat.use_nodes = True
    nodes = white_mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs['Base Color'].default_value = (1.0, 1.0, 1.0, 1.0)
    bsdf.inputs['Roughness'].default_value = 0.1
    bsdf.inputs['Subsurface Weight'].default_value = 0.1
    bsdf.inputs['Emission Color'].default_value = (1.0, 1.0, 1.0, 1.0)
    bsdf.inputs['Emission Strength'].default_value = 0.05 

    # 2. Create Sacred Gold (Jewelry/Mantra)
    gold_mat = bpy.data.materials.new(name="Sacred_Ancient_Gold")
    gold_mat.use_nodes = True
    nodes = gold_mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs['Base Color'].default_value = (1.0, 0.8, 0.1, 1.0)
    bsdf.inputs['Metallic'].default_value = 1.0
    bsdf.inputs['Roughness'].default_value = 0.15

    # 3. Create Sacred Green (Mantra/Utpala)
    green_mat = bpy.data.materials.new(name="Sacred_Utpala_Green")
    green_mat.use_nodes = True
    nodes = green_mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs['Base Color'].default_value = (0.0, 0.5, 0.2, 1.0)
    bsdf.inputs['Emission Color'].default_value = (0.0, 1.0, 0.4, 1.0)
    bsdf.inputs['Emission Strength'].default_value = 0.2

    # --- Apply to Objects ---
    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            name = obj.name.lower()
            obj.data.materials.clear()
            if "mantra" in name:
                obj.data.materials.append(gold_mat)
            elif "seed" in name:
                obj.data.materials.append(green_mat)
            else:
                obj.data.materials.append(white_mat)

def main():
    file_path = "/Users/kevinwoods/Desktop/white tara/3d_model/GreenTaraRevReverse.fbx"
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    bpy.ops.import_scene.fbx(filepath=file_path)
    apply_sacred_materials()
    bpy.ops.wm.save_as_mainfile(filepath="/Users/kevinwoods/Desktop/white tara/renders/GreenTara_SacredMaterials.blend")

main()
