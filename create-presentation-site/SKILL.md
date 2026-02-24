---
name: create-presentation-site
description: Build a polished presentation website from scratch. Use when user says "create a presentation", "build a pitch site", "make a slide deck website", "presentation website", runs "/create-presentation-site", or wants to create a visual presentation that outshines PowerPoint or Google Slides. Creates distinctive, production-grade presentations with optional audio and password protection.
---

# Create Presentation Site

Build polished, static HTML presentation sites that outshine traditional slide tools. Perfect for briefs, pitches, retrospectives, reports, and any story worth telling well.

## Prerequisites

This skill requires the `/frontend-design` plugin for design quality. The frontend-design principles ensure every section looks polished from the moment it's created.

## Target Audience

Spotify marketing teams across all functions:
- **Creative** — campaign concepts, brand work, visual direction
- **Product Marketing** — launches, positioning, go-to-market
- **Social** — content strategies, platform pitches, trend reports
- **Brand** — guidelines, identity work, partner presentations
- **Analytics** — performance reports, insights, recommendations
- **Leadership** — strategy updates, team presentations, exec reviews

Approach all guidance with:
- Plain language (avoid jargon)
- Visual feedback at every step
- Clear checkpoints for approval
- Patience and encouragement

---

## Phase 1: Discovery

Get context fast, then let the materials drive the structure.

### Opening

```
Let's build you a presentation site that'll outshine any slide deck.

First, give me the quick context:
```

### Quick Context

**Who's this for and what's the ask?**

Use AskUserQuestion to combine audience and goal in one natural question:
- **Leadership / approval** — Presenting to execs, need a decision
- **Team / alignment** — Getting everyone on the same page
- **Partners / external** — Sharing with agencies, artists, or vendors
- **Stakeholders / update** — Informing people on progress or results

### Materials

After context, immediately ask what they have to work with:

**What do you have so far?**

Use AskUserQuestion:
- **I have files to share** — Docs, decks, images, notes
- **I can describe it** — I'll explain what I'm presenting
- **Just the topic** — Help me figure out the structure

**If they share files/notes**, review and summarize:
```
Got it. Looking at what you shared, I see:
- [Key points extracted]
- [Apparent structure]
- [Any questions or gaps]
```

**If they describe it**, actively listen and reflect back key themes.

**If just the topic**, ask 1-2 clarifying questions to understand what they're trying to communicate.

### Smart Contextual Structure

After reviewing materials, propose structure options **specific to their content**. Use AskUserQuestion with options tailored to what they shared.

**Example — if they shared campaign results:**
```
Based on your Q1 results, here's how I'd suggest structuring this:
```
- **Story arc** — Setup → Key wins → Learnings → Next steps (4 sections)
- **Data-forward** — Metrics hero → Deep dives → Recommendations (6 sections)
- **Executive summary** — One-pager with expandable details (3 sections)

**Example — if they described a product launch:**
```
For a launch presentation, a few directions:
```
- **The pitch** — Problem → Solution → Why now → Ask (4 sections)
- **Full GTM** — Market → Product → Strategy → Timeline → Team (6+ sections)
- **Teaser** — Hook → Key benefits → CTA (3 sections)

**Example — if they're presenting strategy:**
```
For a strategy proposal, I'm thinking:
```
- **The case** — Why now → The opportunity → Our approach → Resources (4 sections)
- **Full breakdown** — Context → Analysis → Options → Recommendation → Next steps (5 sections)
- **Quick sell** — One compelling slide per key point (3 sections)

**Guidelines for generating structure options:**
- Always offer 3 options with different depth levels (tight/medium/comprehensive)
- Name each option with a memorable label (not just "Option 1")
- Include section count in parentheses
- Show the narrative arc with → arrows
- Tailor options to the specific content they shared

### Proactive Research Offers (Optional)

If the user seems to need help with visuals or doesn't have materials:

**Would you like me to help with visual research?**

