"""Lay out the slices whose numbers change, as templates for Decepticon's scripts/readme_stats.py.

Run after art/render.py: python3 art/live.py FONTS
FONTS holds Geist.ttf, NotoSansKR.ttf and InstrumentSerif-Italic.ttf from github.com/google/fonts (OFL).
Needs fonttools, uharfbuzz and Pillow. Text becomes outlines, so the published SVGs need no fonts.
"""

import io
import json
import math
import sys
from functools import cache
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image

ART = Path(__file__).resolve().parent
PAGE = ART.parent / 'profile' / 'assets'
DECEPTICON = ART.parent.parent / 'Decepticon' / 'assets' / 'readme'
FONTS = Path(sys.argv[1])
BONE, MUTE, LINE = '#f7f6f0', '#a3a0a0', '#f7f6f0" fill-opacity=".13'
SUFFIX = ('', '-ko', '-tr')

# Every entry is [English, Korean, Turkish]; in headings *word* is set in the italic serif.
STARS = ('GitHub stars', 'GitHub 스타', 'GitHub yıldızı')
SOLVED = ('XBOW challenges solved', 'XBOW 챌린지 해결', 'çözülen XBOW testi')
CLASSES = ('web attack classes covered', '웹 공격 유형 검증', 'web saldırı sınıfı')
OPEN = ('Open source, developed in public', '오픈 소스로 공개 개발')
HINTS = ('Black-box, vulnerability tags given as hints', '블랙박스, 취약점 태그를 힌트로 제공')
BENCH = ('The *benchmark*', '벤치마크', 'Kıyaslama *testi*')
METHOD = ('XBOW validation benchmarks. Black-box, with vulnerability tags given as hints.',
          'XBOW 검증 벤치마크. 블랙박스 방식이며 취약점 태그를 힌트로 제공했습니다.',
          'XBOW doğrulama testleri. Kara kutu, güvenlik açığı etiketleri ipucu olarak verildi.')
LEVELS = (('Easy', 'Medium', 'Hard'), ('쉬움', '보통', '어려움'), ('Kolay', 'Orta', 'Zor'))
TOTALS = (45, 51, 8)
COPY = json.dumps([STARS, SOLVED, CLASSES, OPEN, HINTS, BENCH, METHOD, LEVELS], ensure_ascii=False)


@cache
def face(name, weight):
    font = TTFont(FONTS / name)
    options = Options()
    options.layout_features = ['kern', 'mark', 'ccmp']
    subsetter = Subsetter(options)
    subsetter.populate(text=COPY + '0123456789,./ ')
    subsetter.subset(font)
    if 'fvar' in font:
        font = instantiateVariableFont(font, {'wght': weight})
    data = io.BytesIO()
    font.save(data)
    return font, font.getGlyphSet(), hb.Font(hb.Face(data.getvalue()))


def outline(text, x, y, size, weight=400, spacing=0.0, serif=False):
    """Return the path of a line of text and its width, spaced like canvas letterSpacing."""
    runs = []
    for char in text:
        name = 'InstrumentSerif-Italic.ttf' if serif else 'NotoSansKR.ttf' if '가' <= char <= '힣' else 'Geist.ttf'
        if runs and runs[-1][0] == name:
            runs[-1][1] += char
        else:
            runs.append([name, char])
    pen_x, paths = x, []
    for name, run in runs:
        font, glyphs, shaper = face(name, weight)
        buffer = hb.Buffer()
        buffer.add_str(run)
        buffer.guess_segment_properties()
        hb.shape(shaper, buffer, {'kern': True, 'liga': False})
        scale = size / font['head'].unitsPerEm
        for info, position in zip(buffer.glyph_infos, buffer.glyph_positions):
            pen = SVGPathPen(glyphs, ntos=lambda v: f'{v:.1f}'.removesuffix('.0'))
            glyphs[font.getGlyphName(info.codepoint)].draw(
                TransformPen(pen, (scale, 0, 0, -scale, pen_x + position.x_offset * scale, y)))
            paths.append(pen.getCommands())
            pen_x += position.x_advance * scale + spacing * size
    return ''.join(paths), pen_x - x


