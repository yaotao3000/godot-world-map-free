"""Draw the MIT-licensed map textures and listing icon with Pillow."""

from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
INK = "#e7ecdd"
GOLD = "#ffd488"
LAND = "#2b4741"
WATER = "#518689"


def map_background(river_chart: bool) -> Image.Image:
    image = Image.new("RGB", (640, 384), LAND)
    draw = ImageDraw.Draw(image)
    for x in range(32, 640, 32):
        draw.line((x, 0, x, 383), fill="#35514a")
    for y in range(32, 384, 32):
        draw.line((0, y, 639, y), fill="#35514a")

    draw.polygon([(0, 0), (189, 0), (199, 90), (102, 141), (0, 100)], fill="#40534e")
    draw.polygon([(198, 0), (344, 0), (335, 88), (218, 116)], fill="#3c5746")
    draw.polygon([(640, 240), (528, 225), (493, 311), (534, 384), (640, 384)], fill="#545944")
    draw.rounded_rectangle((382, 251, 469, 305), 26, fill="#467475")

    river = [(448, 0), (417, 79), (450, 151), (415, 222), (468, 300), (445, 384)]
    if river_chart:
        river = [(540, 0), (478, 66), (457, 117), (472, 160), (401, 225), (418, 319), (367, 384)]
        draw.line([(360, 224), (393, 221)], fill="#869b8d", width=3)
    draw.line(river, fill="#284b4c", width=44, joint="curve")
    draw.line(river, fill=WATER, width=34, joint="curve")
    bridge_x = 472 if river_chart else 446
    draw.rectangle((bridge_x - 27, 152, bridge_x + 27, 168), fill="#9c8968", outline="#bac0a3")
    draw.line((96, 288, 288, 288, 288, 160, bridge_x - 27, 160), fill="#7a8a72", width=2)
    draw.line((bridge_x + 27, 160, 544, 160), fill="#7a8a72", width=2)
    draw.rectangle((0, 0, 639, 383), outline="#829284", width=2)
    return image


def draw_symbols() -> None:
    polygons = {
        "marker-town": [(10, 31), (32, 10), (54, 31), (48, 31), (48, 52), (16, 52), (16, 31)],
        "marker-camp": [(8, 52), (32, 13), (56, 52), (47, 52), (32, 30), (18, 52)],
        "marker-waypoint": [(32, 7), (55, 29), (32, 57), (9, 29)],
        "terrain-mountain": [(4, 51), (20, 23), (27, 33), (39, 13), (60, 51)],
        "terrain-pine": [(32, 8), (12, 43), (27, 43), (27, 56), (37, 56), (37, 43), (52, 43)],
    }
    names = (*polygons, "terrain-lake", "terrain-dunes")
    for name in names:
        image = Image.new("RGBA", (64, 64))
        draw = ImageDraw.Draw(image)
        if name in polygons:
            draw.polygon(polygons[name], fill=INK)
        if name == "marker-town":
            draw.rectangle((27, 37, 36, 52), fill=(0, 0, 0, 0))
        elif name == "marker-waypoint":
            draw.ellipse((25, 22, 39, 36), fill=(0, 0, 0, 0))
        elif name == "terrain-lake":
            draw.ellipse((9, 16, 55, 48), fill=INK)
        elif name == "terrain-dunes":
            draw.arc((7, 17, 34, 47), 186, 345, fill=INK, width=5)
            draw.arc((29, 19, 57, 49), 183, 342, fill=INK, width=5)
        image.save(ROOT / "art" / f"{name}.png")


def draw_route_tiles() -> None:
    segments = {
        "end_e": [(32, 64, False)],
        "straight_ew": [(0, 64, False)],
        "straight_ns": [(0, 64, True)],
        "corner_nw": [(0, 32, False), (0, 32, True)],
    }
    for name, axes in segments.items():
        image = Image.new("RGBA", (64, 64))
        draw = ImageDraw.Draw(image)
        for start, stop, vertical in axes:
            for offset in range(start + 4, stop, 16):
                end = min(offset + 7, stop - 1)
                box = (29, offset, 34, end) if vertical else (offset, 29, end, 34)
                draw.rectangle(box, fill=GOLD)
        image.save(ROOT / "art" / f"route-{name}.png")


def draw_listing_icon() -> None:
    icon = Image.new("RGB", (256, 256), "#13282c")
    field = map_background(river_chart=True).crop((269, 80, 520, 331))
    icon.paste(field.resize((224, 224), Image.Resampling.LANCZOS), (16, 16))
    draw = ImageDraw.Draw(icon)
    draw.rectangle((15, 15, 240, 240), outline=GOLD, width=3)
    for x in range(44, 111, 16):
        draw.rectangle((x, 163, x + 7, 168), fill=GOLD)
    draw.ellipse((97, 109, 209, 221), fill="#13282c", outline=INK, width=3)
    marker = Image.open(ROOT / "art" / "marker-waypoint.png")
    marker = marker.resize((86, 86), Image.Resampling.LANCZOS)
    icon.paste(marker, (110, 122), marker)
    icon.save(ROOT / "docs" / "asset-icon.png")


def main() -> None:
    map_background(river_chart=False).save(ROOT / "art" / "valley-grid.png")
    map_background(river_chart=True).save(ROOT / "art" / "river-chart.png")
    draw_symbols()
    draw_route_tiles()
    draw_listing_icon()


if __name__ == "__main__":
    main()