Use AskUserQuestion:
- **Yes, find references** — I'll search for images related to your topic
- **Yes, research a style** — I'll look into a specific brand/artist/aesthetic
- **No, I have my own** — I'll use what you share

When user wants research help:
- Pull reference images and organize into folders
- Research artist/campaign visual language
- Summarize key themes and visual elements

### Style Selection

**Choose your presentation style**

Use AskUserQuestion:
- **Spotify Premium (Recommended)** — Dark theme with rotating pastel accents
- **Spotify Light** — Light theme for external/formal presentations
- **Custom** — We'll design a unique look together
- **Preview styles first** — Open the style switcher to compare

If user selects "Preview styles first":
```bash
open ~/.claude/skills/create-presentation-site/templates/style-preview.html
```

Then ask them to choose their style after previewing.

### Aesthetic Direction (Custom Style Only)

**What visual direction fits this project?** *(only if "Custom" was selected)*

Use AskUserQuestion:
- **Dark & cinematic** — Dramatic, immersive
- **Light & minimal** — Clean, editorial
- **Bold & saturated** — High energy, impactful
- **Something specific** — (describe or share references)

### Background Music (Optional)

**Background music?**

Use AskUserQuestion:
- **Yes, I have tracks** — I'll share the audio files
- **Maybe later** — Let's focus on visuals first
- **No audio** — Keep it silent

### Discovery Checkpoint

Before building, summarize in a conversational way:

```
Here's what I understand:

You're presenting [topic] to [audience] to [goal].
I'm thinking [X] sections with the [style] style:

1. [Section 1] — [what it covers]
2. [Section 2] — [what it covers]
3. [Section 3] — [what it covers]

Does this structure work? Anything to add or change?
```

Wait for confirmation, then move to Phase 2: Project Setup.

---

## Phase 2: Project Setup

### What Happens

1. Create project directory with clear naming
2. Copy Spotify Mix fonts to the project
3. Create `index.html`, `styles.css` with the chosen style
4. Set up asset folders including fonts
5. Initialize git repository
6. Open first preview in browser

### Style-Specific Setup

**For Spotify Premium (default):**
```
Setting up your presentation with the Spotify Premium style...

✓ Created folder: [project-name]/
✓ Copied Spotify Mix fonts
✓ Set up dark theme with rotating accent colors
✓ Organized asset folders
✓ Opening a preview in your browser...

You should see a dark page with your title. The pastel accent colors
(pink, purple, yellow, blue) will rotate automatically per section!

Ready to build Section 1?
```

**For Spotify Light:**
```
Setting up your presentation with the Spotify Light style...

✓ Created folder: [project-name]/
✓ Copied Spotify Mix fonts
✓ Set up light theme for professional presentation
✓ Organized asset folders
✓ Opening a preview in your browser...

You should see a clean white page with your title. Perfect for
external stakeholders and formal presentations.

Ready to build Section 1?
```

### Technical Setup

Create this structure:
```
project-name/
├── index.html
├── styles.css
├── script.js
└── assets/
    ├── fonts/
    │   ├── SpotifyMix-Regular.otf
    │   ├── SpotifyMix-Medium.otf
    │   ├── SpotifyMix-Bold.otf
    │   └── SpotifyMix-Extrabold.otf
    ├── images/
    └── audio/
```

Copy fonts from the skill bundle:
```bash
cp ~/.claude/skills/create-presentation-site/fonts/*.otf ./assets/fonts/
```

Base HTML must include:
- Viewport meta for 16:9 presentation
- CSS scroll-snap container
- Font-face declarations for Spotify Mix
- Keyboard navigation script
- Animation observer script
- Audio system (if using music)

---

## CSS Architecture

### Spotify Premium Style (Default)

The comprehensive CSS custom properties system:

```css
/* ─────────────────────────────────────────────────────────────────────
   Spotify Mix Font Faces
   ───────────────────────────────────────────────────────────────────── */
@font-face {
    font-family: 'Spotify Mix';
    src: url('assets/fonts/SpotifyMix-Regular.otf') format('opentype');
    font-weight: 400;
    font-style: normal;
    font-display: swap;
}
@font-face {
    font-family: 'Spotify Mix';
    src: url('assets/fonts/SpotifyMix-Medium.otf') format('opentype');
    font-weight: 500;
    font-style: normal;
    font-display: swap;
}
@font-face {
    font-family: 'Spotify Mix';
    src: url('assets/fonts/SpotifyMix-Bold.otf') format('opentype');
    font-weight: 700;
    font-style: normal;
    font-display: swap;
}
@font-face {
    font-family: 'Spotify Mix';
    src: url('assets/fonts/SpotifyMix-Extrabold.otf') format('opentype');
    font-weight: 800;
    font-style: normal;
    font-display: swap;
}

/* ─────────────────────────────────────────────────────────────────────
   Design Tokens
   ───────────────────────────────────────────────────────────────────── */
:root {
    /* Background */
    --bg: #121212;
    --bg-surface: #1a1a1a;

    /* Text */
    --text: #ffffff;
    --text-muted: rgba(255,255,255,0.7);

    /* Spotify Green (CTAs only) */
    --spotify-green: #1ED760;

    /* Rotating Accent Colors */
    --accent-1: #ffd2d7;  /* Pink */
    --accent-2: #c4b1d4;  /* Purple */
    --accent-3: #ffc862;  /* Yellow */
    --accent-4: #a5bbd1;  /* Blue */

    /* Border Radius */
    --radius-sm: 10px;
    --radius-lg: 20px;

    /* Typography Scale */
    --font-hero: clamp(4rem, 8vw, 8rem);
    --font-h1: clamp(3rem, 6vw, 5rem);
    --font-h2: clamp(2rem, 4vw, 3.5rem);
    --font-h3: clamp(1.25rem, 2vw, 1.5rem);
    --font-body: clamp(1.125rem, 2vw, 1.5rem);
    --font-small: clamp(0.875rem, 1.5vw, 1rem);

    /* Animation Timing */
    --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
    --duration-fast: 0.2s;
    --duration-normal: 0.3s;
    --duration-slow: 0.6s;
}

/* ─────────────────────────────────────────────────────────────────────
   Auto-Rotating Accent System
   ───────────────────────────────────────────────────────────────────── */

/* Section accent rotation: Pink → Purple → Yellow → Blue → repeat */
section:nth-of-type(4n+1) { --section-accent: var(--accent-1); }
section:nth-of-type(4n+2) { --section-accent: var(--accent-2); }
section:nth-of-type(4n+3) { --section-accent: var(--accent-3); }
section:nth-of-type(4n+4) { --section-accent: var(--accent-4); }

/* Use --section-accent for headlines, borders, and accents within each section */
.section-title { color: var(--section-accent); }
.accent-border { border-color: var(--section-accent); }
```

### Spotify Light Style

```css
:root {
    /* Background */
    --bg: #ffffff;
    --bg-surface: #f5f5f5;

    /* Text */
    --text: #121212;
    --text-muted: rgba(18,18,18,0.7);

    /* Spotify Green (CTAs only) */
    --spotify-green: #1ED760;

    /* Accent Colors (more subdued for light theme) */
    --accent-1: #121212;   /* Black */
    --accent-2: #1ED760;   /* Green */
    --accent-3: #535353;   /* Dark Gray */
    --accent-4: #b3b3b3;   /* Light Gray */

    /* Same radius and typography as Premium */
    --radius-sm: 10px;
    --radius-lg: 20px;
    /* ... typography tokens same as above ... */
}
```

### Animation Patterns

All animations use CSS only with Intersection Observer triggering:

```css
/* Base animation state */
.anim {
    opacity: 0;
    transform: translateY(30px);
    transition:
        opacity var(--duration-slow) var(--ease-out),
        transform var(--duration-slow) var(--ease-out);
}

/* Visible state (triggered by JS) */
.anim.visible {
    opacity: 1;
    transform: translateY(0);
}

/* Staggered delays via CSS custom property */
.anim { transition-delay: calc(var(--delay, 0) * 100ms); }

/* Button hover */
.cta-button {
    transition: transform var(--duration-fast) var(--ease-out);
}
.cta-button:hover {
    transform: scale(1.05);
}

/* Card hover */
.card {
    transition:
        transform var(--duration-normal) var(--ease-out),
        box-shadow var(--duration-normal) var(--ease-out);
}
.card:hover {
    transform: translateY(-8px);
    box-shadow: 0 20px 40px rgba(0,0,0,0.3);
}
```

---

## Phase 3: Section-by-Section Building

Build each section with design quality from the start (via /frontend-design principles).

### Section Templates Reference

Reference templates are available in `~/.claude/skills/create-presentation-site/templates/`:

| Template | Use For |
|----------|---------|
| `section-hero.html` | Opening slides, title cards, video backgrounds |
| `section-feature-cards.html` | 3-4 key points, pillars, benefits |
| `section-image-showcase.html` | Campaign visuals, asset galleries |
| `section-comparison-table.html` | Options, before/after, metrics |
| `section-stats.html` | KPIs, charts, performance data |
| `section-quote.html` | Testimonials, key statements |
| `section-timeline.html` | Roadmaps, milestones, phases |
| `section-cta.html` | Closing, next steps, contact |

Read the appropriate template when building each section type. Templates include multiple variants and full CSS.

### For Each Section

1. **Ask for content** — title, body text, images, key points
2. **Choose template** — reference the appropriate template file
3. **Build the section** — with full design polish, not placeholder
4. **Show preview** — open in browser automatically
5. **Get approval** — before moving to next section

### Section Checkpoint Pattern

```
Section [N] is ready! I've added:
- [What was built]
- [Key visual elements]
- [Accent color used: pink/purple/yellow/blue]

Take a look at your browser — refresh if needed.

How does it look?
- Perfect, continue to Section [N+1]
- Make some changes (tell me what)
- Start this section over
```

### Section Types (Common Patterns)

**Hero / Title Section** → Use `section-hero.html`
- Large display typography with --font-hero
- Minimal text, maximum impact
- Optional background image or video
- Sets the tone for everything after

**Context / Setup Section** → Use `section-feature-cards.html`
- Clear problem statement or background
- Supporting data or quotes
- Visual hierarchy guiding the eye

**The Core Idea Section** → Use `section-quote.html`
- Boldest typography
- Central concept front and center
- Breathing room around key message

**Supporting Points Section** → Use `section-feature-cards.html`
- Grid or card layout
- Consistent visual treatment
- Easy to scan

**Visual Showcase Section** → Use `section-image-showcase.html`
- Image-forward layout
- Minimal text overlay
- Let visuals tell the story

**Data / Results Section** → Use `section-stats.html`
- Pure CSS charts and visualizations
- Big number displays
- Progress rings and bars

**Call to Action / Next Steps** → Use `section-cta.html`
- Clear asks or decisions needed
- Contact or follow-up info
- Strong closing impression

---

## Phase 4: Animation & Interactivity

After all sections exist, add polish:

### Scroll-Triggered Animations

- Elements fade in as sections enter viewport
- Staggered timing for visual rhythm (100ms per element)
- Subtle scale/translate effects

```
I'm adding animations so elements appear smoothly as you scroll.

Refresh your browser and scroll through — notice how the text
and images now animate in?
```

### Keyboard Navigation

- Arrow keys (up/down, left/right) advance sections
- Space bar advances
- Visual indication of current section

```
Try using your arrow keys to navigate between sections.
This makes presenting much smoother.
```

### Restart Functionality

- Restart button at the end
- Resets all animations
- Returns to first section

---

