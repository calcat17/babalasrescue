/*  BottleEnvelope.jsx  —  Babalas Rescue "New Year's Resolutions" bottle
 *
 *  Run this from Illustrator with your file open:
 *      File > Scripts > Other Script...  > choose BottleEnvelope.jsx
 *
 *  What it does (nothing in your existing artwork is changed or deleted):
 *    1. Reads every line of text in your document (or only the text you have
 *       selected, if you select some first).
 *    2. Lets you check / reorder / edit the lines in a dialog.
 *    3. Adds a NEW artboard + NEW layer called "Bottle Envelope".
 *    4. Builds a justified text block: every line is sized so it is exactly the
 *       same width (short lines become big, long lines become small).
 *    5. Draws a bottle-shaped path, puts it on top, and runs
 *       Object > Envelope Distort > Make with Top Object.
 *    6. Places an undistorted copy of the block next to it (like the example),
 *       plus a bottle cap and the title/subtitle underneath.
 *
 *  All text stays LIVE and editable:
 *    - Select the bottle > Object > Envelope Distort > Edit Contents (Shift+Ctrl/Cmd+V)
 */
#target illustrator

(function () {
    if (app.documents.length === 0) {
        alert("Open your New Year's Resolutions file first, then run this script again.");
        return;
    }

    var doc = app.activeDocument;
    var LAYER_NAME = "Bottle Envelope";

    // ------------------------------------------------------------------ settings
    var BLOCK_W = 360;          // width of the text block / bottle (pt)
    var GAP_RATIO = 0.02;       // space between lines, as a fraction of the block width
    var STRETCH = 1.45;         // bottle height = block height x STRETCH (gives the tall neck lettering)
    var MAX_BOTTLE_H = 1180;    // keep the bottle on the 1080 x 1920 artboard

    // Right half of the bottle outline. x = distance from centre as a fraction of the
    // full width (0.5 = widest), y = 0 at the top of the neck .. 1 at the base.
    // Each entry is one cubic curve: [start, handle1, handle2, end].
    var BOTTLE = [
        [[0.225, 0.000], [0.228, 0.010], [0.222, 0.020], [0.215, 0.025]],   // lip
        [[0.215, 0.025], [0.210, 0.060], [0.215, 0.120], [0.225, 0.150]],   // neck
        [[0.225, 0.150], [0.240, 0.220], [0.470, 0.300], [0.480, 0.420]],   // shoulder
        [[0.480, 0.420], [0.490, 0.530], [0.430, 0.680], [0.415, 0.760]],   // taper to waist
        [[0.415, 0.760], [0.400, 0.830], [0.500, 0.870], [0.500, 0.930]],   // lower bulge
        [[0.500, 0.930], [0.500, 0.975], [0.475, 1.000], [0.440, 1.000]]    // rounded base
    ];

    // ------------------------------------------------------------ collect text
    function collectFrames(items, out) {
        for (var i = 0; i < items.length; i++) {
            var it = items[i];
            if (it.typename === "TextFrame") out.push(it);
            else if (it.typename === "GroupItem") collectFrames(it.pageItems, out);
        }
    }

    var frames = [];
    if (doc.selection && doc.selection.length > 0) {
        collectFrames(doc.selection, frames);
    }
    if (frames.length === 0) {
        for (var f = 0; f < doc.textFrames.length; f++) {
            var tfr = doc.textFrames[f];
            if (tfr.layer && tfr.layer.name === LAYER_NAME) continue;   // skip a previous run
            frames.push(tfr);
        }
    }
    if (frames.length === 0) {
        alert("I couldn't find any live text in this file.\n\n" +
              "If your text is still inside your old envelope, select it and choose\n" +
              "Object > Envelope Distort > Release, delete the bottle shape that comes out,\n" +
              "then run this script again.\n\n" +
              "If the text was converted to outlines, retype it (one resolution per line).");
        return;
    }

    // top-to-bottom, then left-to-right (Illustrator's y axis points up)
    frames.sort(function (a, b) {
        if (Math.abs(a.top - b.top) > 2) return b.top - a.top;
        return a.left - b.left;
    });

    var lines = [];
    for (var k = 0; k < frames.length; k++) {
        var parts = frames[k].contents.split(/[\r\n\u0003]+/);
        for (var p = 0; p < parts.length; p++) {
            var s = parts[p].replace(/^\s+|\s+$/g, "").replace(/\s+/g, " ");
            if (s.length) lines.push(s);
        }
    }

    // font + colour from your own text
    var srcAttr = frames[0].textRange.characters[0].characterAttributes;
    var srcFont = srcAttr.textFont;
    var srcColor = srcAttr.fillColor;
    if (!srcColor || srcColor.typename === "NoColor") srcColor = null;

    function makeRed() {
        if (doc.documentColorSpace === DocumentColorSpace.CMYK) {
            var c = new CMYKColor(); c.cyan = 5; c.magenta = 100; c.yellow = 80; c.black = 15; return c;
        }
        var r = new RGBColor(); r.red = 200; r.green = 16; r.blue = 46; return r;
    }
    function isBlack(c) {
        if (!c) return true;
        if (c.typename === "GrayColor") return c.gray > 90;
        if (c.typename === "RGBColor") return c.red < 40 && c.green < 40 && c.blue < 40;
        if (c.typename === "CMYKColor") return c.black > 85;
        return false;
    }

    var hasBrandLine = false;
    for (var b = 0; b < lines.length; b++) if (/babalas/i.test(lines[b])) hasBrandLine = true;

    // ------------------------------------------------------------------ dialog
    var dlg = new Window("dialog", "Babalas Rescue – Bottle Envelope");
    dlg.alignChildren = "fill";
    dlg.add("statictext", undefined,
        "One line = one row in the bottle. Edit, reorder or delete lines here.");
    var linesBox = dlg.add("edittext", undefined, lines.join("\n"), { multiline: true, scrolling: true });
    linesBox.preferredSize = [420, 300];

    var g1 = dlg.add("group"); g1.add("statictext", undefined, "Big brand line in the middle (leave empty for none):");
    var brandBox = dlg.add("edittext", undefined, hasBrandLine ? "" : "BABALAS RESCUE");

    var g2 = dlg.add("group"); g2.orientation = "column"; g2.alignChildren = "fill";
    g2.add("statictext", undefined, "Title under the bottle:");
    var titleBox = g2.add("edittext", undefined, "NEW YEAR'S RESOLUTIONS");
    g2.add("statictext", undefined, "Subtitle:");
    var subBox = g2.add("edittext", undefined, "Babalas Rescue · 2027");

    var capsBox = dlg.add("checkbox", undefined, "ALL CAPS (recommended – rows line up much more evenly)");
    capsBox.value = true;
    var redBox = dlg.add("checkbox", undefined, "Use red instead of my text colour");
    redBox.value = isBlack(srcColor);
    var flatBox = dlg.add("checkbox", undefined, "Also place the straight (undistorted) block next to the bottle");
    flatBox.value = true;

    var gb = dlg.add("group"); gb.alignment = "right";
    gb.add("button", undefined, "Cancel", { name: "cancel" });
    gb.add("button", undefined, "Build bottle", { name: "ok" });
    if (dlg.show() !== 1) return;

    lines = [];
    var raw = linesBox.text.split(/[\r\n]+/);
    for (var r = 0; r < raw.length; r++) {
        var t = raw[r].replace(/^\s+|\s+$/g, "");
        if (t.length) lines.push(t);
    }
    var brand = brandBox.text.replace(/^\s+|\s+$/g, "");
    if (brand.length) lines.splice(Math.floor(lines.length / 2), 0, brand);
    if (lines.length < 2) { alert("Please give me at least 2 lines."); return; }

    var COLOR = (redBox.value || !srcColor) ? makeRed() : srcColor;
    var CAPS = capsBox.value;

    // ------------------------------------------------------ artboard + layer
    var maxRight = -1e9, topMost = -1e9;
    for (var a = 0; a < doc.artboards.length; a++) {
        var ar = doc.artboards[a].artboardRect;
        if (ar[2] > maxRight) maxRight = ar[2];
        if (ar[1] > topMost) topMost = ar[1];
    }
    var abL = maxRight + 100, abT = topMost, abW = 1080, abH = 1920;
    var ab = doc.artboards.add([abL, abT, abL + abW, abT - abH]);
    ab.name = "Bottle Envelope";
    doc.artboards.setActiveArtboardIndex(doc.artboards.length - 1);

    var layer = doc.layers.add();
    layer.name = LAYER_NAME;

    function findFont(names, fallback) {
        for (var i = 0; i < names.length; i++) {
            try { return app.textFonts.getByName(names[i]); } catch (e) {}
        }
        return fallback;
    }

    // --------------------------------------------------------- helpers
    function inkBounds(tf) {              // bounds of the actual letter shapes
        var d = tf.duplicate();
        var g = d.createOutlines();
        var bb = g.geometricBounds;       // [left, top, right, bottom]
        g.remove();
        return bb;
    }

    function styleText(tf, font, size, color, caps) {
        var ca = tf.textRange.characterAttributes;
        ca.textFont = font;
        ca.size = size;
        ca.fillColor = color;
        ca.tracking = 0;
        ca.horizontalScale = 100;
        ca.verticalScale = 100;
        ca.capitalization = caps ? FontCapsOption.ALLCAPS : FontCapsOption.NORMALCAPS;
    }

    // --------------------------------------------- 1. build the justified block
    function buildBlock(left, top, width) {
        var grp = layer.groupItems.add();
        grp.name = "Resolutions block";
        var y = top, gap = width * GAP_RATIO;
        for (var i = 0; i < lines.length; i++) {
            var tf = layer.textFrames.add();
            tf.contents = lines[i];
            styleText(tf, srcFont, 100, COLOR, CAPS);
            var bb = inkBounds(tf);
            var size = Math.min(1296, 100 * width / (bb[2] - bb[0]));
            tf.textRange.characterAttributes.size = size;
            bb = inkBounds(tf);
            // fine-tune so the ink is exactly `width` wide
            var w = bb[2] - bb[0];
            if (Math.abs(w - width) > 0.5) {
                tf.textRange.characterAttributes.size = Math.min(1296, size * width / w);
                bb = inkBounds(tf);
            }
            tf.translate(left - bb[0], y - bb[1]);
            y -= (bb[1] - bb[3]) + gap;
            tf.move(grp, ElementPlacement.PLACEATEND);
        }
        return grp;
    }

    var bottleL = abL + 130, bottleT = abT - 260;
    var block = buildBlock(bottleL, bottleT, BLOCK_W);
    var blockH = block.geometricBounds[1] - block.geometricBounds[3];

    // keep the bottle on the artboard if there are many lines
    var W = BLOCK_W;
    if (blockH * STRETCH > MAX_BOTTLE_H) {
        var f = MAX_BOTTLE_H / (blockH * STRETCH);
        block.resize(f * 100, f * 100, true, true, true, true, f * 100, Transformation.TOPLEFT);
        W = BLOCK_W * f;
        blockH = blockH * f;
    }
    var BW = W, BH = blockH * STRETCH;

    // undistorted copy on the right, bottom-aligned with the bottle
    var flatL = abL + 590;
    var flatT = bottleT - BH + blockH;
    if (flatBox.value) {
        var flat = block.duplicate();
        flat.name = "Resolutions block (straight – edit me)";
        flat.translate(flatL - flat.geometricBounds[0], flatT - flat.geometricBounds[1]);
    }

    // ------------------------------------------------------ 2. bottle path
    function pt(xy, sign) { return [bottleL + BW / 2 + sign * xy[0] * BW, bottleT - xy[1] * BH]; }

    var bottle = layer.pathItems.add();
    bottle.name = "Bottle shape";
    var n = BOTTLE.length;                     // segments; anchors = n + 1
    function anchorAt(k) { return k < n ? BOTTLE[k][0] : BOTTLE[n - 1][3]; }

    function addPoint(anchor, left, right) {
        var pp = bottle.pathPoints.add();
        pp.anchor = anchor; pp.leftDirection = left; pp.rightDirection = right;
        pp.pointType = PointType.CORNER;
    }
    // right side, top -> base
    for (var i = 0; i <= n; i++) {
        var A = anchorAt(i);
        addPoint(pt(A, 1),
                 i > 0 ? pt(BOTTLE[i - 1][2], 1) : pt(A, 1),
                 i < n ? pt(BOTTLE[i][1], 1) : pt(A, 1));
    }
    // left side (mirrored), base -> top
    for (var j = n; j >= 0; j--) {
        var B = anchorAt(j);
        addPoint(pt(B, -1),
                 j < n ? pt(BOTTLE[j][1], -1) : pt(B, -1),
                 j > 0 ? pt(BOTTLE[j - 1][2], -1) : pt(B, -1));
    }
    bottle.closed = true;
    bottle.filled = false;
    bottle.stroked = true;
    bottle.strokeWidth = 0.5;

    // --------------------------------- 3. Envelope Distort > Make with Top Object
    // The envelope maps the block's bounding box onto the bottle's bounding box,
    // so the block must be sitting on the bottle area with the bottle ON TOP.
    block.translate(bottleL - block.geometricBounds[0], bottleT - block.geometricBounds[1]);
    // Invisible spacer below the last line: the rounded base then curves through empty
    // space instead of slicing the bottom row of letters.
    var gbk = block.geometricBounds;
    var pad = blockH * 0.05;
    var spacer = layer.pathItems.rectangle(gbk[1], gbk[0], gbk[2] - gbk[0], (gbk[1] - gbk[3]) + pad);
    spacer.filled = false; spacer.stroked = false; spacer.name = "spacer (invisible)";
    spacer.move(block, ElementPlacement.PLACEATEND);
    bottle.zOrder(ZOrderMethod.BRINGTOFRONT);
    doc.selection = null;
    block.selected = true;
    bottle.selected = true;
    var envelopeOK = true;
    try { app.executeMenuCommand("Make Envelope"); } catch (e) { envelopeOK = false; }
    if (doc.selection.length !== 1) envelopeOK = false;
    if (envelopeOK) doc.selection[0].name = "Bottle (envelope – Edit Contents to change text)";

    // -------------------------------------------------------- 4. bottle cap
    if (flatBox.value) {
        var capCX = flatL + W / 2, capR = 72, capCY = flatT + 40 + capR;
        var cap = layer.pathItems.star(capCX, capCY, capR, capR * 0.93, 28, false);
        cap.filled = false; cap.stroked = true; cap.strokeColor = COLOR; cap.strokeWidth = 1.5;
        var ring = layer.pathItems.ellipse(capCY + capR * 0.78, capCX - capR * 0.78, capR * 1.56, capR * 1.56);
        ring.filled = false; ring.stroked = true; ring.strokeColor = COLOR; ring.strokeWidth = 1;
        var capTxt = layer.textFrames.add();
        capTxt.contents = "BABALAS\rRESCUE";
        styleText(capTxt, srcFont, 18, COLOR, true);
        capTxt.textRange.paragraphAttributes.justification = Justification.CENTER;
        capTxt.left = capCX - capTxt.width / 2;
        capTxt.top = capCY + capTxt.height / 2;
    }

    // ------------------------------------------------------ 5. title + subtitle
    function centredText(str, font, size, topY) {
        if (!str.length) return null;
        var tf = layer.textFrames.add();
        tf.contents = str;
        styleText(tf, font, size, COLOR, false);
        tf.textRange.paragraphAttributes.justification = Justification.CENTER;
        if (tf.width > abW - 120) tf.textRange.characterAttributes.size = size * (abW - 120) / tf.width;
        tf.left = abL + abW / 2 - tf.width / 2;
        tf.top = topY;
        return tf;
    }
    var titleFont = findFont(["CinzelDecorative-Bold", "Cinzel-Bold", "TrajanPro3-Bold", "TrajanPro-Bold",
                              "MinionPro-Bold", "Georgia-Bold", "TimesNewRomanPS-BoldMT"], srcFont);
    var subFont = findFont(["MinionPro-It", "Georgia-Italic", "TimesNewRomanPS-ItalicMT"], srcFont);
    var titleTop = bottleT - BH - 70;
    var title = centredText(titleBox.text, titleFont, 64, titleTop);
    centredText(subBox.text, subFont, 34, title ? title.top - title.height - 6 : titleTop);

    doc.selection = null;
    if (envelopeOK) {
        alert("Done! Your bottle is on the new artboard \"Bottle Envelope\".\n\n" +
              "To change the wording later: select the bottle, then\n" +
              "Object > Envelope Distort > Edit Contents.\n\n" +
              "For the smoothest letters: with the bottle selected, open\n" +
              "Object > Envelope Distort > Envelope Options and set Fidelity to 100.");
    } else {
        block.selected = true; bottle.selected = true;
        alert("Almost done – the text block and bottle shape are built and selected.\n\n" +
              "Finish with: Object > Envelope Distort > Make with Top Object\n" +
              "(Alt+Ctrl+C on Windows, Option+Cmd+C on Mac).");
    }
})();
