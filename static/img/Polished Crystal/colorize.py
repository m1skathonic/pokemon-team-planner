
from PIL import Image
from pathlib import Path
import re

# Main folder containing Pokémon subfolders
root = Path(r"C:\Users\cszaf\Downloads\Video Games\Pokemon\Teams\Planner\Polished Crystal\pokemon")

# Separate destination folder for coloured sprites
output_folder = Path(r"C:\Users\cszaf\Downloads\Video Games\Pokemon\Teams\Planner\Polished Crystal\colored")
output_folder.mkdir(parents=True, exist_ok=True)

processed = 0
skipped = 0

for png_path in root.rglob("front.png"):

    folder = png_path.parent
    pal_path = folder / "normal.pal"

    if not pal_path.exists():
        print(f"Missing palette: {folder.name}")
        skipped += 1
        continue

    try:
        # Read palette
        content = pal_path.read_text()

        matches = re.findall(
            r"RGB\s+(\d+)\s*,\s*(\d+)\s*,\s*(\d+)",
            content
        )

        if len(matches) != 2:
            print(f"Unexpected palette: {folder.name}")
            skipped += 1
            continue

        # Convert Game Boy RGB to standard RGB
        colors = [
            tuple(int(v) * 8 for v in match)
            for match in matches
        ]

        # Load image
        img = Image.open(png_path).convert("RGBA")
        gray = img.convert("L")
        alpha = img.getchannel("A")

        color_map = {
            0: (0, 0, 0),
            85: colors[1],
            170: colors[0],
            255: (255, 255, 255)
        }

        # Check grayscale values
        shades = set(gray.get_flattened_data())
        unexpected = shades - set(color_map)

        if unexpected:
            print(f"Unexpected shades in {folder.name}: {unexpected}")
            skipped += 1
            continue

        # Apply colours
        pixels = [
            (*color_map[pixel], a)
            for pixel, a in zip(
                gray.get_flattened_data(),
                alpha.get_flattened_data()
            )
        ]

        result = Image.new("RGBA", img.size)
        result.putdata(pixels)

        # Save using folder name
        output_path = output_folder / f"{folder.name}.png"
        result.save(output_path)

        print(f"Done: {folder.name}")
        processed += 1

    except Exception as e:
        print(f"Error in {folder.name}: {e}")
        skipped += 1

print("\nBatch processing complete!")
print(f"Successfully processed: {processed}")
print(f"Skipped: {skipped}")
print(f"Output location: {output_folder}")
