#!/usr/bin/env python3
"""
create_placeholder_images.py
Creates 1x1 pixel transparent PNG placeholders for every expected image.
Run this ONLY for testing – replace with real images before building the APK.
Requires Pillow: pip install Pillow
"""
from PIL import Image
import os

IMAGES = [
    # logo
    "src/assets/images/aqua-logo.png",
    # hero
    "src/assets/images/hero/kinkajou.jpg",
    "src/assets/images/hero/beach1.jpg",
    "src/assets/images/hero/beach2.jpg",
    "src/assets/images/hero/luxury-suite.jpg",
    "src/assets/images/hero/restaurant-view.jpg",
    # weddings
    *[f"src/assets/images/weddings/wedding{i}.jpg" for i in range(1,6)],
    # restaurant (15 images)
    *[f"src/assets/images/restaurant/{n}.jpg" for n in [
        "dining1","lobster","outdoor","view1","table","experience",
        "ocean-view","atmosphere","bar","cuisine","cocktails","ingredients",
        "ambiance","sunset","beachfront"]],
    # spa (10 images)
    *[f"src/assets/images/spa/{n}.jpg" for n in [
        "interior","treatment-room","massage","relaxation","amenities",
        "wellness","treatments","tranquil","details","retreat"]],
    # rooms
    *[f"src/assets/images/rooms/{n}.jpg" for n in [
        "forest-view","ocean-view","beachfront","luxury-suite"]],
    # gallery – beach
    *[f"src/assets/images/gallery/beach{i}.jpg" for i in range(1,9)],
    # gallery – villa
    *[f"src/assets/images/gallery/villa{i}.jpg" for i in range(1,10)],
    # gallery – restaurant
    *[f"src/assets/images/gallery/restaurant{i}.jpg" for i in range(1,6)],
    # gallery – spa
    *[f"src/assets/images/gallery/spa{i}.jpg" for i in range(1,9)],
    # gallery – nature
    *[f"src/assets/images/gallery/nature{i}.jpg" for i in range(1,7)],
]

def main():
    for path in IMAGES:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(path):
            img = Image.new("RGBA", (800, 600), (43, 89, 101, 255))
            img.save(path)
            print(f"  Created placeholder: {path}")
        else:
            print(f"  Skipped (exists): {path}")
    print("\nDone! Replace placeholders with real images before building the APK.")

if __name__ == "__main__":
    main()
