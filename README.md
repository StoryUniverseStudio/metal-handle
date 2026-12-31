# Metal handle

One adjustable handle for Blender, for chests, drawers, doors and gates. It can swing in its eyes or be fixed to its plates.

![A swinging chest handle and a twisted door pull, nailed to an oak board](images/preview.jpg)

- **It works:** change one angle, or animate it, and the handle swings
- **Built from other parts:** a [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) held by two [Metal straps](https://github.com/StoryUniverseStudio/metal-strap). The adjustable file links to them, so it needs their folders beside this one. The finished shapes work on their own
- **Real geometry:** hammer marks, worn edges and rust pits are modelled, not painted on
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

The adjustable file links to [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) and [Metal strap](https://github.com/StoryUniverseStudio/metal-strap). This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/metal-handle
python3 asset-format/asset_tool.py fetch metal-handle
```

1. **For an adjustable one,** open `Metal handle.blend`, or append the **Metal handle** object to your scene. Select it and change the settings in its Geometry Nodes modifier.
2. **For a common size,** use the settings under [Common sizes](#common-sizes).
3. Replace the placeholder **Metal** material with [Forged iron](https://github.com/StoryUniverseStudio/forged-iron), which is what the pictures here show, or with your own.

The surface it's fixed to is at Z = 0, and the handle hangs towards -Y. The origin is on the surface, midway between the two sides. Made and tested in Blender 5.3. Older versions haven't been tested.

## Swinging it

![The same handle at 0, 90 and 180 degrees](images/swing.jpg)

| Swing | Position |
|---|---|
| 0° | Hanging flat |
| 90° | Straight out |
| 180° | Folded right up |

Swing only affects the Swinging style. A finished shape made from a preset is fixed in the hanging position, so use the adjustable one for anything that moves.

## Settings

| Setting | What it does |
|---|---|
| Style | Swinging, like a chest handle, or Fixed, like a door pull |
| Swing | How far it's lifted |
| Length | Between the middles of the two legs |
| Height | From the pivot, or the surface, to the middle of the grip |
| Corner radius | Half the Length makes it fully round |
| Section, Bar width, Swell, Twists | The bar |
| Bar ends | Cut, Rounded or Ball, where it pokes out of the eyes |
| Plate length, Plate width, Plate thickness | The plates |
| Plate end, Tip length | Square, Rounded, Pointed or Leaf |
| Holes, Hole size, Hole margin | Nail holes in each plate |
| Seed | A different one for each number |
| Unevenness, Hammer marks, Edge wear | From machine-made to hand-forged |
| Pitting | Small rust pits. Hero only |
| Metal | The material |
| Detail | Hero, Standard or Background |

## Common sizes

These are settings, not finished files. Each one is under `presets` in [asset.json](asset.json), so you can set the same numbers yourself, or have a finished shape made. For that you need [Asset format](https://github.com/StoryUniverseStudio/asset-format) in a folder beside this one:

```
blender -b --factory-startup --python-exit-code 1 -P ../asset-format/compile.py -- asset.json --library .. --make "chest-handle-100:Hero"
```

| Handle | Style | Bar |
|---|---|---|
| Chest handle 100 | Swinging | 9 mm round |
| Chest handle 160 | Swinging | 13 mm round |
| Drawer handle 70 | Swinging | 6 mm round |
| Door pull 140 | Fixed | 10 mm round |
| Twisted door pull 220 | Fixed | 13 mm square |

Nails aren't included, but [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) has some that fit.

Names, sizes and origins match at every level, so you can swap one level for another.

## Detail levels

![Hero on the left, Standard in the middle, Background on the right](images/detail-levels.jpg)

| Level | Faces on Chest handle 100 |
||---|---|
| Hero | About 25,900 |
| Standard | About 1,900 |
| Background | 234 |

![Close-up at Hero detail](images/close-up.jpg)

## Using your own metal

- The UV map is called `UVMap`. One UV unit is 1 metre.
- Two point attributes, from 0 to 1, are there for your material to use: `wear` for rubbed edges and `cavity` for rust pits.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The pictures use [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) and [Oak wood](https://github.com/StoryUniverseStudio/wood-oak), made from the textures below with their colours adjusted. The board is a [Wooden board](https://github.com/StoryUniverseStudio/wooden-board) and the nails are [Metal fasteners](https://github.com/StoryUniverseStudio/metal-fastener).

All textures were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Iron, in the pictures | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |
| Oak, in the first picture | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Oak ends, in the first picture | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.2.0:** finished files are no longer stored here. Their settings are under `presets` in `asset.json`, and [Asset format](https://github.com/StoryUniverseStudio/asset-format) makes them. The script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The adjustable file is the same
- **1.1.0:** the adjustable file links to its parts instead of holding copies, so it needs their folders beside it. The shapes and settings are the same
- **1.0.2:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **1.0.1:** adds asset.json, which lists the version and what this needs
- **1.0.0:** first version
