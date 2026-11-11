/*  BottleFit.jsx  —  Babalas Rescue "New Year's Resolutions" bottle, NO warping
 *
 *  Run from Illustrator with your file open:
 *      File > Scripts > Other Script...  > choose BottleFit.jsx
 *
 *  Every line stays perfectly straight, level and centred — nothing is bent, squashed
 *  or sliced. Each line is sized so it fills the width of YOUR bottle silhouette
 *  (cap, collar, shoulders, rounded base) at its height, so the lines form the bottle.
 *
 *  Default style: lowercase, Century Gothic.
 *  Nothing in your existing artwork is changed: the result goes on a NEW artboard and a
 *  NEW layer called "Bottle Fit". All text stays live and editable.
 */
#target illustrator

(function () {
    if (app.documents.length === 0) {
        alert("Open your New Year's Resolutions file first, then run this script again.");
        return;
    }
    var doc = app.activeDocument;
    var LAYER_NAME = "Bottle Fit";

    // ------------------------------------------------------------------ settings
    var W = 400;                 // width of the bottle body (pt)
    var GAP_RATIO = 0.012;       // normal space between lines, as a fraction of W
    var PAD = 0.02;              // empty space inside the top of the cap / bottom of the base

    // Your bottle silhouette, traced from the image you sent: half-width of the bottle
    // (fraction of the body width, 0.5 = full body) at 301 evenly spaced heights, top -> base.
    var BOTTLE_ASPECT = 2.3798;   // height / width of your bottle silhouette
    var HW = [
        0.0546, 0.1831, 0.2213, 0.2377, 0.2459, 0.2514, 0.2568, 0.2596, 0.2596, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623,
        0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623,
        0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2623, 0.2650, 0.2650, 0.2650, 0.2650, 0.2650, 0.2459, 0.2814,
        0.2923, 0.2923, 0.2923, 0.2923, 0.2842, 0.2240, 0.2240, 0.2240, 0.2240, 0.2240, 0.2240, 0.2240, 0.2240, 0.2240, 0.2240,
        0.2240, 0.2240, 0.2240, 0.2268, 0.2322, 0.2404, 0.2514, 0.2623, 0.2705, 0.2814, 0.2896, 0.3005, 0.3115, 0.3224, 0.3333,
        0.3443, 0.3552, 0.3634, 0.3716, 0.3825, 0.3934, 0.4044, 0.4126, 0.4235, 0.4344, 0.4426, 0.4508, 0.4590, 0.4617, 0.4699,
        0.4754, 0.4781, 0.4836, 0.4863, 0.4918, 0.4918, 0.4945, 0.4973, 0.4973, 0.4973, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000, 0.5000,
        0.5000, 0.4973, 0.4973, 0.4945, 0.4945, 0.4918, 0.4891, 0.4836, 0.4781, 0.4699, 0.4645, 0.4481, 0.4180, 0.3689, 0.2814,
        0.1721
    ];

    function halfwidth(t) {
        if (t < 0) t = 0; if (t > 1) t = 1;
        var x = t * (HW.length - 1), i = Math.floor(x), f = x - i;
        if (i >= HW.length - 1) return HW[HW.length - 1];
        return HW[i] * (1 - f) + HW[i + 1] * f;
    }
    function minHalfwidth(t0, t1) {
        var n = Math.max(2, Math.ceil((t1 - t0) * (HW.length - 1) * 2) + 2), m = 1;
        for (var i = 0; i <= n; i++) m = Math.min(m, halfwidth(t0 + (t1 - t0) * i / n));
        return m;
    }

    // stack rows (each given as row-height / ink-width at the same size) into the bottle
    function stack(aspects, BH, gap, k) {
        var rows = [], y = PAD * BH;
        for (var i = 0; i < aspects.length; i++) {
            var w = 2 * halfwidth(y / BH) * W * k, h;
            for (var it = 0; it < 40; it++) {
                h = aspects[i] * w;
                w = 2 * minHalfwidth(y / BH, (y + h) / BH) * W * k;
            }
            h = aspects[i] * w;
            rows.push({ y: y, w: w, h: h });
            y += h + gap;
        }
        return { rows: rows, total: y - gap };
    }

    function fit(aspects, BH) {
        var usable = BH * (1 - 2 * PAD), gap = W * GAP_RATIO, lo, hi, i;
        if (stack(aspects, BH, gap, 1).total <= usable) {       // spread spare space evenly
            lo = gap; hi = BH;
            for (i = 0; i < 50; i++) {
                var g = (lo + hi) / 2;
                if (stack(aspects, BH, g, 1).total > usable) hi = g; else lo = g;
            }
            return { k: 1, rows: stack(aspects, BH, lo, 1).rows };
        }
        lo = 0.2; hi = 1;                                         // too much text: narrow lines
        for (i = 0; i < 50; i++) {
            var k = (lo + hi) / 2;
            if (stack(aspects, BH, gap, k).total > usable) hi = k; else lo = k;
        }
        return { k: lo, rows: stack(aspects, BH, gap, lo).rows };
    }

    // ------------------------------------------------------------ collect text
    function collectFrames(items, out) {
        for (var i = 0; i < items.length; i++) {
            var it = items[i];
            if (it.typename === "TextFrame") out.push(it);
            else if (it.typename === "GroupItem") collectFrames(it.pageItems, out);
        }
    }
    var frames = [];
    if (doc.selection && doc.selection.length > 0) collectFrames(doc.selection, frames);
    if (frames.length === 0) {
        for (var f = 0; f < doc.textFrames.length; f++) {
            var tfr = doc.textFrames[f];
            if (tfr.layer && (tfr.layer.name === LAYER_NAME || tfr.layer.name === "Bottle Envelope")) continue;
            frames.push(tfr);
        }
    }
    if (frames.length === 0) {
        alert("I couldn't find any live text in this file.\n\n" +
              "If your text is inside an envelope, select it and choose\n" +
              "Object > Envelope Distort > Release, delete the bottle shape that comes out,\n" +
              "then run this script again.");
        return;
    }
    frames.sort(function (a, b) {
        if (Math.abs(a.top - b.top) > 2) return b.top - a.top;
        return a.left - b.left;
    });
    var lines = [];
    for (var q = 0; q < frames.length; q++) {
        var parts = frames[q].contents.split(/[\r\n\u0003]+/);
        for (var p = 0; p < parts.length; p++) {
            var s = parts[p].replace(/^\s+|\s+$/g, "").replace(/\s+/g, " ");
            if (s.length) lines.push(s);
        }
    }

    var srcAttr = frames[0].textRange.characters[0].characterAttributes;
    var srcFont = srcAttr.textFont;
    var srcColor = srcAttr.fillColor;
    if (!srcColor || srcColor.typename === "NoColor") srcColor = null;
    function makeYellow() {
        if (doc.documentColorSpace === DocumentColorSpace.CMYK) {
            var c = new CMYKColor(); c.cyan = 2; c.magenta = 2; c.yellow = 75; c.black = 0; return c;
        }
        var r = new RGBColor(); r.red = 252; r.green = 238; r.blue = 85; return r;
    }
    function makeBlack() {
        if (doc.documentColorSpace === DocumentColorSpace.CMYK) {
            var c = new CMYKColor(); c.cyan = 0; c.magenta = 0; c.yellow = 0; c.black = 100; return c;
        }
        var r = new RGBColor(); r.red = 0; r.green = 0; r.blue = 0; return r;
    }
    function findFont(names) {
        for (var i = 0; i < names.length; i++) { try { return app.textFonts.getByName(names[i]); } catch (e) {} }
        return null;
    }

    // ------------------------------------------------------------------ dialog
    var dlg = new Window("dialog", "Babalas Rescue – Bottle (no warping)");
    dlg.alignChildren = "fill";
    dlg.add("statictext", undefined, "One resolution per line. Top lines go in the cap, bottom lines in the base.");
    var linesBox = dlg.add("edittext", undefined, lines.join("\n"), { multiline: true, scrolling: true });
    linesBox.preferredSize = [460, 300];
    var splitBox = dlg.add("checkbox", undefined,
        "Automatically split long lines so the text fills the bottle edge to edge");
    splitBox.value = true;
    dlg.add("statictext", undefined, "   (untick to keep my line breaks exactly as typed above)");

    var fg = dlg.add("group");
    fg.add("statictext", undefined, "Century Gothic weight:");
    var weightList = fg.add("dropdownlist", undefined, ["Bold", "Regular"]);
    weightList.selection = 0;
    var lowerBox = dlg.add("checkbox", undefined, "lowercase everything");
    lowerBox.value = true;

    dlg.add("statictext", undefined, "Title under the bottle (leave empty for none):");
    var titleBox = dlg.add("edittext", undefined, "new year's resolutions");
    dlg.add("statictext", undefined, "Subtitle:");
    var subBox = dlg.add("edittext", undefined, "babalas rescue · 2027");

    var cg = dlg.add("group");
    cg.add("statictext", undefined, "Text colour:");
    var colourList = cg.add("dropdownlist", undefined, ["My text colour", "Babalas yellow"]);
    colourList.selection = srcColor ? 0 : 1;
    var silBox = dlg.add("checkbox", undefined, "Put the bottle silhouette behind the text (you can recolour/delete it)");
    silBox.value = false;

    var gb = dlg.add("group"); gb.alignment = "right";
    gb.add("button", undefined, "Cancel", { name: "cancel" });
    gb.add("button", undefined, "Build bottle", { name: "ok" });
    if (dlg.show() !== 1) return;

    var LOWER = lowerBox.value;
    lines = [];
    var raw = linesBox.text.split(/[\r\n]+/);
    for (var r = 0; r < raw.length; r++) {
        var tx = raw[r].replace(/^\s+|\s+$/g, "").replace(/\s+/g, " ");
        if (LOWER) tx = tx.toLowerCase();
        if (tx.length) lines.push(tx);
    }
    if (lines.length < 1) { alert("Please give me at least 1 line."); return; }

    var bold = weightList.selection.index === 0;
    var FONT = bold ? findFont(["CenturyGothic-Bold", "CenturyGothicPro-Bold", "CenturyGothic"])
                    : findFont(["CenturyGothic", "CenturyGothicPro", "CenturyGothic-Bold"]);
    if (!FONT) {
        alert("Century Gothic isn't installed/activated on this computer, so I'll use your text's font (" +
              srcFont.name + ") instead.\n\nTip: activate Century Gothic in Creative Cloud > Fonts, then run me again.");
        FONT = srcFont;
    }
    var COLOR = (colourList.selection.index === 0 && srcColor) ? srcColor : makeYellow();

    // ------------------------------------------------------ artboard + layer
    var maxRight = -1e9, topMost = -1e9;
    for (var a = 0; a < doc.artboards.length; a++) {
        var ar = doc.artboards[a].artboardRect;
        if (ar[2] > maxRight) maxRight = ar[2];
        if (ar[1] > topMost) topMost = ar[1];
    }
    var abL = maxRight + 100, abT = topMost, abW = 1080, abH = 1920;
    doc.artboards.add([abL, abT, abL + abW, abT - abH]).name = "Bottle Fit";
    doc.artboards.setActiveArtboardIndex(doc.artboards.length - 1);
    var layer = doc.layers.add();
    layer.name = LAYER_NAME;

    function styleText(tf, font, size, color) {
        var ca = tf.textRange.characterAttributes;
        ca.textFont = font; ca.size = size; ca.fillColor = color;
        ca.tracking = 0; ca.horizontalScale = 100; ca.verticalScale = 100;
        ca.capitalization = FontCapsOption.NORMALCAPS;
    }
    function inkBounds(tf) {
        var d = tf.duplicate(), g = d.createOutlines(), bb = g.geometricBounds;
        g.remove();
        return bb;                       // [left, top, right, bottom]
    }

    // ------------------------------------- 1. measuring (at 100 pt)
    var widthCache = {};
    function inkWidth(str) {
        if (widthCache.hasOwnProperty(str)) return widthCache[str];
        var t = layer.textFrames.add(); t.contents = str; styleText(t, FONT, 100, COLOR);
        var bb = inkBounds(t); t.remove();
        return (widthCache[str] = bb[2] - bb[0]);
    }
    // every row gets the same height box (tallest letters to lowest tails) so spacing is even
    var ref = layer.textFrames.add(); ref.contents = "bdfhklgjpqy"; styleText(ref, FONT, 100, COLOR);
    var rb = inkBounds(ref), baseY = ref.anchor[1];
    var ASC = rb[1] - baseY, DESC = baseY - rb[3], ROWH = ASC + DESC;
    ref.remove();

    var BH = W * BOTTLE_ASPECT;
    function aspectsOf(rowsTxt) {
        var out = [];
        for (var i = 0; i < rowsTxt.length; i++) out.push(ROWH / inkWidth(rowsTxt[i]));
        return out;
    }

    // ------------------------------------- 2. automatic line breaks
    function bestSplit(str) {
        var w = str.split(" ");
        if (w.length < 2) return null;
        var best = null, bestW = 1e9;
        for (var i = 1; i < w.length; i++) {
            var a1 = w.slice(0, i).join(" "), a2 = w.slice(i).join(" ");
            var m = Math.max(inkWidth(a1), inkWidth(a2));
            if (m < bestW) { bestW = m; best = [a1, a2]; }
        }
        return best;
    }
    var rowsTxt = lines.slice(0);
    if (splitBox.value) {
        var usable = BH * (1 - 2 * PAD), gap0 = W * GAP_RATIO;
        for (var guard = 0; guard < 60; guard++) {
            if (stack(aspectsOf(rowsTxt), BH, gap0, 1).total >= usable) break;
            var bi = -1, bw = -1;
            for (var c = 0; c < rowsTxt.length; c++) {
                if (rowsTxt[c].indexOf(" ") < 0) continue;
                var cw = inkWidth(rowsTxt[c]);
                if (cw > bw) { bw = cw; bi = c; }
            }
            if (bi < 0) break;
            var sp = bestSplit(rowsTxt[bi]);
            var trial = rowsTxt.slice(0, bi).concat(sp, rowsTxt.slice(bi + 1));
            if (stack(aspectsOf(trial), BH, gap0, 1).total > usable * 1.04) break;
            rowsTxt = trial;
        }
    }

    // ------------------------------------- 3. size + place every row
    var res = fit(aspectsOf(rowsTxt), BH);
    var cx = abL + abW / 2;
    var top = abT - Math.max(120, (abH - BH) / 2 - 110);

    if (silBox.value) {                               // silhouette behind the text
        var sil = layer.pathItems.add();
        sil.name = "Bottle silhouette";
        var pts = [], n = HW.length - 1, u;
        for (u = 0; u <= n; u++) pts.push([cx + HW[u] * W, top - (u / n) * BH]);
        for (u = n; u >= 0; u--) pts.push([cx - HW[u] * W, top - (u / n) * BH]);
        sil.setEntirePath(pts);
        sil.closed = true; sil.stroked = false; sil.filled = true; sil.fillColor = makeBlack();
    }

    var grp = layer.groupItems.add();
    grp.name = "Resolutions bottle (straight text)";
    for (var j = 0; j < rowsTxt.length; j++) {
        var row = res.rows[j];
        var t2 = layer.textFrames.add();
        t2.contents = rowsTxt[j];
        var size = Math.min(1296, 100 * row.w / inkWidth(rowsTxt[j]));
        styleText(t2, FONT, size, COLOR);
        var b2 = inkBounds(t2);
        var wantBaseline = top - (row.y + ASC * size / 100);
        t2.translate(cx - (b2[0] + b2[2]) / 2, wantBaseline - t2.anchor[1]);
        t2.move(grp, ElementPlacement.PLACEATEND);
    }

    // ------------------------------------- 4. title + subtitle
    function centredText(str, font, size, topY) {
        if (!str.length) return null;
        var tf2 = layer.textFrames.add();
        tf2.contents = LOWER ? str.toLowerCase() : str;
        styleText(tf2, font, size, COLOR);
        tf2.textRange.paragraphAttributes.justification = Justification.CENTER;
        if (tf2.width > abW - 120) tf2.textRange.characterAttributes.size = size * (abW - 120) / tf2.width;
        tf2.left = cx - tf2.width / 2;
        tf2.top = topY;
        return tf2;
    }
    var regFont = findFont(["CenturyGothic", "CenturyGothicPro"]) || FONT;
    var title = centredText(titleBox.text, FONT, 60, top - BH - 55);
    centredText(subBox.text, regFont, 36, title ? title.top - title.height - 8 : top - BH - 55);

    doc.selection = null;
    var msg = "Done! See the new artboard \"Bottle Fit\".\n\n" +
              "Every line is straight, unwarped live text – double-click any line to edit it.\n" +
              "If you change the wording a lot, run the script again for a fresh fit.";
    if (res.k < 0.97) {
        msg += "\n\nNote: there's a bit too much text to reach the bottle's edges, so the lines were " +
               "narrowed to " + Math.round(res.k * 100) + "% width. For a crisper silhouette, combine " +
               "some short lines or remove a few.";
    }
    alert(msg);
})();
