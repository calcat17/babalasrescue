# Babalas Rescue – New Year's Resolutions bottle

## ⭐ Recommended: `BottleFit.jsx` (no warping at all)

![No-warping preview](preview-no-warping.png)

*Left: with the bottle silhouette shown behind (optional). Right: text only. Only the first three resolutions are real; the rest are sample filler.*

Every line stays **perfectly straight, level and centred**, with normal letters. Nothing is bent, squashed or sliced. Each line is sized to fill the width of **your bottle silhouette** (cap, collar, shoulders and rounded base) at its height, so together the lines build the bottle. The default style is **lowercase Century Gothic** (Bold or Regular).

1. Make sure **Century Gothic** is activated (Creative Cloud → Fonts).
2. In Illustrator, with your file open: **File → Scripts → Other Script…** → `BottleFit.jsx`.
3. Check your resolutions in the window, one per line. Leave **"Automatically split long lines"** ticked. The script then breaks long resolutions over two rows only where needed, so the text reaches the bottle's edges. Untick it to keep your own line breaks exactly.
4. Click **Build bottle**. It goes on a new artboard and layer called *Bottle Fit*. Double-click any line to edit it.

If there's too much text to reach the edges, the script narrows the lines slightly and tells you. Combine or remove a few short lines and run it again.

---

## Alternative: `BottleEnvelope.jsx` (Envelope Distort look, letters get bent)

![Preview](preview-what-the-script-builds.png)

*The preview uses placeholder lines. The script uses **your** resolutions, font and colour from your file.*

## Option A: run the script (fastest, works in your open file)

1. Download `BottleEnvelope.jsx` from this folder.
2. In Illustrator, with your **New Year's Resolutions** file open: **File → Scripts → Other Script…** → pick `BottleEnvelope.jsx`.
3. A window shows every line of text it found. Fix the order or wording if you need to, then click **Build bottle**.
4. It adds a **new artboard** and a **new layer** called *Bottle Envelope*. Your original artwork isn't touched.
5. For the smoothest letters, select the bottle and set **Object → Envelope Distort → Envelope Options → Fidelity: 100**.

To change the wording later, select the bottle and choose **Object → Envelope Distort → Edit Contents** (Shift+Ctrl/Cmd+V). Edit the text, then click outside.

> If your text is still inside the old envelope: select it, choose **Object → Envelope Distort → Release**, delete the bottle shape that pops out, then run the script.

## Why it looked "weird": the usual mistakes

| Problem | What it does | Fix |
|---|---|---|
| Lines are **different widths** (ragged text) | The envelope stretches every line to the bottle's edge, so short lines get blown up and warped | Make every line exactly the same width. Scale each line until it touches both edges. Short lines get big, long lines get small |
| Text typed as one paragraph / area text | Wrapping and uneven gaps get distorted too | One resolution per line, as separate point-text lines, all left edges lined up |
| Used **Make with Warp** or **Make with Mesh** | Gives a generic arc/flag warp, not your shape | Use **Make with Top Object** (Alt+Ctrl+C / Option+Cmd+C) |
| Bottle shape **behind** the text, or a group/compound path | Illustrator uses the wrong object as the envelope, or greys the command out | Bottle must be **one closed path** and **in front** (Ctrl/Cmd+Shift+]) |
| Bottle drawn the same size as the text block | No vertical stretch, so the neck lettering looks squashed rather than tall | Draw the bottle about **1.4–1.5× taller** than the text block |
| Lower-case text with descenders (g, y, p) | Rows look uneven inside the shape | Use ALL CAPS (Character panel → All Caps) |
| Fidelity left at default | Wobbly or lumpy letter edges | Envelope Options → Fidelity 100 |

## Option B: do it by hand

1. Type each resolution as its own line of point text (click once with the Type tool; don't drag a box). Turn on ALL CAPS.
2. Select all the lines and set **Align → Left**. Then scale each line by dragging its corner with **Shift** held, until it is the same width as the widest one.
3. Stack the lines with small, even gaps (use **Distribute Spacing**) and **Group** them (Ctrl/Cmd+G).
4. Draw the bottle with the Pen tool as **one closed path**, about the same width as the block and ~1.45× its height. Put it on top of the block.
5. Select both and choose **Object → Envelope Distort → Make with Top Object**.

---

## Ready-made Illustrator file

`Babalas-Rescue-New-Years-Resolutions-Bottle.ai` opens directly in Illustrator. It holds live, editable text in **Century Gothic Bold/Regular** (lowercase), already laid out in the bottle shape on a 1080 × 1920 artboard. The grey background is its own rectangle, so you can recolour or delete it.

Only the first three resolutions are confirmed; the rest are placeholders. To rebuild it with the real list:

```bash
python3 illustrator/tools/make_ai.py out.ai "first resolution" "second resolution" ...
```
