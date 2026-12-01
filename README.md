# Godot 4 RPG world map with quest-locked routes

Alder Valley is a free, editable Godot 4.6 project. Select a map marker, show a route, and unlock East Gate when the player gets a bridge pass. The GDScript example lets a quest or inventory flag control whether the route appears.

| Example | Run it in Godot 4.6 |
| --- | --- |
| **River chart** | Open [the fourth-destination scene](examples/west_ferry.tscn) from this repository and press F6. Select West Ferry, collect the bridge pass at Pine Camp and unlock East Gate. |
| **Bridge-pass map** | [Download the bridge-pass ZIP](https://github.com/yaotao3000/godot-world-map-free/releases/download/v1.0.0/small-hours-godot-bridge-pass-free-project.zip). Press F5, take the pass at Pine Camp, then select East Gate. |
| **Basic map** | [Download the basic map ZIP](https://github.com/yaotao3000/godot-world-map-free/releases/download/v1.0.0/small-hours-godot-world-map-free-project.zip). Press F5 to select locations and preview the six-tile route to Pine Camp. |

[Watch the 36-second demo and get the free project](https://small-hours-assets.vercel.app/guides/godot-world-map-bridge-pass?utm_source=github_bridge_pass_readme) · [Wire a quest flag to the map in GDScript](docs/quest-locked-routes.md) · [Watch the 61-second world map tutorial](https://www.youtube.com/watch?v=sb3LY0ox1tk)

[Add a custom location marker](docs/custom-map-marker.md) in `world_map.json`. The example adds a clickable ferry landing using a PNG included in both downloads.

![Godot 4.6 running the sample with a dashed route to Pine Camp](docs/godot-preview.png)

For the basic map, import `project.godot` in Godot 4.6 and press F5. Select Pine Camp to preview a route. Select East Gate to inspect the locked state. Use the mouse or Tab and Enter.

## Bring it into your own game

Copy `world_map.tscn`, `world_map.gd`, `world_map.json` and `art/` into a new 2D project at its root. Open the scene and press F6. Point `background` in `world_map.json` at your own map image in `art/`. Keep the 640 × 384 logical canvas and update each center in `position` using coordinates measured from the top left. Keep route tile centers 64 pixels apart for seamless joins. Edit location names and details in JSON. Add a destination route by mapping its ID under `routes`, using the supplied tile names or extra tiles from the Map Route Tiles pack. A location without a route entry still shows its details.

## Replace the map background

The original valley and the river chart use the same scene with different JSON layouts. Copy the map files and art folder into your project. Duplicate [world_map_ferry.json](world_map_ferry.json), change the background filename and assign the JSON to the scene’s Layout field. The guide shows how to move the ferry and keep the five-tile bridge quest working.

[Try both layouts and download the free starter](https://small-hours-assets.vercel.app/guides/godot-world-map-custom-marker?utm_source=github_free_world_map&utm_campaign=river_chart#replace-world-map). For more destination art, the separate [Exploration Map Markers pack](https://yaotao3000.itch.io/exploration-map-markers) includes 16 designs.

## Add clickable markers to your own 2D map

Use a `TextureRect` for the map and a `Button` for each location. Store marker positions as fractions of the source image. In **Keep Aspect Centered** mode, place each marker inside the area drawn by the texture so it stays on the landmark as the window resizes.

[Try the four clickable markers and copy the GDScript](https://small-hours-assets.vercel.app/guides/godot-map-markers?utm_source=github_map_marker_setup). The guide includes a separate Godot 4.6 project and four free PNG icons.

## Let players place, name and save their own pins

[Get the free Godot 4.6 pin workshop and integration guide](https://small-hours-assets.vercel.app/guides/godot-map-markers?utm_source=github_map_marker_setup#place-and-save-map-pins). In the sample ZIP, import `map-pin-workshop/project.godot`. Choose an icon, enter a name and click the map. Save two pins, quit and run the game again to restore their names and positions. The four-icon project includes the GDScript scene so you can bring the same interaction into your own game.

## Filter map markers by category

[Open the category filter in the free four-marker example](https://small-hours-assets.vercel.app/guides/godot-map-markers?utm_source=github_map_marker_setup#filter-map-markers-by-category). Choose **Camp** to show only Pine Camp, then **Waypoint** to show East Gate. If a selected marker disappears, the details panel switches to a visible place.

To add a merchant filter in that Godot 4.6 project, add `"Merchant"` to the filter options in `_ready()` in `map.gd`. River Trader already uses that category. The bridge-pass project above is a separate example.

## Add a route to East Gate

The free project starts with a locked gate. Try the following in a copy of the project.

1. In `world_map.json`, find `gate` under `places`. Set its `status` to `Route available` and update its `detail` to explain that the bridge pass was granted.
2. Add the `gate` entry below to the existing `routes` object alongside `camp`, separated by a comma.
3. Save the file, press F5 and select East Gate. Five tiles connect Pine Camp to the gate. The last cap rotates 180° to face the trail.

```json
{
  "gate": [
    {"tile": "end_e", "position": [288, 160]},
    {"tile": "straight_ew", "position": [352, 160]},
    {"tile": "straight_ew", "position": [416, 160]},
    {"tile": "straight_ew", "position": [480, 160]},
    {"tile": "end_e", "position": [544, 160], "rotation": 180}
  ]
}
```

In your game, use your quest or inventory state to decide when the bridge pass reveals the route.

## Unlock East Gate with a bridge pass

[Download the ready-to-run bridge-pass ZIP](https://github.com/yaotao3000/godot-world-map-free/releases/download/v1.0.0/small-hours-godot-bridge-pass-free-project.zip). Import `project.godot` in Godot 4.6 and press F5.

Open [`examples/bridge_pass_map.tscn`](examples/bridge_pass_map.tscn) in Godot 4.6 and press **F6**. If you started with the basic map ZIP, place the [scene](examples/bridge_pass_map.tscn) and [GDScript](examples/world_map_bridge_pass.gd) in an `examples/` folder next to `project.godot` first.

1. Select **East Gate**. It shows **Locked** and the route stays hidden.
2. Select **Pine Camp**, then **Take bridge pass**.
3. Select **East Gate** again. Five dashed tiles connect the camp to the gate.

![Godot shows the unlocked East Gate route after the player takes the bridge pass](docs/bridge-pass-open.png)

Call `set_bridge_pass(owned)` on the map after it is ready whenever your game's inventory or quest state changes. The sample keeps ownership in memory for the current run. Connect your own save system if the pass should persist. The separate scene uses the free project art and keeps the original map scene available with **F5**.

[Take the bridge pass and unlock East Gate in your browser](https://small-hours-assets.vercel.app/guides/godot-world-map?utm_source=github_world_map_project#world-title) · [Find the route and quest icon packs in the Black Friday sale](https://small-hours-assets.vercel.app/black-friday?utm_source=github_world_map_project)

## What you get

Both ZIPs include a replaceable map diagram, GDScript, route JSON and 11 transparent 64 × 64 PNGs from three free samples. The basic ZIP opens the first scene. The bridge-pass ZIP includes both scenes and opens the interactive gate example.

- [Read the Godot guide](https://small-hours-assets.vercel.app/guides/godot-world-map?utm_source=github_world_map_project)
- [Browse the Small Hours Black Friday packs](https://small-hours-assets.vercel.app/black-friday?utm_source=github_world_map_project)
- Exploration Map Markers — https://yaotao3000.itch.io/exploration-map-markers
- Map Route Tiles — https://yaotao3000.itch.io/map-route-tiles
- World Map Terrain Symbols — https://yaotao3000.itch.io/world-map-terrain-symbols

Small Hours used AI assistance with vector design, code and documentation. See LICENSE.txt.
