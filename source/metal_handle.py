"""Builds the Metal handle node group: a Metal bar held by two Metal straps. It can swing in rolled eyes, or be fixed to plates. Imported by the other scripts."""
import bpy, math
ENDS = 'Square', 'Rounded', 'Pointed', 'Leaf'


def build(bar, strap):
    g = bpy.data.node_groups.new('Metal handle', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; N = g.nodes.new; L = g.links.new
    I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    def S(p, n, t, d=None, lo=None, hi=None, sub=None, tip=''):
        s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocket' + t, parent=p); s.description = tip
        if sub: s.subtype = sub
        if d is not None: s.default_value = d
        if lo is not None: s.min_value = lo
        if hi is not None: s.max_value = hi
        return s
    style = S(None, 'Style', 'Menu', tip='Swinging hangs in two eyes, like a chest handle. Fixed stands out from its plates, like a door pull')
    S(None, 'Swing', 'Float', 0., 0, math.pi, 'ANGLE', '0 hangs flat, 90 sticks straight out, 180 is folded right up')
    p = I.new_panel('Size'); S(p, 'Length', 'Float', .1, .01, 5, 'DISTANCE', 'Between the middles of the two legs'); S(p, 'Height', 'Float', .05, .005, 5, 'DISTANCE', 'From the pivot, or the surface, to the middle of the grip'); S(p, 'Corner radius', 'Float', .02, .001, 5, 'DISTANCE', 'Half the Length makes it fully round')
    p = I.new_panel('Bar'); section = S(p, 'Section', 'Menu'); S(p, 'Bar width', 'Float', .009, .001, .2, 'DISTANCE'); S(p, 'Swell', 'Float', .3, 0, 2, 'FACTOR', 'Thicker in the middle, for a better grip'); S(p, 'Twists', 'Float', 0., -100, 100, tip='Full turns. Best with a square section'); bar_end = S(p, 'Bar ends', 'Menu', tip='Where the bar pokes out of the eyes')
    p = I.new_panel('Plates'); S(p, 'Plate length', 'Float', .06, .01, 2, 'DISTANCE'); S(p, 'Plate width', 'Float', .022, .004, .4, 'DISTANCE'); S(p, 'Plate thickness', 'Float', .0025, .0008, .03, 'DISTANCE'); plate_end = S(p, 'Plate end', 'Menu'); S(p, 'Tip length', 'Float', .025, .002, .5, 'DISTANCE', 'For pointed and leaf ends')
    S(p, 'Holes', 'Int', 1, 0, 50, tip='In each plate'); S(p, 'Hole size', 'Float', .005, .001, .05, 'DISTANCE', 'Diameter'); S(p, 'Hole margin', 'Float', .03, .002, .5, 'DISTANCE', 'From the end to the last hole')
    p = I.new_panel('Condition'); S(p, 'Seed', 'Int', 1, 0, 100000, tip='A different handle for each number')
    cond = ('Unevenness', .5, 'Slightly wavy, from being forged by hand'), ('Hammer marks', .5, 'Shallow, overlapping dents'), ('Edge wear', .4, 'Rubbed, softened edges'), ('Pitting', .3, 'Small rust pits. Hero only')
    for n, d, tip in cond: S(p, n, 'Float', d, 0, 1, 'FACTOR', tip)
    p = I.new_panel('Materials'); S(p, 'Metal', 'Material')
    detail = S(None, 'Detail', 'Menu', tip='Hero for close-ups, Standard for a few metres away, Background for filling a scene')
    gi = N('NodeGroupInput').outputs
    def put(v, s):
        if isinstance(v, bpy.types.NodeSocket): L(v, s)
        else: s.default_value = v
    def m(op, *a):
        n = N('ShaderNodeMath'); n.operation = op
        for i, v in enumerate(a): put(v, n.inputs[i])
        return n.outputs[0]
    add, sub, mul = (lambda a, b, op=op: m(op, a, b) for op in ('ADD', 'SUBTRACT', 'MULTIPLY'))
    def xyz(*v):
        n = N('ShaderNodeCombineXYZ'); [put(q, n.inputs[i]) for i, q in enumerate(v)]; return n.outputs[0]
    def number(socket, names):   # reads a menu as a number, so several parts can share it
        n = N('GeometryNodeMenuSwitch'); n.data_type = 'INT'; n.enum_items.clear(); L(gi[socket], n.inputs[0])
        for i, q in enumerate(names): n.enum_items.new(q); n.inputs[q].default_value = i
        return n.outputs[0]
    def name(number_, target, names):   # and passes the choice on by name
        n = N('GeometryNodeIndexSwitch'); n.data_type = 'MENU'; [n.index_switch_items.new() for _ in names[2:]]; L(number_, n.inputs[0]); L(n.outputs[0], target)
        for i, q in enumerate(names): n.inputs[i + 1].default_value = q
    LEVELS = 'Hero', 'Standard', 'Background'; which = number('Detail', LEVELS); fixed = number('Style', ('Swinging', 'Fixed')); swings = sub(1, fixed); round_ = number('Section', ('Round', 'Square')); tip = number('Bar ends', ('Cut', 'Rounded', 'Ball')); shape = number('Plate end', ENDS)
    def part(group, **k):
        n = N('GeometryNodeGroup'); n.node_tree = group
        for q in [c[0] for c in cond] + ['Metal']: L(gi[q], n.inputs[q])
        for q, v in k.items(): put(v, n.inputs[q.replace('_', ' ')])
        name(which, n.inputs['Detail'], LEVELS); return n
    def place(geo, move, turn):
        n = N('GeometryNodeTransform'); L(geo, n.inputs['Geometry']); put(move, n.inputs['Translation']); put(turn, n.inputs['Rotation']); return n.outputs[0]
    choose = lambda a, b: add(mul(swings, a), mul(fixed, b)); rad = mul(gi['Bar width'], .5); bend = mul(rad, 2.4); T = gi['Plate thickness']; W = gi['Plate width']; axis = add(mul(gi['Bar width'], .535), T); out = N('GeometryNodeJoinGeometry')
    # the bar hangs along -Y from the pivot, or stands up from the surface
    n = part(bar, Length=gi['Length'], Height=gi['Height'], Corner_radius=gi['Corner radius'], Bar_width=gi['Bar width'], Swell=gi['Swell'], Twists=gi['Twists'], Twist_length=.35, Ball_size=mul(rad, 3.2), Ends_out=mul(swings, add(add(bend, W), add(mul(rad, .9), .001))), Seed=mul(gi['Seed'], 3))
    n.inputs['Shape'].default_value = 'Bow'; name(round_, n.inputs['Section'], ('Round', 'Square')); [name(tip, n.inputs[f'End {k}'], ('Cut', 'Rounded', 'Ball')) for k in '12']
    turn = choose(sub(-math.pi / 2, gi['Swing']), math.pi); L(place(n.outputs[0], xyz(0, 0, mul(swings, axis)), xyz(turn, 0, 0)), out.inputs[0])
    # a strap on each side, rolled round the bar or flat under it
    for k, side in (('1', -1), ('2', 1)):
        n = part(strap, Length=gi['Plate length'], Width=W, Thickness=T, Edge_radius=.0005, Tip_length=gi['Tip length'], Holes_in_the_middle=gi['Holes'], Hole_size=gi['Hole size'], Hole_margin=gi['Hole margin'], Pin_width=gi['Bar width'], Seed=add(mul(gi['Seed'], 3), int(k)))
        name(shape, n.inputs['End 2'], ENDS); flat = N('GeometryNodeIndexSwitch'); flat.data_type = 'MENU'; L(add(mul(swings, 4), mul(fixed, shape)), flat.inputs[0]); L(flat.outputs[0], n.inputs['End 1']); [flat.index_switch_items.new() for _ in range(3)]
        for i, q in enumerate(ENDS + ('Rolled',)): flat.inputs[i + 1].default_value = q
        x = mul(side, add(mul(gi['Length'], .5), mul(swings, add(add(bend, mul(W, .5)), .0005))))
        L(place(n.outputs[0], xyz(x, mul(swings, mul(gi['Plate length'], .5)), 0), (0, 0, math.pi / 2)), out.inputs[0])
    L(out.outputs[0], N('NodeGroupOutput').inputs[0]); style.default_value = 'Swinging'; section.default_value = 'Round'; bar_end.default_value = 'Rounded'; plate_end.default_value = 'Leaf'; detail.default_value = 'Hero'; return g


def new(name, g, col, **k):
    o = bpy.data.objects.new(name, bpy.data.meshes.new(name)); col.objects.link(o); md = o.modifiers.new('Metal handle', 'NODES'); md.node_group = g; setin(md, **k); return o


def setin(md, **k):
    ids = {s.name: s.identifier for s in md.node_group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items(): getattr(md.properties.inputs, ids[n.replace('_', ' ')]).value = v
