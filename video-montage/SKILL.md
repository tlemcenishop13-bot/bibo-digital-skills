---
name: video-montage
description: Build or edit bibo's short-form vertical videos (Reels/TikTok/Shorts) — hooks, pacing, kinetic captions, audio, export. Use whenever a BIBO DIGITAL video is built, rebuilt, reviewed, or prepared for publishing.
---

# Video Montage — BIBO DIGITAL

## Operating contract (Infology Skills-course standard, adopted 2026-12-09)

- **Required inputs before building:** script/lines, target length, house style (dark trend / paper explainer / Seif stage), audio track (nasheed — beatless only, trimmed to the needed segment), episode/series context. If one is missing and it changes the result, ask ONE short question; otherwise use the house defaults in this file.
- **Build order:** design philosophy + token system first → scenes with named easing (shared_easing.py) → mux audio (−14 LUFS) → QC frames → validator script → deliver.
- **Output:** one MP4 (1080×1920, 30 fps) + caption + pinned-comment text for bibo + Drive link when he asks for one.
- **Final checklist (never skip):** run `scripts/validate_video.py <file>` (all PASS) → read a contact sheet with a frame from **every scene's midpoint** (lesson 2026-12-09: Ep3's QC missed the 12 s frame and a tofu-box defect in «ساعة» — Latin font has no Arabic glyphs — shipped in V2/V3 until Firmi's contact-sheet method caught it minutes before publishing) → confirm the audio is the intended track with a fade-out → state plainly what was verified and what was not.
- **Safety (from the course):** third-party skills/repos are read as text and mined for rules; their code is never executed unreviewed.

## Golden numbers (short-form vertical)

- **Hook decides in the first 3 s.** No greeting, no logo intro, no warm-up. First visual change within 2 s.
- **Shot/change rhythm:** something new every 2–3 s; a pattern interrupt (zoom, text pop, graphic, b-roll, SFX) every 5–8 s. Static shot > 5 s loses viewers.
- **Silence between phrases:** 200–300 ms. Cut every silence > 0.5 s in talking videos.
- **On-screen text duration:** `max(1.5 s; words × 0.33 s + 0.5 s)`. A shot never ends before its text can be read.
- **Captions (burned-in social style):** 1–5 words per page, ≤ 2 lines, ≤ 42 chars/line, large bold with black outline or dark box, center-to-lower-middle band; keep clear of the bottom ~15% (app UI) and the right rail on TikTok.
- **Text entrances:** 0.35–0.6 s ease-out for cards/headlines, 0.3 s rows, 0.25 s exits; offset 20–40 px + opacity. No bounce/elastic except a soft overshoot on the CTA. Slowest animation in a scene ≈ 3× the fastest.
- **Graphics anchored to speech:** a graphic enters ≤ 0.5 s before the word that names it; first content within 1 s; never leave a card/frame empty > 1 s; it stays ~1.2 s after its last phrase.
- **Graphics are never decorative** and never repeat the voice verbatim (captions excepted). One idea per card; ≤ ~12 words while the voice says something else.
- **Punch-in:** 110–120 % scale on alternate jump cuts; a zoom never crosses a cut and always points at what the voice names.
- **Transitions:** hard cut = continuity; dissolve (0.2–0.4 s in shorts; 1 s long-form) = time/topic change; fade to black = end of block. No whoosh on continuity cuts; never the same SFX 3× in a row; SFX peak lands 2–4 frames before the visual change.

## Audio

- Master: **−14 LUFS integrated, true peak ≤ −1 dBTP** (YouTube/social loudnorm target); AAC 48 kHz.
- Music under voice: **18–25 dB under**; duck 6–12 dB while speaking (attack 10–50 ms, release 250–700 ms). SFX 12–24 dB under voice. Ambience/room tone ~30 dB under.
- Music with vocals fights speech — prefer instrumental beds under talking; cut/loop music on phrase/bar lines; fade out at the end, never stop mid-note.
- Compute gains, don't guess: `gain = 10 ^ ((voice_lufs − under − sound_lufs) / 20)`, capped at 1.
- Nasheed/vocal tracks that ARE the content (bibo's trend style): sync text changes to the track's phrase boundaries (transcribe/segment the audio first).

## Hooks (write 3, pick the most specific)

Patterns: result first · direct question at the viewer's problem · bold claim + proof · pattern break (mid-action) · callout (name exactly who it's for) · mistake confession.
Rules: dialect beats formal Arabic for DZ audiences; hook text on screen 3–6 words (Arabic reads slower); the spoken hook < 3 s; the payoff must match the hook (no clickbait lies).

