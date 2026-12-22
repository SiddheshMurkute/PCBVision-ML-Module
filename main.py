from pathlib import Path
import random
import yaml
from PIL import Image, ImageDraw

DATASET = Path(r"D:\Projects\PCBVision\processed_data\PCBVISION_FINAL_DATASET")

with open(DATASET / "data.yaml", "r", encoding="utf-8") as f:
    data = yaml.safe_load(f)

names = data["names"]

# Get ESP32-CAM class ID
esp32cam_id = next(
    int(k) for k, v in names.items()
    if v == "ESP32-CAM"
)

image_dir = DATASET / "train" / "images"
label_dir = DATASET / "train" / "labels"

matches = []

for label_file in label_dir.glob("*.txt"):

    contains_esp32cam = False

    with open(label_file, "r", encoding="utf-8") as f:

        for line in f:

            parts = line.strip().split()

            if parts and int(parts[0]) == esp32cam_id:
                contains_esp32cam = True
                break

    if contains_esp32cam:

        # Support common image extensions
        image_file = None

        for ext in [".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"]:
            candidate = image_dir / (label_file.stem + ext)

            if candidate.exists():
                image_file = candidate
                break

        if image_file is not None:
            matches.append(image_file)

print("ESP32-CAM training images found:", len(matches))

# Select up to 20 random images
random.seed(42)
sample = random.sample(
    matches,
    min(20, len(matches))
)

thumb_w = 300
thumb_h = 240
cols = 4
rows = (len(sample) + cols - 1) // cols

sheet = Image.new(
    "RGB",
    (cols * thumb_w, rows * thumb_h),
    "white"
)

draw = ImageDraw.Draw(sheet)

for i, path in enumerate(sample):

    img = Image.open(path).convert("RGB")

    img.thumbnail(
        (thumb_w - 10, thumb_h - 35)
    )

    x = (i % cols) * thumb_w
    y = (i // cols) * thumb_h

    sheet.paste(
        img,
        (
            x + (thumb_w - img.width) // 2,
            y + 5
        )
    )

    draw.text(
        (x + 5, y + thumb_h - 25),
        path.name[:38],
        fill="black"
    )

output = Path("esp32cam_training_samples.jpg")

sheet.save(
    output,
    quality=95
)

print("Contact sheet saved:", output.resolve())