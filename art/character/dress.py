# dress the mapmaker: coat (torso tube + skirt + sleeves), wide-brim hat, then bake AO into a `_ao` vertex
# attribute. our own design, built from the body's shape. imported by build_mapmaker.py (Blender 5.2).
import math, bmesh, bpy
from mathutils import Vector

SEG = 48

def _bone(root, name):
    b = root.data.bones[name]
    return root.matrix_world @ b.head_local, root.matrix_world @ b.tail_local

def _weights(mesh):
    names = {g.index: g.name for g in mesh.vertex_groups}
    return [{names[g.group]: g.weight for g in v.groups} for v in mesh.data.vertices]

def _ring_mesh(name, rings, flip=False):
    """rings: list of lists of Vector (same length); open tube, quads between rings. flip reverses the winding"""
    bm = bmesh.new()
    vs = [[bm.verts.new(p) for p in ring] for ring in rings]
    for a, b in zip(vs, vs[1:]):
        n = len(a)
        for i in range(n):
            q = (a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])
            bm.faces.new(q[::-1] if flip else q)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    # check: normals should point away from the tube's axis (share of faces doing so)
    out = sum(1 for p in me.polygons if p.normal.dot(p.center - _axis_point(rings, p.center)) > 0) / len(me.polygons)
    print('NORMALS', name, 'outward share', round(out, 3))
    return ob

def _axis_point(rings, c):
    # centre of the ring closest to c
    best = min(rings, key=lambda r: ((sum(r, Vector()) / len(r)) - c).length)
    return sum(best, Vector()) / len(best)

def _coat_rings(mesh, root):
    W = _weights(mesh)
    arm = lambda w: sum(v for k, v in w.items() if any(s in k for s in ('Arm', 'Hand', 'Shoulder')))
    pts = [(mesh.matrix_world @ v.co, W[i]) for i, v in enumerate(mesh.data.vertices)]
    neck = _bone(root, 'mixamorig:Neck')[0].z
    hips = _bone(root, 'mixamorig:Hips')[0].z
    knee = _bone(root, 'mixamorig:LeftLeg')[0].z
    ankle = _bone(root, 'mixamorig:LeftFoot')[0].z
    hem = knee - 0.55 * (knee - ankle)
    cy = sum(p.y for p, _ in pts) / len(pts)
    rings, prev = [], None
    zs = [neck - 0.03 - i * (neck - 0.03 - hem) / 39 for i in range(40)]
    for z in zs:
        # torso/leg points only: no arm-weighted points and nothing farther than 0.35 m from the body axis
        # (in the A-pose rest the hands hang beside the hips and used to blow the skirt up to 0.7 m)
        sl = [p for p, w in pts if abs(p.z - z) < 0.025 and arm(w) < 0.3 and math.hypot(p.x, p.y - cy) < 0.35
              and not (z > hips and any('Head' in k for k in w))]
        r = []
        for i in range(SEG):
            a = 2 * math.pi * i / SEG
            d = Vector((math.cos(a), math.sin(a), 0))
            s = max(((p - Vector((0, cy, z))).dot(d) for p in sl), default=0.1)   # support function = convex outline
            r.append(s)
        if prev and z < hips:
            r = [max(a, b) for a, b in zip(r, prev)]       # below the hips the skirt never narrows
        t = max(0.0, (hips - z) / (hips - hem)) if z < hips else 0.0
        off = 0.018 + 0.10 * t ** 1.4                      # close on the torso, flaring to the hem
        rings.append([Vector((0, cy, z)) + Vector((math.cos(2 * math.pi * i / SEG), math.sin(2 * math.pi * i / SEG), 0)) * (r[i] + off) for i in range(SEG)])
        prev = r
    return rings, hips, hem

