#!/usr/bin/env python3
"""
effects.py - free editing effects for talking-head clips, run by Claude Code or by hand.

Each command adds ONE effect to a video with FFmpeg (and Pillow for the graphics).
Nothing is uploaded anywhere; everything runs on your own computer.

Commands:
  spotlight   dim the background and keep the speaker lit
  orbit       send small thumbnails of the clip around the speaker's head
  glass       place floating frosted-glass panels around the frame
  checklist   put a checklist beside the speaker that ticks off as points land
  timeline    show an edit timeline with a moving playhead
  matchcut    cut between "pages" while one word stays locked in the same spot
  switches    flip phone-style on/off switches under the speaker
  all         render every effect into one folder (a preview sheet, not a suggestion to stack them)

Run:  python3 effects.py <command> input.mp4 -o output.mp4 [options]
      python3 effects.py <command> --help
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:
    sys.exit("Pillow is missing. Install it with:  python3 -m pip install pillow")

for tool in ("ffmpeg", "ffprobe"):
    if shutil.which(tool) is None:
        sys.exit(f"{tool} is missing. Install FFmpeg first (macOS: brew install ffmpeg, Ubuntu: sudo apt install ffmpeg).")

# ---------------------------------------------------------------- helpers

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf",
    "/System/Library/Fonts/SFNS.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "C:/Windows/Fonts/segoeui.ttf",
    "C:/Windows/Fonts/arial.ttf",
]


def font(size, weight="SemiBold"):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            try:
                f = ImageFont.truetype(p, size)
                try:
                    f.set_variation_by_name(weight)
                except Exception:
                    pass
                return f
            except Exception:
                continue
    return ImageFont.load_default()


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,width,height,r_frame_rate:stream_side_data=rotation:format=duration",
         "-of", "json", path], capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    num, den = (v.get("r_frame_rate") or "30/1").split("/")
    fps = float(num) / float(den or 1)
    w, h = int(v["width"]), int(v["height"])
    for sd in v.get("side_data_list", []) or []:
        if abs(int(sd.get("rotation", 0))) in (90, 270):
            w, h = h, w
    has_audio = any(s["codec_type"] == "audio" for s in d["streams"])
    return {"w": w, "h": h, "fps": fps or 30.0, "dur": float(d["format"]["duration"]), "audio": has_audio}


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        sys.stderr.write(p.stderr[-3000:])
        raise SystemExit(f"ffmpeg failed ({p.returncode})")


def encode_args(info):
    a = ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p"]
    a += ["-c:a", "aac", "-b:a", "160k"] if info["audio"] else ["-an"]
    return a + ["-movflags", "+faststart"]


def ease_out(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def parse_times(s, n, dur, start=0.8, end_pad=0.6):
    """Comma list of seconds, or spread n moments evenly across the clip."""
    if s:
        ts = [float(x) for x in s.split(",") if x.strip()]
        if len(ts) < n:
            ts += [ts[-1] + 1.0 * (i + 1) for i in range(n - len(ts))]
        return ts[:n]
    if n == 1:
        return [min(dur * 0.5, start)]
    span = max(0.5, dur - start - end_pad)
    return [start + span * i / (n - 1) for i in range(n)]


def rounded_mask(size, radius):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255)
    return m


def extract_frame(src, t, w, h):
    tmp = tempfile.mktemp(suffix=".png")
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1",
         "-vf", f"scale={w}:{h}", tmp])
    im = Image.open(tmp).convert("RGB")
    im.load()
    os.remove(tmp)
    return im


def finish(args, info):
    print(f"Saved {args.output}")


# ---------------------------------------------------------------- spotlight

def cmd_spotlight(a):
    info = probe(a.input)
    W, H = info["w"], info["h"]
    cx, cy = a.cx * W, a.cy * H
    rx, ry = a.rx * W, a.ry * H
    # soft elliptical mask: white = keep lit, black = dim
    small = (W // 4, H // 4)
    m = Image.new("L", small, 0)
    d = ImageDraw.Draw(m)
    d.ellipse([cx / 4 - rx / 4, cy / 4 - ry / 4, cx / 4 + rx / 4, cy / 4 + ry / 4], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(max(4, a.feather * W / 4))).resize((W, H), Image.BICUBIC)
    tmpdir = tempfile.mkdtemp()
    mask_png = os.path.join(tmpdir, "spot.png")
    m.save(mask_png)
    k = a.dim  # how much of the background brightness remains
    fc = (
        f"[0:v]split=2[base][lit];"
        f"[base]eq=brightness={-(1 - k) * 0.35:.3f}:saturation={0.55 + 0.45 * k:.3f},"
        f"colorchannelmixer=rr={k:.3f}:gg={k:.3f}:bb={k:.3f},gblur=sigma={a.blur}[dim];"
        f"[1:v]format=gray,scale={W}:{H}[m];"
        f"[dim][lit][m]maskedmerge,format=yuv420p[v]"
    )
    run(["ffmpeg", "-v", "error", "-y", "-i", a.input, "-loop", "1", "-i", mask_png,
         "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", "-shortest"] + encode_args(info) + [a.output])
    shutil.rmtree(tmpdir, ignore_errors=True)
    finish(a, info)


# ---------------------------------------------------------------- orbit

def cmd_orbit(a):
    info = probe(a.input)
    W, H, dur = info["w"], info["h"], info["dur"]
    n = a.count
    tw = int(W * a.size)
    th = int(tw * 16 / 9) if a.portrait_thumbs else int(tw * 9 / 16)
    tmpdir = tempfile.mkdtemp()
    thumbs = []
    pad = max(4, tw // 22)
    radius = max(8, tw // 9)
    for i in range(n):
        t = dur * (i + 0.5) / n
        fr = extract_frame(a.input, t, tw, th)
        card = Image.new("RGBA", (tw + 2 * pad, th + 2 * pad), (0, 0, 0, 0))
        shadow = Image.new("RGBA", card.size, (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle([pad // 2, pad, card.size[0] - pad // 2, card.size[1]],
                                                 radius=radius, fill=(0, 0, 0, 110))
        shadow = shadow.filter(ImageFilter.GaussianBlur(pad))
        card.alpha_composite(shadow)
        frame = Image.new("RGBA", (tw + 2 * pad, th + 2 * pad), (0, 0, 0, 0))
        ImageDraw.Draw(frame).rounded_rectangle([0, 0, tw + 2 * pad - 1, th + 2 * pad - 1], radius=radius + pad // 2,
                                                fill=(250, 249, 245, 255))
        inner = fr.convert("RGBA")
        inner.putalpha(rounded_mask((tw, th), radius))
        frame.alpha_composite(inner, (pad, pad))
        card.alpha_composite(frame)
        p = os.path.join(tmpdir, f"thumb{i}.png")
        card.save(p)
        thumbs.append(p)

    cx, cy = a.cx * W, a.cy * H
    rx, ry = a.rx * W, a.ry * H
    cw, ch = thumbs and Image.open(thumbs[0]).size
    inputs = ["-i", a.input]
    for p in thumbs:
        inputs += ["-loop", "1", "-i", p]
    parts = []
    prev = "[0:v]"
    period = a.period
    for i in range(n):
        ph = 2 * math.pi * i / n
        ang = f"(2*PI*t/{period}+{ph:.4f})"
        x = f"{cx:.1f}+{rx:.1f}*cos({ang})-{cw / 2:.1f}"
        y = f"{cy:.1f}+{ry:.1f}*sin({ang})-{ch / 2:.1f}"
        # behind the head while passing the top half of the orbit, in front while passing the bottom
        behind = f"lt(sin({ang}),0)" if a.behind else "0"
        out = f"[o{i}]"
        parts.append(f"{prev}[{i + 1}:v]overlay=x='{x}':y='{y}':enable='1-({behind})':shortest=1{out}")
        prev = out
    parts.append(f"{prev}format=yuv420p[v]")
    run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(parts),
         "-map", "[v]", "-map", "0:a?", "-t", f"{dur:.3f}"] + encode_args(info) + [a.output])
    shutil.rmtree(tmpdir, ignore_errors=True)
    finish(a, info)


# ---------------------------------------------------------------- glass widgets

def glass_panel(base, box, radius, title, value, sub, scale):
    """Frosted panel: blur what's behind, add a light tint, hairline border, text."""
    x0, y0, x1, y1 = box
    region = base.crop(box).filter(ImageFilter.GaussianBlur(int(18 * scale)))
    tint = Image.new("RGBA", region.size, (255, 255, 255, 120))
    panel = region.convert("RGBA")
    panel.alpha_composite(tint)
    mask = rounded_mask(region.size, radius)
    shadow = Image.new("RGBA", base.size, (0, 0, 0, 0))
    sh = Image.new("RGBA", region.size, (0, 0, 0, 90))
    shadow.paste(sh, (x0, y0 + int(10 * scale)), mask)
    shadow = shadow.filter(ImageFilter.GaussianBlur(int(16 * scale)))
    base.alpha_composite(shadow)
    base.paste(panel, (x0, y0), mask)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([x0, y0, x1 - 1, y1 - 1], radius=radius, outline=(255, 255, 255, 190), width=max(1, int(2 * scale)))
    px = x0 + int(26 * scale)
    d.text((px, y0 + int(20 * scale)), title.upper(), font=font(int(20 * scale), "SemiBold"), fill=(60, 58, 54, 230))
    d.text((px, y0 + int(48 * scale)), value, font=font(int(46 * scale), "Bold"), fill=(20, 20, 22, 255))
    if sub:
        d.text((px, y1 - int(40 * scale)), sub, font=font(int(20 * scale), "Medium"), fill=(80, 78, 74, 230))