## Structure (short-form)

hook (0–3 s) → setup → payoff → CTA. Listicle: hook → items 5–8 s each → recap + CTA. Tutorial: result → steps → result again → CTA. Last 2 s point somewhere (follow / comment prompt / part 2). Retention checks before delivery: watch muted (must still make sense), watch at 2× (cut anywhere boring).

## Export (Reels/TikTok/Shorts)

1080×1920, 30 fps (match footage), MP4 H.264 + AAC, 8–12 Mbps, < ~500 MB. Export at the resolution you edited at; keep a high-quality master; never re-edit a re-downloaded copy.

## Arabic specifics

- PIL/RAQM or libass for correct shaping; burned-in text via PIL overlays beats ffmpeg drawtext for Arabic.
- Fonts: NotoSansArabic-Black for chunky display text (renders «!» and «،» cleanly); NotoSans-Bold for Latin («BIBO DIGITAL») — Noto Sans Arabic has no Latin glyphs.
- Mixed Arabic+numbers/Latin lines flip visually — always check a rendered frame before delivery.
- Caption what is actually said in dialect; don't "correct" it to formal Arabic.

## BIBO DIGITAL house styles

1. **Dark trend** (faceless B-roll from `ebook-social-growth/backgrounds/`): persistent hook top, large white lines accumulating center, gold keywords, persistent CTA bottom, gentle zoom, nasheed audio. Recipes: `video-builds/trend1/build.py`.
2. **Paper explainer**: grainy cream paper, navy sticker cards (white outline + shadow), tilted icon sticker on the card corner, small mascot cropped bottom-left (feather its edges), watermark handle bottom-right, golden sparkle overlay + burst when an element lights. Full recipe in AGENTS.md; build: `video-builds/anim1/build3.py` (+build4.py for sparkles).
3. Every video carries bibo's standing engagement line in the caption and as the closing line; silent versions are fine — trending audio gets added in-app.

## QC before delivery (always)

Extract frames at several timestamps and READ them: no tofu boxes, no clipped text, mascot/overlays clean, text inside safe zones. Verify duration + streams with ffprobe. Verify the audio is the intended track and fades out at the end.

## Follower-growth research (deep research 2026-12-08, report in research_notes/montage-techniques-follower-growth-20261208-2137/)

Evidence honesty: NO platform publishes a retention/completion threshold or ranking weights — all "% gates" online are third-party folklore. Official signals only: TikTok weights finishing a longer video; follower count is NOT a direct factor. Instagram predicts watch <3 s, watch-through vs same-length peers, reshare, and FOLLOW THE AUTHOR; Mosseri's top-3 = watch time, likes/reach, sends/reach (sends weigh more for non-followers).

Rules added:
- **Length:** default 18–28 s for a new account (Revid, 176K TikToks: median views flat across lengths; median >100M-view TikTok = 22 s). Longer only when similar videos earned it. One faceless account's data: videos ≥25 s died (≤129 views) vs 11–17 s reaching 450+.
- **Hook archetype:** curiosity-gap / investigator questions beat how-to and direct address (46,605-hook preprint; Content Labs 10,042 videos — Investigator the only archetype that scales across tiers). Show the outcome/mistake in the first ~2 s (OpusClip 34,635 clips: outcome-showcase ≈ 2× the views of the weakest type).
- **Retention structure:** open loop at 0–3 s paid off at ~⅔; re-hooks at ~8 s and ~18 s; seamless loop for ≤20–25 s videos (end sentence flows into the first frame) can push average watch >100 %.
- **Follows are the metric:** creator-practice bands per 1,000 views: <1 weak, 1–5 normal, 5–20 healthy, >20 strong. Doubling conversion beats doubling views. Track follows/1,000 views for every video; weekly review; kill/shorten formats <1.
- **Top follow converters (creator practice, convergent):** numbered SERIES with episode number on screen from frame 0; a recurring faceless signature (same template/font/colours/nasheed motif/catchphrase — identifiable muted in 1 s); a SPECIFIC end trigger naming the exact next video and when («الجزء الثاني غدًا: …») — never generic «follow for more», no engagement bait; profile closes the sale (bio = follower outcome in one line; pinned 3 = best core video, Part 1, intro).
- **One "send this" moment per video** (a checklist or a line aimed at a specific person) — sends are an official top-3 signal and the main non-follower multiplier.
- **⚠️ Format trap (official):** Instagram deprioritises majority-text, muted, watermarked, bordered Reels. Keep text as overlay on MOVING picture, audio always present, no cross-platform watermarks.
- **Sound:** >75 % of Reels views are sound-on (Meta, Nov 2024) — the "85 % muted" stat is a 2016 myth. Design: works muted, better with sound; never post a muted video.
- **Captions for education:** line captions (3–6 words) + highlight on the key word only. Per-letter pop/typewriter effects BREAK Arabic letter joining — whole-word/line reveals only, highlight moves right-to-left.
- **Cadence (Buffer, correlational):** IG follower growth ≈ +0.12 %/wk at 1–2 posts/wk vs +0.26 %/wk at 3–5/wk; TikTok median views flat at all frequencies — extra posts only raise breakout odds. Practical: 3–5/week.
- **Arabic split (practice, no studies exist):** lightened Darija in hook/voice, simple MSA in on-screen text and caption; caption starts with the searchable keyword phrase; few relevant hashtags only. Nasheed: no retention data either way; vocals-only is the broadest-acceptance, copyright-safe choice.