def _sleeve_rings(mesh, root, side):
    W = _weights(mesh)
    chain = [f'mixamorig:{side}Arm', f'mixamorig:{side}ForeArm', f'mixamorig:{side}Hand']
    a, _ = _bone(root, chain[0]); e, _ = _bone(root, chain[1]); h, _ = _bone(root, chain[2])
    arm_pts = [mesh.matrix_world @ v.co for i, v in enumerate(mesh.data.vertices)
               if sum(W[i].get(n, 0) for n in chain[:2]) > 0.5]
    def radius_at(p, axis):
        near = [q for q in arm_pts if abs((q - p).dot(axis)) < 0.03]
        return max(((q - p) - axis * (q - p).dot(axis)).length for q in near) if near else 0.04
    rings = []
    path = [a.lerp(e, t / 6) for t in range(6)] + [e.lerp(h, t / 6) for t in range(7)]
    # ring frames by parallel transport: the first ring picks any perpendicular, each next ring carries the previous
    # one over (projected onto its own plane). v1 picked axis.orthogonal() per ring, which jumps when the arm bends
    # at the elbow: the right sleeve twisted ~120 deg between two rings (review #5). both are measured and printed.
    u, twist_old, twist_new, u_old_prev = None, [], [], None
    def turn(p, q, axis):   # angle between two ring frames, measured in the plane of `axis`
        p = (p - axis * p.dot(axis)).normalized(); q = (q - axis * q.dot(axis)).normalized()
        return math.degrees(p.angle(q)) if p.length and q.length else 0.0
    for k, p in enumerate(path):
        axis = ((path[min(k + 1, len(path) - 1)] - path[max(k - 1, 0)])).normalized()
        u_old = axis.orthogonal().normalized()
        u_new = axis.orthogonal().normalized() if u is None else (u - axis * u.dot(axis)).normalized()
        if u is not None: twist_old.append(turn(u_old_prev, u_old, axis)); twist_new.append(turn(u, u_new, axis))
        u, u_old_prev = u_new, u_old
        v = axis.cross(u)
        rr = radius_at(p, axis) + 0.02 + (0.03 * (k - 9) / 3 if k > 9 else 0)   # cuff flares at the wrist
        rings.append([p + (u * math.cos(2 * math.pi * i / 24) + v * math.sin(2 * math.pi * i / 24)) * rr for i in range(24)])
    print('SLEEVE TWIST', side, 'max deg between rings: orthogonal()', round(max(twist_old), 1), '-> transported', round(max(twist_new), 1))
    return rings

def _skin(ob, mesh, root, hips_z=None, hem_z=None, k=4, skip_arms=False, hips_blend=0.65):
    """copy bone weights from the 4 nearest body vertices (inverse-distance blend, KD-tree); below the hips
    blend toward Hips so the skirt doesn't split between the legs"""
    from mathutils.kdtree import KDTree
    bones = set(root.data.bones.keys())
    # bone groups only: MPFB bodies also carry non-bone groups (helpers, masks) that would take up the
    # 4 influences glTF keeps and leave the vertex without real bone weights
    W = [{n: w for n, w in d.items() if n in bones} for d in _weights(mesh)]
    ARM = ('Arm', 'Hand', 'Shoulder')
    keep = [i for i in range(len(W)) if not skip_arms or sum(w for n, w in W[i].items() if any(a in n for a in ARM)) < 0.3]
    tree = KDTree(len(keep))
    for i in keep: tree.insert(mesh.matrix_world @ mesh.data.vertices[i].co, i)
    tree.balance()
    groups = {}
    for v in ob.data.vertices:
        p = ob.matrix_world @ v.co
        acc = {}
        for co, i, d in tree.find_n(p, k):
            for name, w in W[i].items(): acc[name] = acc.get(name, 0) + w / (d + 1e-4)
        if hips_z is not None and p.z < hips_z:
            s = hips_blend * min(1.0, (hips_z - p.z) / (hips_z - hem_z))
            tot = sum(acc.values()) or 1
            acc = {n: w / tot * (1 - s) for n, w in acc.items()}
            acc['mixamorig:Hips'] = acc.get('mixamorig:Hips', 0) + s
        tot = sum(acc.values()) or 1
        for name, w in sorted(acc.items(), key=lambda x: -x[1])[:4]:      # glTF keeps 4 influences
            g = groups.get(name) or ob.vertex_groups.new(name=name); groups[name] = g
            g.add([v.index], w / tot, 'REPLACE')
    ob.matrix_parent_inverse.identity()   # a garment keeps MPFB's old parent inverse otherwise (fine only at identity)
    ob.parent = root
    a = ob.modifiers.new('Armature', 'ARMATURE'); a.object = root