def cmd_glass(a):
    info = probe(a.input)
    W, H, fps, dur = info["w"], info["h"], info["fps"], info["dur"]
    scale = W / 1080
    widgets = []
    for w in a.widgets.split("|"):
        bits = [b.strip() for b in w.split(";")]
        widgets.append((bits[0], bits[1] if len(bits) > 1 else "", bits[2] if len(bits) > 2 else ""))
    widgets = widgets[:3]
    # panels sit in the corners, away from the face
    pw, ph = int(W * 0.40), int(H * 0.13)
    spots = [
        (int(W * 0.05), int(H * 0.08)),
        (W - pw - int(W * 0.05), int(H * 0.24)),
        (int(W * 0.05), int(H * 0.74)),
    ]
    tmpdir = tempfile.mkdtemp()
    nfr = int(math.ceil(dur * fps))
    # pre-render each widget's still panel from a representative frame, then fade/slide it in over time
    panels = []
    for i, (t, v, s) in enumerate(widgets):
        at = parse_times(a.at, len(widgets), dur)[i]
        fr = extract_frame(a.input, min(at + 0.3, dur - 0.05), W, H).convert("RGBA")
        x, y = spots[i]
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        layer = fr.copy()
        glass_panel(layer, (x, y, x + pw, y + ph), int(28 * scale), t, v, s, scale)
        # keep only the panel area (plus its shadow) so the rest of the frame stays untouched
        m =  int(40 * scale)
        crop_box = (max(0, x - m), max(0, y - m), min(W, x + pw + m), min(H, y + ph + m))
        piece = layer.crop(crop_box)
        orig = fr.crop(crop_box)
        # alpha = difference from original, dilated, so shadow is kept
        from PIL import ImageChops
        d = ImageChops.difference(piece.convert("RGB"), orig.convert("RGB"))
        dr, dg, db = d.split()
        dmax = ImageChops.lighter(ImageChops.lighter(dr, dg), db)
        alpha = dmax.point(lambda q: 255 if q > 6 else 0).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3))
        piece.putalpha(alpha)
        panels.append((piece, crop_box, at))

    for f in range(nfr):
        t = f / fps
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for piece, (x0, y0, x1, y1), at in panels:
            if t < at:
                continue
            p = ease_out((t - at) / 0.45)
            pc = piece.copy()
            al = pc.getchannel("A").point(lambda q: int(q * p))
            pc.putalpha(al)
            img.alpha_composite(pc, (x0, y0 + int((1 - p) * 30 * scale)))
        img.save(os.path.join(tmpdir, f"f{f:05d}.png"))
    overlay_sequence(a, info, tmpdir, fps)
    shutil.rmtree(tmpdir, ignore_errors=True)
    finish(a, info)


