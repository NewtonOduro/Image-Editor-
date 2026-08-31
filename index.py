import argparse
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter
from tqdm import tqdm


def process_images(
    input_dir: Path,
    output_dir: Path,
    contrast: float,
    angle: int,
    grayscale: bool,
    sharpen: bool,
):
    output_dir.mkdir(parents=True, exist_ok=True)
    valid_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff"}

    # Filter image files
    image_files = [
        f
        for f in input_dir.iterdir()
        if f.is_file() and f.suffix.lower() in valid_extensions
    ]

    if not image_files:
        print(f"No valid images found in {input_dir}")
        return

    # Progress bar setup
    print(f"Processing {len(image_files)} images...")
    for file_path in tqdm(image_files, desc="Batch Progress", unit="img"):
        try:
            with Image.open(file_path) as img:
                processed_img = img

                # 1. Sharpen filter
                if sharpen:
                    processed_img = processed_img.filter(ImageFilter.SHARPEN)

                # 2. Convert to Grayscale
                if grayscale:
                    processed_img = processed_img.convert("L")

                # 3. Dynamic Rotation
                if angle != 0:
                    processed_img = processed_img.rotate(angle, expand=True)

                # 4. Customizable Contrast Adjustment
                if contrast != 1.0:
                    enhancer = ImageEnhance.Contrast(processed_img)
                    processed_img = enhancer.enhance(contrast)

                # Save output
                output_path = output_dir / f"{file_path.stem}_processed.jpg"
                processed_img.convert("RGB").save(
                    output_path, quality=90, optimize=True
                )

        except Exception as e:
            tqdm.write(f"Failed to process {file_path.name}: {e}")

    print(f"Complete! Processed files saved to: {output_dir.resolve()}")


def main():
    parser = argparse.ArgumentParser(
        description="Batch Image Processing Tool with Customizable Settings."
    )

    parser.add_argument(
        "-i",
        "--input",
        type=Path,
        default=Path("./imgs"),
        help="Input directory path (default: ./imgs)",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("./ngupImgs"),
        help="Output directory path (default: ./ngupImgs)",
    )
    parser.add_argument(
        "-c",
        "--contrast",
        type=float,
        default=1.5,
        help="Contrast multiplier (e.g., 1.0 = original, 1.5 = +50%%, 0.5 = -50%%). Default: 1.5",
    )
    parser.add_argument(
        "-a",
        "--angle",
        type=int,
        default=90,
        help="Rotation angle in degrees counter-clockwise (e.g., 90, 180, 270). Default: 90",
    )
    parser.add_argument(
        "--no-grayscale",
        action="store_false",
        dest="grayscale",
        help="Disable grayscale conversion and retain original colors.",
    )
    parser.add_argument(
        "--no-sharpen",
        action="store_false",
        dest="sharpen",
        help="Disable automatic sharpening.",
    )

    args = parser.parse_args()

    process_images(
        input_dir=args.input,
        output_dir=args.output,
        contrast=args.contrast,
        angle=args.angle,
        grayscale=args.grayscale,
        sharpen=args.sharpen,
    )


if __name__ == "__main__":
    main()












# from PIL import Image, ImageEnhance, ImageFilter
# import os

# # Input and output folders
# path = "./imgs"
# pathOut = "./ngupImgs"

# # Create output folder if it doesn't exist
# os.makedirs(pathOut, exist_ok=True)

# # Process every file in imgs
# for filename in os.listdir(path):

#     # Full path to the image
#     input_path = os.path.join(path, filename)

#     # Skip folders
#     if not os.path.isfile(input_path):
#         continue

#     try:
#         # Open image
#         img = Image.open(input_path)

#         # Sharpen → grayscale → rotate
#         edit = img.filter(ImageFilter.SHARPEN).convert("L").rotate(90)

#         # Increase contrast
#         factor = 1.5
#         enhancer = ImageEnhance.Contrast(edit)
#         edit = enhancer.enhance(factor)

#         # Remove original extension
#         clean_name = os.path.splitext(filename)[0]

#         # Output filename
#         output_path = os.path.join(
#             pathOut,
#             f"{clean_name}_ngup.jpg"
#         )

#         # Save
#         edit.save(output_path)

#         print(f"Processed: {filename} → {output_path}")

#     except Exception as e:
#         print(f"Could not process {filename}: {e}")

# print("Done!")







# # from PIL import Image, ImageEnhance, ImageFilter
# # import os

# # path = './imgs'
# # pathOut = '/ngupImgs'

# # for filename in os.listdir(path):
# #     img = Image.open(f"{path}/{filename}")
    
# #     edit = img.filter(ImageFilter.SHARPEN).convert('L').rotate(-90)
    
# #     factor = 1.5
# #     enhancer = ImageEnhance.Contrast(edit)
# #     edit = enhancer.enhance(factor)
    
# #     clean_name = os.path.splitext(filename)[0]
    
# #     edit.save(f'.{pathOut}/{clean_name}_ngup.jpg')