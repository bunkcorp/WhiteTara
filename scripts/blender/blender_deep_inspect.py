import bpy
import os

file_path = "/Users/kevinwoods/Desktop/white tara/3d_model/GreenTaraRevReverse.fbx"

def deep_inspect():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()

    if not os.path.exists(file_path):
        print("ERROR: File not found!")
        return
    
    bpy.ops.import_scene.fbx(filepath=file_path)

    print("\n" + "="*50)
    print("DEEP GEOMETRY & STRUCTURE ANALYSIS")
    print("="*50)

    # 1. Hierarchy and Object Types
    print("\n[1] SCENE HIERARCHY:")
    for obj in bpy.context.scene.objects:
        parent_name = obj.parent.name if obj.parent else "None"
        print(f" - {obj.name} (Type: {obj.type}, Parent: {parent_name})")

    # 2. Mesh Details
    print("\n[2] MESH DATA DETAILS:")
    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            mesh = obj.data
            v_count = len(mesh.vertices)
            f_count = len(mesh.polygons)
            print(f" - Object: {obj.name}")
            print(f"   Vertices: {v_count}, Polygons: {f_count}")
            
            # Vertex Groups
            if obj.vertex_groups:
                v_groups = [vg.name for vg in obj.vertex_groups]
                print(f"   Vertex Groups ({len(v_groups)}): {', '.join(v_groups[:10])}...")
            else:
                print("   Vertex Groups: None")

            # UV Maps
            uv_maps = [uv.name for uv in mesh.uv_layers]
            print(f"   UV Maps: {uv_maps}")

    # 3. Materials & Textures
    print("\n[3] MATERIALS & TEXTURE SLOTS:")
    for mat in bpy.data.materials:
        print(f" - Material: {mat.name}")
        if mat.use_nodes:
            for node in mat.node_tree.nodes:
                if node.type == 'TEX_IMAGE' and node.image:
                    print(f"   Texture: {node.image.filepath}")

    # 4. Rigging & Animation
    print("\n[4] RIGGING & ANIMATION:")
    armatures = [obj for obj in bpy.context.scene.objects if obj.type == 'ARMATURE']
    if armatures:
        for arm in armatures:
            print(f" - Armature: {arm.name}")
            bones = [bone.name for bone in arm.data.bones]
            print(f"   Bones ({len(bones)}): {', '.join(bones[:15])}...")
    else:
        print(" - No Armatures (Bones) found.")

    actions = bpy.data.actions
    if actions:
        print(f"\n[5] ACTIONS (Animations): {len(actions)}")
        for act in actions:
            print(f" - {act.name}")
    else:
        print("\n[5] ACTIONS (Animations): None found.")

    print("\n" + "="*50)

deep_inspect()