## Phase 5: Audio Integration (Optional)

If user requested background music:

### Audio Setup

- Separate track per section (or shared across sections)
- Automatic playback when section enters viewport
- Fade out when leaving section
- Volume at 50% (non-intrusive)
- Start time can be customized per track

```
I've connected your audio tracks:
- Section 3: [track_name.mp3] — starts at 0:00
- Section 4: [track_name.mp3] — starts at 1:30

The music will play automatically as you scroll to each section
and fade out when you leave.
```

### Audio Behavior

- Plays once (no loop) unless specified
- Resets on presentation restart
- Graceful handling if audio fails to load

---

## Phase 6: Password Protection (Optional)

If user needs access control:

```
Would you like to add a password so only certain people can view this?
- Yes, add password protection
- No, keep it accessible to anyone with the link
```

### Implementation

Simple client-side password gate:
- Password prompt on load
- Stores in sessionStorage (persists during session)
- Clean, on-brand design for the prompt

```
Password protection is set up.
Password: [password]

Anyone visiting will need to enter this password to view the presentation.
```

---

## Phase 7: Final Polish

Before considering complete:

### Checklist

- [ ] All sections fit 16:9 viewport without scrolling within section
- [ ] Typography is readable at presentation distance
- [ ] Images are optimized and loading properly
- [ ] Animations are smooth, not jarring
- [ ] Keyboard navigation works correctly
- [ ] Accent colors rotate correctly per section
- [ ] Fonts load properly (Spotify Mix)
- [ ] Audio plays/fades correctly (if applicable)
- [ ] Password gate works (if applicable)
- [ ] Tested in multiple browsers

### Final Preview

```
Your presentation is complete! Let's do a final walkthrough:

1. Refresh your browser
2. Use arrow keys to go through each section
3. Check that everything looks and sounds right

Everything working as expected?
```

---

## Phase 8: Deployment

When the presentation is ready to go online:

### Ask for Project Name

```
Your presentation is ready to deploy!

What would you like to call this project?
This will be part of the URL (e.g., "string-theory-pitch" → string-theory-pitch.vercel.app)
```

### Deploy with Vercel

Read the stored token and deploy:

```bash
# Get the token
VERCEL_TOKEN=$(cat ~/.config/presentation-site-creator/vercel-token)

# Deploy (creates new project with the chosen name)
vercel --yes --token=$VERCEL_TOKEN --name=[project-name]
```

### Success Message

```
Your presentation is live!

URL: https://[project-name].vercel.app

Share this link with anyone — they'll be able to view your presentation.
[If password protected] They'll need the password: [password]

Want to make changes? Just edit the files and say "redeploy" to update.
```

### Redeployment

If user wants to update after changes:

```bash
vercel --yes --token=$VERCEL_TOKEN --prod
```

---

## Technical Constraints

The skill enforces these automatically:

| Constraint | Why |
|------------|-----|
| No npm/build tools | Simple, no dependencies to manage |
| Plain HTML/CSS/JS | Works anywhere, easy to maintain |
| 16:9 sections | Fits presentation screens |
| CSS scroll-snap | Reliable section navigation |
| Vanilla JS only | No framework complexity |
| Mobile-responsive | Works on any device |
| Spotify Mix fonts | On-brand typography |
| CSS-only animations | No animation libraries needed |

---

## Templates

### Base HTML Structure (Spotify Premium)

```html
<!DOCTYPE html>
<html lang="en" data-theme="premium">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>[Presentation Title]</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <main class="presentation">
        <!-- Sections go here -->
    </main>

    <!-- Accent bar at bottom -->
    <div class="accent-bar">
        <span></span>
        <span></span>
        <span></span>
        <span></span>
    </div>

    <script src="script.js"></script>
</body>
</html>
```

### Base CSS (Complete)