def overlay_sequence(a, info, tmpdir, fps):
    run(["ffmpeg", "-v", "error", "-y", "-i", a.input, "-framerate", f"{fps:.4f}",
         "-i", os.path.join(tmpdir, "f%05d.png"),
         "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto:shortest=1,format=yuv420p[v]",
         "-map", "[v]", "-map", "0:a?"] + encode_args(info) + [a.output])


# ---------------------------------------------------------------- checklist

def cmd_checklist(a):
    info = probe(a.input)
    W, H, fps, dur = info["w"], info["h"], info["fps"], info["dur"]
    s = W / 1080
    items = [x.strip() for x in a.items.split("|") if x.strip()][:6]
    ticks = parse_times(a.at, len(items), dur, start=1.2)
    fnt = font(int(34 * s), "SemiBold")
    title_f = font(int(22 * s), "SemiBold")
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    text_w = max(tmp.textlength(x, font=fnt) for x in items)
    row_h = int(64 * s)
    pw = int(min(W * 0.62, text_w + 130 * s))
    ph = int(row_h * len(items) + 80 * s)
    side_right = a.side == "right"
    px0 = W - pw - int(W * 0.05) if side_right else int(W * 0.05)
    py0 = int(H * a.y)
    tmpdir = tempfile.mkdtemp()
    nfr = int(math.ceil(dur * fps))
    for f in range(nfr):
        t = f / fps
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        appear = ease_out(t / 0.4)
        card = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=int(26 * s), fill=(250, 249, 245, 236),
                            outline=(20, 20, 22, 20), width=max(1, int(2 * s)))
        d.text((int(30 * s), int(24 * s)), a.title.upper(), font=title_f, fill=(140, 138, 132, 255))
        for i, item in enumerate(items):
            cy = int(70 * s + row_h * i + row_h / 2)
            r = int(19 * s)
            bx = int(30 * s)
            done = t >= ticks[i]
            prog = ease_out((t - ticks[i]) / 0.3) if done else 0
            d.ellipse([bx, cy - r, bx + 2 * r, cy + r], outline=(150, 148, 142, 255), width=max(2, int(3 * s)))
            if prog > 0:
                rr = int(r * prog)
                d.ellipse([bx + r - rr, cy - rr, bx + r + rr, cy + rr], fill=(28, 28, 30, 255))
                if prog > 0.6:
                    k = (prog - 0.6) / 0.4
                    p1 = (bx + 0.55 * r, cy + 0.05 * r)
                    p2 = (bx + 0.9 * r, cy + 0.4 * r)
                    p3 = (bx + 1.5 * r, cy - 0.4 * r)
                    lw = max(2, int(4 * s))
                    d.line([p1, p2], fill=(250, 249, 245, 255), width=lw)
                    if k > 0.3:
                        kk = (k - 0.3) / 0.7
                        d.line([p2, (p2[0] + (p3[0] - p2[0]) * kk, p2[1] + (p3[1] - p2[1]) * kk)],
                               fill=(250, 249, 245, 255), width=lw)
            col = (120, 118, 112, 255) if prog > 0.9 else (20, 20, 22, 255)
            tx = bx + 2 * r + int(22 * s)
            d.text((tx, cy), item, font=fnt, fill=col, anchor="lm")
            if prog > 0.9:
                tw = d.textlength(item, font=fnt)
                d.line([tx, cy, tx + tw, cy], fill=(120, 118, 112, 255), width=max(1, int(2 * s)))
        if appear < 1:
            card.putalpha(card.getchannel("A").point(lambda q: int(q * appear)))
        img.alpha_composite(card, (px0 + int((1 - appear) * (40 * s) * (1 if side_right else -1)), py0))
        img.save(os.path.join(tmpdir, f"f{f:05d}.png"))
    overlay_sequence(a, info, tmpdir, fps)
    shutil.rmtree(tmpdir, ignore_errors=True)
    finish(a, info)


