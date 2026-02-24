---
name: create-moodboard
description: Create polished HTML/CSS moodboards from reference images. Use when user says "create a moodboard", "make a mood board", "visual references board", "inspiration board", runs "/create-moodboard", or wants to organize reference images into a cohesive visual presentation. Outputs a 16:9 HTML page with images, color palette, and annotations.
---

# Create Moodboard

Create polished, static HTML moodboards from reference images. Designed for creative teams organizing visual inspiration for projects, pitches, and campaigns.

## Bundled Tools

This skill includes two Python scripts for image processing:

### crop_image.py

Crop images to specific regions or aspect ratios with focal point control.

```bash
# Crop to 16:9 centered
python scripts/crop_image.py input.jpg output.jpg --mode aspect --aspect 16:9 --focal center

# Crop to 1:1 preserving the top (for portraits/posters)
python scripts/crop_image.py input.jpg output.jpg --mode aspect --aspect 1:1 --focal top

# Crop to explicit region (x, y, width, height)
python scripts/crop_image.py input.jpg output.jpg --mode region --region 100,50,400,300

# Crop and resize
python scripts/crop_image.py input.jpg output.jpg --mode aspect --aspect 1:1 --size 500,500
```

**Focal points:** `center`, `top`, `bottom`, `left`, `right`

### extract_colors.py

Extract dominant colors from an image for palette generation.

```bash
# Get 5 hex colors
python scripts/extract_colors.py input.jpg --count 5 --format hex
# Output: #1DB954 #6B4C9A #E8DCC4 #1E3A5F #0A0A0A

# Get JSON with RGB values
python scripts/extract_colors.py input.jpg --count 5 --format json
```

---

## Workflow

### Phase 1: Discovery

Before building, understand what images are available and the subject matter.

1. **List images in the folder:**
   ```bash
   ls -la /path/to/reference/folder/
   ```

2. **View key images** using the Read tool to understand:
   - Subject matter and themes
   - Dominant colors and mood
   - Which image should be the "hero" (largest/most prominent)

3. **Extract colors** from 1-2 representative images:
   ```bash
   python scripts/extract_colors.py /path/to/key_image.jpg --count 5 --format hex
   ```

4. **Identify the accent color** — the most vibrant or thematically important color for highlights.

### Phase 2: Image Preparation

If any images need cropping for the layout:

1. **Crop to aspect ratio** for grid cells:
   ```bash
   python scripts/crop_image.py source.jpg cropped.jpg --mode aspect --aspect 16:9 --focal center
   ```

2. **Use focal points** strategically:
   - `top` for portraits or posters with titles at top
   - `center` for landscapes or centered subjects
   - `bottom` for images with important lower content

3. **Save cropped images** to an `assets/` folder within the moodboard project.

### Phase 3: Build the Moodboard

Create an HTML file using the template from `assets/moodboard-template.html`.

**Key layout principles:**

| Element | Specification |
|---------|---------------|
| Frame | 16:9 aspect ratio, max-width 1600px |
| Grid | 12 columns × 4 rows using CSS Grid |
| Hero image | Left side, spans ~4 columns × all 4 rows |
| Supporting images | Fill remaining grid cells |
| Color palette | Thin vertical strip (1 column), 5 swatches |
| Note card | 2 columns, contains visual direction text |
| Tags | Theme keywords below the note |

**Grid positioning example:**
```css
.item-hero { grid-column: 1 / 5; grid-row: 1 / 5; }
.item-secondary { grid-column: 5 / 8; grid-row: 1 / 3; }
.palette { grid-column: 10 / 11; grid-row: 1 / 3; }
.note { grid-column: 11 / 13; grid-row: 1 / 3; }
```

### Phase 4: Customize Theme

Adjust the CSS custom properties based on extracted colors:

```css
:root {
    --bg: #0a0a0a;           /* Dark background */
    --bg-gradient: #1a1520;   /* Gradient end (optional tint) */
    --accent: #1DB954;        /* Primary accent from palette */
    --text: #ffffff;
    --text-muted: rgba(255,255,255,0.6);
}
```

**Theme guidelines:**
- Dark backgrounds work best for most moodboards
- Use the most vibrant extracted color as `--accent`
- Apply accent to: header highlight, note title, primary tag

### Phase 5: Preview & Iterate

1. **Open in browser:**
   ```bash
   open moodboard.html
   ```

2. **Check that all images load** — watch for broken paths (especially macOS screenshot filenames with Unicode spaces)

3. **Verify 16:9 fit** — all content should fit without scrolling within the frame

4. **Adjust crops** if images feel too tight or miss the subject

---

## File Structure

When creating a moodboard, use this structure:

```
project-moodboard/
├── moodboard.html          # The moodboard page
├── styles.css              # (optional) External styles
└── assets/
    ├── hero.jpg            # Cropped images
    ├── image_2.jpg
    └── ...
```

Or embed styles directly in the HTML for a single-file output.

---

## Tips

1. **Hero image matters** — Choose the most evocative, representative image for the large left panel

2. **Fill the grid** — No empty corners. Every cell should have content (image, palette, note, or tags)

3. **Color palette placement** — The thin vertical strip works well in column 10 or 11

4. **Rename problem files** — macOS screenshots have Unicode spaces that break paths. Rename them:
   ```bash
   mv Screenshot*at*.png descriptive_name.png
   ```

5. **Use object-fit: cover** for most images, `contain` for logos or icons that shouldn't be cropped

6. **Accent color usage:**
   - Header title highlight
   - Note card heading
   - Primary tag background
   - Subtle gradient tint in background

---

## Reference

See `references/layout-patterns.md` for complete CSS grid templates and variations.

See `assets/moodboard-template.html` for the base HTML structure.
