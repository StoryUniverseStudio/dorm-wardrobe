# Dorm wardrobe: notes for AI agents

An assembly of separate objects that follow one control object. The pieces come from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about the wardrobe.

## Files

| File | What it is |
|---|---|
| `Dorm wardrobe.json` | The recipe: every setting, part and position. **This is the master** |
| `Dorm wardrobe.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Origin:** the **Dorm wardrobe** empty is under the middle of the wardrobe, at floor level. The front faces -Y.
- **Collections:** `Dorm wardrobe`. Ready-made versions are named after themselves, such as `Dorm wardrobe open`. The empty inside is always `Dorm wardrobe`.
- **Doors turn** with `Dorm wardrobe, left door pivot` and `Dorm wardrobe, right door pivot`, also in ready-made versions. Opening is minus Z on the left and plus Z on the right. In ready-made versions, their `motion` property gives the limits.
- **Pieces:** `Dorm wardrobe, <part>`, such as `Dorm wardrobe, left door`, `Dorm wardrobe, drawer 1` and `Dorm wardrobe, clothes rod`.

## Known traps

- **Door angles are in radians** in scripts.
- **To hang something on a door,** parent it to that door's pivot. For a drawer, parent it to the drawer's object.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them. Their drawers are fixed. For another position, use the adjustable file, because the middle of each slide can't follow.
- **Unused pieces are hidden, not deleted.** In `Dorm wardrobe.blend`, drivers set `hide_render` and `hide_viewport`.

## Change it

Edit `Dorm wardrobe.json`, then follow the shared guide. Check 0, 1 and 2 doors, 0 and 3 drawers, doors at 0°, 90° and 270°, and the smallest and largest sizes with everything open.
