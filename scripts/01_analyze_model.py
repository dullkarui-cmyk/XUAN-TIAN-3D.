"""
Xuan Tian — Stage 1: inspect the supplied GLB without altering its geometry.
Run with Blender 4.x:
blender -b --python scripts/01_analyze_model.py
"""
import bpy, os, math
from mathutils import Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MODEL = os.path.join(ROOT, "models", "xuan_tian_original.glb")
REPORT_DIR = os.path.join(ROOT, "reports")
OUT_DIR = os.path.join(ROOT, "output")
os.makedirs(REPORT_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

if not os.path.exists(MODEL):
    raise FileNotFoundError(
        "Place your original model at: " + MODEL
    )

# Start clean, then import the original GLB.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=MODEL)

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
if not meshes:
    raise RuntimeError("No mesh objects were found in the GLB.")

lines = []
lines.append("XUAN TIAN — MODEL ANALYSIS")
lines.append("=" * 48)
lines.append("Source: models/xuan_tian_original.glb")
lines.append("Mesh object count: %d" % len(meshes))

total_verts = sum(len(o.data.vertices) for o in meshes)
total_faces = sum(len(o.data.polygons) for o in meshes)
lines.append("Total vertices: %d" % total_verts)
lines.append("Total polygons: %d" % total_faces)
lines.append("")
for i, obj in enumerate(meshes, 1):
    dims = obj.dimensions
    lines.append("MESH %02d: %s" % (i, obj.name))
    lines.append("  vertices: %d" % len(obj.data.vertices))
    lines.append("  polygons: %d" % len(obj.data.polygons))
    lines.append("  material slots: %d" % len(obj.material_slots))
    lines.append("  dimensions: X %.4f | Y %.4f | Z %.4f" % (dims.x, dims.y, dims.z))
    mats = [slot.material.name if slot.material else "(empty)" for slot in obj.material_slots]
    lines.append("  materials: %s" % (", ".join(mats) if mats else "(none)"))
    lines.append("")

# Report connected components (disconnected islands) per mesh.
for obj in meshes:
    me = obj.data
    adjacency = [[] for _ in me.vertices]
    for edge in me.edges:
        a, b = edge.vertices
        adjacency[a].append(b)
        adjacency[b].append(a)
    seen = set()
    components = []
    for v in range(len(me.vertices)):
        if v in seen:
            continue
        stack = [v]
        seen.add(v)
        count = 0
        while stack:
            cur = stack.pop()
            count += 1
            for nxt in adjacency[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        components.append(count)
    components.sort(reverse=True)
    lines.append("CONNECTED ISLANDS — %s" % obj.name)
    lines.append("  island count: %d" % len(components))
    lines.append("  largest island vertex counts: %s" % components[:20])
    lines.append("")

report_path = os.path.join(REPORT_DIR, "model_analysis.txt")
with open(report_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("\n".join(lines))

# Create a neutral studio render for inspection. No aura or fantasy effects.
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.render.resolution_x = 900
scene.render.resolution_y = 1200
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.film_transparent = False
scene.world.color = (0.12, 0.12, 0.12)

# Frame all mesh objects.
bpy.context.view_layer.update()
points = []
for obj in meshes:
    for corner in obj.bound_box:
        points.append(obj.matrix_world @ Vector(corner))
min_v = Vector((min(p.x for p in points), min(p.y for p in points), min(p.z for p in points)))
max_v = Vector((max(p.x for p in points), max(p.y for p in points), max(p.z for p in points)))
center = (min_v + max_v) / 2
size = max(max_v.x-min_v.x, max_v.y-min_v.y, max_v.z-min_v.z, 1.0)

# Camera faces the front of the imported model (front is assumed to be -Y).
cam_data = bpy.data.cameras.new("InspectionCamera")
cam = bpy.data.objects.new("InspectionCamera", cam_data)
scene.collection.objects.link(cam)
cam.location = (center.x, center.y - size*2.8, center.z + size*0.08)
target = center
direction = target - cam.location
cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
cam.data.type = "ORTHO"
cam.data.ortho_scale = size * 1.25
scene.camera = cam

def area_light(name, location, energy, size_light):
    data = bpy.data.lights.new(name, "AREA")
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = location
    data.energy = energy
    data.shape = "DISK"
    data.size = size_light
    obj.rotation_euler = (target - obj.location).to_track_quat("-Z", "Y").to_euler()

area_light("KeyLight", (center.x-size, center.y-size, center.z+size*1.4), 1400, size*1.2)
area_light("FillLight", (center.x+size, center.y-size*0.6, center.z+size*0.5), 850, size*1.4)
area_light("RimLight", (center.x, center.y+size, center.z+size), 1100, size)

# Keep imported materials as they are. Render is for inspection only.
scene.render.filepath = os.path.join(OUT_DIR, "xuan_tian_analysis_preview.png")
bpy.ops.render.render(write_still=True)

# Export an analysis copy; original file is never overwritten.
export_path = os.path.join(OUT_DIR, "xuan_tian_analysis_copy.glb")
bpy.ops.export_scene.gltf(
    filepath=export_path,
    export_format="GLB",
    use_selection=False
)
print("Analysis complete. Original model was not overwritten.")