```css
/* ─────────────────────────────────────────────────────────────────────
   Font Faces
   ───────────────────────────────────────────────────────────────────── */
@font-face {
    font-family: 'Spotify Mix';
    src: url('assets/fonts/SpotifyMix-Regular.otf') format('opentype');
    font-weight: 400;
    font-style: normal;
    font-display: swap;
}
@font-face {
    font-family: 'Spotify Mix';
    src: url('assets/fonts/SpotifyMix-Medium.otf') format('opentype');
    font-weight: 500;
    font-style: normal;
    font-display: swap;
}
@font-face {
    font-family: 'Spotify Mix';
    src: url('assets/fonts/SpotifyMix-Bold.otf') format('opentype');
    font-weight: 700;
    font-style: normal;
    font-display: swap;
}
@font-face {
    font-family: 'Spotify Mix';
    src: url('assets/fonts/SpotifyMix-Extrabold.otf') format('opentype');
    font-weight: 800;
    font-style: normal;
    font-display: swap;
}

/* ─────────────────────────────────────────────────────────────────────
   Design Tokens
   ───────────────────────────────────────────────────────────────────── */
:root {
    --bg: #121212;
    --bg-surface: #1a1a1a;
    --text: #ffffff;
    --text-muted: rgba(255,255,255,0.7);
    --spotify-green: #1ED760;
    --accent-1: #ffd2d7;
    --accent-2: #c4b1d4;
    --accent-3: #ffc862;
    --accent-4: #a5bbd1;
    --radius-sm: 10px;
    --radius-lg: 20px;
    --font-hero: clamp(4rem, 8vw, 8rem);
    --font-h1: clamp(3rem, 6vw, 5rem);
    --font-h2: clamp(2rem, 4vw, 3.5rem);
    --font-body: clamp(1.125rem, 2vw, 1.5rem);
    --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
}

/* Light theme override */
[data-theme="light"] {
    --bg: #ffffff;
    --bg-surface: #f5f5f5;
    --text: #121212;
    --text-muted: rgba(18,18,18,0.7);
    --accent-1: #121212;
    --accent-2: #1ED760;
    --accent-3: #535353;
    --accent-4: #b3b3b3;
}

/* ─────────────────────────────────────────────────────────────────────
   Base Styles
   ───────────────────────────────────────────────────────────────────── */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-snap-type: y mandatory;
    scroll-behavior: smooth;
}

body {
    background: var(--bg);
    color: var(--text);
    font-family: 'Spotify Mix', -apple-system, BlinkMacSystemFont, sans-serif;
    font-weight: 400;
    line-height: 1.5;
    overflow-x: hidden;
}

/* ─────────────────────────────────────────────────────────────────────
   Section Base
   ───────────────────────────────────────────────────────────────────── */
section {
    min-height: 100vh;
    width: 100%;
    scroll-snap-align: start;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: clamp(3rem, 6vw, 6rem);
    position: relative;
}

/* Section accent rotation */
section:nth-of-type(4n+1) { --section-accent: var(--accent-1); }
section:nth-of-type(4n+2) { --section-accent: var(--accent-2); }
section:nth-of-type(4n+3) { --section-accent: var(--accent-3); }
section:nth-of-type(4n+4) { --section-accent: var(--accent-4); }

/* 16:9 aspect ratio optimization */
@media (min-aspect-ratio: 16/9) {
    section {
        padding: clamp(2rem, 5vh, 4rem) clamp(4rem, 10vw, 12rem);
    }
}

/* ─────────────────────────────────────────────────────────────────────
   Animations
   ───────────────────────────────────────────────────────────────────── */
.anim {
    opacity: 0;
    transform: translateY(30px);
    transition: opacity 0.6s var(--ease-out), transform 0.6s var(--ease-out);
    transition-delay: calc(var(--delay, 0) * 100ms);
}

.anim.visible {
    opacity: 1;
    transform: translateY(0);
}

/* ─────────────────────────────────────────────────────────────────────
   Accent Bar
   ───────────────────────────────────────────────────────────────────── */
.accent-bar {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    height: 4px;
    display: flex;
    z-index: 100;
}

.accent-bar span { flex: 1; }
.accent-bar span:nth-child(1) { background: var(--accent-1); }
.accent-bar span:nth-child(2) { background: var(--accent-2); }
.accent-bar span:nth-child(3) { background: var(--accent-3); }
.accent-bar span:nth-child(4) { background: var(--accent-4); }
```