def text(content, x, y, size, weight=400, color=BONE, spacing=0.0, serif=False):
    path, width = outline(content, x, y, size, weight, spacing, serif)
    return f'<path fill="{color}" d="{path}"/>', width


def paragraph(content, x, y, width, size, leading, color=MUTE):
    """Break at width; return the paths and the last baseline."""
    out, cursor, space = [], 0.0, outline(' ', 0, 0, size, spacing=-.01)[1]
    for word in content.split(' '):
        advance = outline(word, 0, 0, size, spacing=-.01)[1]
        if cursor and cursor + advance > width:
            cursor, y = 0.0, y + leading
        out.append(text(word, x + cursor, y, size, color=color, spacing=-.01)[0])
        cursor += advance + space
    return ''.join(out), y


def heading(content, x, y, size):
    out = []
    for index, part in enumerate(content.split('*')):
        if part:
            path, width = (text(part, x, y, size * 1.14, spacing=-.02, serif=True) if index % 2
                           else text(part, x, y, size, 500, spacing=-.045))
            out.append(path)
            x += width
    return ''.join(out)


def number(parts, x, y, size, spacing=-.045, **extra):
    return {'parts': parts, 'x': x, 'y': y, 'size': size, 'spacing': spacing, **extra}


def glow(left, top, width, height, center_x, center_y, radius, start):
    """The light and dot grid a neighbouring section casts over this slice; y values are page positions."""
    dots = []
    for y in range(math.ceil(max(center_y - radius, start + 8) / 32) * 32, top + height + 2, 32):
        for x in range(16, left + width + 2, 32):
            strength = 1 - math.hypot(x - center_x, y - center_y) / radius
            if strength > 0 and x > left - 2 and y > top - 2:
                dots.append(f'<path fill="#fff" fill-opacity="{.09 * min(1, strength * 1.6):.3f}" '
                            f'd="M{x - 1 - left} {y - 1 - top}h3v3h-3z"/>')
    return (f'<radialGradient id="g" gradientUnits="userSpaceOnUse" cx="{center_x - left}" cy="{center_y - top}" r="{radius}">'
            '<stop stop-color="#1e2123"/><stop offset="1" stop-color="#08090a"/></radialGradient>'
            f'<path fill="url(#g)" d="M0 0h{width}v{height}H0z"/>' + ''.join(dots))


def frame(width, height, column, columns, light=''):
    """Card background, rules above and below, column dividers and the page's outer border."""
    left = ('<path fill="#fff" fill-opacity=".18" d="M0 0h2v{0}H0z"/>' if column == 0 else f'<path fill="{LINE}" d="M0 0h1v{{0}}H0z"/>')
    right = ('<path fill="#fff" fill-opacity=".18" d="M{1} 0h2v{0}h-2z"/>' if column == columns - 1
             else f'<path fill="{LINE}" d="M{{2}} 0h1v{{0}}h-1z"/>')
    return (f'<path fill="#08090a" d="M0 0h{width}v{height}H0z"/>{light}<path fill="{LINE}" d="M0 0h{width}v1H0zM0 {height - 1}h{width}v1H0z"/>'
            + (left + right).format(height, width - 2, width - 1))


def heights(folder, prefix, names, suffix):
    total = 0
    for name in names:
        with Image.open(folder / f'{prefix}-{name}{suffix}.webp') as image:
            total += image.height
    return total


def readme_stats(language, compact):
    size, margin = (900, 46) if compact else (1800, 96)
    suffix = SUFFIX[language] + ('-compact' if compact else '')
    top = heights(DECEPTICON, 'decepticon', ('hero', 'nav-website'), suffix)
    width, height = size // 3, 260 if compact else 214
    light = (450, 470, 640) if compact else (1345, 450, 900)
    stars = '{stars_tr}' if language == 2 else '{stars}'
    cells = (('stars', [[stars, 500, BONE]], STARS), ('score', [['{solved}', 500, BONE], ['/{total}', 400, MUTE]], SOLVED),
             ('classes', [['{classes}', 500, BONE]], CLASSES))
    for column, (name, parts, label) in enumerate(cells):
        x = (24 if compact else 44) if column else margin
        art = frame(width, height, column, 3, glow(column * width, top, width, height, *light, 0))
        if compact:
            art += paragraph(label[language], x, 150, width - (34 if column else 56), 34, 42)[0]
            slot = number(parts, x, 96, 62)
        else:
            art += text(label[language], x, 162, 32, color=MUTE, spacing=-.01)[0]
            slot = number(parts, x, 112, 92)
        yield name + suffix, width, height, [art, slot]


