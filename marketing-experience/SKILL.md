---
name: marketing-experience
description: Build a Spotify Marketing Experience - an interactive, personalized web feature optimized for engagement and sharing. Creates clickable prototypes with iPhone mockup, Spotify app intro, and mock user data.
---

This skill guides creation of **Spotify Marketing Experiences** - interactive, personalized web features like "My Top 5", "Get Ready with Music", "Playlist in a Bottle", and Spotify Wrapped. These are mobile-first experiences that use listening data to create engaging, shareable moments.

## Your Task

Guide the user through concepting and building a **functional, clickable prototype** of their Marketing Experience idea. The output is a self-contained HTML/CSS/JS project they can open in a browser.

## Step 1: Discovery Questions

Before building, ask the user about their idea using the AskUserQuestion tool.

**First, ask if they have an idea:**

1. **Starting Point**: Do you already have an experience concept in mind?
   - Yes, I have an idea (let them describe via "Other")
   - No, show me some inspiration

**If they need inspiration, offer these thought starters:**

2. **Concept Sparks**: Which of these directions excites you?
   - "On This Day" - Your music on this date across the years
   - "Mood Ring" - What your listening says about your emotional patterns
   - "Music DNA" - A visual breakdown of your unique taste genome
   - "Time Capsule" - Send a playlist to your future self
   - Something else (describe via "Other")

**Then ask about execution:**

3. **Core Mechanic**: What's the main interaction?
   - Quiz/Questionnaire (like Get Ready with Music)
   - Ranking/Selection (like My Top 5)
   - Reveal/Discovery (like Wrapped stats)
   - Time Capsule/Reflection (like Playlist in a Bottle)

4. **Visual Mood**: What's the aesthetic direction?
   - Bold & Energetic (bright colors, dynamic motion)
   - Nostalgic & Analog (Wrapped 2025 style: grunge textures, holographic, mixtape vibes)
   - Clean & Minimal (sleek, modern, lots of whitespace)
   - Playful & Illustrated (custom graphics, whimsical)

5. **Design Reference**: "Do you have a visual reference or specific design feel in mind? Share a link, describe the vibe, or say 'no preference'." (free text via "Other")

6. **What data should it "use"?**: What listening data does the experience pretend to know?
   - Top artists/songs
   - Listening habits (time of day, duration)
   - Genre preferences
   - Mood/vibe patterns
   - Other (let them specify)

## Design Principles

Apply these principles to elevate the experience beyond a basic prototype:

### 1. Use Real Assets
Never use gradient placeholders when real artwork exists. Fetch actual album covers, artist photos, and playlist images. This dramatically elevates perceived quality.

### 2. Environment Transformation > Static Scrolling
Instead of content scrolling past a static background, make the environment transform WITH each section. Colors, lighting, ambient elements should shift as users progress. Creates immersion.

### 3. Subtle Animations, Not Gimmicks
Add life through understated motion: shimmer effects, floating particles, gentle glows, spinning vinyl. Keep effects sleek and cool—never gimmicky or overwhelming.

### 4. Dynamic Color Theming
Extract or use colors from each piece of content (album art, artist imagery) to theme the surrounding UI—glows, gradients, orbs, backgrounds. Creates visual cohesion.

### 5. Label Mixed Content Types
When combining music data with non-music content (cultural moments, news, memories), clearly label what's what. Use icons and labels like "Meanwhile..." with a globe icon to distinguish context.

### 6. Experience Structure: Intro → Content → Outro
- **Intro**: Context-setting with preview of what's coming
- **Content**: The main journey with progress indicators
- **Outro**: Clear destination with share CTA

### 7. Progress & Era Indicators
Show users where they are in the journey. Subtle dot indicators, timeline markers, or year labels help users understand scope and progress.

### 8. Audio That Fits the Pitch
Include audio that complements the experience mood—ambient tones, subtle sound effects on interactions, or thematic music snippets. Audio should enhance, not distract.

## Step 2: Build the Prototype

After gathering answers, create a complete prototype with these requirements:

### Required Structure
Create a new folder in the current working directory named after their concept (kebab-case, e.g., `mood-journey-experience/`). Include:

```
{experience-name}/
├── index.html      # Main entry point
├── styles.css      # All styles
├── app.js          # Interactions and state
├── fonts/          # Copy Spotify Mix fonts here
│   ├── SpotifyMix-Regular.otf
│   ├── SpotifyMix-Medium.otf
│   ├── SpotifyMix-Bold.otf
│   └── SpotifyMix-Extrabold.otf
└── assets/         # Any images if needed
```

### Technical Requirements

**1. Spotify Mix Font (REQUIRED)**
ALWAYS use Spotify Mix font for ALL text in every project. Copy fonts from `~/.claude/skills/marketing-experience/fonts/` to the project's fonts folder.

Include this EXACT CSS at the top of every styles.css:
```css
@font-face {
  font-family: 'Spotify Mix';
  src: url('fonts/SpotifyMix-Regular.otf') format('opentype');
  font-weight: 400;
}
@font-face {
  font-family: 'Spotify Mix';
  src: url('fonts/SpotifyMix-Medium.otf') format('opentype');
  font-weight: 500;
}
@font-face {
  font-family: 'Spotify Mix';
  src: url('fonts/SpotifyMix-Bold.otf') format('opentype');
  font-weight: 700;
}
@font-face {
  font-family: 'Spotify Mix';
  src: url('fonts/SpotifyMix-Extrabold.otf') format('opentype');
  font-weight: 800;
}

* {
  font-family: 'Spotify Mix', -apple-system, sans-serif;
}
```