# ---------------------------------------------------------------- timeline

def cmd_timeline(a):
    info = probe(a.input)
    W, H, fps, dur = info["w"], info["h"], info["fps"], info["dur"]
    s = W / 1080
    labels = [x.strip() for x in a.clips.split("|") if x.strip()]
    weights = [float(x) for x in a.weights.split(",")] if a.weights else [1.0] * len(labels)
    if len(weights) != len(labels):
        weights = [1.0] * len(labels)
    tmpdir = tempfile.mkdtemp()
    nfr = int(math.ceil(dur * fps))
    x0, x1 = int(W * 0.06), int(W * 0.94)
    top = int(H * a.y)
    track_h = int(70 * s)
    gap = int(6 * s)
    total = sum(weights)
    palette = [(38, 38, 42), (70, 68, 64), (120, 112, 98), (52, 56, 64), (92, 86, 78), (30, 30, 34)]
    lf = font(int(22 * s), "SemiBold")
    tf = font(int(22 * s), "Medium")
    for f in range(nfr):
        t = f / fps
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        panel_top = top - int(56 * s)
        panel_bot = top + track_h + int(26 * s)
        panel = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        pd = ImageDraw.Draw(panel)
        pd.rounded_rectangle([x0 - int(20 * s), panel_top, x1 + int(20 * s), panel_bot], radius=int(24 * s),
                             fill=(18, 18, 20, 215))
        img.alpha_composite(panel)
        d = ImageDraw.Draw(img)
        # ruler
        for k in range(0, 11):
            rx = x0 + (x1 - x0) * k / 10
            d.line([rx, panel_top + int(16 * s), rx, panel_top + int(28 * s)], fill=(160, 158, 152, 255), width=max(1, int(2 * s)))
        secs = dur * (t / dur)
        d.text((x1, panel_top + int(22 * s)), f"{int(secs // 60):02d}:{secs % 60:04.1f}", font=tf, fill=(220, 218, 212, 255), anchor="rm")
        d.text((x0, panel_top + int(22 * s)), a.title.upper(), font=tf, fill=(160, 158, 152, 255), anchor="lm")
        cx = x0
        for i, lab in enumerate(labels):
            wseg = (x1 - x0) * weights[i] / total
            col = palette[i % len(palette)]
            d.rounded_rectangle([cx + gap / 2, top, cx + wseg - gap / 2, top + track_h], radius=int(10 * s), fill=col + (255,))
            if wseg > d.textlength(lab, font=lf) + 24 * s:
                d.text((cx + int(16 * s), top + track_h / 2), lab, font=lf, fill=(245, 243, 238, 255), anchor="lm")
            cx += wseg
        ph = x0 + (x1 - x0) * min(1.0, t / dur)
        d.line([ph, panel_top + int(10 * s), ph, panel_bot - int(10 * s)], fill=(232, 196, 120, 255), width=max(2, int(4 * s)))
        hs = int(11 * s)
        d.polygon([(ph - hs, panel_top + int(6 * s)), (ph + hs, panel_top + int(6 * s)), (ph, panel_top + int(6 * s) + hs * 1.3)],
                  fill=(232, 196, 120, 255))
        img.save(os.path.join(tmpdir, f"f{f:05d}.png"))
    overlay_sequence(a, info, tmpdir, fps)
    shutil.rmtree(tmpdir, ignore_errors=True)
    finish(a, info)