def benchmark(language, compact):
    width, margin = (900, 46) if compact else (1800, 96)
    art = heading(BENCH[language], margin - 3, 132 if compact else 160, 80 if compact else 96)
    if compact:
        body, last = paragraph(METHOD[language], margin, 208, width - 2 * margin, 42, 56)
    else:
        body, last = paragraph(METHOD[language], 980, 124, width - margin - 980, 36, 50)
        last = max(160, last)
    top, layers = last + (90 if compact else 110), []
    x, step = margin, (width - 2 * margin) / 52 if compact else (width - 2 * margin - 68) / sum(TOTALS)
    for level, total in enumerate(TOTALS):
        parts = [[f'{{solved_{level}}}', 500, BONE], [f'/{total}', 400, MUTE]]
        bars = {'level': level, 'total': total, 'step': round(step, 3), 'x': x}
        if compact:
            art += text(LEVELS[language][level], margin, top + 26, 40)[0]
            layers += [number([[f'{{solved_{level}}}/{total}', 500, BONE]], width - margin, top + 26, 44, 0, end=True),
                       {**bars, 'y': top + 56, 'height': 80}]
            top += 206
        else:
            art += text(LEVELS[language][level], x, top, 32, color=MUTE)[0]
            layers += [{**bars, 'y': top + 34, 'height': 150}, number(parts, x - 2, top + 258, 64, -.04)]
            x += total * step + 34
    height = top + (10 if compact else 320)
    yield 'benchmark' + SUFFIX[language] + ('-compact' if compact else ''), width, height, [frame(width, height, 0, 1) + art + body, *layers]


def page_stats(language, compact):
    size, margin = (900, 46) if compact else (1800, 96)
    suffix = SUFFIX[language] + ('-compact' if compact else '')
    start = heights(PAGE, 'page', ('hero', 'nav-website'), suffix)
    top = heights(PAGE, 'page', ('hero', 'nav-website', 'decepticon'), suffix)
    width, height = size // 2, (380 if language else 430) if compact else 200
    light = (450, start + 400, 620) if compact else (1330, start + 400, 820)
    cells = (('score', [['{solved}', 500, BONE], ['/{total}' if compact else ' / {total}', 400, MUTE]], SOLVED, HINTS),
             ('stars', [['{stars}', 500, BONE]], STARS, OPEN))
    for column, (name, parts, title, note) in enumerate(cells):
        x = (40 if compact else 60) if column else margin
        art = frame(width, height, column, 2, glow(column * width, top, width, height, *light, start))
        if compact:
            first, last = paragraph(title[language], x, 178, width - margin - 34, 38, 50, BONE)
            art += first + paragraph(note[language], x, last + 54, width - margin - 30, 36, 48)[0]
            slot = number(parts, x, 112, 88)
        else:
            # Drawn at x=0 and moved behind the number, whose width varies.
            room = width - x - 380 if column else 415
            label = text(title[language], 0, 92, 34)[0] + paragraph(note[language], 0, 136, room, 30, 38)[0]
            slot = number(parts, x, 126, 80, after=label, gap=32)
        yield f'org-{name}{suffix}', width, height, [art, slot]


def main():
    font, glyphs, _ = face('Geist.ttf', 500)
    digits = {}
    for weight in (400, 500):
        digits[weight] = {char: [round(width / 1000, 4), path] for char in '0123456789,./ '
                          for path, width in [outline(char, 0, 0, 1000, weight)]}
    images = {}
    for compact in (False, True):
        for language in (0, 1, 2):
            for name, width, height, layers in (*readme_stats(language, compact), *benchmark(language, compact),
                                                *(page_stats(language, compact) if language < 2 else ())):
                images[name] = {'width': width, 'height': height, 'layers': layers}
    target = DECEPTICON / 'stats.json'
    target.write_text(json.dumps({'digits': digits, 'images': images}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    print(f'{len(images)} templates in {target}, {target.stat().st_size} bytes')


if __name__ == '__main__':
    main()