## Deep craft additions (GitHub study round 2, 2026-12-08)

Studied in depth: Viprasol-Tech/claude-video-editing-skills (95 skills — faceless-explainer, retention-reel, hook-lab) and Rajbharti06/Ultimate-Video-Editing-Skills, plus the rest of agent-video-editor (recipes + review checklist).

- **Retention structure by % of length:** hook 0–6 % (on screen by 1.5 s, ≤ 7 words, held to ~2.4 s) → open loop/setup 6–18 % → value beats 18–76 % (one idea per beat, 3–6 s each) → payoff 76–92 % (the shareable line) → loop-back or CTA in the last 2 s. Nothing after the payoff.
- **Pacing is varied, never a metronome:** average shot 1.5–3 s in shorts; a 4 s hold on the emotional line, 1 s snaps inside a list. Removing EVERY pause is a mistake (breathless edits tire viewers) — keep 0.1 s of breath before a word.
- **Punch-in choreography:** alternate 1.12× / 1.07× so jump cuts don't feel mechanical; zooms on 4–8 key words only, starting 0.05 s before the word, never closer than 2.4 s apart.
- **SFX density in shorts:** ~10–15 per minute (pop on key words, swish on cuts, impact on the payoff). **Drop the music 0.5 s before the payoff line** — the brief dip is an attention spike.
- **Cold open:** the strongest line goes first even if it was recorded at 0:40 — reorder the story, don't accept a weak recorded opening.
- **Hook A/B:** build 3 hook variants of the same video (question / bold claim / result-first) when a video matters; compare follows per 1,000 views, not vibes.
- **Faceless explainer discipline:** one visual per sentence; the visual matches the words being said at that second (literal for nouns, metaphor for ideas); every number becomes a counter/chart appearing 0.1 s before it's spoken; never reuse the same stock clip twice in one video; no visual sits > 6 s without motion; chapter cards between sections with a single soft transition kind (fade 0.3 s) reserved for chapter changes only.
- **Open-loop devices:** an on-screen progress chip or countdown ("باقي 2…") makes the end feel worth waiting for; a checklist whose items tick as they're named.
- **Cut hygiene (technical):** 30 ms audio fades at every cut boundary (kills pops/clicks); pad cut edges 30–200 ms to absorb timestamp drift; never cut inside a word; extract segments losslessly and concat instead of double-encoding.
- **Color order:** correct first (exposure/white balance, shots matched), then ONE look at 0.5–0.8 intensity. Mood guide: warm = happy/trust, cool blue-teal = tense/tech, lifted blacks + warm = nostalgic.
- **Energy curve:** high hook → dip setup → build → peak payoff → breathe/CTA. Tension needs release; silence after noise is a tool.
- **Pre-delivery review (adopted checklist):** measured (loudness −14 LUFS/−1 dBTP via ebur128, duration, no black head/tail frames, 48 kHz) → by eye (frames at every graphic/cut/hook/end) → by ear (headphones: levels steady, no digital-silence gaps, music ends on a phrase or fade) → one full 1× watch of the export.

## Case study: @seif_income (analyzed 2026-12-08, 27.6K followers, DZ money niche)

Animated faceless explainers about how much Algerian trades/businesses earn. Transferable techniques:

- **One fixed stage template:** dark blue grid + spotlights, same avatar character at a desk, UI-style cards and status chips (قريباً → مفتوح), DZD coin icon. Recognizable muted in 1 s — the template IS the brand.
- **Fixed episode length:** most standard episodes are exactly 26.0 s — a repeatable production template, several posts per day in bursts.
- **Money-math story arc:** hook question (Darija: «شحال يربح مول لافاج فشهر؟») → startup capital → daily sales → monthly total → expenses → **net profit revealed last** (numbers as animated counters; the biggest number is the payoff, withheld to the end).
- **Visual open loop at the end:** next episode teased as a storefront under a «?» — curiosity carries to the next video; plus a comment question («هل تبدأ هذا المشروع؟») and a follow prompt.
- **Participation series beat everything:** his 30-day challenge launch (audience suggests projects, votes by likes, daily episode promise, «الحلقة الثانية» tease) got ~6–100× the likes/comments of his template episodes (574 likes / 69 comments vs 4–92 / 0–3). A public build-in-public challenge with voting is the strongest follow/comment engine seen in this niche.
- **Trust device:** states numbers are examples that vary by city and rent — credibility inside a numbers video.
- **Packaging discipline:** French emoji bio with an explicit follow CTA; identical brand hashtag block on every post (#SeifIncome #CombienIlGagne…); follows only 4 accounts (authority posture).
- Caution: his recent template reels draw modest likes despite 27.6K followers — the template alone doesn't compound; the series/participation format is what spiked. Copy the mechanics, not just the look.

Application for BIBO DIGITAL: a «شحال يربح…؟»-style numbers format fits the Smart Seller / seller audience (e.g., real profit of an Instagram seller after COD returns), and a public 30-day challenge (build the product / first sale, daily episodes, audience votes) is a ready-made series engine for the channel.

## Case study: @ma1.digital carousel funnel (analyzed 2026-12-08, 13.2K followers)

Not video — a 5-slide Arabic carousel lead-magnet system, worth copying as a format alongside reels:

- **Slide 0 = result-claim title card** («سلّمت حسابي لـClaude: مليون مشاهدة و5000 متابع في أسبوعين») — big numbers + a named AI tool as the curiosity hook. (His claim is unverified marketing; recent posts draw modest likes — copy the structure, not the claim.)
- **Slides 1–3 = real teachable value:** numbered, copy-paste prompts (brainstorm patterns, 15 hooks in 5 named categories, retention rewrite, brand-message clarity). Specificity and lists drive saves.
- **Last slide = keyword CTA** for a free guide by DM. Observed results: 682 comments vs 333 likes on the linked post; 415 vs 162 on the next — **keyword comments run 2–3× likes**; a one-word keyword is near-zero friction and comment volume fuels distribution.
- Caption repeats the offer + save/share prompts + a paid consultation upsell via bio link: free guide → DM conversation → paid service, the same funnel shape as bibo's free book → paid book.
- Note: his caption keyword («تم») differed from his slide keyword («تحليل») and comments followed the slide — the on-screen/last-slide instruction is what people obey.

Application for BIBO DIGITAL: a teaching carousel (e.g., «5 هوكات توقف التمرير» from the premium book's frameworks) ending with the free-book DM offer is cheap to produce (static slides), save-heavy, and feeds the same funnel as the reels.

## US digital-seller system (deep research 2026-12-08; full report in research_notes/us-digital-sellers-pages-videos-20261208-2217)

The US faceless machine: short loop Reels + teaching carousels → one keyword comment → DM freebie → nurture touches → low-ticket ladder. Transferable parts:

- **Loop Reel format:** 4–12 s, ONE B-roll clip, ONE centred hook line, trending audio, and the long caption does the teaching; the video loops while people read the caption. Realistic cadence 1–2/day (MRR guides push 2–3).
- **Double hook:** on-screen text hook + visual hook (pouring, typing, walking, journaling motion) + caption hook + audio — never rely on one.
- **Hook patterns that recur:** result-first («I grew 90,000 followers in 6 months»), «Steal my…», «It took me X to learn this, I'll teach you in 5 seconds», «POV: you found…», «3 mistakes to stop making…», «This feels illegal to know…».
- **CapCut production line:** 9:16 1080×1920/30 → voiceover → Auto Captions → style once, apply to all; 3–5 words per line; word-by-word highlight with the keyword recoloured; music 10–15% under voice. Batch by Duplicate + Replace clips in one or two sessions a week. Premiere is NOT their tool; fancy transitions are listed under "what didn't matter".
- **Trending audio timing:** pick sounds under ~5–10K uses, spot on TikTok, post to Instagram within 24–48 h; roughly 60% trending / 40% original voice.
- **Page template:** bio = identity (searchable name) / outcome for a specific person / proof / one CTA. Pinned three = Start Here/origin, offer breakdown, proof. Highlights: Start Here → Freebie → Products → Results → FAQ. Carousels (5–13 slides: hook → steps → proof → keyword) carry the sales pitch; Reels carry reach.
- **Origin paths:** (a) buy a course/MRR and sell from day 1; (b) post free value for months first (Justin Welsh: 7 months daily before his first $50 product). Maria Wendt started at 847 followers with a 90-minute 3-page PDF and made $1,421 in week one — small audience + simple product beats waiting. Repeated starter mistake: daily posting with no funnel ($0 despite views).
- **Price psychology:** low front price removes debate («$27 buyers don't debate, $97 they pause») — the principle transfers, the dollar numbers don't; in DZ the ladder is free book → 1,500 DZD launch → bundle/VIP later.
- **Does NOT transfer:** Stan Store/Stripe/TikTok Shop plumbing (no Stripe in Algeria — keep the manual-payment page and manual DMs, viable until ~30–50 comments/day), MRR/resale-rights as a model, and ALL income claims — every figure in the research is seller self-reported and unaudited; BIBO's proof must be follower/reach growth numbers, never income promises.

## Sources

mahmoudkhairyy-cell/video-editing-skill (MIT) — hooks/pacing/captions/export for Arabic short-form. kmilo93sd/agent-video-editor (MIT) — sourced numbers for pacing, text timing, audio levels, retention (BBC/Netflix caption guides, YouTube Help, Mayer, Cutting 2011, Guo 2014). Deep research 2026-12-08 — TikTok Newsroom, Instagram Ranking Explained, Mosseri Jan 2025, Buffer cadence datasets, Revid/OpusClip/Content Labs datasets, DataReportal Digital 2026 Algeria (TikTok 24.8M adults 18+).

## Trend montage stack (researched 2026-12-09 from social + web; applied to «سلسلة الأرقام» Ep3 V2)

What the current high-retention faceless edits stack together (Big Toast retention study, CapCut kinetic-typography masterclass, Editoria subtitle formula, Modern Creator, faceless-channel research):

- **0.3-second hook:** motion in frame 1 — word bounce / StarBurst typography on the first phrase, no fade-from-black intro, bold premise stated immediately.
- **Kinetic typography:** text reveals word by word, 3–5 words max per line, key word recoloured; something must change on screen every 3–5 seconds (text pop, zoom, SFX, graphic) — movement is retention.
- **Punch-in zooms:** scale punch at every cut (fast 1.10→1.00 settle) plus a slow push-in inside each scene; ease in/out on all keyframes.
- **Micro-SFX layering:** whoosh on transitions, pop on text/graphic entrances, riser before the punchline, ticks under animated counters, ding on the payoff — timed to the visuals, under the music.
- **Beat-synced cuts:** cuts land on the audio's rhythm; remove dead air and pauses.
- **Chromatic shift on punchlines:** a brief RGB-split glitch on the payoff word/number resets attention.
- **Seamless loop:** the last frames crossfade into the hook frame and the end line connects back to the opening, so a re-watch registers >100% retention.
- **Contrast system:** highlighter gold/yellow or electric cyan on dark backgrounds; ONE font, one palette, one recurring element repeated every video = brand recognition (too many fonts/colors/effects is the named failure mode).
- **Faceless formats that dominate:** Kinetic B-Roll Loop 15–25 s (one visual loop + kinetic text + narration) and the 10-slide narrative carousel; consistency + hook engineering beat cinematic quality.
- **Sound-off reality:** 60%+ watch muted — captions/kinetic text are the content, not an accessory.

BIBO application (Ep3 V2, build seif4): Seif stage kept (the one consistent element), plus word-by-word pops, per-cut punch zooms, floating gold particles, synthesized micro-SFX (pops/whoosh/ticks/riser/ding) mixed under the nasheed, RGB-split on the payoff counter, progress bar, and a loop crossfade back to the hook.

**Bibo's ruling (2026-12-09):** micro-SFX were removed from Ep3 V2 at his order — do not add synthesized sound effects to his videos unless he asks; keep the nasheed/music only. The visual trend stack (kinetic words, punch zooms, particles, loop) stays.

## Anthropic skills study (anthropics/skills, studied 2026-12-09 at bibo's order)

Honest finding: that repo (19 skills) has **no dedicated video/montage skill**. The transferable ones were read in full and mined: `slack-gif-creator` (animation), `canvas-design` + `frontend-design` (visual design), `algorithmic-art` (generative motion), `theme-factory` + `brand-guidelines` (theme tokens), `skill-creator` (how to structure/test a skill). Rules adopted:

- **Named easing, never linear** (slack-gif-creator `core/easing.py`): every motion gets a timing function — `ease_out` for entrances, `back_out` for slide-ins that overshoot then settle, `ease_in` for falls/exits, `ease_in_out` for zooms; bounce/elastic exist but are rationed (bibo's ruling spirit: one playful move per video max). Pulse = `sin(t·freq·2π)` scale 0.8–1.2; shake = sin/cos offset + small random jitter; wobble = sine angle instead of linear spin. Shared module: `video-builds/shared_easing.py`.
- **Particle physics, not decoration:** particles get angle + velocity, `vy += gravity`, alpha fades over life (the Ep3 gold particles and payoff star-burst already follow this; now formalised).
- **Polish rules from the GIF skill:** outlines ≥2 px (thin lines read amateur), layer shapes for depth (glow = larger translucent copy behind), gradient backgrounds over flat fills, vibrant-but-complementary palette with contrast outlines.
- **Validate before delivery, programmatically:** the GIF skill ships validators; our equivalent is a scripted ffprobe check (duration, 1080×1920, fps, audio stream present, loudness) run on every export — not eyeballing alone.
- **Design philosophy BEFORE building** (canvas-design): name the video's movement in 1–2 words and write its visual rules (space, colour, rhythm, hierarchy) before code; screen = **90% visual, 10% essential text** — text as a visual accent, never paragraphs on screen.
- **Second pass = refine, don't add** (canvas-design + frontend-design's Chanel rule): after the first render, remove one accessory/effect and polish what exists instead of stacking more effects; nothing overlaps, everything breathes inside the canvas.
- **Spend boldness in ONE place** (frontend-design): one orchestrated motion moment per video (the payoff) beats scattered effects everywhere; the rest stays quiet and disciplined. Also: write a compact **token system before building** (4–6 named colours with hex, type roles, layout concept) and critique it against the brief — if the plan could fit any channel, it's a generic default, revise it. Numbered markers only when the content truly is a sequence (ours usually is — keep, consciously).
- **Avoid the generic-AI tells** (frontend-design): identical rounded cards with the same shadow on everything, gradient washes as decoration, accenting one word in a headline as a reflex — our gold keyword colouring stays only because it's a measured house device, not a default.
- **Seeded randomness** (algorithmic-art): seed every random element in a build (particles, jitter, sparkles) so a render is reproducible — same seed = same video; QC frames can be re-rendered exactly. Tunable values live in one `params` dict at the top of each build script. Colour can encode motion: fast particles burn bright, slow ones fade.
- **Theme as tokens** (theme-factory/brand-guidelines): BIBO DIGITAL's theme is a fixed token set (navy stage, gold accent, cream text, NotoSansArabic-Black display / NotoSans-Bold Latin) applied identically across every artifact — a theme is chosen once and applied consistently, never re-invented per video.
- **Skill hygiene** (skill-creator): keep this skill in progressive-disclosure layers (core rules up top, case studies below), and test a new technique on ONE video and measure (follows/1,000 views) before adopting it as a rule.

## Case study: Firmi (@Firmi09 YouTube / @firmi.a Instagram, studied 2026-12-09 at bibo's order)

Anes Haddad — Algerian AI/automation creator (Instagram ~240K followers; YouTube «من الصفر إلى 10,000$ بالذكاء الاصطناعي | FROM 0 TO HERO EP.01» 46K views). He edits ENTIRELY with Claude + one skill — the same production model as BIBO DIGITAL — and teaches the system openly. His literal recipe:

- **On-camera setup (his look):** dim room with **blue ambient lighting**, medium close-up, glasses + backward cap, small wireless lav mic in hand, direct eye contact, Darija speech. (Bibo is faceless — transfer the blue-lit dark mood and the system, not the face.)
- **His editing skill does, automatically:** (1) cuts all silences/pauses; (2) transcribes speech and burns **word-by-word synced Arabic captions** (Whisper); (3) adds motion graphics + B-roll scenes **in his own brand colours**; (4) exports vertical 9:16 with a **ready end card**.
- **His production environment (tutorial «جهّز بيئة مونتاج كاملة بالـ AI على Claude»):** three folders — **Raw / Reference / Exports** — plus a **CLAUDE.md style file** (= our SKILL.md + AGENTS.md recipe); five tools — **FFmpeg, Whisper, yt-dlp, Remotion, Hyperframes**; teach the style from **5 reference videos**; write the editing request so it comes out right the first time. His own videos are fully AI-made: ElevenLabs cloned voice, Whisper captions, Hyperframes motion, Claude editing.
- **Packaging:** bilingual series branding with episode numbers («FROM 0 TO HERO EP.01»), titles in Darija with a number + curiosity gap + emoji («خليت الذكاء الاصطناعي يمنتجلي فيديو كامل… والنتيجة صدمتني 🤯»), on-screen text reinforcing each spoken point with keyword highlighting, big graphic numbers/props popping beside him, end branding + CTA (comment / share / subscribe).
- **Funnel:** reels create comment demand («ابعثلي الرابط») → he replies directing to DMs / the YouTube tutorial → course sales. Comment volume is the engine, exactly like our keyword flows.

**Adopted for BIBO DIGITAL:** silence-cut rule stays (already in golden numbers); word-by-word Whisper-synced captions become the standard the day bibo adds voiceovers; a fixed **end card** (logo + follow CTA + next-episode tease) is now part of the episode skeleton; Raw/Reference/Exports discipline maps to incoming/ + reference builds + files/; style-learning from reference videos stays our default intake method. NOT adopted: on-camera face, cloned-voice narration (bibo's nasheed-only audio rule stands).

### Firmi's actual skill file (downloaded + fully reviewed 2026-12-09 on bibo's explicit order)

`video-ad-editor.skill` (Drive, 4.5 MB zip) — copied in full to `~/workspace/custom-skills/firmi-video-ad-editor/` (SKILL.md + 15 pipeline scripts + Remotion template + guide). Safety scan before any use: no exfiltration, no credential access, no destructive commands; only benign URLs (Google Fonts Cairo, Homebrew note, Drive download of the user's own footage, localhost studio). It is a **talking-head ad editor** (Gulf-dialect user style). Rules merged into our practice:

- **Pipeline order is law:** cut plan → Whisper word timestamps → fix transcript + mark «hot» words (highlight capsule on the spoken word) → **script-edit step: show the user the numbered transcript and delete sentences BEFORE designing scenes** (deleting after scene design shifts every timing) → cut+zoom → scenes → master → SRT + transcript .txt delivered with the video.
- **Repeated-sentence rule:** when a speaker re-says a sentence, the FIRST take is the mistake and the second is the correction — propose deleting the first.
- **Safe zones in pixels (Instagram):** no text in top 150 px, bottom 300 px, or the right 180 px rail between y 1100–1750; progress bar ~y 1600, caption card bottom edge ~1500. **First caption must appear within 0.5 s.**
- **Scenes are visual metaphors for the sentence being said** — brainstorm 3–4 ideas per line, pick the metaphor (counting → cards flipping to checkmarks; a number → counter landing with a hit; «it broke» → glitch slices; a fix → progress bar + checklist ticking). The reference file is a pattern library, never a template to copy; invent fresh scenes each video, timed to the word in caps.json, not approximate timings.
- **theme.json discipline:** every colour derives from ONE theme file (creator's own colours — never assume a default palette); text colour on accent buttons is computed from the accent's luminance. (= our token system, now formalised.)
- **SFX (his rule, stricter twin of bibo's):** an effect must attach to a meaningful moment, ≤15 events/minute, peaks under −18 dBFS, and tell the user where they were placed before export. Bibo's ruling still governs: none at all unless he asks.
- **Verification stack (added to our checklist):** automated safe-zone/hook check → re-transcribe the export and compare sentence starts to caps.json (<0.1 s drift) → loudness ≈ −14 LUFS, peak ≤ −1.5 dBTP → ONE contact sheet of ≥6 frames read once (never frame-by-frame reads) → file <30 MB.
- **Token economy:** clean session per video, contact sheet instead of separate stills, batch independent commands in one round, long renders in background, keep caps.json/cut.json so later edits never re-transcribe.
- **Signature-effect rationing:** his «text passes behind the person» (Arabic kashida stretching behind the speaker; macOS Vision only, so not runnable on this Linux box) is capped at 1–2 uses per video, best on the hook — the same rationing we apply to the RGB-split payoff.
- **User-handling style (adopted):** never ask the user technical choices or dump requirements on him; check silently, prepare silently, ask one thing at a time, report progress with numbers («removed 52 s of silence — 98 s became 46 s»), show a preview before the full render, delivery = file only, never publish from the skill.
- The skill text references two sibling skills NOT included in the package — `carousel-creator` and `animated-video-cover`; they cannot be copied from this file (noted, not invented).

## Infology Skills course (studied 2026-12-09 at bibo's order; full notes in references/infology-skills-course.md)

«احترف الـ Skills» — Infology (Mohamed Hamed), ~44 min Arabic course on mastering Agent Skills. Its method, applied to this skill and to Ep3 V3:

- **Write once, reuse forever:** a repeated prompt (>2 uses) becomes a skill; consistency comes from the file, not from re-explaining. This skill is the single source for every BIBO video build.
- **Description decides triggering:** frontmatter description rewritten to say what + when in one breath.
- **Body = inputs → rules → output structure → final checklist** (see Operating contract at the top of this file).
- **Progressive disclosure with real folders:** long material lives in `references/` (course notes first entry), runnable helpers in `scripts/` — `scripts/validate_video.py` now gates every delivery (dimensions/fps/duration/audio/loudness/true-peak, PASS/FAIL). Ep3 V3 was its first full run: 6/6 PASS.
- **Skill from a reference video:** the course's signature method — analyse a reference, extract its style as written rules, rebuild with your own content. That is exactly how the Seif stage, the paper explainer, and the trend stack entered this skill; treat it as the default way to learn a new style bibo sends.
- **Safety with found skills:** read the whole SKILL.md, inspect scripts, never run unreviewed code, prefer known sources, keep secrets away from unreviewed skills.
- **Short-video outline pattern** (course's creator ideas): hook in the first 5 s + 3 points + CTA — the same skeleton Ep3 already uses (hook → 3 steps → payoff/CTA); keep it as the default episode skeleton.

## Product-bridge rule + realignment (2026-12-09, bibo's finding + standing mandate)

Bibo's finding: «السكريبتات تاعنا ماعندها حتى صلة بالكتاب ولا بالمنتج كيما سيف» — the Arqam seller-math scripts (COD returns, trader profits) target e-commerce sellers, but the product is a followers-growth ebook; a viewer with a returns problem has no reason to buy a followers book. Seif's content works because his topic IS his offer's world.

Standing mandate from bibo (2026-12-09): «اي حاجة تتصحح صححها وزيد طورها وتعلم من هذو الحسابات» — fix whatever needs fixing, keep developing, keep learning from Seif / ma1.digital / Firmi.

Rules from now on:
- **Product-bridge test:** every script must pass — if a viewer loves this video, the book (or free book) is the obvious next step. No bridge, no build.
- **Arqam retooled, not killed:** same stage/format, topics move to growth numbers: value of 10K followers, videos-to-first-1,000 math, small creator digital-product income, followers→orders math. Seller-math topics only when angled through followers/reach.
- **Challenge series (Seif's actual winner):** his «تحدي 30 يوم نبنيو مشروع من الصفر» episode drew 671 likes / 76 comments vs 2–11 likes on his recent math episodes (checked 2026-12-09; 27,681 followers, 11 posts). Our version: build-in-public journey to the first sale with real numbers (views, comments, sales) — the product is the hero of the story.
- **Length correction:** default 12–18s, designed to loop. Evidence: our 11s «منتج» reel averaged 15s watch (looping) while 18–26s videos averaged 3–7s with 85–88% skip.
- **Hook correction:** curiosity gap, never a bare title. «غلطة تاكل 108,000 دج من جيبك وانت ما تعرفش» beats «كيفاش تنقص المرتجعات».
- **Comment engine (ma1.digital):** one easy comment question + the keyword visible ON SCREEN (people obey the screen, not the caption); his keyword posts draw ~2x comments vs likes (485 comments / 227 likes).
- **Send moment:** one «ابعثها لصاحبك اللي…» line per video — shares are the strongest push signal we have never asked for.
- Judge every video after 24h: avg watch, skip rate, follows per 1,000 views.
