import math, cairocffi as cairo

W, H = 1080, 1350

def hexrgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

GREEN = hexrgb('#0F5C3A')
YELLOW = hexrgb('#FFC83D')
CREAM = hexrgb('#FFF6DC')

def kiwi(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*col)
    c.save(); c.rotate(math.radians(-10)); c.scale(1.0, 0.8)
    c.arc(10, 0, 75, 0, 2 * math.pi); c.restore(); c.fill()
    c.arc(-52, -16, 28, 0, 2 * math.pi); c.fill()
    c.move_to(-60, -42); c.curve_to(-30, -50, -10, -45, 10, -40)
    c.line_to(10, 30); c.line_to(-60, 8); c.close_path(); c.fill()
    c.arc(-36, -4, 34, 0, 2 * math.pi); c.fill()
    p0, p1, p2, p3 = (-74, -18), (-110, -10), (-138, 18), (-152, 60)
    def bez(t):
        u = 1 - t
        return (u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1])
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(40):
        a, b = bez(i / 40), bez((i + 1) / 40)
        c.set_line_width(11 - 7 * i / 40); c.move_to(*a); c.line_to(*b); c.stroke()
    for lx in (-5, 25):
        c.set_line_width(11); c.move_to(lx, 45); c.line_to(lx - 6, 92); c.stroke()
        c.set_line_width(7)
        for dx in (-20, 0, 14):
            c.move_to(lx - 6, 92); c.line_to(lx - 6 + dx, 100); c.stroke()
    c.restore()

def font(c, face, size, bold=False):
    c.select_font_face(face, cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)

def wrap(c, text, maxw):
    lines, cur = [], ''
    for word in text.split():
        trial = (cur + ' ' + word).strip()
        if c.text_extents(trial)[4] <= maxw:
            cur = trial
        else:
            lines.append(cur); cur = word
    if cur:
        lines.append(cur)
    return lines

def draw_lines(c, lines, x, y, lh):
    for ln in lines:
        c.move_to(x, y); c.show_text(ln); y += lh
    return y

def post(fn, scheme, tag, hero, hero_note, headline, body, source):
    bg, fg, accent = (GREEN, CREAM, YELLOW) if scheme == 'green' else (YELLOW, GREEN, GREEN)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    c.set_source_rgb(*bg); c.paint()
    M = 90

    # header: kiwi + brand
    kiwi(c, M + 62, 118, 0.42, fg)
    font(c, 'Archivo Black', 34); c.set_source_rgb(*fg)
    c.move_to(M + 112, 132); c.show_text('GOOD AS NZ')

    # tag chip
    font(c, 'Archivo Black', 24)
    tw = c.text_extents(tag)[4]
    cw, ch = tw + 48, 50
    x0, y0 = W - M - cw, 92
    c.set_source_rgb(*accent)
    r = ch / 2
    c.new_sub_path()
    c.arc(x0 + r, y0 + r, r, math.pi / 2, 3 * math.pi / 2)
    c.arc(x0 + cw - r, y0 + r, r, -math.pi / 2, math.pi / 2)
    c.close_path(); c.fill()
    c.set_source_rgb(*bg); c.move_to(x0 + 24, y0 + 35); c.show_text(tag)

    # hero number
    y = 550
    font(c, 'Archivo Black', 250)
    while c.text_extents(hero)[4] > W - 2 * M:
        c.set_font_size(c.get_font_matrix().xx - 10)
    c.set_source_rgb(*accent); c.move_to(M - 8, y); c.show_text(hero)

    # note under hero
    y += 62
    font(c, 'Fira Sans', 34, bold=True); c.set_source_rgb(*fg)
    y = draw_lines(c, wrap(c, hero_note, W - 2 * M), M, y, 44)

    # divider
    y += 26
    c.set_source_rgb(*accent); c.rectangle(M, y, 90, 8); c.fill()
    y += 92

    # headline
    font(c, 'Archivo Black', 64); c.set_source_rgb(*fg)
    y = draw_lines(c, wrap(c, headline, W - 2 * M), M, y, 76)

    # body
    y += 20
    font(c, 'Fira Sans', 38); c.set_source_rgb(*fg)
    draw_lines(c, wrap(c, body, W - 2 * M), M, y, 54)

    # footer
    font(c, 'Fira Sans', 26); c.set_source_rgb(*fg)
    c.move_to(M, H - 80); c.show_text('Source: ' + source)
    font(c, 'Fira Sans', 26, bold=True)
    handle = '@goodasnz'
    c.move_to(W - M - c.text_extents(handle)[4], H - 80); c.show_text(handle)

    s.write_to_png(fn)

