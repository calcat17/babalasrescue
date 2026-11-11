/*  BottleFit.jsx  —  Babalas Rescue "New Year's Resolutions" bottle, NO warping
 *
 *  Run from Illustrator with your file open:
 *      File > Scripts > Other Script...  > choose BottleFit.jsx
 *
 *  Unlike Envelope Distort, nothing is bent or squashed. Every line stays perfectly
 *  straight, level and centred, with normal-looking letters. Each line is simply sized
 *  so it fills the bottle's width at its height, so the lines together form the bottle.
 *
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
    var W = 380;                 // widest part of the bottle (pt)
    var GAP_RATIO = 0.022;       // space between lines, as a fraction of W
    var MIN_ASPECT = 2.2;        // bottle height / width limits
    var MAX_ASPECT = 3.6;

    // Right half of the bottle outline (same shape as BottleEnvelope.jsx).
    // x = distance from centre as a fraction of full width (0.5 = widest), y = 0 top .. 1 base.
    var BOTTLE = [
        [[0.225, 0.000], [0.228, 0.010], [0.222, 0.020], [0.215, 0.025]],
        [[0.215, 0.025], [0.210, 0.060], [0.215, 0.120], [0.225, 0.150]],
        [[0.225, 0.150], [0.240, 0.220], [0.470, 0.300], [0.480, 0.420]],
        [[0.480, 0.420], [0.490, 0.530], [0.430, 0.680], [0.415, 0.760]],
        [[0.415, 0.760], [0.400, 0.830], [0.500, 0.870], [0.500, 0.930]],
        [[0.500, 0.930], [0.500, 0.975], [0.475, 1.000], [0.440, 1.000]]
    ];

    // ------------------------------------------------------ bottle profile table
    function bez(p0, c1, c2, p1, t) {
        var u = 1 - t;
        return [u*u*u*p0[0] + 3*u*u*t*c1[0] + 3*u*t*t*c2[0] + t*t*t*p1[0],
                u*u*u*p0[1] + 3*u*u*t*c1[1] + 3*u*t*t*c2[1] + t*t*t*p1[1]];
    }
    var PROFILE = [];
    for (var sgi = 0; sgi < BOTTLE.length; sgi++) {
        var sg = BOTTLE[sgi];
        for (var si = 0; si < 120; si++) PROFILE.push(bez(sg[0], sg[1], sg[2], sg[3], si / 119));
    }
    PROFILE.sort(function (a, b) { return a[1] - b[1]; });

    function halfwidth(t) {                 // fraction of full width, at height fraction t
        if (t < 0) t = 0; if (t > 1) t = 1;
        var lo = 0, hi = PROFILE.length - 1;
        while (hi - lo > 1) { var m = (lo + hi) >> 1; if (PROFILE[m][1] <= t) lo = m; else hi = m; }
        var a = PROFILE[lo], b = PROFILE[hi];
        if (b[1] === a[1]) return Math.max(a[0], b[0]);
        return a[0] + (b[0] - a[0]) * (t - a[1]) / (b[1] - a[1]);
    }
    function minHalfwidth(t0, t1) {
        var m = 1;
        for (var i = 0; i <= 20; i++) m = Math.min(m, halfwidth(t0 + (t1 - t0) * i / 20));
        return m;
    }

    // stack lines (each given as ink height/width ratio) into a bottle of height BH
    function stack(aspects, BH, gap, k) {
        var rows = [], y = 0;
        for (var i = 0; i < aspects.length; i++) {
            var w = 2 * halfwidth(y / BH) * W * k, h;
            for (var it = 0; it < 30; it++) {
                h = aspects[i] * w;
                w = 2 * minHalfwidth(y / BH, (y + h) / BH) * W * k;
            }
            h = aspects[i] * w;
            rows.push({ y: y, w: w, h: h });
            y += h + gap;
        }
        return { rows: rows, total: y - gap };
    }

    function fit(aspects) {
        var gap = W * GAP_RATIO, k = 1, lo = 1.5 * W, hi = 6 * W, i, BH;
        for (i = 0; i < 60; i++) {           // find the bottle height the lines fill exactly
            BH = (lo + hi) / 2;
            if (stack(aspects, BH, gap, 1).total > BH) lo = BH; else hi = BH;
        }
        BH = hi;
        if (BH > MAX_ASPECT * W) {            // lots of lines: shrink them a little
            BH = MAX_ASPECT * W; lo = 0.2; hi = 1;
            for (i = 0; i < 60; i++) {
                k = (lo + hi) / 2;
                if (stack(aspects, BH, gap, k).total > BH) hi = k; else lo = k;
            }
            k = lo;
        } else if (BH < MIN_ASPECT * W) {     // few lines: open up the spacing a little
            BH = MIN_ASPECT * W; lo = gap; hi = BH;
            for (i = 0; i < 60; i++) {
                var g = (lo + hi) / 2;
                if (stack(aspects, BH, g, 1).total > BH) hi = g; else lo = g;
            }
            gap = lo;
        }
        return { BH: BH, rows: stack(aspects, BH, gap, k).rows };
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

    // ------------------------------------------------------------------ dialog
    var dlg = new Window("dialog", "Babalas Rescue – Bottle (no warping)");
    dlg.alignChildren = "fill";
    dlg.add("statictext", undefined, "One line = one row. Shortest lines at the TOP (the neck) look best.");
    dlg.add("statictext", undefined, "Tip: split long resolutions over two rows, e.g. \"LEAVE WHEN\" / \"DIE BOKKE ARE DONE\".");
    var linesBox = dlg.add("edittext", undefined, lines.join("\n"), { multiline: true, scrolling: true });
    linesBox.preferredSize = [440, 320];
    dlg.add("statictext", undefined, "Title under the bottle:");
    var titleBox = dlg.add("edittext", undefined, "NEW YEAR'S RESOLUTIONS");
    dlg.add("statictext", undefined, "Subtitle:");
    var subBox = dlg.add("edittext", undefined, "Babalas Rescue · 2027");
    var capsBox = dlg.add("checkbox", undefined, "ALL CAPS (recommended – no g/p/y tails, rows line up cleanly)");
    capsBox.value = true;
    var redBox = dlg.add("checkbox", undefined, "Use red instead of my text colour");
    redBox.value = isBlack(srcColor);
    var guideBox = dlg.add("checkbox", undefined, "Draw a thin bottle outline (guide)");
    guideBox.value = false;
    var gb = dlg.add("group"); gb.alignment = "right";
    gb.add("button", undefined, "Cancel", { name: "cancel" });
    gb.add("button", undefined, "Build bottle", { name: "ok" });
    if (dlg.show() !== 1) return;

    lines = [];
    var raw = linesBox.text.split(/[\r\n]+/);
    for (var r = 0; r < raw.length; r++) {
        var tx = raw[r].replace(/^\s+|\s+$/g, "");
        if (tx.length) lines.push(tx);
    }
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
    doc.artboards.add([abL, abT, abL + abW, abT - abH]).name = "Bottle Fit";
    doc.artboards.setActiveArtboardIndex(doc.artboards.length - 1);
    var layer = doc.layers.add();
    layer.name = LAYER_NAME;

    function inkBounds(tf) {
        var d = tf.duplicate(), g = d.createOutlines(), bb = g.geometricBounds;
        g.remove();
        return bb;                       // [left, top, right, bottom]
    }
    function styleText(tf, font, size, color, caps) {
        var ca = tf.textRange.characterAttributes;
        ca.textFont = font; ca.size = size; ca.fillColor = color;
        ca.tracking = 0; ca.horizontalScale = 100; ca.verticalScale = 100;
        ca.capitalization = caps ? FontCapsOption.ALLCAPS : FontCapsOption.NORMALCAPS;
    }
    function findFont(names, fallback) {
        for (var i = 0; i < names.length; i++) { try { return app.textFonts.getByName(names[i]); } catch (e) {} }
        return fallback;
    }

    // ------------------------------------- 1. measure every line at 100 pt
    var frs = [], aspects = [], inkW100 = [];
    for (var i = 0; i < lines.length; i++) {
        var tf = layer.textFrames.add();
        tf.contents = lines[i];
        styleText(tf, srcFont, 100, COLOR, CAPS);
        var bb = inkBounds(tf);
        frs.push(tf);
        inkW100.push(bb[2] - bb[0]);
        aspects.push((bb[1] - bb[3]) / (bb[2] - bb[0]));
    }

    // ------------------------------------- 2. work out sizes + positions
    var res = fit(aspects), BH = res.BH;
    var cx = abL + abW / 2;
    var top = abT - Math.max(120, (abH - BH) / 2 - 110);

    var grp = layer.groupItems.add();
    grp.name = "Resolutions bottle (straight text)";
    for (var j = 0; j < frs.length; j++) {
        var row = res.rows[j], t = frs[j];
        t.textRange.characterAttributes.size = Math.min(1296, 100 * row.w / inkW100[j]);
        var b2 = inkBounds(t);
        t.translate(cx - (b2[0] + b2[2]) / 2, (top - row.y) - b2[1]);   // centred, exact row top
        t.move(grp, ElementPlacement.PLACEATEND);
    }

    // ------------------------------------- 3. optional outline guide
    if (guideBox.value) {
        var path = layer.pathItems.add();
        path.name = "Bottle outline (guide)";
        var n = BOTTLE.length;
        var anchorAt = function (k) { return k < n ? BOTTLE[k][0] : BOTTLE[n - 1][3]; };
        var P = function (xy, sign) { return [cx + sign * xy[0] * W, top - xy[1] * BH]; };
        var add = function (an, l, rr) {
            var pp = path.pathPoints.add();
            pp.anchor = an; pp.leftDirection = l; pp.rightDirection = rr; pp.pointType = PointType.CORNER;
        };
        for (var u = 0; u <= n; u++) {
            var A = anchorAt(u);
            add(P(A, 1), u > 0 ? P(BOTTLE[u - 1][2], 1) : P(A, 1), u < n ? P(BOTTLE[u][1], 1) : P(A, 1));
        }
        for (var v = n; v >= 0; v--) {
            var B = anchorAt(v);
            add(P(B, -1), v < n ? P(BOTTLE[v][1], -1) : P(B, -1), v > 0 ? P(BOTTLE[v - 1][2], -1) : P(B, -1));
        }
        path.closed = true; path.filled = false; path.stroked = true;
        path.strokeColor = COLOR; path.strokeWidth = 0.5; path.opacity = 40;
    }

    // ------------------------------------- 4. title + subtitle
    function centredText(str, font, size, topY) {
        if (!str.length) return null;
        var tf2 = layer.textFrames.add();
        tf2.contents = str;
        styleText(tf2, font, size, COLOR, false);
        tf2.textRange.paragraphAttributes.justification = Justification.CENTER;
        if (tf2.width > abW - 120) tf2.textRange.characterAttributes.size = size * (abW - 120) / tf2.width;
        tf2.left = cx - tf2.width / 2;
        tf2.top = topY;
        return tf2;
    }
    var titleFont = findFont(["CinzelDecorative-Bold", "Cinzel-Bold", "TrajanPro3-Bold", "TrajanPro-Bold",
                              "MinionPro-Bold", "Georgia-Bold", "TimesNewRomanPS-BoldMT"], srcFont);
    var subFont = findFont(["MinionPro-It", "Georgia-Italic", "TimesNewRomanPS-ItalicMT"], srcFont);
    var title = centredText(titleBox.text, titleFont, 64, top - BH - 60);
    centredText(subBox.text, subFont, 36, title ? title.top - title.height - 6 : top - BH - 60);

    doc.selection = null;
    alert("Done! See the new artboard \"Bottle Fit\".\n\n" +
          "Every line is straight, unwarped live text – double-click any line to edit it.\n" +
          "If you change the wording a lot, just run the script again for a fresh fit.");
})();
