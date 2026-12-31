# Metal handle: notes for AI agents

One adjustable handle, swinging or fixed. It holds no shape code of its own: it places one `Metal bar` and two `Metal strap` node groups. It's made for Blender only, with geometry nodes. `README.md` explains every setting to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Metal handle.blend` | The adjustable model. The node group is called `Metal handle` |
| `asset.json` | The version, the common sizes, and which other repositories the file links to |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Metal handle.blend", link=False) as (src, dst):
    dst.node_groups = ["Metal handle"]
group = dst.node_groups[0]
obj = bpy.data.objects.new("My piece", bpy.data.meshes.new("My piece"))
bpy.context.scene.collection.objects.link(obj)
mod = obj.modifiers.new("Metal handle", "NODES")
mod.node_group = group
ids = {s.name: s.identifier for s in group.interface.items_tree
       if s.item_type == "SOCKET" and s.in_out == "INPUT"}
settings = {"Swing": 0.8, "Length": 0.12, "Bar width": 0.01}
for name, value in settings.items():
    getattr(mod.properties.inputs, ids[name]).value = value
```

- Set values through `modifier.properties.inputs`, as above. In Blender 5.3 the older `modifier["Socket_2"]` way fails.
- Find inputs by name, not number. The numbers can change between versions.
- Units are metres, and angles are radians.

## What to rely on

- **Origin:** on the surface it is fixed to, midway between the two sides. +Z points away from the surface, and the handle hangs towards -Y.
- **Materials:** one slot, `Metal`. The files hold plain placeholders on purpose. The shape never includes a finish. [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) is made to go with it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Detail levels:** Hero, Standard and Background share the same names, sizes and origins, so they can be swapped.
- **Attributes:** `wear` for rubbed edges and `cavity` for rust pits, both on points.
- **The pivot** runs along X, at Z = Bar width x 0.535 + Plate thickness and Y = 0. The eyes are there, and the plates run from it towards +Y.
- **Fixed handles** have a plate centred under each leg. Use an even number of Holes, or one will land under the bar.
- **Swing** is in radians and only affects the Swinging style. A preset is fixed hanging down.
- **The parts inside are linked, not copied.** `Metal handle.blend` links to [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) and [Metal strap](https://github.com/StoryUniverseStudio/metal-strap), so keep their folders beside this one. A file that appends it gets the same links.

## Change it

The script is `metal-handle/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Common sizes are `presets` in `asset.json`. Look at it close up and from a few metres away, at all three detail levels.