### JavaScript (script.js)

```javascript
// ─────────────────────────────────────────────────────────────────────
// Keyboard Navigation
// ─────────────────────────────────────────────────────────────────────
document.addEventListener('keydown', (e) => {
    const sections = document.querySelectorAll('section');
    const current = Math.round(window.scrollY / window.innerHeight);

    if (e.key === 'ArrowDown' || e.key === 'ArrowRight' || e.key === ' ') {
        e.preventDefault();
        const next = Math.min(current + 1, sections.length - 1);
        sections[next].scrollIntoView({ behavior: 'smooth' });
    }

    if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') {
        e.preventDefault();
        const prev = Math.max(current - 1, 0);
        sections[prev].scrollIntoView({ behavior: 'smooth' });
    }
});

// ─────────────────────────────────────────────────────────────────────
// Animation Observer
// ─────────────────────────────────────────────────────────────────────
const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
        }
    });
}, { threshold: 0.1 });

document.querySelectorAll('.anim').forEach(el => observer.observe(el));

// ─────────────────────────────────────────────────────────────────────
// Restart Function
// ─────────────────────────────────────────────────────────────────────
function restartPresentation() {
    // Reset all animations
    document.querySelectorAll('.anim').forEach(el => {
        el.classList.remove('visible');
    });

    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });

    // Re-trigger first section animations after scroll
    setTimeout(() => {
        document.querySelectorAll('section:first-of-type .anim').forEach(el => {
            el.classList.add('visible');
        });
    }, 500);
}
```

---

## Troubleshooting

### "The text is too small to read"

Increase font sizes. Presentation typography should be larger than you think — viewers may be far from the screen.

### "Sections don't fit the screen"

Check that content isn't overflowing. Each section should fit within the viewport without internal scrolling.

### "Audio isn't playing"

Browsers require user interaction before playing audio. Make sure the user has clicked or pressed a key before expecting audio to play.

### "Animations feel janky"

Reduce complexity or use `transform` and `opacity` only — these are GPU-accelerated and smoothest.

### "I want to make changes after it's deployed"

Edit the files locally, then redeploy. The presentation is just static files — no complex build process.

### "Fonts aren't loading"

Check that the font files were copied to `assets/fonts/` and the @font-face paths are correct. The fonts should be at `assets/fonts/SpotifyMix-*.otf`.

### "Image links are broken for macOS screenshots"

macOS screenshot filenames contain Unicode non-breaking spaces (U+00A0) that look like regular spaces but aren't. This causes broken links even when paths look correct.

**Solution**: Rename files using glob patterns to avoid the Unicode issue:

```bash
cd assets/folder/
mv Screenshot*1.27.54* descriptive_name.png
```

Or rename all screenshots at once:
```bash
for f in Screenshot*.png; do
    newname=$(echo "$f" | sed 's/Screenshot [0-9-]* at //' | tr ' ' '_' | tr -d '.')
    mv "$f" "$newname"
done
```

Always rename macOS screenshots to simple, descriptive names without spaces before using them in HTML.

---

## Tips for Great Presentations

1. **Less is more** — Each section should have one clear point
2. **Let images breathe** — Full-bleed visuals are more impactful than thumbnails
3. **Typography is design** — The right font at the right size does most of the work
4. **Consistency matters** — Use the same visual language throughout
5. **Test at distance** — Step back from your screen to check readability
6. **Sound enhances** — The right music elevates the emotional impact
7. **End strong** — Your last section is what people remember
8. **Trust the accents** — Let the auto-rotating colors add visual variety
