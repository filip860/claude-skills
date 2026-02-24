#!/usr/bin/env python3
"""
crop_image.py - Image cropping utility for moodboard creation

Modes:
  region  - Crop to explicit pixel box (x, y, width, height)
  aspect  - Crop to aspect ratio with focal point anchor

Usage:
  python crop_image.py input.jpg output.jpg --mode aspect --aspect 16:9 --focal center
  python crop_image.py input.jpg output.jpg --mode region --region 100,50,400,300
  python crop_image.py input.jpg output.jpg --mode aspect --aspect 1:1 --focal top --size 500,500
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow")
    sys.exit(1)


def parse_aspect_ratio(aspect_str: str) -> tuple[int, int]:
    """Parse aspect ratio string like '16:9' into (16, 9)."""
    try:
        w, h = aspect_str.split(':')
        return int(w), int(h)
    except ValueError:
        raise ValueError(f"Invalid aspect ratio format: {aspect_str}. Use format like '16:9'")


def parse_region(region_str: str) -> tuple[int, int, int, int]:
    """Parse region string like '100,50,400,300' into (x, y, width, height)."""
    try:
        parts = [int(p.strip()) for p in region_str.split(',')]
        if len(parts) != 4:
            raise ValueError("Region must have 4 values")
        return tuple(parts)
    except ValueError as e:
        raise ValueError(f"Invalid region format: {region_str}. Use format like '100,50,400,300' (x,y,width,height)")


def parse_size(size_str: str) -> tuple[int, int]:
    """Parse size string like '500,500' into (width, height)."""
    try:
        parts = [int(p.strip()) for p in size_str.split(',')]
        if len(parts) != 2:
            raise ValueError("Size must have 2 values")
        return tuple(parts)
    except ValueError:
        raise ValueError(f"Invalid size format: {size_str}. Use format like '500,500'")


def crop_to_region(img: Image.Image, x: int, y: int, width: int, height: int) -> Image.Image:
    """Crop image to explicit pixel region."""
    # PIL crop uses (left, upper, right, lower)
    box = (x, y, x + width, y + height)
    return img.crop(box)


def crop_to_aspect(img: Image.Image, aspect_w: int, aspect_h: int, focal: str = "center") -> Image.Image:
    """
    Crop image to target aspect ratio, anchoring to focal point.

    Focal points:
      center - crop equally from all sides
      top    - preserve top edge, crop from bottom
      bottom - preserve bottom edge, crop from top
      left   - preserve left edge, crop from right
      right  - preserve right edge, crop from left
    """
    img_w, img_h = img.size
    target_ratio = aspect_w / aspect_h
    current_ratio = img_w / img_h

    if abs(current_ratio - target_ratio) < 0.001:
        # Already at target ratio
        return img

    if current_ratio > target_ratio:
        # Image is wider than target - crop width
        new_w = int(img_h * target_ratio)
        new_h = img_h

        if focal == "left":
            x_offset = 0
        elif focal == "right":
            x_offset = img_w - new_w
        else:  # center (default for width crop)
            x_offset = (img_w - new_w) // 2

        y_offset = 0
    else:
        # Image is taller than target - crop height
        new_w = img_w
        new_h = int(img_w / target_ratio)

        if focal == "top":
            y_offset = 0
        elif focal == "bottom":
            y_offset = img_h - new_h
        else:  # center (default for height crop)
            y_offset = (img_h - new_h) // 2

        x_offset = 0

    box = (x_offset, y_offset, x_offset + new_w, y_offset + new_h)
    return img.crop(box)


def main():
    parser = argparse.ArgumentParser(
        description="Crop images for moodboard creation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )

    parser.add_argument("source", help="Input image path")
    parser.add_argument("output", help="Output image path")
    parser.add_argument(
        "--mode",
        choices=["region", "aspect"],
        required=True,
        help="Cropping mode"
    )
    parser.add_argument(
        "--region",
        help="Crop region as 'x,y,width,height' (for region mode)"
    )
    parser.add_argument(
        "--aspect",
        help="Target aspect ratio as 'w:h', e.g., '16:9' (for aspect mode)"
    )
    parser.add_argument(
        "--focal",
        choices=["center", "top", "bottom", "left", "right"],
        default="center",
        help="Focal point for aspect crop (default: center)"
    )
    parser.add_argument(
        "--size",
        help="Resize after crop as 'width,height'"
    )
    parser.add_argument(
        "--quality",
        type=int,
        default=95,
        help="JPEG quality (default: 95)"
    )

    args = parser.parse_args()

    # Validate inputs
    source_path = Path(args.source)
    if not source_path.exists():
        print(f"Error: Source file not found: {args.source}")
        sys.exit(1)

    # Load image
    try:
        img = Image.open(source_path)
        # Convert to RGB if necessary (for PNG with alpha, etc.)
        if img.mode in ('RGBA', 'P'):
            img = img.convert('RGB')
    except Exception as e:
        print(f"Error loading image: {e}")
        sys.exit(1)

    # Perform crop based on mode
    if args.mode == "region":
        if not args.region:
            print("Error: --region is required for region mode")
            sys.exit(1)
        try:
            x, y, width, height = parse_region(args.region)
            img = crop_to_region(img, x, y, width, height)
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)

    elif args.mode == "aspect":
        if not args.aspect:
            print("Error: --aspect is required for aspect mode")
            sys.exit(1)
        try:
            aspect_w, aspect_h = parse_aspect_ratio(args.aspect)
            img = crop_to_aspect(img, aspect_w, aspect_h, args.focal)
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)

    # Optional resize
    if args.size:
        try:
            new_size = parse_size(args.size)
            img = img.resize(new_size, Image.Resampling.LANCZOS)
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)

    # Save output
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        # Determine format from extension
        ext = output_path.suffix.lower()
        if ext in ('.jpg', '.jpeg'):
            img.save(output_path, 'JPEG', quality=args.quality)
        elif ext == '.png':
            img.save(output_path, 'PNG')
        elif ext == '.webp':
            img.save(output_path, 'WEBP', quality=args.quality)
        else:
            img.save(output_path)

        print(f"Saved: {output_path} ({img.size[0]}x{img.size[1]})")
    except Exception as e:
        print(f"Error saving image: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
