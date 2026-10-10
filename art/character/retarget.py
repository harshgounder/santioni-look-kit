# bake a walk from a source Mixamo-named skeleton onto our rig (Blender 5.2), written because MPFB's
# world-space copy-rotation flips bones ~180 deg when the two rigs' bone rolls differ (measured 2026-10-10:
# hips 146 deg, thighs 164-175 deg off rest, which flipped the skirt up).
# rules: torso, legs, head: copy the source bone's CHANGE from its own rest onto our rest (roll-proof).
#        arms (rest poses differ, T vs A): point our bone along the source bone's direction (swing only).
#        hips also takes the source hips position. fingers stay at rest.
import bpy
from mathutils import Matrix

ARMS = ('Shoulder', 'Arm', 'ForeArm', 'Hand')

# source rigs that don't use Mixamo names: our bone -> their bone (classification by OUR name stays the same)
def _side(m, r): return {f'mixamorig:Left{k}': v.format(s='L') for k, v in m.items()} | {f'mixamorig:Right{k}': v.format(s='R') for k, v in m.items()}
RIGIFY = {'mixamorig:Hips': 'DEF-hips', 'mixamorig:Spine': 'DEF-spine.001', 'mixamorig:Spine1': 'DEF-spine.002',
          'mixamorig:Spine2': 'DEF-spine.003', 'mixamorig:Neck': 'DEF-neck', 'mixamorig:Head': 'DEF-head'} | _side({
          'Shoulder': 'DEF-shoulder.{s}', 'Arm': 'DEF-upper_arm.{s}', 'ForeArm': 'DEF-forearm.{s}', 'Hand': 'DEF-hand.{s}',
          'UpLeg': 'DEF-thigh.{s}', 'Leg': 'DEF-shin.{s}', 'Foot': 'DEF-foot.{s}', 'ToeBase': 'DEF-toe.{s}'}, None)
MAPS = {'mixamo': {}, 'rigify': RIGIFY}     # 'mixamo' = same names on both sides (three.js Xbot test walk)

def _depth(b):
    d = 0
    while b.parent: b, d = b.parent, d + 1
    return d

def bake(src, tgt, f0, f1, name_map=None):
    sc = bpy.context.scene
    srcname = lambda n: (name_map or {}).get(n, n)
    names = [b.name for b in sorted(tgt.data.bones, key=_depth) if srcname(b.name) in src.pose.bones]
    for pb in tgt.pose.bones: pb.rotation_mode = 'QUATERNION'
    tgt.animation_data_create()
    act = bpy.data.actions.new('walk'); tgt.animation_data.action = act
    if hasattr(tgt.animation_data, 'action_slot') and act.slots: tgt.animation_data.action_slot = act.slots[0]
    tw = tgt.matrix_world
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        for n in names:
            if 'Hand' in n and n != n.split('Hand')[0] + 'Hand':   # finger bones (LeftHandIndex1 ...): leave at rest
                continue
            sp, tp = src.pose.bones[srcname(n)], tgt.pose.bones[n]
            s_rest = (src.matrix_world @ sp.bone.matrix_local).to_quaternion()
            s_pose = (src.matrix_world @ sp.matrix).to_quaternion()
            t_rest = (tw @ tp.bone.matrix_local).to_quaternion()
            if any(n.endswith(a) for a in ARMS):
                d_src = ((src.matrix_world @ sp.tail) - (src.matrix_world @ sp.head)).normalized()
                d_rest = t_rest @ __import__('mathutils').Vector((0, 1, 0))
                rot = d_rest.rotation_difference(d_src) @ t_rest
            else:
                rot = (s_pose @ s_rest.inverted()) @ t_rest
            head = (src.matrix_world @ sp.head) if n.endswith('Hips') else (tw @ tp.head)
            tp.matrix = tw.inverted() @ Matrix.LocRotScale(head, rot, None)
            bpy.context.view_layer.update()                      # children read their parent's new pose
        for n in names:
            tp = tgt.pose.bones[n]
            tp.keyframe_insert('rotation_quaternion', frame=f)
            if n.endswith('Hips'): tp.keyframe_insert('location', frame=f)
    return act
