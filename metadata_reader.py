from PIL import Image
from PIL.ExifTags import TAGS
import matplotlib.pyplot as plt

img_path = "images/source1.jpg"
img = Image.open(img_path)

print("Image loaded successfully.\n")

print("Basic Metadata:")
print("Format:", img.format)
print("Mode:", img.mode)
print("Size (Width, Height):", img.size)

exif_data = img.getexif()

print("\nEXIF Metadata:")
if exif_data:
    for tag_id, value in exif_data.items():
        tag = TAGS.get(tag_id, tag_id)
        print(f"{tag}: {value}")
else:
    print("No EXIF metadata found.")

with open("outputs/q2_metadata_output.txt", "w", encoding="utf-8") as f:
    f.write("Basic Metadata:\n")
    f.write(f"Format: {img.format}\n")
    f.write(f"Mode: {img.mode}\n")
    f.write(f"Size (Width, Height): {img.size}\n\n")

    f.write("EXIF Metadata:\n")
    if exif_data:
        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            f.write(f"{tag}: {value}\n")
    else:
        f.write("No EXIF metadata found.\n")

img.save("outputs/q2_source_image_copy.jpg")

plt.figure(figsize=(8,6))
plt.imshow(img)
plt.title("Source Image")
plt.axis("off")
plt.show()

print("\nMetadata saved successfully.")