def _hat(mesh, root):
    W = _weights(mesh)
    head_pts = [mesh.matrix_world @ v.co for i, v in enumerate(mesh.data.vertices) if W[i].get('mixamorig:Head', 0) > 0.5]
    top = max(p.z for p in head_pts)
    c = sum(head_pts, Vector()) / len(head_pts)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.24, depth=0.012, location=(c.x, c.y, top - 0.055))
    brim = bpy.context.active_object
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.115, radius2=0.1, depth=0.13, location=(c.x, c.y, top + 0.0))
    crown = bpy.context.active_object
    bpy.ops.object.select_all(action='DESELECT'); brim.select_set(True); crown.select_set(True)
    bpy.context.view_layer.objects.active = brim; bpy.ops.object.join()
    hat = bpy.context.active_object; hat.name = 'mapmaker_hat'
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    g = hat.vertex_groups.new(name='mixamorig:Head'); g.add(list(range(len(hat.data.vertices))), 1.0, 'REPLACE')
    hat.parent = root
    a = hat.modifiers.new('Armature', 'ARMATURE'); a.object = root
    return hat

def _bake_ao(objs, samples=48):
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples
    # AO as CONTACT shadow (armpits, under the hood, inside folds): Blender's default world AO distance is 10 m, so on
    # a thick, many-folded robe everything occluded everything (robe mean 0.57, hood 0.70 vs 0.11 for the thin coat)
    # and the shader pushed most of the robe into solid shadow (figure gate: 67% coarse). measured sweep, visible robe
    # AO / figure coarse share: 10 m 0.46 / 67, 0.3 m 0.38 / 44-57, 0.1 m 0.30 / 17-24 (pass), 0.05 m 0.23 / 17-24. 0.1 m
    sc.world.light_settings.distance = float(__import__('os').environ.get('MM_AO_DIST', '0.1'))
    for ob in objs:
        if not ob.data.materials:
            ob.data.materials.append(bpy.data.materials.new(ob.name + '_mat'))
        ca = ob.data.color_attributes.new('aobake', 'FLOAT_COLOR', 'POINT')
        ob.data.color_attributes.active_color = ca
        bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active = ob
        bpy.ops.object.bake(type='AO', target='VERTEX_COLORS')
        ao = ob.data.attributes.new('_ao', 'FLOAT', 'POINT')      # `_` prefix = exported as a custom glTF attribute
        ao.data.foreach_set('value', [1.0 - c.color[0] for c in ca.data])   # 0 = open, 1 = fully occluded
        ob.data.color_attributes.remove(ca)
        vals = [d.value for d in ob.data.attributes['_ao'].data]
        print('AO', ob.name, 'mean occlusion', round(sum(vals) / len(vals), 3), 'max', round(max(vals), 3))

def _replace_weights(ob):
    # MPFB's interpolated groups would stay next to ours: clear every group and the armature modifier first
    ob.vertex_groups.clear()
    for m in [m for m in ob.modifiers if m.type == 'ARMATURE']: ob.modifiers.remove(m)
    ob.parent = None

