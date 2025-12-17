# Hexagonal Wallpaper Generator

Generate hexagon-based SVG wallpapers from JPG/PNG images with a small Marimo UI.

## Project Overview
- **HexagonGenerator** class turns raster images into SVG hex grids.
- **Marimo UI** lets you upload an image and choose hex size interactively.
- **SVG output** stays crisp at any resolution.

## Installation
Prerequisites: Python 3.13+ and Poetry.

```bash
# 1) Clone the repository
git clone https://github.com/elala/hex-wallpaper.git
cd hex-wallpaper

# 2) Install dependencies
poetry install
```

## Usage
### Launch the interactive app
Opens the Marimo editor so you can upload an image and generate the SVG.

```bash
poetry run marimo edit src/hex_wallpaper/app.py
```

### Generate via Python (headless)
```bash
poetry run python - <<"PY"
from hex_wallpaper.generator import HexagonGenerator

gen = HexagonGenerator("input.jpg", hex_size=20)
out = gen.generate_svg("wallpaper.svg")
print("Created:", out)
PY
```

### Lint
```bash
poetry run pylint src/hex_wallpaper
```

## Key Features
1. Loads JPG/PNG with Pillow and samples colors per hex center.
2. Offset hex grid for smooth tiling across the image.
3. Generates clean SVG polygons with per-hex RGB fills.
4. Adjustable hex size from the UI slider.

---
**Author:** Ayman El alass  
*University of Lille - 2025/2026*
