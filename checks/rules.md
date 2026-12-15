# Rules check

Run `./check` first: it enforces `brand/rules.yaml` (items marked [auto]). Then read the draft against the rest. Record PASS / FAIL / BLOCKED in the draft's front matter (`rules_check`). Any FAIL = back to drafting. BLOCKED = waiting on Zafra (for now: approved CTAs).

## Facts and claims
1. **Facts only from the repo:** `brand/facts.md`, `brand/story.md`, `products/`. Anything else is a question in `_gaps.md`.
[auto] 2. **No health or functional claims.** "Naturally uplifting" is the strongest benefit line.
[auto] 3. **No pending claims** ("world's first", "only drink", "studies suggest").
[auto] 4. **Saffron = 36 mg.** Never 38.
[auto] 5. **Prices** only from `products/`, under 30 days old, written `AED 24.64`.
6. **Not confirmed stays out:** Zero Sugar, newsletter, Arabic.

## Voice
7. **Voice** matches `brand/voice.md`: sensory, warm, fewer words, quiet confidence. Still sells.
[auto] 8. **No superlatives**, no cocktail, mixer or soda language, no reductive colour words.
[auto] 9. **No em dashes.** Max 1 exclamation mark. No emoji.
[auto] 10. **Wordmark** typed "Zafra" (ZAFRA in an all-caps line). The logo is never typed.

## Format
[auto] 11. **Format** is one of: product reel, world reel, carousel, story set, giveaway. **Template** named and followed.
[auto] 12. **Limits:** product reel 7 to 11 s with no text on screen; world reel 6 to 12 s; carousel and giveaway 4 to 6 slides (carousel with at least one video slide), titles and labels up to 6 words, body up to 35 words; story set 3 to 5 frames, up to 6 words a frame; captions up to 5 lines and 3 hashtags.
13. **Purpose:** the piece does its format's one job (`brand/pillars.md`, "How the formats share the work"). A product reel shows the product; a world reel builds the world; a carousel mixes beauty and information; a story set has one message and one action.
[auto] 14. **Pillar** is one of the five slugs, and the content fits it.

## Visual
[auto] 15. **Assets from the library**, files exist, nothing marked "do not reuse", usage rules respected.
16. **Usage logged:** `used_in`, `times_used`, `last_used` (`tools/zafra_render.py --log`).
[auto] 17. **Held frames only.** No camera move, zoom, Ken Burns or handheld shot while a shot plays. No full-frame phone clip.
18. **Zoomed in, label readable** when the product is in frame, movement right next to it.
19. **On-screen text** cream (#FFF9DA) or white only, Euclid Flex caps for titles and labels, one size each.
20. **Logo:** a file from `assets/logos/`, cream or yellow on imagery, never red on imagery, never on top of the label's own wordmark.
21. **Fonts:** licensed Euclid Flex and Acumin only (`assets/fonts/`). Pieces rendered before 2026-12-14 used the trial: re-render before sending.
22. **Serve:** chilled or over ice, on its own, no stemmed or cocktail glassware.
23. **Looked at the render:** every frame viewed at phone size before it goes to review.

## CTA
[auto] 24. **One approved CTA**, approved links only. BLOCKED until Zafra approves the CTA list.
