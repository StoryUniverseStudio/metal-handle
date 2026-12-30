"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs metal-bar and metal-strap in folders beside this one, and links to their node groups.
Edit the shape in metal_handle.py, or the ready-made sizes below. Don't edit the ready-made files by hand.
"""
import bpy, bmesh, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import metal_handle as model

NAME = 'Metal handle'
MATERIALS = {'Metal': ((.10, .10, .105), 1, .55)}   # socket: (base colour, metallic, roughness), plain placeholders only
DEFAULT = {}
ALL = ('Hero', 'Standard', 'Background')
READY_MADE = [   # name, settings, levels
    ('Chest handle 100', dict(), ALL),
    ('Chest handle 160', dict(Length=0.16, Height=0.065, Corner_radius=0.025, Bar_width=0.013, Plate_length=0.085, Plate_width=0.03, Plate_thickness=0.0035, Tip_length=0.035, Hole_size=0.006, Hole_margin=0.042), ALL),
    ('Drawer handle 70', dict(Length=0.07, Height=0.032, Corner_radius=0.016, Bar_width=0.006, Plate_length=0.036, Plate_width=0.014, Plate_thickness=0.0015, Plate_end='Rounded', Hole_size=0.0035, Hole_margin=0.009), ALL),
    ('Door pull 140', dict(Style='Fixed', Plate_end='Rounded', Holes=2, Length=0.14, Height=0.045, Corner_radius=0.018, Bar_width=0.01, Plate_length=0.075, Plate_width=0.026, Hole_margin=0.011), ALL),
    ('Twisted door pull 220', dict(Style='Fixed', Plate_end='Rounded', Holes=2, Length=0.22, Height=0.055, Section='Square', Bar_width=0.013, Swell=0.0, Twists=3.0, Plate_length=0.09, Plate_width=0.032, Plate_thickness=0.003, Hole_size=0.006, Hole_margin=0.013), ALL),
]
FILES = [(l, l, lambda n: True) for l in ALL]   # file suffix, level, which ready-made pieces


SHAPES = {}   # name: how many holes and separate parts Hero has, so a hole can't go missing at Standard


def fresh():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.unit_settings.system = 'METRIC'; s.unit_settings.length_unit = 'MILLIMETERS'; mats = {}
    for n, (c, metal, rough) in MATERIALS.items():
        m = bpy.data.materials.new(n); m.use_nodes = True; m.diffuse_color = (*c, 1); b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough; mats[n] = m
    return s, mats


def parts():
    found = []
    for repo, name in (('metal-bar', 'Metal bar'), ('metal-strap', 'Metal strap')):
        path = os.path.join(os.path.dirname(os.path.dirname(HERE)), repo, name + '.blend')
        if not os.path.exists(path): sys.exit(f'Missing {name}.blend. Clone {repo} into a folder beside this one.')
        with bpy.data.libraries.load(path, link=True) as (src, dst): dst.node_groups = [name]   # linked, so a part is only stored once
        found.append(dst.node_groups[0])
    return found


def save(suffix=''):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'{NAME}{suffix}.blend'), compress=True, relative_remap=True)


sockets = lambda mats: {n.replace(' ', '_'): m for n, m in mats.items()}
s, mats = fresh(); g = model.build(*parts()); g.asset_mark()
o = model.new(NAME, g, s.collection, Detail='Standard', **sockets(mats), **DEFAULT); o.asset_mark(); save()
for suffix, level, wanted in FILES:
    s, mats = fresh(); g = model.build(*parts()); col = bpy.data.collections.new(NAME + 's'); s.collection.children.link(col); y = 0
    for i, (n, settings, levels) in enumerate(READY_MADE):
        if level not in levels or not wanted(n): continue
        k = {'Seed': i + 1, **settings}; o = model.new(n, g, col, Detail=level, **sockets(mats), **k); bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        order = [list(mats).index(m.name) if m else 0 for m in me.materials]; idx = [order[p.material_index] if order else 0 for p in me.polygons]
        o.modifiers.clear(); old = o.data; o.data = me; bpy.data.meshes.remove(old); me.name = n; me.materials.clear(); [me.materials.append(m) for m in mats.values()]
        me.polygons.foreach_set('material_index', idx); me.uv_layers.active = me.uv_layers['UVMap']; me.update()
        bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); vol = bm.calc_volume(signed=True) * 1e6; bm.free()
        o.location = (0, y, k.get('Arm_2', 0)); y += max(o.dimensions.y, .02) + .03; o.asset_mark()
        print('BAKED', level, n, len(me.polygons), 'faces', [round(v * 1000, 1) for v in o.dimensions], 'mm, gaps', gaps, f'volume {vol:.2f} cm3', 'INVALID' if me.validate() else 'ok')
        if gaps or vol <= 0: sys.exit(f'{n} is not a closed surface')
        count = len(me.vertices) - len(me.edges) + len(me.polygons)
        if level != 'Background' and SHAPES.setdefault(n, count) != count: sys.exit(f'{n} has a different number of holes at {level}')
    for x in [x for x in bpy.data.node_groups if not x.library]: bpy.data.node_groups.remove(x)
    bpy.data.orphans_purge(do_recursive=True); [bpy.data.libraries.remove(x) for x in list(bpy.data.libraries) if not x.users_id]
    save(f' - {suffix}')
