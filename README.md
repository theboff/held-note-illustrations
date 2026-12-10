# Beneath the Hush illustrations (repo name unchanged; the book was called The Held Note until 10 Dec 2026)

One transparent pencil-style illustration per chapter, shown centred above the chapter title.
Files: `images/prologue.png`, `images/chapter-N.png` (raw links are inserted into the Google Docs).

## Subjects used (one object each)
Prologue: standing stone. Ch1: wristwatch, strap buckled in a loop. Ch2: glass bell jar with a small knob inside.
Ch3: pencil beside a folded sheet of paper. Ch4: worn notebook with pencils. Ch5: clasped ledger.
Ch6: wire coil in a rod frame on a base board.

## Process
1. `tools/dezgo_generate.py` with a short subject line and a seed. Make 3 to 6 seeds per chapter and pick the best.
2. `tools/make_transparent.py` to remove the paper and crop. Chop stray edge marks with the margin arguments.
3. Add to `images/` here, push, then insert in the Docs with insertInlineImage (height 144 pt, width = 144 x w/h).
No API key is stored in this repo.


## Edge handling (updated)

make_transparent.py now fades the drawing out smoothly near the picture edge (smoothstep over 100 px) instead of cutting hard margins, so shadows and straps are never clipped. It also drops small stray marks such as signatures. Choose seeds where the object and its shadow sit well inside the frame.

Chapter 7: a round pocket compass (seed 101 of the "c7b" prompt).

## Front cover

`cover/beneath-the-hush-cover-2400x3600.png` (and `.jpg`) is the front cover of Beneath the Hush, Book One of The Undersong, rendered at 2400 x 3600 px (400 dpi at 6 x 9 in) from the Design canvas as of 10 Dec 2026. `cover/cover.html` is the same layout (800 x 1200 CSS px) and `cover/cover-art-800x1200.jpg` is the painted art under the type. Re-render by opening `cover.html` in Chrome at device scale 3 and taking an 800 x 1200 screenshot. Fonts: Marcellus and Cinzel (SIL Open Font License). The painted art is 800 x 1200, so at full size the picture is softer than the type.
