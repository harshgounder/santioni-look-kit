# build our character (the old mapmaker) in Blender 5.2 from an MPFB base body (MakeHuman assets are CC0)
# usage: blender -b --factory-startup --python art/character/build_mapmaker.py -- OUT.glb [WALK_SOURCE.glb]
# WALK_SOURCE = a glTF with a walk action, mapped onto our Mixamo-NAMED rig by retarget.py. shipped walk: the CC0
# Quaternius Universal Animation Library with WALK_MAP=rigify (art/character/SOURCES.md has the exact command).
# a walk taken from a Mixamo-derived source (e.g. the three.js Xbot) stays local (*.local*.glb, git-ignored).
# step 1 (this file so far): body proportions + Mixamo-compatible rig + clean export copy + glTF with explicit flags
import importlib, sys, bpy

def dynamic_import(pkg, key):  # MPFB is an extension: its absolute module path is only known at run time
    for m in sys.modules:
        if m.endswith(pkg):
            return getattr(importlib.import_module(m), key)
    raise ValueError(pkg)

if 'mpfb' not in {a.module.split('.')[-1] for a in bpy.context.preferences.addons}:
    bpy.ops.preferences.addon_enable(module='bl_ext.blender_org.mpfb')
HumanService = dynamic_import('mpfb.services.humanservice', 'HumanService')
TargetService = dynamic_import('mpfb.services.targetservice', 'TargetService')
HumanObjectProperties = dynamic_import('mpfb.entities.objectproperties', 'HumanObjectProperties')
ExportService = dynamic_import('mpfb.services.exportservice', 'ExportService')
ObjectService = dynamic_import('mpfb.services.objectservice', 'ObjectService')

args = sys.argv[sys.argv.index('--') + 1:]
out, walk_src = args[0], (args[1] if len(args) > 1 else None)
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)

body = HumanService.create_human()
# MPFB macros are 0..1: gender 1 = female, age 0.5 = 25 y, 1.0 = 90 y
for k, v in {'gender': 1.0, 'age': 0.9, 'muscle': 0.35, 'weight': 0.3, 'height': float(__import__('os').environ.get('MM_HEIGHT', '0.55')), 'proportions': 0.6}.items():
    HumanObjectProperties.set_value(k, v, entity_reference=body)
TargetService.reapply_macro_details(body)
rig = HumanService.add_builtin_rig(body, 'mixamo')
# MM_OUTFIT=robe: the CC0 Monk's robe (+ a CC0 hood variant, MM_HOOD=up|off|none) from the MakeHuman community, fitted
# to the body by MPFB (art/character/SOURCES.md has URLs + sha256; files in sources/monks_robe, git-ignored).
# MPFB fits the shape; dress.py then re-weights it like the scripted coat (skirt blended to the hips, so the hem
# does not split between the legs). default since 2026-10-11 (visual audit fix 3); MM_OUTFIT=coat keeps the scripted coat + sleeves.
import os
OUTFIT, HOOD = os.environ.get('MM_OUTFIT', 'robe'), os.environ.get('MM_HOOD', 'up')
garments = []
if OUTFIT == 'robe':
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources', 'monks_robe')
    files = [('mapmaker_robe', 'Monks_Robe.mhclo')] + ({'up': [('mapmaker_hood', 'Monks_Hood.mhclo')], 'off': [('mapmaker_hood', 'Monks_Hood_Off.mhclo')]}.get(HOOD, []))
    for name, f in files:
        g = HumanService.add_mhclo_asset(os.path.join(src, f), body, asset_type='Clothes', subdiv_levels=0)
        g.name = name; garments.append(name)
    print('GARMENTS', garments)

root = ExportService.create_character_copy(body, name_suffix='_export')
mesh = ObjectService.find_object_of_type_amongst_nearest_relatives(root, 'Basemesh')
# with garments the body keeps its hidden verts until dress.py has copied weights from them (masks applied there)
ExportService.bake_modifiers_remove_helpers(mesh, bake_masks=not garments, bake_subdiv=False, remove_helpers=True, also_proxy=True)
for o in list(bpy.data.objects):                      # keep only the export copy
    if o is not root and o.parent is not root and o is not mesh:
        bpy.data.objects.remove(o)
