# Moodboard Layout Patterns

CSS Grid patterns for creating balanced, visually appealing moodboards.

---

## Base Frame

All moodboards use a 16:9 aspect ratio frame:

```css
.frame {
    width: 100%;
    max-width: 1600px;
    aspect-ratio: 16 / 9;
    background: linear-gradient(135deg, var(--bg) 0%, var(--bg-gradient) 100%);
    border-radius: 4px;
    overflow: hidden;
    padding: 24px;
    display: flex;
    flex-direction: column;
}
```

---

## Standard Grid (12×4)

The primary layout uses a 12-column, 4-row grid:

```css
.moodboard {
    flex: 1;
    min-height: 0;
    display: grid;
    grid-template-columns: repeat(12, 1fr);
    grid-template-rows: repeat(4, 1fr);
    gap: 12px;
}
```

---

## Layout Pattern A: Hero Left

Hero image on left, supporting content on right.

```
┌─────────────┬───────┬───────┬───┬─────┐
│             │       │       │ P │     │
│    HERO     │ IMG 2 │ IMG 3 │ A │NOTE │
│             │       │       │ L │     │
│   1-4, 1-4  │ 5-8   │ 8-10  │ E │11-12│
├─────────────┼───────┼───────┤ T ├─────┤
│             │       │       │ T │     │
│             │ IMG 4 │ IMG 5 │ E │TAGS │
│             │       │       │   │     │
│             │ 5-7   │ 7-9   │10 │11-12│
└─────────────┴───────┴───────┴───┴─────┘
```

```css
.item-hero { grid-column: 1 / 5; grid-row: 1 / 5; }
.item-2 { grid-column: 5 / 8; grid-row: 1 / 3; }
.item-3 { grid-column: 8 / 10; grid-row: 1 / 3; }
.item-4 { grid-column: 5 / 7; grid-row: 3 / 5; }
.item-5 { grid-column: 7 / 9; grid-row: 3 / 5; }
.item-6 { grid-column: 9 / 11; grid-row: 3 / 5; }
.palette { grid-column: 10 / 11; grid-row: 1 / 3; }
.note { grid-column: 11 / 13; grid-row: 1 / 3; }
.tags { grid-column: 11 / 13; grid-row: 3 / 5; }
```

---

## Layout Pattern B: Hero Top

Hero spans the top, supporting content below.

```
┌───────────────────────────────────────┐
│                 HERO                  │
│              1-10, 1-2                │
├───────┬───────┬───────┬───────┬───────┤
│ IMG 2 │ IMG 3 │ IMG 4 │  NOTE │ TAGS  │
│ 1-3   │ 3-5   │ 5-7   │ 7-10  │ 10-12 │
├───────┴───────┴───────┴───────┴───────┤
│  PALETTE (horizontal strip)           │
└───────────────────────────────────────┘
```

```css
.item-hero { grid-column: 1 / 11; grid-row: 1 / 3; }
.item-2 { grid-column: 1 / 4; grid-row: 3 / 5; }
.item-3 { grid-column: 4 / 7; grid-row: 3 / 5; }
.item-4 { grid-column: 7 / 10; grid-row: 3 / 5; }
.note { grid-column: 11 / 13; grid-row: 1 / 3; }
.tags { grid-column: 11 / 13; grid-row: 3 / 4; }
.palette { grid-column: 10 / 13; grid-row: 4 / 5; }
```

---

## Item Styles

### Image Items

```css
.item {
    border-radius: 6px;
    overflow: hidden;
    background: #1a1a1a;
}

.item img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}
```

### Contain Mode (for logos/icons)

```css
.item-logo img {
    object-fit: contain;
    padding: 16px;
    background: #f5f5f5;
}
```

---

## Color Palette Styles

### Vertical Strip

```css
.palette {
    display: flex;
    flex-direction: column;
    border-radius: 6px;
    overflow: hidden;
}

.swatch {
    flex: 1;
    display: flex;
    align-items: flex-end;
    padding: 4px 6px;
}

.swatch span {
    font-size: 8px;
    font-family: 'SF Mono', Monaco, monospace;
    opacity: 0.8;
}
```

### Swatch Color Definitions

```css
/* Example palette */
.sw-1 { background: #1DB954; }
.sw-1 span { color: #000; }

.sw-2 { background: #6B4C9A; }
.sw-2 span { color: #fff; }

.sw-3 { background: #E8DCC4; }
.sw-3 span { color: #333; }

.sw-4 { background: #1E3A5F; }
.sw-4 span { color: #fff; }

.sw-5 { background: #0A0A0A; }
.sw-5 span { color: #555; }
```

---

## Note Card Styles

```css
.note {
    background: rgba(255,255,255,0.03);
    padding: 16px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    border-radius: 6px;
    border: 1px solid rgba(255,255,255,0.08);
}

.note h3 {
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--accent);
    margin-bottom: 8px;
    font-weight: 600;
}

.note p {
    font-size: 12px;
    line-height: 1.5;
    color: rgba(255,255,255,0.6);
}
```

---

## Tags Styles

```css
.tags-area {
    display: flex;
    flex-wrap: wrap;
    align-content: flex-start;
    gap: 6px;
    padding: 8px;
}

.tag {
    background: rgba(255,255,255,0.06);
    color: rgba(255,255,255,0.5);
    padding: 5px 10px;
    border-radius: 16px;
    font-size: 10px;
    font-weight: 500;
}

.tag.accent {
    background: var(--accent);
    color: #000;
}
```

---

## Header Styles

```css
.header {
    margin-bottom: 16px;
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    flex-shrink: 0;
}

.header h1 {
    font-size: 24px;
    font-weight: 600;
    color: #fff;
}

.header h1 span {
    color: var(--accent);
}

.header .subtitle {
    font-size: 11px;
    color: #555;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}
```

---

## Theme Variables

### Dark Theme (Default)

```css
:root {
    --bg: #0a0a0a;
    --bg-gradient: #0a0a0a;
    --accent: #1DB954;
    --text: #ffffff;
    --text-muted: rgba(255,255,255,0.6);
}
```

### Dark with Color Tint

```css
/* Purple tint (ethereal) */
:root {
    --bg: #1a1520;
    --bg-gradient: #2D1F3D;
    --accent: #E8A87C;
}

/* Green tint (electronic) */
:root {
    --bg: #0a0a0a;
    --bg-gradient: #0f1a12;
    --accent: #1DB954;
}

/* Pink tint (K-pop) */
:root {
    --bg: #0a0a0a;
    --bg-gradient: #1a0a15;
    --accent: #FF1493;
}
```

---

## Responsive Considerations

For viewing on different screen sizes:

```css
body {
    background: #111;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 24px;
}
```

This centers the 16:9 frame and adds dark padding around it.
