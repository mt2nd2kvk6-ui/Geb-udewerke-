"""Atkinson Hyperlegible Next: Null ohne Schrägstrich (Gegenform statt zwei Hälften).
Aufruf: python3 werkzeuge/einmalig/null_ohne_schraegstrich.py EIN.woff2 AUS.woff2
Angewendet am 08.12.2026 auf projekt/entwuerfe/2026-12/b-ordner/schriften/atkinson-*-400/700-normal.woff2."""
import sys
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.ttLib.tables import ttProgram

def rund(font, name):
    glyf = font['glyf']; g = glyf[name]
    if g.isComposite():
        return f'{name}: Komposit, übersprungen'
    coords, ends, flags = g.getCoordinates(glyf)
    if len(ends) != 3:
        return f'{name}: {len(ends)} Konturen, unverändert'
    a = list(coords[:ends[0] + 1]); fa = list(flags[:ends[0] + 1])
    innen = list(coords[ends[0] + 1:])
    ax = [p[0] for p in a]; ay = [p[1] for p in a]
    ix = [p[0] for p in innen]; iy = [p[1] for p in innen]
    acx, acy = (min(ax) + max(ax)) / 2, (min(ay) + max(ay)) / 2
    icx, icy = (min(ix) + max(ix)) / 2, (min(iy) + max(iy)) / 2
    sx = (max(ix) - min(ix)) / (max(ax) - min(ax)); sy = (max(iy) - min(iy)) / (max(ay) - min(ay))
    neu = [(round(icx + (x - acx) * sx), round(icy + (y - acy) * sy)) for x, y in a][::-1]
    fneu = fa[::-1]
    g.coordinates = GlyphCoordinates(a + neu)
    g.flags = bytearray(fa + fneu)
    g.endPtsOfContours = [len(a) - 1, len(a) * 2 - 1]
    g.numberOfContours = 2
    g.program = ttProgram.Program(); g.program.fromBytecode(b'')
    g.recalcBounds(glyf)
    return f'{name}: Gegenform x {min(ix)}-{max(ix)}, y {min(iy)}-{max(iy)}'

ein, aus = sys.argv[1:3]
f = TTFont(ein, lazy=False)
for _n in f.getGlyphOrder():
    f['glyf'][_n].expand(f['glyf'])
for n in ('zero', 'zero.tf'):
    if n in f['glyf'].keys():
        print(rund(f, n))
f.flavor = 'woff2'
f.save(aus)
