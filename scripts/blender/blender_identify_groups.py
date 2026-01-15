import bpy
import os

file_path = "/Users/kevinwoods/Desktop/white tara/3d_model/GreenTaraRevReverse.fbx"
output_path = "/Users/kevinwoods/Desktop/white tara/renders/IDENTIFIED_GROUPS.png"

def create_identified_render():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    bpy.ops.import_scene.fbx(filepath=file_path)

    def create_id_mat(name, color):
        mat = bpy.data.materials.new(name=name)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        bsdf.inputs['Base Color'].default_value = color
        return mat

    mantra_mat = create_id_mat("ID_Mantra", (1, 0, 0, 1)) # Red
    seed_mat = create_id_mat("ID_Seed", (0, 0, 1, 1))     # Blue
    body_mat = create_id_mat("ID_Body", (0, 1, 0, 1))     # Green

    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            obj.data.materials.clear()
            name = obj.name.lower()
            parent_name = obj.parent.name.lower() if obj.parent else ""
            if "sepmantra" in name or "sepmantra" in parent_name:
                obj.data.materials.append(mantra_mat)
            elif "seed" in name or "seed" in parent_name:
                obj.data.materials.append(seed_mat)
            else:
                obj.data.materials.append(body_mat)

    bpy.ops.object.camera_add(location=(0.3, -0.3, 0.2), rotation=(1.1, 0, 0.78))
    bpy.context.scene.camera = bpy.context.object
    bpy.ops.object.light_add(type='SUN', location=(1, -1, 2))
    bpy.context.object.data.energy = 5

    bpy.ops.object.select_all(action='DESELECT')
    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            obj.select_set(True)
    bpy.ops.view3d.camera_to_view_selected()

    scene = bpy.context.scene
    scene.render.filepath = output_path
    scene.render.image_settings.file_format = 'PNG'
    scene.render.engine = 'BLENDER_EEVEE'
    bpy.ops.render.render(write_still=True)

if __name__ == "__main__":
    create_identified_render()
