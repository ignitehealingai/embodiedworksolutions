# Photo plan · Embodied Work Solutions

The site is ready to share **today** with the photos it already has. Every new
photo below has a reserved spot. Until the file exists, the page shows a
stand-in (one of SK's nature photos or a credited Centre for Ageing Better /
Unsplash photo) or quietly hides that spot. Nothing looks broken.

## Photos in use (Unsplash License: free to use, no permission needed)

Downloaded from Unsplash by SK on Nov 29, 2026. Credit isn't required, but it's kind.

| File | Where | Photographer | Unsplash page |
|---|---|---|---|
| `entrepreneur-messy-middle.webp` | Home: For Individuals | Elisa Ventur | https://unsplash.com/photos/yjHh4JpZQT8 |
| `organizational-change-team.webp` | Home: For Organizations (rotated 180° so the notes read upright) | UX Indonesia | https://unsplash.com/photos/w00FkE6e8zE |
| `experience-recognition.webp` | Home: "You need a team." | Vitaly Gariev | https://unsplash.com/photos/PsV8ypwsd-0 |
| `experience-perspective.webp` | Home: "Let's bring your vision into focus." (cropped to the ball, rotated so the mountains stand upright) | Sean Foster | https://unsplash.com/photos/ZbWkQu9Z-Jc |
| `experience-action.webp` | Home: "Now let's get to work." | Centre for Ageing Better (also public domain) | https://unsplash.com/photos/0kyNvW-Oa7o |
| `finally-able-to-exhale.webp` | Home: "Imagine being able to exhale." | Vitaly Gariev | https://unsplash.com/photos/CjtMyZmo2OU |
| `how-it-works-team.webp` | How it works: header | Christina @ #WOCinTech Chat | https://unsplash.com/photos/jzonFmreWok |
| `contact-conversation.webp` | Contact: header | Christina @ #WOCinTech Chat | https://unsplash.com/photos/LQ1t-8Ms5PY |
| `help-ageing-better.webp`, `home-ageing-better.webp` | Using AI header; fallbacks | Centre for Ageing Better | (credited on page) |

## How to add a photo (no code changes needed)

1. Export the photo as **WebP** at the size listed (or close to it). Free:
   [squoosh.app](https://squoosh.app) → WebP, quality ~80. Aim for under 250 KB.
2. Name it **exactly** as listed (lowercase, hyphens).
3. Put it in `assets/photos/`.
4. Search the HTML for the filename and update its `alt="..."` text so it
   describes what's actually in *your* photo.
5. Commit and push. The stand-in and its Unsplash credit disappear on their own.

Keep the main subjects near the **center** of the frame: some spots crop to a
wider or taller shape on phones.

**Before shooting:** get written OK from everyone pictured to use their image on
the website. Keep screens and papers free of real names, finances, passwords,
or client information. These are illustrative scenes, so the site labels them
that way; don't caption them as real client work.

## Your own photos later (optional)

Every photo above can be swapped for one of your own by saving it under the same filename. The list below is the original shot plan.

## Priority order (shoot these first)

| # | Filename | Where it appears | Export size | Scene | Feeling | Shows now |
|---|---|---|---|---|---|---|
| 1 | `entrepreneur-messy-middle.webp` | Home: For Individuals (half-screen photo) | 1200 × 900 | One adult at a kitchen table: laptop, open notebooks, scattered notes, a mug. Thinking about what to do next. | Recognizable overload, not distress | Reference image |
| 2 | `organizational-change-team.webp` | Home: For Organizations (half-screen photo) | 1200 × 900 | 3–5 adults around a table mapping a process: paper, sticky notes, a laptop. | Professional credibility, engagement | Reference image |
| 3 | `experience-recognition.webp` | Home: "You need a team." | 800 × 1000 (portrait) | One adult at a desk covered in papers, head in hand. | Overload you recognize | Reference image |
| 4 | `experience-perspective.webp` | Home: "Let's bring your vision into focus." | 800 × 1000 (portrait) | A hand holding a lens (or glasses, or a camera) up to a landscape, the view sharp through it. Could be one of SK's own photos. | Clarity | Reference image |
| 5 | `experience-action.webp` | Home: "Now let's get to work." | 800 × 1000 (portrait) | SK and someone at a laptop, one explaining, one taking notes. | Momentum | Reference image |
| 6 | `finally-able-to-exhale.webp` | Home: "Imagine being able to exhale." | 800 × 1000 (portrait) | One adult closing a laptop, smiling. | Relief | Reference image |
| 7 | `sk-working-with-client.webp` | About, next to "I see how things connect" | 1200 × 900 | SK listening or explaining while someone points at a step. | Competence, care | Hidden until added |


## Your own photography, already in use

- **The lens section** pairs `ease.webp` (inside the forest) with
  `clarity.webp` (the mountain overlook). The overlook starts slightly blurred
  and comes into focus as you scroll to it. People who've set their device to
  reduce motion see it sharp from the start.
- **Exhale feelings:** `relief.webp`, `pride.webp`, `thrill.webp`.
- **Magnolia sequence** (`q1`–`q4`) on the How it works steps.
- **Embodiment moments:** leaves on still water (`exhale.webp`) beside "We start in the body"; new leaf (`build.webp`) beside Scrum for One™; butterfly (`thrill.webp`) under "Your magic sauce" on About; iris (`iris.webp`) beside the AI commitments; tangled roots (`systems.webp`) behind the homepage closing invitation.
- **Share image:** `assets/share-forest-3.jpg`, the forest with the site name and tagline, shown when the link is shared. The seedling version is still on the `seedling-share-image` branch.
- **About:** `rcsd-mushrooms.webp` and the page header.
- **Headers:** the homepage top is your green forest with text only, and every inner page header still uses your nature photo as its background (green overlay kept), with a people photo or your headshot set into it.

## One efficient photo session

You can get the whole list in about two hours with **SK + 2–4 friends** and
two settings.

**Setting A: kitchen table or home office** (natural window light, side-lit)
1. Friend alone, scattered notes and laptop → #1
2. Same friend, head in hand over a pile of papers (shoot portrait) → #3
3. Same friend, laptop closed, smiling and leaning back (portrait) → #6
4. SK sits down beside them; one explains, one takes notes (portrait) → #5
5. SK listening while the friend points at a step → #7

**Setting B: meeting room, library study room, or coworking space**
7. 3–5 people around a table, process on paper and sticky notes → #2

**Your own camera:** a lens, glasses, or phone held up to a wide view → #4

Tips: shoot landscape and portrait of each scene. Ask people to actually do the
task (real conversation, real sticky notes) rather than pose. Skip direct eye
contact with the camera. Natural range of ages, bodies, and backgrounds.

- `thread-trunks.webp` (About, The common thread): SK's own photo. Four trunks from one base.
- `grounded-roots.webp` (Staying human with AI, Staying grounded): SK's own photo.
- `creek-redbud.webp` (Staying human with AI, break before Questions): SK's own photo (IMG_2317).
