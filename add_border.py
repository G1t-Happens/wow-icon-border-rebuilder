from pathlib import Path
from PIL import Image
from tqdm import tqdm

# -------------------- Configuration --------------------
INPUT_FOLDER: Path = Path("ICONS")
BORDER_PATH: Path = Path("Border.png")
MASK_PATH: Path = Path("Mask.png")
OUTPUT_FOLDER: Path = Path("ICONS_REBUILD")

FINAL_SIZE: int = 128
INSET: int = 2
HALO_THRESHOLD: int = 10
TRIM_THRESHOLD: int = 5

SUPPORTED_EXTENSIONS = (".png", ".jpg", ".jpeg", ".tga", ".bmp")
# -------------------------------------------------------

def trim_transparent(img: Image.Image, threshold: int = 0) -> Image.Image:
    """
    Crop transparent edges of an RGBA image.
    If threshold > 0, treat alpha <= threshold as fully transparent.
    """
    if threshold > 0:
        alpha = img.split()[3].point(lambda p: 255 if p > threshold else 0)
        bbox = alpha.getbbox()
    else:
        bbox = img.getbbox()

    if bbox:
        return img.crop(bbox)
    return img


def remove_white_halo(img: Image.Image, threshold: int = HALO_THRESHOLD) -> Image.Image:
    """
    Remove faint halo pixels by thresholding alpha channel.
    """
    r, g, b, a = img.split()
    a = a.point(lambda p: 255 if p > threshold else 0)
    img.putalpha(a)
    return img


def process_icons():
    """
    Process all icons in INPUT_FOLDER:
    - Trim transparency
    - Resize to inner size
    - Apply mask
    - Remove halo
    - Paste on canvas
    - Overlay border
    - Trim again and save
    """
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    # Load and prepare border once
    with Image.open(BORDER_PATH).convert("RGBA") as border:
        border = trim_transparent(border)
        border = border.resize((FINAL_SIZE, FINAL_SIZE), Image.LANCZOS)

    # Load mask once
    with Image.open(MASK_PATH).convert("RGBA") as mask_original:
        inner_size = FINAL_SIZE - (INSET * 2)
        mask_resized = mask_original.resize((inner_size, inner_size), Image.NEAREST)
        mask_alpha = mask_resized.split()[3]

    # Iterate over all supported images
    icon_files = [f for f in INPUT_FOLDER.iterdir() if f.suffix.lower() in SUPPORTED_EXTENSIONS]

    for icon_path in tqdm(icon_files, desc="Processing icons"):
        try:
            with Image.open(icon_path).convert("RGBA") as icon:
                # Trim transparency and resize
                icon = trim_transparent(icon)
                icon = icon.resize((inner_size, inner_size), Image.LANCZOS)

                # Apply mask and remove halo
                icon.putalpha(mask_alpha)
                icon = remove_white_halo(icon)

                # Paste on canvas
                canvas = Image.new("RGBA", (FINAL_SIZE, FINAL_SIZE), (0, 0, 0, 0))
                canvas.paste(icon, (INSET, INSET), icon)

                # Overlay border
                final_image = Image.alpha_composite(canvas, border)

                # Trim strictly and final resize
                final_image = trim_transparent(final_image, threshold=TRIM_THRESHOLD)
                final_image = final_image.resize((FINAL_SIZE, FINAL_SIZE), Image.LANCZOS)

                # Save
                output_path = OUTPUT_FOLDER / icon_path.name
                final_image.save(output_path)

                print(f"{icon_path.name} processed – no transparent outer edges remaining.")

        except Exception as e:
            print(f"Failed to process {icon_path.name}: {e}")

    print(f"Done – All icons are now {FINAL_SIZE}x{FINAL_SIZE} with borders restored.")


if __name__ == "__main__":
    process_icons()