# ---------------------------------------------------------------- match cut

PAGES = [
    {"bg": (245, 243, 238), "ink": (20, 20, 22), "muted": (140, 138, 132)},
    {"bg": (20, 20, 22), "ink": (250, 249, 245), "muted": (150, 148, 142)},
    {"bg": (232, 226, 214), "ink": (32, 30, 28), "muted": (130, 124, 112)},
    {"bg": (255, 255, 255), "ink": (20, 20, 22), "muted": (150, 148, 142)},
    {"bg": (44, 42, 40), "ink": (245, 240, 230), "muted": (160, 154, 144)},
]


def cmd_matchcut(a):
    info = probe(a.input)
    W, H, fps, dur = info["w"], info["h"], info["fps"], info["dur"]
    s = W / 1080
    heads = [x.strip() for x in a.pages.split("|") if x.strip()]
    n = len(heads)
    cuts = parse_times(a.at, n, dur, start=0.0, end_pad=0.0)
    cuts[0] = 0.0
    tmpdir = tempfile.mkdtemp()
    nfr = int(math.ceil(dur * fps))
    word_f = font(int(a.word_size * s), "Bold")
    head_f = font(int(54 * s), "Bold")
    small_f = font(int(24 * s), "SemiBold")
    body_f = font(int(28 * s), "Medium")
    lines = [x.strip() for x in a.lines.split("|")] if a.lines else []
    wy = a.word_y * H
    for f in range(nfr):
        t = f / fps
        idx = max(i for i, c in enumerate(cuts) if t >= c)
        pg = PAGES[idx % len(PAGES)]
        img = Image.new("RGBA", (W, H), pg["bg"] + (255,))
        d = ImageDraw.Draw(img)
        # page furniture changes on every cut
        d.text((int(W * 0.07), int(H * 0.06)), f"{idx + 1:02d} / {n:02d}", font=small_f, fill=pg["muted"] + (255,))
        d.text((int(W * 0.93), int(H * 0.06)), a.label.upper(), font=small_f, fill=pg["muted"] + (255,), anchor="ra")
        d.line([int(W * 0.07), int(H * 0.095), int(W * 0.93), int(H * 0.095)], fill=pg["muted"] + (255,), width=max(1, int(2 * s)))
        d.text((W / 2, int(H * 0.20)), heads[idx], font=head_f, fill=pg["ink"] + (255,), anchor="mm")
        # faux body text lines, different lengths per page, so each page reads as a different page
        ly = int(H * 0.66)
        for k in range(5):
            frac = 0.55 + 0.3 * ((k * 7 + idx * 3) % 5) / 5
            d.rounded_rectangle([int(W * 0.12), ly, int(W * 0.12 + W * 0.76 * frac), ly + int(14 * s)],
                                radius=int(7 * s), fill=pg["muted"] + (90,))
            ly += int(40 * s)
        if idx < len(lines) and lines[idx]:
            d.text((W / 2, int(H * 0.90)), lines[idx], font=body_f, fill=pg["ink"] + (255,), anchor="mm")
        # the locked word: same position, same size, on every page
        d.text((W / 2, wy), a.word, font=word_f, fill=pg["ink"] + (255,), anchor="mm")
        img.convert("RGB").save(os.path.join(tmpdir, f"f{f:05d}.png"))
    run(["ffmpeg", "-v", "error", "-y", "-framerate", f"{fps:.4f}", "-i", os.path.join(tmpdir, "f%05d.png"),
         "-i", a.input, "-map", "0:v", "-map", "1:a?", "-t", f"{dur:.3f}", "-r", f"{fps:.4f}"]
        + encode_args(info) + [a.output])
    shutil.rmtree(tmpdir, ignore_errors=True)
    finish(a, info)


