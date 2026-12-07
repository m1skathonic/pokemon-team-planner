
from PIL import Image
from pathlib import Path

# Folder containing your colourized sprites
input_folder = Path(
    r"C:\Users\cszaf\Downloads\Video Games\Pokemon\Teams\Planner\Polished Crystal\colored"
)

# Folder for the cropped sprites
output_folder = Path(
    r"C:\Users\cszaf\Downloads\Video Games\Pokemon\Teams\Planner\Polished Crystal\cropped"
)

output_folder.mkdir(parents=True, exist_ok=True)

processed = 0
skipped = 0

for image_path in input_folder.glob("*.png"):

    try:
        img = Image.open(image_path).convert("RGBA")

        width, height = img.size

        # Individual sprites are square
        sprite_height = width

        # Check that the image contains complete frames
        if height % sprite_height != 0:
            print(f"Unexpected dimensions: {image_path.name}")
            skipped += 1
            continue

        sprite_count = height // sprite_height

        # Crop the first sprite only
        cropped = img.crop((
            0,
            0,
            width,
            sprite_height
        ))

        # Save using original filename
        cropped.save(output_folder / image_path.name)

        print(
            f"{image_path.stem}: "
            f"{sprite_count} sprites -> "
            f"{width}x{sprite_height}"
        )

        processed += 1

    except Exception as e:
        print(f"Error: {image_path.name}: {e}")
        skipped += 1

print("\nCropping complete!")
print(f"Processed: {processed}")
print(f"Skipped: {skipped}")
print(f"Output: {output_folder}")