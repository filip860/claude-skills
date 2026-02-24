#!/usr/bin/env python3
"""
extract_colors.py - Extract dominant colors from an image

Useful for generating color palettes for moodboards.

Usage:
  python extract_colors.py input.jpg --count 5 --format hex
  python extract_colors.py input.jpg --count 3 --format rgb
  python extract_colors.py input.jpg --count 5 --format json
"""

import argparse
import json
import sys
from pathlib import Path
from collections import Counter

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow")
    sys.exit(1)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Convert RGB to hex color code."""
    return f"#{r:02X}{g:02X}{b:02X}"


def get_luminance(r: int, g: int, b: int) -> float:
    """Calculate relative luminance for sorting."""
    return 0.299 * r + 0.587 * g + 0.114 * b


def color_distance(c1: tuple, c2: tuple) -> float:
    """Calculate Euclidean distance between two RGB colors."""
    return sum((a - b) ** 2 for a, b in zip(c1, c2)) ** 0.5


def is_too_similar(color: tuple, existing_colors: list, threshold: float = 50) -> bool:
    """Check if a color is too similar to existing colors."""
    for existing in existing_colors:
        if color_distance(color, existing) < threshold:
            return True
    return False


def extract_dominant_colors(img: Image.Image, count: int = 5) -> list[tuple[int, int, int]]:
    """
    Extract dominant colors from an image using color quantization.

    Returns a list of RGB tuples sorted by luminance (darkest to lightest).
    """
    # Resize for faster processing
    img = img.copy()
    img.thumbnail((200, 200))

    # Convert to RGB if necessary
    if img.mode != 'RGB':
        img = img.convert('RGB')

    # Quantize to reduce colors, then get palette
    # Request more colors than needed to filter similar ones
    num_colors = min(count * 4, 256)
    quantized = img.quantize(colors=num_colors, method=Image.Quantize.MEDIANCUT)

    # Get palette data
    palette = quantized.getpalette()
    if not palette:
        # Fallback: sample pixels directly
        pixels = list(img.getdata())
        color_counts = Counter(pixels)
        return [color for color, _ in color_counts.most_common(count)]

    # Convert palette to RGB tuples
    palette_colors = []
    for i in range(0, len(palette), 3):
        if i + 2 < len(palette):
            palette_colors.append((palette[i], palette[i + 1], palette[i + 2]))

    # Count occurrences of each palette index
    pixels = list(quantized.getdata())
    color_counts = Counter(pixels)

    # Get colors sorted by frequency
    sorted_indices = [idx for idx, _ in color_counts.most_common()]

    # Build diverse color list (filter out too-similar colors)
    result_colors = []
    for idx in sorted_indices:
        if idx < len(palette_colors):
            color = palette_colors[idx]
            # Skip nearly white or nearly black unless we need them
            r, g, b = color
            if len(result_colors) < count - 2:  # Reserve slots for extremes
                if (r > 240 and g > 240 and b > 240) or (r < 15 and g < 15 and b < 15):
                    continue

            if not is_too_similar(color, result_colors, threshold=40):
                result_colors.append(color)
                if len(result_colors) >= count:
                    break

    # Sort by luminance (dark to light)
    result_colors.sort(key=lambda c: get_luminance(*c))

    return result_colors


def main():
    parser = argparse.ArgumentParser(
        description="Extract dominant colors from an image",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )

    parser.add_argument("source", help="Input image path")
    parser.add_argument(
        "--count",
        type=int,
        default=5,
        help="Number of colors to extract (default: 5)"
    )
    parser.add_argument(
        "--format",
        choices=["hex", "rgb", "json"],
        default="hex",
        help="Output format (default: hex)"
    )

    args = parser.parse_args()

    # Validate input
    source_path = Path(args.source)
    if not source_path.exists():
        print(f"Error: Source file not found: {args.source}")
        sys.exit(1)

    # Load image
    try:
        img = Image.open(source_path)
    except Exception as e:
        print(f"Error loading image: {e}")
        sys.exit(1)

    # Extract colors
    colors = extract_dominant_colors(img, args.count)

    # Output in requested format
    if args.format == "hex":
        hex_colors = [rgb_to_hex(*c) for c in colors]
        print(" ".join(hex_colors))

    elif args.format == "rgb":
        for r, g, b in colors:
            print(f"rgb({r}, {g}, {b})")

    elif args.format == "json":
        output = {
            "colors": [
                {
                    "hex": rgb_to_hex(*c),
                    "rgb": {"r": c[0], "g": c[1], "b": c[2]}
                }
                for c in colors
            ]
        }
        print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
