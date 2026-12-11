"""Shared poster sheet for the Hitai isometric studies.

A poster, not a diagram: the scene runs to the edges, the title is big and
sits on the image, the sheet is a colour field, and the small print is one
line at the foot. Every `hitai_*.py` tool builds its scene and hands it to
`sheet()`; `--notes` on a tool brings the callouts and legends back for a
working version.
"""
SANS = "Archivo,sans-serif"
MONO = "'IBM Plex Mono',monospace"

W_POSTER, H_POSTER = 1080, 1440
W_MOTION, H_MOTION = 1080, 1920


def title_size(lines, cap=200, width=W_POSTER - 96):
    """Archivo Black is wide: about 0.74 em per capital. Size to the longest line."""
    longest = max(len(l) for l in lines)
    return min(cap, width / (0.74 * longest))


def sheet(inner, bbox, motion, *, bg, fg, title=None, small="", num="", fill=1.2, ax=0.5, ay=0.58,
          motion_css="", page_title="Hitai Studio", title_cap=200, title_at="top", accent=None):
    """Return the HTML for one poster or reel.

    inner, bbox: the scene's SVG and its (x0, y0, x1, y1) in scene units.
    fill: scene width as a fraction of the sheet width (over 1 bleeds off the edges).
    ax, ay: where the scene's centre sits on the sheet, as fractions of W and H.
    title: list of lines, or None when the name is in the picture.
    small: the one line of small print; num: the study number, top right.
    """
    W, H = (W_MOTION, H_MOTION) if motion else (W_POSTER, H_POSTER)
    x0, y0, x1, y1 = bbox
    scale = fill * W / (x1 - x0)
    tx = ax * W - (x0 + x1) / 2 * scale
    ty = ay * H - (y0 + y1) / 2 * scale
    accent = accent or fg
    head = ""
    if title:
        size = title_size(title, title_cap)
        top = 96 if motion else 44
        pos = f"top:{top}px" if title_at == "top" else f"bottom:{(160 if motion else 120)}px"
        head = f'<div class="title" style="{pos};font-size:{size:.0f}px">{"<br>".join(title)}</div>'
    numdiv = f'<div class="num">{num}</div>' if num else ""
    foot = (f'<div class="foot"><span>HITAI STUDIO · NEW YORK · 2026{(" · " + small) if small else ""}</span><span>DRAFT</span></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{page_title} {'motion' if motion else 'poster'}</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;700&display=swap');
html,body{{margin:0;background:{bg}}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;color:{fg}}}
svg{{position:absolute;inset:0}}
.title{{position:absolute;left:44px;right:44px;font-family:'Archivo Black',{SANS};line-height:.9;letter-spacing:-.03em;color:{fg};white-space:nowrap}}
.num{{position:absolute;right:48px;top:{104 if motion else 52}px;font-family:{MONO};font-size:26px;font-weight:700;color:{accent};letter-spacing:.04em}}
.foot{{position:absolute;left:48px;right:48px;bottom:{(88 if motion else 40)}px;display:flex;justify-content:space-between;font-family:{MONO};font-size:18px;letter-spacing:.03em;color:{fg};white-space:nowrap;gap:32px}}
.foot span:first-child{{overflow:hidden;text-overflow:ellipsis;min-width:0}}
{motion_css if motion else ""}
</style></head><body>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<g transform="translate({tx:.1f},{ty:.1f}) scale({scale:.4f})">{inner}</g>
</svg>{head}{numdiv}{foot}</body></html>"""