**2. iPhone Mockup Frame**
Wrap the entire experience in a browser-based iPhone frame:
- Fixed iPhone 15 Pro dimensions: 393px × 852px (or similar)
- Realistic device frame with notch/dynamic island
- Centered on page with subtle shadow
- Dark background outside the phone
- The "screen" area contains the actual experience

**3. Spotify App Intro with Real Artwork**
The experience MUST start with a simulated Spotify app screen:
- Show a realistic Spotify home screen or "Now Playing" view
- Transition/animation into the Marketing Experience
- Could be: a banner the user "taps", a story-like swipe, or a modal that slides up

**Use real album artwork everywhere in the Spotify mockup** - no gradient placeholders:
```html
<!-- Quick picks with real art -->
<div class="quick-item">
    <img class="quick-img" src="https://is1-ssl.mzstatic.com/image/thumb/.../100x100bb.jpg" alt="Album">
    <span>Album Name</span>
</div>

<!-- Card items with real art -->
<div class="card-item">
    <img class="card-img" src="https://is1-ssl.mzstatic.com/image/thumb/.../200x200bb.jpg" alt="Album">
    <div class="card-title">Album</div>
    <div class="card-sub">Artist</div>
</div>
```
Use iTunes API to fetch artwork URLs. Different sizes: 100x100bb.jpg for small, 200x200bb.jpg for medium, 500x500bb.jpg for large.

**4. Mock User Data with Real Artwork**
Generate realistic mock data based on what they specified:
- Top artists: Use real popular artists (Taylor Swift, Bad Bunny, Drake, The Weeknd, etc.)
- Songs: Use real song titles
- Stats: Realistic numbers (e.g., "You listened to 47,000 minutes this year")
- Make it feel personal and specific

**Fetch real album artwork using the iTunes Search API.** Batch multiple requests in a single bash command:

```bash
# Fetch album artwork AND audio preview URLs at once
for query in "taylor+swift+anti+hero" "the+weeknd+blinding+lights" "drake+gods+plan"; do
  curl -s "https://itunes.apple.com/search?term=${query}&media=music&limit=1" | \
  python3 -c "
import sys,json
d=json.load(sys.stdin)
if d.get('resultCount',0)>0:
    r=d['results'][0]
    print('artwork:', r.get('artworkUrl100','').replace('100x100','500x500'))
    print('preview:', r.get('previewUrl',''))
"
done
```

This returns:
- **artworkUrl**: Apple Music CDN URLs (mzstatic.com) for album art. Replace `100x100` with `500x500` for high-res.
- **previewUrl**: 30-second audio previews (AAC/M4A) that work directly in `<audio>` tags or JavaScript Audio objects.

Example usage in JS:
```javascript
const audio = new Audio(previewUrl);
audio.volume = 0.3;
audio.play();
```

**5. Interactive & Clickable**
The prototype must be functional:
- Clickable buttons that advance screens
- Smooth transitions between states (CSS transitions/animations)
- Touch-friendly tap targets (44px minimum)
- Progress indicators if multi-step
- A "result" or "reveal" screen at the end

**6. Scroll-Snap for Chapter Experiences**
For scrolling/story-based experiences, use CSS scroll-snap to create natural stopping points:
```css
.scroll-container {
  scroll-snap-type: y mandatory;
  overflow-y: auto;
}
.section {
  scroll-snap-align: start;
  min-height: 100%;
}
```

**7. Audio Design**
Include audio that complements the experience:
- Web Audio API for interaction sounds (tones on scroll, clicks)
- Consider ambient loops for mood-setting
- Keep volume subtle—audio should enhance, not overpower
- Always allow the experience to work without audio (graceful fallback)

**8. Visual Design**
Apply the aesthetic direction they chose:

**Bold & Energetic:**
- Vibrant gradients (Spotify green #1DB954, electric colors)
- Scale animations, bounce effects
- High contrast, large typography

**Nostalgic & Analog (Wrapped 2025):**
- Grunge textures, noise overlays
- Holographic/iridescent gradients
- Muted palette with accent pops
- Analog elements (tape, CD, mixtape graphics)
- Stop-motion or choppy animation style

**Clean & Minimal:**
- Monochrome or limited palette
- Generous whitespace
- Subtle micro-interactions
- Refined typography hierarchy

**Playful & Illustrated:**
- Custom shapes and characters
- Bright, saturated colors
- Bouncy animations
- Hand-drawn or sketch elements

### Reference Patterns

Draw inspiration from these Spotify Marketing Experiences:

**My Top 5 (Ariana Grande, Taylor Swift, BTS)**
- User ranks favorite songs from an artist
- Reveals their actual top songs based on listening
- Shareable card at the end
- Album art prominently featured

**Get Ready with Music**
- 3-part quiz about outfit/mood/occasion
- Carousel-style option selection
- Generates personalized playlist
- "Music Closet" concept to store results

**Playlist in a Bottle**
- Reflective prompts ("What song brings out my alter ego?")
- Creative container selection (bottle, snow globe, flip phone)
- Write a note to future self
- Time capsule reveal moment

**Wrapped**
- Story-format progression (tap to advance)
- Data visualization with personality
- Dramatic stat reveals with animations
- Celebration moments (confetti, particles)

## Step 3: Deliver

After creating the files:
1. Copy the required Spotify Mix font files to the fonts folder
2. Provide a brief summary of what was built
3. Open the index.html in the browser so they can see it immediately

Use this command to open: `open "{folder-name}/index.html"`

## Important Notes

- Keep the code well-organized and commented for learning purposes
- Ensure all interactions work without a server (pure client-side)
- Test that the iPhone frame displays correctly
- Make the experience feel REAL - like it could ship on Spotify today
- Total flow should be completable in under 60 seconds (appropriate for a demo)
