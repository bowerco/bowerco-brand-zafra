# Reuse ideas: crops per source

The Bower move: one source, many held frames. Crops are `w:h:x:y` in source pixels, ready for a `tools/zafra_render.py` recipe. Never post the same crop twice in feed within 8 weeks: check `times_used` and `last_used` in `assets/index.yaml`.

Format codes: **R1** product reel, **R2** world reel, **C** carousel slide, **S** story frame, **G** giveaway slide.

## zaf-video-007: bottle on sand, the wave (4K master, 2160x3840)
The wave arrives top left at about 3.5 s. Tested renders exist for every crop.

| Frame | Crop (9:16) | Logo | Best as |
|---|---|---|---|
| Shoreline tight (Emi's pick) | 900:1600:760:1130 | none, the label is the logo | R2, S |
| The wave | 1440:2560:150:1050 | cream, y 0.17 | R2, S |
| Label macro | 1080:1920:560:1640 | none | R1 cut, S detail, C colour field (4:5 version 1080:1350:560:1900) |
| The cap | 1080:1920:60:1250 | none | R1 cut |
| Glow and shadow | 1160:2062:1000:1778 | cream in the shadow, y 0.74 | S payoff, G slide 4 |
| Shoreline wide | 1080:1920:0:300 | cream, y 0.42 | R2, S |
| **Bottle low, wave above (used: world-reel-beach-season)** | 1600:2844:120:330 | none, the label is the logo | R2 |

## zaf-video-045: sunset sea (4K master, 3840x2160)
| Frame | Crop | Best as |
|---|---|---|
| Sun on the horizon, 4.7 to 8 s | 1215:2160:1310:0 (9:16) | S lifestyle frame |
| Horizon band, 4.7 to 8 s | 1728:2160:1050:0 (4:5) | C lifestyle moment |
The camera tilts before 4.7 s and after 8 s: not a world reel.

## zaf-video-042: camels at sunset (1920x1080)
| Frame | Crop | Best as |
|---|---|---|
| Caravan centre | 608:1080:656:0 (9:16) | R2 (tested), S lifestyle |
| Sun disc and one camel | 4:5 crop 864:1080:528:0 | C lifestyle moment (heritage) |

## zaf-video-043, 044: saffron crocus
| Frame | Crop | Best as |
|---|---|---|
| 043 bloom with threads, 0 to 3 s | 608:1080:656:0 | C ingredient (video), R1 ingredient cut |
| 044 field in the wind | 1080:1350:0:45 (4:5) | C lifestyle moment, R2 |

## Studio stills (full-res masters in `photos/masters/`)
| Source | Crops | Best as |
|---|---|---|
| zaf-photo-001 lemons, threads, rose (1638x2048) | Lemon slice with threads; bed of lemons; the rose | C ingredient (lemon), R1 still cuts |
| zaf-photo-002 flat lay on violet (2061x2576) | Single label script; a cap; three bottles diagonal | R1 bottle close, C cover |
| zaf-photo-003 glass from above (2061x2576) | Lemon and threads in the glass; sun stripes alone | C colour field, S closer, C cover |
| zaf-photo-004 two bottles (2061x2576) | Upright bottle, label centred; empty space top left | R1 hero (stopgap), C product still, G how to enter |
| zaf-photo-005 pour (5350x6687) | Pour stream; glass with ice; bottle neck | R1 liquid cut, C ritual (still), S closer |

## More sources to crop next
| Asset | Ideas |
|---|---|
| zaf-video-033, 034 hands on linen | Tight on the two labels; the hands lift the bottles. Don't stabilise. C cover (video), S |
| zaf-video-030 to 032 pool ledge | Tight on the labels with water behind; crop out the yellow item until confirmed |
| zaf-video-024 sea of red caps | Crop until the script on each cap reads. C heritage |
| zaf-video-012 bottles filling | Tight on the liquid: the glow on the line. C heritage, R1 liquid (supporting) |
| zaf-video-041 water caustics | C colour field, S background |
| zaf-photo-099 dunes (ripples) | C colour field (heritage), S background |
| zaf-photo-100 desert, dune and sky | Dune curve against the blue sky (4:5 crop 850:1062:750:0): C cover with the title in the sky. Purple shrub (crop 600:750:900:317): C colour field, a nod to the crocus. S background |
| zaf-ig-004 thread bed | C ingredient, G slide 2 |
| zaf-ig-011 four-pack by the sea | G cover (Oman) |
| zaf-ig-040 label macro with condensation | Whole frame: C cover or product still (title on the yellow at left). Crops: the script with drops (R1 cut), NATURALLY UPLIFTING (S detail), SAFFRON ROSE WATER & LEMON (C label slide) |
| zaf-ig-041 stacked bottles | Whole frame only (label text is distorted): C product still, G how to enter (space at left) |
| zaf-ig-042 net bag on the court (video) | 9:16 hold 0 to 3 s: S frame. 4:5 crop 720:900:0:190: C ritual or lifestyle slide |

## Studio set, delivered Jan 2026 (added 2026-12-03, crops not yet tested)
Web copies are 1366x2048. For tight crops, render from the Drive original (`original` or `original_tif` in the index). Always crop out studio edges: tape, sweep ends, light stands.

| Asset | Ideas |
|---|---|
| zaf-photo-101 bottle on ice | Label diagonal across the frame (R1 still cut, C cover); ice texture alone (C colour field, S background) |
| zaf-photo-108 coral: lemon, peel, rose | The rose at the base (C ingredient, rose water); peel curl (C ingredient, lemon); full frame (C cover) |
| zaf-photo-114 glass of roses | Tipped glass meeting the roses (R1 still cut, S payoff); label upright (C product still) |
| zaf-photo-120, 122 roses and petals | Label with the rose stem (R1 hero); petal bed alone (C colour field, S background) |
| zaf-photo-126, 127 four-pack | Carton front (S where to buy, G how to enter); bottle across the carton (C product still) |
| zaf-photo-137 to 139 two bottles, space above | 4:5 with the title in the cream space (C cover); 9:16 bottles low (S background) |
| zaf-photo-140 lemon tower | C ingredient (lemon), colour field |
| zaf-photo-144 to 148 saffron threads | Threads on the floor in front of the label (C why saffron, ingredient); tight on the threads (C colour field) |
| zaf-photo-162 to 164 glass on dark | The gold glow (R1 liquid cut, S payoff, C cover at night) |
| zaf-video-050 rose petals | Petals falling around the label, slow motion (R1 hero moment), then the held petal bed |
| zaf-video-048 the pour | Slow-motion stream into the ribbed glass (R1 liquid cut) |
| zaf-video-049 cap pop | R1 opening cut, slowed |