def dress(mesh, root, bake=True, garments=(), hat=True):
    """garments: fitted MHCLO clothes (robe, hood); when given they replace the scripted coat + sleeves and are
    re-weighted here (robe: skirt blended to the hips like the coat)"""
    hips_z = _bone(root, 'mixamorig:Hips')[0].z
    objs = [mesh]
    if garments:
        for g in garments:
            for m in [m for m in g.modifiers if m.type != 'ARMATURE']:   # apply fitting modifiers (masks, subdiv 0)
                bpy.context.view_layer.objects.active = g; bpy.ops.object.modifier_apply(modifier=m.name)
            mw = g.matrix_world.copy(); _replace_weights(g); g.matrix_world = mw
            zs = [(g.matrix_world @ v.co).z for v in g.data.vertices]
            if 'robe' in g.name:
                # the CC0 walk takes long strides: in profile the trailing shin swung out through the back of the
                # robe (2026-10-11 render). flare the hem outward below the knee and pin it a little less to the hips
                knee = _bone(root, 'mixamorig:LeftLeg')[0].z; hem = min(zs)
                cx, cy = sum((g.matrix_world @ v.co).x for v in g.data.vertices) / len(zs), sum((g.matrix_world @ v.co).y for v in g.data.vertices) / len(zs)
                inv = g.matrix_world.inverted()
                for v in g.data.vertices:
                    w = g.matrix_world @ v.co
                    if w.z < knee:
                        t = ((knee - w.z) / (knee - hem)) ** 1.3
                        k = 1 + float(__import__('os').environ.get('MM_FLARE', '0.30')) * t
                        v.co = inv @ __import__('mathutils').Vector((cx + (w.x - cx) * k, cy + (w.y - cy) * k, w.z))
                # soften the pleats: many deep folds drew coarse crease lines (9-13 px) over the fine hatch; the figure
                # gate measured 67% coarse patches (limit 25). a smooth pass keeps the big folds, drops the small ones
                it = int(__import__('os').environ.get('MM_ROBE_SMOOTH', '8'))
                if it:
                    sm = g.modifiers.new('soften', 'SMOOTH'); sm.factor = 0.8; sm.iterations = it
                    bpy.context.view_layer.objects.active = g; bpy.ops.object.modifier_apply(modifier=sm.name)
                _skin(g, mesh, root, hips_z, hem, hips_blend=float(__import__('os').environ.get('MM_HIPS_BLEND', '0.65')))
            else: _skin(g, mesh, root)
            objs.append(g)
        # now hide the body under the clothes (MPFB's delete groups, as MASK modifiers): fewer verts, no poke-through.
        # done AFTER skinning, which copies weights from the nearest body verts (the hidden ones are the right ones)
        n0 = len(mesh.data.vertices)
        for m in [m for m in mesh.modifiers if m.type == 'MASK']:
            bpy.context.view_layer.objects.active = mesh; bpy.ops.object.modifier_apply(modifier=m.name)
        print('DRESS garments', [(g.name, len(g.data.vertices)) for g in garments], 'hips', round(hips_z, 3), 'body verts', n0, '->', len(mesh.data.vertices))
    else:
        rings, hips_z, hem_z = _coat_rings(mesh, root)
        coat = _ring_mesh('mapmaker_coat', rings, flip=True)   # rings run downward + counter-clockwise -> inward unless flipped
        _skin(coat, mesh, root, hips_z, hem_z, skip_arms=True)   # the coat body never follows the arms; sleeves do
        sleeves = []
        for side in ('Left', 'Right'):
            s = _ring_mesh(f'mapmaker_sleeve_{side}', _sleeve_rings(mesh, root, side)); _skin(s, mesh, root); sleeves.append(s)
        objs += [coat, *sleeves]
        print('DRESS coat verts', len(coat.data.vertices), 'sleeves', [len(s.data.vertices) for s in sleeves], 'hips', round(hips_z, 3), 'hem', round(hem_z, 3))
    if hat:
        h = _hat(mesh, root); objs.append(h); print('DRESS hat verts', len(h.data.vertices))
    # 128 samples: at 48 the bake noise moved the figure gate by ~3 points between two builds of the same settings
    if bake: _bake_ao(objs, samples=int(__import__('os').environ.get('MM_AO_SAMPLES', '128')))
    return objs
