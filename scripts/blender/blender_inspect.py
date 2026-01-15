import bpy
import os

# --- 1. CONFIGURATION ---
# Path to your FBX model
file_path = "/Users/kevinwoods/Desktop/white tara/3d_model/GreenTaraRevReverse.fbx"

def inspect_tara_geometry():
    # Clear existing objects in the scene
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()

    # --- 2. IMPORT THE MODEL ---
    print(f"Importing: {file_path}")
    if os.path.exists(file_path):
        bpy.ops.import_scene.fbx(filepath=file_path)
    else:
        print("ERROR: File not found!")
        return

    # --- 3. ANALYZE BOUNDS & SCALE ---
    # Find the main mesh (Green Tara)
    tara_obj = None
    for obj in bpy.context.scene.objects:
        if obj.type == 'MESH':
            tara_obj = obj
            break
            
    if not tara_obj:
        print("No mesh found in the FBX!")
        return

    # Get dimensions in meters (Blender units)
    dims = tara_obj.dimensions
    height = dims.z
    width = dims.x
    
    # --- 4. SACRED RATIO CALCULATION (GELUG/MENRI) ---
    # In Menri, Total Seated Height = 5 Faces (60 sor-mo)
    # We will derive the "Implicit Face Unit" (U) from the current height
    implied_U = height / 5.0
    implied_SOR = implied_U / 12.0
    
    print("-" * 30)
    print(f"MODEL ANALYSIS: {tara_obj.name}")
    print(f"Total Height: {height:.3f}m")
    print(f"Total Width: {width:.3f}m")
    print(f"Implied Face Unit (U): {implied_U:.4f}m")
    print(f"Implied Digit Unit (sor): {implied_SOR:.4f}m")
    
    # Check Shoulder-to-Waist Ratio (Should be 2:1 in Menri)
    aspect_ratio = width / height
    print(f"Aspect Ratio (W/H): {aspect_ratio:.3f}")
    print("-" * 30)

    # --- 5. INITIAL SACRED MARKER ---
    heart_y = implied_U * 2.5
    bpy.ops.mesh.primitive_uv_sphere_add(radius=implied_SOR * 2, location=(0, 0, heart_y))
    heart_marker = bpy.context.active_object
    heart_marker.name = "Sacred_Heart_Center"
    
    # Create Gold Material
    gold_mat = bpy.data.materials.new(name="SacredGold")
    gold_mat.use_nodes = True
    nodes = gold_mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs['Base Color'].default_value = (1.0, 0.8, 0.1, 1.0) # Gold
    bsdf.inputs['Metallic'].default_value = 1.0
    bsdf.inputs['Roughness'].default_value = 0.2
    
    heart_marker.data.materials.append(gold_mat)
    
    print("Placed Sacred Heart Center marker (Gold).")

# Run the analysis
inspect_tara_geometry()
