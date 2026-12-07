# Godot 4 RPG world map with quest-locked routes

Alder Valley World Map Starter is a runnable, MIT-licensed Godot 4.6 example with geometric placeholder art. Select a map marker, preview a route, and take a bridge pass to unlock East Gate. The GDScript example shows how a quest or inventory flag controls the route.

For finished artwork, see [Exploration Map Markers ($2.90)](https://yaotao3000.itch.io/exploration-map-markers) for illustrated icons or the [Small Hours 2D Game Start Kit ($4.14 during the launch sale, $6.90 regular)](https://yaotao3000.itch.io/quest-objective-icons) for a complete playable example with map art, rooms, and a persistent checkpoint. [Get all eight systems for $14.90](https://itch.io/s/230500/small-hours-godot-46-systems-launch-sale) through Dec 19 at 16:00 UTC (Dec 20 at 00:00 Beijing time).

**AI disclosure.** AI assisted the GDScript, the Python code that draws the geometric placeholders, and the documentation. The placeholder PNGs and listing icon come from deterministic drawing code. The screenshots capture the running Godot project.

Download the [v1.2.1 project ZIP](https://github.com/yaotao3000/godot-world-map-free/releases/download/v1.2.1/alder-valley-world-map-starter-1.2.1.zip), extract it, and import `project.godot` in Godot 4.6.

| Example | Run it in Godot 4.6 |
| --- | --- |
| **Basic map** | Press F5 to select locations and preview the six-tile route to Pine Camp. |
| **Bridge-pass map** | Open [the bridge-pass scene](examples/bridge_pass_map.tscn) and press F6. Take the pass at Pine Camp, then select East Gate. |
| **River chart** | Open [the fourth-destination scene](examples/west_ferry.tscn) and press F6. Select West Ferry, collect the bridge pass at Pine Camp and unlock East Gate. |

[Wire a quest flag to the map in GDScript](docs/quest-locked-routes.md)

[Add a custom location marker](docs/custom-map-marker.md) in `world_map.json`. The example adds a clickable ferry landing using the included waypoint PNG.

![Godot 4.6 running the sample with a dashed route to Pine Camp](docs/godot-preview.png)

For the basic map, import `project.godot` in Godot 4.6 and press F5. Select Pine Camp to preview a route. Select East Gate to inspect the locked state. Use the mouse or Tab and Enter.

## Bring it into your own game

Copy `world_map.tscn`, `world_map.gd`, `world_map.json` and `art/` into a new 2D project at its root. Open the scene and press F6. Point `background` in `world_map.json` at your own map image in `art/`. Keep the 640 × 384 logical canvas and update each center in `position` using coordinates measured from the top left. Keep route tile centers 64 pixels apart for seamless joins. Edit location names and details in JSON. Add a destination route by mapping its ID under `routes`. For a custom tile named `junction`, save its image as `art/route-junction.png` and set `tile` to `junction`. A location without a route entry still shows its details.

## Replace the map background

The original valley and the river chart use the same scene with different JSON layouts. Copy the map files and art folder into your project. Duplicate [world_map_ferry.json](world_map_ferry.json), change the background filename and assign the JSON to the scene’s Layout field. The guide shows how to move the ferry and keep the five-tile bridge quest working.

[Try both layouts in the browser guide](https://small-hours-assets.vercel.app/guides/godot-world-map-custom-marker?utm_source=github_free_world_map&utm_campaign=river_chart#replace-world-map). The browser guide uses the artwork from the itch edition.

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

Open [`examples/bridge_pass_map.tscn`](examples/bridge_pass_map.tscn) in Godot 4.6 and press **F6**.

1. Select **East Gate**. It shows **Locked** and the route stays hidden.
2. Select **Pine Camp**, then **Take bridge pass**.
3. Select **East Gate** again. Five dashed tiles connect the camp to the gate.

![Godot shows the unlocked East Gate route after the player takes the bridge pass](docs/bridge-pass-open.png)

Call `set_bridge_pass(owned)` on the map after it is ready whenever your game's inventory or quest state changes. The sample keeps ownership in memory for the current run. Connect your own save system if the pass should persist. The separate scene uses the free project art and keeps the original map scene available with **F5**.

[Take the bridge pass and unlock East Gate in your browser](https://small-hours-assets.vercel.app/guides/godot-world-map?utm_source=github_world_map_project#world-title)

## What you get

The project ZIP includes three scenes, their GDScript and JSON layouts, two replaceable backgrounds, and 11 transparent 64 × 64 PNGs for markers, terrain, and route tiles.

- [Read the Godot guide](https://small-hours-assets.vercel.app/guides/godot-world-map?utm_source=github_world_map_project)
- [Compare the five game icon packs and try the free samples](https://small-hours-assets.vercel.app/game-icon-bundle)
- Map Route Tiles — https://yaotao3000.itch.io/map-route-tiles
- World Map Terrain Symbols — https://yaotao3000.itch.io/world-map-terrain-symbols

## License

The [MIT license](LICENSE) covers this edition’s code and documentation, the geometric placeholders in `art/`, the drawing code in `tools/draw_placeholders.py`, the listing icon at `docs/asset-icon.png`, and the screenshots in `docs/`. The images are ready to use. If you want to redraw the placeholders or icon, run `python3 tools/draw_placeholders.py` with Pillow installed.

This MIT license applies to the open-source edition introduced in v1.2.0. The v1.1.0 GitHub release and the illustrated itch download have their own licenses.
