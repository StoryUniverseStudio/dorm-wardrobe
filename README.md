# Dorm wardrobe

An adjustable university dorm wardrobe for Blender, in oak, with doors that fold right back, drawers that open, a hat shelf and a clothes rod.

![An oak dorm wardrobe with both doors and the top drawer open](images/preview.jpg)

- **The doors open** on wrap-around hinges, and fold back against the sides
- **Every drawer opens** on its own metal slides, with dovetailed corners inside
- **Adjustable:** size, two doors, one or none, up to three drawers, handles and wood colour
- **Fitted inside:** a hat shelf, a clothes rod, towel hooks and magnetic catches
- **Every piece is separate:** doors, hinges, drawers, slides, shelf, rod, hooks, handles, sides, rails, back and feet
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/dorm-wardrobe
python3 asset-format/asset_tool.py fetch dorm-wardrobe
```

Then link or append the **Dorm wardrobe** collection from `Dorm wardrobe.blend`. It has no scripts inside.

It's 91 cm wide, 61 cm deep and 183 cm high (36 × 24 × 72 in). Move or turn it with the **Dorm wardrobe** empty, which is at floor level. Made and tested in Blender 5.3. Older versions haven't been tested.

![The one-door, no-drawer and open-front wardrobes](images/kinds.jpg)

![The standard wardrobe, closed](images/closed.jpg)

## Changing it

Open `Dorm wardrobe.blend`, select the **Dorm wardrobe** empty and change its custom properties:

| Setting | What it does | Range |
|---|---|---|
| Width, Depth, Height | The size | 0.50 to 1.22 m, 0.50 to 0.75 m, 1.50 to 2.20 m |
| Doors | One is hinged on the left. 0 is an open front | 0 to 2 |
| Left door open, Right door open | How far each one is open | 0 to 270° |
| Door handles | What the doors are pulled open with | 0 wire pulls, 1 wooden knobs |
| Drawers | Under the doors | 0 to 3 |
| Drawer 1 open to Drawer 3 open | How far each one is out, counted from the top | 0 to 0.70 m |
| Drawer fronts | How the drawers are pulled open | 0 finger groove, 1 short grooves, 2 scoop, 3 wire pulls, 4 wooden knobs |
| Slides | Ball bearings open all the way, and rollers most of the way | 0 ball bearings, 1 rollers |
| Hat shelf | Above the clothes rod | 0 off, 1 on |
| Towel hooks | Inside the left door | 0 off, 1 on |
| Wood colour | The stain on the oak | 0 light, 1 honey, 2 brown |
| Wear | Knocks and rubbed edges | 0 to 1 |

- **Doors stop a few degrees before 270°,** when the handle touches the side.
- **Drawers stop** before they'd come off. With rollers, that's about 9 cm sooner.

![The shelf, rod, hooks and hinges](images/inside.jpg)

![A door folded back on its wrap-around hinge](images/close-up.jpg)

## Where the design comes from

It's a common type of American university wardrobe. The size and the way it's built follow published university furniture lists and standards. The fittings and other small details are estimates, and it isn't a copy of any maker's wardrobe.

## What it's made from

| Part | Repository |
|---|---|
| Hinges | [Cabinet hinge](https://github.com/StoryUniverseStudio/cabinet-hinge) |
| Door catches | [Magnetic catch](https://github.com/StoryUniverseStudio/magnetic-catch) |
| Drawers | [Drawer](https://github.com/StoryUniverseStudio/drawer) |
| Slides | [Ball slide](https://github.com/StoryUniverseStudio/ball-slide) and [Drawer slide](https://github.com/StoryUniverseStudio/drawer-slide) |
| Doors, top, sides, shelf, floor, rails and back | [Sawn board](https://github.com/StoryUniverseStudio/sawn-board) |
| Clothes rod, towel hooks and wire pulls | [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) |
| Knobs | [Turned part](https://github.com/StoryUniverseStudio/turned-part) |
| Feet, rod holders and hook plates | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) |
| Wood | [Varnished oak](https://github.com/StoryUniverseStudio/wood-oak-varnished) |
| Metal of the hinges, rod, hooks and ball-bearing slides | [Zinc-plated steel](https://github.com/StoryUniverseStudio/zinc-plated-steel) |
| Coating on the roller slides, pulls and catches, and the plastic parts | [Powder coat](https://github.com/StoryUniverseStudio/powder-coat) |

## Rebuilding it

You only need this if you change the design. The wardrobe is described in one file, `Dorm wardrobe.json`, which lists its settings, its parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch dorm-wardrobe --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "dorm-wardrobe/Dorm wardrobe.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Dorm wardrobe open:Standard"`, or leave out `--make` to build everything.

| Wardrobe | What's different | Faces: Hero, Standard, Background |
|---|---|---|
| Dorm wardrobe | Two doors over two drawers, closed | 1,089,000, 95,000, 2,300 |
| Dorm wardrobe open | One door folded back, one part-way, and a drawer out | 1,089,000, 95,000, 2,300 |
| Dorm wardrobe one door | 61 cm (24 in) wide, one drawer with grooves | 666,000, 54,000, 1,500 |
| Dorm wardrobe no drawers | Brown oak, wooden knobs | 718,000, 45,000, 1,300 |
| Dorm wardrobe open front | No doors, honey oak, wire pulls | 931,000, 80,000, 1,800 |

They all have ball-bearing slides, and only the one-door version differs in size.

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.4.0/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

[Dorm dresser](https://github.com/StoryUniverseStudio/dorm-dresser), [Dorm desk](https://github.com/StoryUniverseStudio/dorm-desk) and [Dorm chair](https://github.com/StoryUniverseStudio/dorm-chair) are made to go with it.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. The tooltip of a setting with a fixed set of choices now lists them. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Dorm wardrobe.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The adjustable wardrobe looks and works the same. The old files and scripts are in version 1.1.0
- **1.1.0:** links to its parts instead of holding copies, so it needs their folders beside it too. Settings can now be changed where it is linked into another file. New **Shown** setting, which hides everything. It looks the same as before
- **1.0.0:** first version