def people_post(fn, scheme, tag, headline, body, quote, who, source):
    bg, fg, accent = (GREEN, CREAM, YELLOW) if scheme == 'green' else (YELLOW, GREEN, GREEN)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    c.set_source_rgb(*bg); c.paint()
    M = 90
    kiwi(c, M + 62, 118, 0.42, fg)
    font(c, 'Archivo Black', 34); c.set_source_rgb(*fg)
    c.move_to(M + 112, 132); c.show_text('GOOD AS NZ')
    font(c, 'Archivo Black', 24)
    tw = c.text_extents(tag)[4]
    cw, ch = tw + 48, 50
    x0, y0 = W - M - cw, 92
    c.set_source_rgb(*accent); r = ch / 2
    c.new_sub_path()
    c.arc(x0 + r, y0 + r, r, math.pi / 2, 3 * math.pi / 2)
    c.arc(x0 + cw - r, y0 + r, r, -math.pi / 2, math.pi / 2)
    c.close_path(); c.fill()
    c.set_source_rgb(*bg); c.move_to(x0 + 24, y0 + 35); c.show_text(tag)

    # headline, big
    font(c, 'Archivo Black', 86); c.set_source_rgb(*accent)
    hl = wrap(c, headline, W - 2 * M)
    y = 330 + (3 - len(hl)) * 80
    y = draw_lines(c, hl, M, y, 98)

    # body
    y += 24
    font(c, 'Fira Sans', 37); c.set_source_rgb(*fg)
    y = draw_lines(c, wrap(c, body, W - 2 * M), M, y, 52)

    # quote block
    y += 50
    c.set_source_rgb(*accent); c.rectangle(M, y - 10, 8, 10)  # placeholder, replaced below
    qx = M + 40
    font(c, 'Fira Sans', 42, bold=True)
    c.select_font_face('Fira Sans', cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(42)
    qlines = wrap(c, '\u201c' + quote + '\u201d', W - M - qx)
    top = y - 40
    c.set_source_rgb(*fg)
    y = draw_lines(c, qlines, qx, y, 56)
    font(c, 'Fira Sans', 30); c.set_source_rgb(*fg)
    c.move_to(qx, y + 6); c.show_text('\u2014 ' + who)
    bottom = y + 14
    c.set_source_rgb(*accent); c.rectangle(M, top, 10, bottom - top); c.fill()

    font(c, 'Fira Sans', 26); c.set_source_rgb(*fg)
    c.move_to(M, H - 80); c.show_text('Source: ' + source)
    font(c, 'Fira Sans', 26, bold=True)
    handle = '@goodasnz'
    c.move_to(W - M - c.text_extents(handle)[4], H - 80); c.show_text(handle)
    s.write_to_png(fn)


if __name__ == "__main__":
    import json, sys
    spec = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    if spec["kind"] == "people":
        people_post(out, spec["scheme"], spec["tag"], spec["headline"], spec["body"],
                    spec["quote"], spec["who"], spec["source"])
    else:
        post(out, spec["scheme"], spec["tag"], spec["hero"], spec["hero_note"],
             spec["headline"], spec["body"], spec["source"])
    print("wrote", out)