mesh.name, root.name = 'mapmaker_body', 'mapmaker_rig'
# bake the macro shape keys into the mesh: the exporter would otherwise write the un-morphed basis while the
# skeleton was fitted to the morphed body (seen 2026-10-10: basis 1.67 m vs morphed 2.12 m)
if mesh.data.shape_keys:
    bpy.context.view_layer.objects.active = mesh
    bpy.ops.object.select_all(action='DESELECT'); mesh.select_set(True)
    bpy.ops.object.shape_key_remove(all=True, apply_mix=True)
print('BODY verts', len(mesh.data.vertices), 'bones', len(root.data.bones), 'first bones', [b.name for b in root.data.bones][:4])
ev = mesh.evaluated_get(bpy.context.evaluated_depsgraph_get()); zs = [(mesh.matrix_world @ v.co).z for v in ev.data.vertices]
print('BODY height m (evaluated, world)', round(max(zs) - min(zs), 3), 'shape keys', len(mesh.data.shape_keys.key_blocks) if mesh.data.shape_keys else 0)

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dress import dress
garment_objs = [o for o in bpy.data.objects if any(o.name.startswith(n) for n in garments) and o.parent is root]
for o in garment_objs: o.name = next(n for n in garments if o.name.startswith(n))     # drop the _export suffix
# fail loudly: with no garments found dress() would quietly build the coat, and the body's masks (not baked above)
# would never be applied
assert len(garment_objs) == len(garments), f'garments {garments} but found {[o.name for o in garment_objs]}'
outfit = dress(mesh, root, bake=os.environ.get('MM_BAKE', '1') == '1', garments=garment_objs, hat=os.environ.get('MM_HAT', '0' if garments and HOOD == 'up' else '1') == '1')   # no hat over a raised hood

if walk_src:
    # snap our rig to a Mixamo skeleton with MPFB's own operator (world-space copy rotation + hips location),
    # then bake to plain keys and drop the source
    before = set(bpy.data.objects)
    import os
    bpy.ops.import_scene.gltf(filepath=walk_src, bone_heuristic=os.environ.get('BONE_HEURISTIC', 'FORTUNE'))  # BLENDER flips the legs (tested 2026-10-10)
    src_objs = [o for o in bpy.data.objects if o not in before]
    src = next(o for o in src_objs if o.type == 'ARMATURE')
    # WALK_ACTION picks the clip by name (CC0 Quaternius library: Walk_Loop); WALK_MAP = mixamo | rigify
    want = os.environ.get('WALK_ACTION', '').lower()
    act = next(a for a in bpy.data.actions if (want and a.name.lower().startswith(want)) or (not want and 'walk' in a.name.lower()))
    from retarget import MAPS
    name_map = MAPS[os.environ.get('WALK_MAP', 'mixamo')]
    src.animation_data_create(); src.animation_data.action = act
    if hasattr(src.animation_data, 'action_slot') and act.slots: src.animation_data.action_slot = act.slots[0]
    f0, f1 = map(int, act.frame_range)
    # match proportions: scale the source skeleton so its rest hips sit at our rest hip height
    hip = lambda a, n='mixamorig:Hips': (a.matrix_world @ a.data.bones[n].head_local).z
    src.scale *= hip(root) / hip(src, name_map.get('mixamorig:Hips', 'mixamorig:Hips')); bpy.context.view_layer.update()
    print('HIPS ours', round(hip(root), 3), 'source after scale', round(hip(src, name_map.get('mixamorig:Hips', 'mixamorig:Hips')), 3))
    print('WALK source', src.name, 'action', act.name, 'frames', f0, f1)
    bpy.ops.object.select_all(action='DESELECT')
    src.select_set(True); root.select_set(True); bpy.context.view_layer.objects.active = src
    from retarget import bake          # MPFB's map_mixamo flips bones when rolls differ, see retarget.py
    bake(src, root, f0, f1, name_map)
    for o in src_objs: bpy.data.objects.remove(o)
    for a in list(bpy.data.actions):
        if a is not root.animation_data.action: bpy.data.actions.remove(a)
    print('BAKED', root.animation_data.action.name, f0, f1)

bpy.ops.object.select_all(action='DESELECT')
root.select_set(True)
for o in outfit: o.select_set(True)
bpy.context.view_layer.objects.active = root
# explicit flags (research D6 + LIE-HUNT #2): no stray COLOR_0, custom attributes on, no animation yet
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', use_selection=True, export_skins=True,
                          export_animations=bool(walk_src), export_animation_mode='ACTIONS', export_vertex_color='NONE', export_all_vertex_colors=False,
                          export_attributes=True, export_yup=True)
print('WROTE', out)
