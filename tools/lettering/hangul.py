"""Hangul as strokes: every jamo as the lines it is written with, in writing order, and how jamo stand in a syllable.

A line is a list of points in the box of its jamo, x to the right, y downwards, 0..1. 'o' is a ring."""
import numpy as np
RING = 'o'
# consonants: strokes in writing order. A corner inside a line is a corner of the written stroke.
CONS = {
 'ㄱ': [[(0, 0), (1, 0), (1, 1)]],
 'ㄴ': [[(0, 0), (0, 1), (1, 1)]],
 'ㄷ': [[(0, 0), (1, 0)], [(0, 0), (0, 1), (1, 1)]],
 'ㄹ': [[(0, 0), (1, 0), (1, .5)], [(0, .5), (1, .5)], [(0, .5), (0, 1), (1, 1)]],
 'ㅁ': [[(0, 0), (0, 1)], [(0, 0), (1, 0), (1, 1)], [(0, 1), (1, 1)]],
 'ㅂ': [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, .5), (1, .5)], [(0, 1), (1, 1)]],
 'ㅅ': [[(.5, 0), (.4, .45), (0, 1)], [(.47, .35), (.65, .7), (1, 1)]],
 'ㅇ': [RING],
 'ㅈ': [[(0, 0), (1, 0)], [(.52, 0), (.42, .5), (0, 1)], [(.47, .4), (.65, .72), (1, 1)]],
 'ㅊ': [[(.5, -.28), (.5, 0)], [(0, 0), (1, 0)], [(.52, 0), (.42, .5), (0, 1)], [(.47, .4), (.65, .72), (1, 1)]],
 'ㅋ': [[(0, 0), (1, 0), (1, 1)], [(0, .48), (1, .48)]],
 'ㅌ': [[(0, 0), (1, 0)], [(0, .5), (1, .5)], [(0, 0), (0, 1), (1, 1)]],
 'ㅍ': [[(0, 0), (1, 0)], [(.27, 0), (.27, 1)], [(.73, 0), (.73, 1)], [(0, 1), (1, 1)]],
 'ㅎ': [[(.5, -.22), (.5, 0)], [(0, .08), (1, .08)], ('o', (.12, .34, .88, 1))],
}
DOUBLE = {'ㄲ': 'ㄱㄱ', 'ㄸ': 'ㄷㄷ', 'ㅃ': 'ㅂㅂ', 'ㅆ': 'ㅅㅅ', 'ㅉ': 'ㅈㅈ', 'ㄳ': 'ㄱㅅ', 'ㄵ': 'ㄴㅈ', 'ㄶ': 'ㄴㅎ', 'ㄺ': 'ㄹㄱ', 'ㄻ': 'ㄹㅁ', 'ㄼ': 'ㄹㅂ', 'ㄽ': 'ㄹㅅ', 'ㄾ': 'ㄹㅌ', 'ㄿ': 'ㄹㅍ', 'ㅀ': 'ㄹㅎ', 'ㅄ': 'ㅂㅅ'}
L_ = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'; V_ = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'; T_ = ['', *'ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ']
def split(ch):
    n = ord(ch) - 0xAC00
    if not 0 <= n < 11172: return None
    return L_[n // 588], V_[n % 588 // 28], T_[n % 28]
# vowels: standing part (x of its lines in the right-hand column 0..1, y over the height) and lying part
STAND = {   # strokes in writing order; x: 0 left .. 1 right of the vowel's column, y: 0..1 of its height
 'ㅏ': [[(.0, 0), (.0, 1)], [(.0, .45), (1, .45)]],
 'ㅑ': [[(.0, 0), (.0, 1)], [(.0, .33), (1, .33)], [(.0, .58), (1, .58)]],
 'ㅓ': [[(0, .45), (1, .45)], [(1, 0), (1, 1)]],
 'ㅕ': [[(0, .33), (1, .33)], [(0, .58), (1, .58)], [(1, 0), (1, 1)]],
 'ㅣ': [[(.5, 0), (.5, 1)]],
 'ㅐ': [[(0, .02), (0, .97)], [(0, .47), (1, .47)], [(1, 0), (1, 1)]],
 'ㅒ': [[(0, .02), (0, .97)], [(0, .35), (1, .35)], [(0, .6), (1, .6)], [(1, 0), (1, 1)]],
 'ㅔ': [[(-.1, .45), (.5, .45)], [(.5, .02), (.5, .97)], [(1, 0), (1, 1)]],
 'ㅖ': [[(-.1, .33), (.5, .33)], [(-.1, .58), (.5, .58)], [(.5, .02), (.5, .97)], [(1, 0), (1, 1)]],
}
LIE = {     # x over the width, y: 0..1 of the part below the consonant
 'ㅗ': [[(.5, 0), (.5, 1)], [(0, 1), (1, 1)]],
 'ㅛ': [[(.33, 0), (.33, 1)], [(.67, 0), (.67, 1)], [(0, 1), (1, 1)]],
 'ㅜ': [[(0, 0), (1, 0)], [(.5, 0), (.5, 1)]],
 'ㅠ': [[(0, 0), (1, 0)], [(.33, 0), (.33, 1)], [(.67, 0), (.67, 1)]],
 'ㅡ': [[(0, .5), (1, .5)]],
}
MIXED = {'ㅘ': 'ㅗㅏ', 'ㅙ': 'ㅗㅐ', 'ㅚ': 'ㅗㅣ', 'ㅝ': 'ㅜㅓ', 'ㅞ': 'ㅜㅔ', 'ㅟ': 'ㅜㅣ', 'ㅢ': 'ㅡㅣ'}
def _box(strokes, b, part):
    """strokes drawn in the box b = (x0, y0, x1, y1)"""
    f = lambda p: (b[0] + (b[2] - b[0]) * p[0], b[1] + (b[3] - b[1]) * p[1]); out = []
    for s in strokes:
        if s == RING: out.append(dict(ring=b, part=part))
        elif isinstance(s, tuple): r = s[1]; out.append(dict(ring=(*f(r[:2]), *f(r[2:])), part=part))
        else: out.append(dict(p=np.array([f(q) for q in s], float), part=part))
    return out
def _cons(c, b, part, tall=False):
    if c in DOUBLE:
        m = (b[0] + b[2]) / 2; g = (b[2] - b[0]) * .07; return _cons(DOUBLE[c][0], (b[0], b[1], m - g, b[3]), part + '1') + _cons(DOUBLE[c][1], (m + g, b[1], b[2], b[3]), part + '2')
    s = CONS[c]
    if c in 'ㅊㅎ': t = .28 if c == 'ㅊ' else .22; h = (b[3] - b[1]) / (1 + t); b = (b[0], b[1] + t * h, b[2], b[3])
    return _box(s, b, part)
def syllable(ch, final=None, wide=1.0, low=0.0):
    """The strokes of a syllable in writing order, in a box 0..1: [dict(p: points | ring: box, part: which jamo)].
    final: how much of the height the letters above a final consonant take; wide: how wide the standing vowel is (1: as usual);
    low: how far down the first consonant stands beside a standing vowel - typefaces differ in that"""
    v = split(ch)
    if v is None: return None
    l, m, t = v; st, ly = (m, None) if m in STAND else (None, m) if m in LIE else (MIXED[m][1], MIXED[m][0]); y1 = (.60 if final is None else final) if t else 1.0; out = []
    if ly is None:
        wv = {'ㅣ': .06, 'ㅏ': .2, 'ㅑ': .2, 'ㅓ': .2, 'ㅕ': .2, 'ㅐ': .24, 'ㅒ': .24, 'ㅔ': .34, 'ㅖ': .34}[st] * wide; x = 1 - wv; c = (0.02, (.1 + low) * y1, x - .14 * wide, ((.82 if not t else .86) + low / 2) * y1); out += _cons(l, c, 'L'); out += _box(STAND[st], (x, 0, 1, y1), 'V')
    elif st is None:
        k = y1 if t else 1.0; c = (.14, 0, .86, .44 * k); lie = {'ㅗ': (.6, .92), 'ㅛ': (.6, .92), 'ㅜ': (.62, 1.), 'ㅠ': (.62, 1.), 'ㅡ': (.7, 1.)}[ly]
        out += _cons(l, c, 'L'); out += _box(LIE[ly], (0, lie[0] * k, 1, lie[1] * k), 'V')
    else:
        wv = {'ㅣ': .06, 'ㅏ': .2, 'ㅓ': .2, 'ㅐ': .24, 'ㅔ': .3}[st] * wide; x = 1 - wv; k = y1; c = (.04, .03, x - .16 * wide, .45 * k); lie = {'ㅗ': (.55, .8), 'ㅜ': (.62, .92), 'ㅡ': (.62, .92)}[ly]
        out += _cons(l, c, 'L'); out += _box(LIE[ly], (0, lie[0] * k, x - .06, lie[1] * k), 'V1'); out += _box(STAND[st], (x, 0, 1, y1), 'V2')
    if t: out += _cons(t, (.16, y1 + .10, .92, 1.0), 'T')
    return out
def layouts(ch):
    """A syllable in the layouts typefaces use, the most usual first"""
    t = split(ch)[2]; v = [dict(), dict(low=.12), dict(wide=1.35), dict(wide=.75)] if not t else [dict(), dict(final=.5), dict(final=.7, wide=1.2), dict(final=.55, wide=.8, low=.1)]
    return [syllable(ch, **k) for k in v]