# ---------------------------------------------------------------- phone-style switches

def cmd_switches(a):
    info = probe(a.input)
    W, H, fps, dur = info["w"], info["h"], info["fps"], info["dur"]
    s = W / 1080
    labels = [x.strip() for x in a.labels.split("|") if x.strip()][:4]
    flips = parse_times(a.at, len(labels), dur, start=1.0)
    n = len(labels)
    row_h = int(96 * s)
    pw = int(W * 0.62)
    ph = row_h * n + int(20 * s)
    px0 = (W - pw) // 2
    py0 = int(H * a.y)
    lf = font(int(34 * s), "Medium")
    tmpdir = tempfile.mkdtemp()
    nfr = int(math.ceil(dur * fps))
    for f in range(nfr):
        t = f / fps
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        appear = ease_out(t / 0.4)
        card = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=int(28 * s), fill=(250, 249, 245, 240),
                            outline=(20, 20, 22, 22), width=max(1, int(2 * s)))
        for i, lab in enumerate(labels):
            cy = int(10 * s + row_h * i + row_h / 2)
            if i:
                d.line([int(30 * s), int(10 * s + row_h * i), pw - int(30 * s), int(10 * s + row_h * i)],
                       fill=(20, 20, 22, 25), width=max(1, int(2 * s)))
            d.text((int(34 * s), cy), lab, font=lf, fill=(20, 20, 22, 255), anchor="lm")
            sw, sh = int(104 * s), int(60 * s)
            sx1 = pw - int(34 * s)
            sx0 = sx1 - sw
            p = ease_out((t - flips[i]) / 0.28) if t >= flips[i] else 0.0
            off, on = (214, 212, 206), (52, 160, 92)
            col = tuple(int(off[k] + (on[k] - off[k]) * p) for k in range(3))
            d.rounded_rectangle([sx0, cy - sh / 2, sx1, cy + sh / 2], radius=sh // 2, fill=col + (255,))
            kr = sh / 2 - int(5 * s)
            kx_off = sx0 + sh / 2
            kx_on = sx1 - sh / 2
            kx = kx_off + (kx_on - kx_off) * p
            d.ellipse([kx - kr, cy - kr + int(2 * s), kx + kr, cy + kr + int(2 * s)], fill=(0, 0, 0, 40))
            d.ellipse([kx - kr, cy - kr, kx + kr, cy + kr], fill=(255, 255, 255, 255))
        if appear < 1:
            card.putalpha(card.getchannel("A").point(lambda q: int(q * appear)))
        img.alpha_composite(card, (px0, py0 + int((1 - appear) * 30 * s)))
        img.save(os.path.join(tmpdir, f"f{f:05d}.png"))
    overlay_sequence(a, info, tmpdir, fps)
    shutil.rmtree(tmpdir, ignore_errors=True)
    finish(a, info)


# ---------------------------------------------------------------- all

def cmd_all(a):
    os.makedirs(a.outdir, exist_ok=True)
    base = [sys.executable, os.path.abspath(__file__)]
    jobs = {
        "spotlight": [],
        "orbit": [],
        "glass": [],
        "checklist": [],
        "timeline": [],
        "matchcut": ["--word", a.word],
        "switches": [],
    }
    for name, extra in jobs.items():
        out = os.path.join(a.outdir, f"{name}.mp4")
        subprocess.run(base + [name, a.input, "-o", out] + extra, check=True)


# ---------------------------------------------------------------- CLI

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("input")
        p.add_argument("-o", "--output", required=True)

    p = sub.add_parser("spotlight", help="dim the background, keep the speaker lit")
    common(p)
    p.add_argument("--cx", type=float, default=0.5, help="spotlight center x, 0-1 of width")
    p.add_argument("--cy", type=float, default=0.40, help="spotlight center y, 0-1 of height")
    p.add_argument("--rx", type=float, default=0.42, help="spotlight radius x")
    p.add_argument("--ry", type=float, default=0.36, help="spotlight radius y")
    p.add_argument("--dim", type=float, default=0.38, help="background brightness kept, 0-1")
    p.add_argument("--blur", type=float, default=6, help="background blur sigma")
    p.add_argument("--feather", type=float, default=0.10, help="edge softness")
    p.set_defaults(fn=cmd_spotlight)

    p = sub.add_parser("orbit", help="thumbnails circling the speaker's head")
    common(p)
    p.add_argument("--count", type=int, default=6)
    p.add_argument("--size", type=float, default=0.17, help="thumbnail width, fraction of frame width")
    p.add_argument("--cx", type=float, default=0.5)
    p.add_argument("--cy", type=float, default=0.36)
    p.add_argument("--rx", type=float, default=0.36)
    p.add_argument("--ry", type=float, default=0.13)
    p.add_argument("--period", type=float, default=8.0, help="seconds per full turn")
    p.add_argument("--portrait-thumbs", action="store_true", help="tall thumbnails instead of wide")
    p.add_argument("--behind", action="store_true", help=argparse.SUPPRESS)
    p.set_defaults(fn=cmd_orbit)

    p = sub.add_parser("glass", help="floating frosted-glass panels")
    common(p)
    p.add_argument("--widgets", default="Step;01;Plan the shot|Focus;02;Say the hook|Result;03;Post it",
                   help='up to 3 panels: "title;big text;small text|title;big text;small text"')
    p.add_argument("--at", default="", help="seconds when each panel appears, e.g. 0.5,2,3.5")
    p.set_defaults(fn=cmd_glass)

    p = sub.add_parser("checklist", help="checklist beside the speaker that ticks off")
    common(p)
    p.add_argument("--items", default="Pick one idea|Write the hook|Film it|Post it")
    p.add_argument("--at", default="", help="seconds when each item ticks, e.g. 1.5,3,4.5,6")
    p.add_argument("--title", default="Checklist")
    p.add_argument("--side", choices=["left", "right"], default="right")
    p.add_argument("--y", type=float, default=0.56, help="top of the card, 0-1 of height")
    p.set_defaults(fn=cmd_checklist)

    p = sub.add_parser("timeline", help="edit timeline with a moving playhead")
    common(p)
    p.add_argument("--clips", default="Hook|Problem|Demo|Result|CTA")
    p.add_argument("--weights", default="", help="relative clip lengths, e.g. 1,2,3,2,1")
    p.add_argument("--title", default="Timeline")
    p.add_argument("--y", type=float, default=0.80, help="top of the track, 0-1 of height")
    p.set_defaults(fn=cmd_timeline)

    p = sub.add_parser("matchcut", help="cut between pages with one word locked in place")
    p.add_argument("input", help="used for duration, size, fps and audio")
    p.add_argument("-o", "--output", required=True)
    p.add_argument("--word", required=True, help="the word that stays locked")
    p.add_argument("--pages", default="Start here|Then this|Now this|Done", help="page headings separated by |")
    p.add_argument("--lines", default="", help="optional caption per page, separated by |")
    p.add_argument("--label", default="Notes")
    p.add_argument("--at", default="", help="seconds of each page cut, e.g. 0,2,4,6")
    p.add_argument("--word-y", type=float, default=0.46)
    p.add_argument("--word-size", type=int, default=150)
    p.set_defaults(fn=cmd_matchcut)

    p = sub.add_parser("switches", help="phone-style on/off switches under the speaker")
    common(p)
    p.add_argument("--labels", default="Captions|B-roll|Music")
    p.add_argument("--at", default="", help="seconds when each switch turns on")
    p.add_argument("--y", type=float, default=0.70)
    p.set_defaults(fn=cmd_switches)

    p = sub.add_parser("all", help="render every effect into a folder")
    p.add_argument("input")
    p.add_argument("--outdir", default="effects-preview")
    p.add_argument("--word", default="FOCUS")
    p.set_defaults(fn=cmd_all)

    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
