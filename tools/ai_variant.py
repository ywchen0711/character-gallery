"""(Re)build the `ai` variant (AI 手繪 / AI painted) for every character that has painted art in Longmen Tactics,
and merge it into chars/index.json, leaving every other variant and character untouched.

    python -P tools/ai_variant.py [--force] [--src C:/LongmenTactics]

Reads (from the Longmen Tactics repo, painted locally with Animagine XL 4.0):
    art/cut/<id>_portrait.webp            384x384 transparent upper-body portrait
    art/chibi/<id>_{front,side,back}.png  832x1216 chibi paintings on a flat background (side painted looking left)
Writes:
    chars/<id>/ai/portrait.webp           the portrait as it is
    chars/<id>/ai/front.webp, side.webp, back.webp   the cut-out views (side flipped to face right), tight crops
    chars/<id>/ai/body.webp               the front view in a sheet cell
    chars/<id>/ai/sheet.webp, sheet.json  rows idle, walk, walk_side, walk_up, one still frame each

Re-run it whenever more paintings are done: views whose outputs are newer than their paintings are skipped (unless
--force), and paintings that cannot be opened yet (still being written) are skipped; that character keeps whatever
it had before, or gets a portrait-only variant. A full `tools/export.py` rewrites index.json without this variant:
run this script again afterwards.
"""
import json
import os
import shutil
import sys
import time

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARGS = sys.argv[1:]
FORCE = '--force' in ARGS
SRC = ARGS[ARGS.index('--src') + 1] if '--src' in ARGS else 'C:/LongmenTactics'
sys.path.insert(0, os.path.join(SRC, 'tools'))
import ai_chibi  # noqa: E402  (its cut() takes the figure off the flat background)

ai_chibi.H, ai_chibi.MAXW = 176, 156          # figure size inside a cell: sharp and large
FW, FH, FOOT = 160, 184, 4                    # sheet cell; feet FOOT px above the cell bottom
VIEWS = ('front', 'side', 'back')
ROWS = (('idle', 'front'), ('walk', 'front'), ('walk_side', 'side'), ('walk_up', 'back'))
Q = 88                                        # webp quality

STYLE = {
    'name': {'zh': 'AI 手繪', 'en': 'AI painted'},
    'blurb': {
        'zh': '在本機用 Animagine XL 4.0（CreativeML Open RAIL++-M 授權）畫的插畫風：384×384 半身頭像（去背），'
              '以及正面、側面、背面三張 Q 版全身圖（不加像素 LoRA，從純色背景裁下）。沒有逐格動畫，動畫表每列只放一張靜止圖。',
        'en': 'Painted locally with Animagine XL 4.0 (CreativeML Open RAIL++-M): a 384×384 transparent upper-body '
              'portrait, and front, side and back chibi full-body paintings (no pixel LoRA), cut off their flat '
              'background. There are no animation frames, so each sheet row holds one still.'},
    'painted': True,
}


def load(path):
    """The image, or None if it is missing, too fresh or not fully written yet."""
    if not os.path.exists(path) or time.time() - os.path.getmtime(path) < 10:
        return None
    try:
        im = Image.open(path)
        im.load()
        return im
    except Exception:   # noqa: BLE001  half-written by the painting job
        return None


def fresh(out, src):
    return not FORCE and os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src)


def cell(fig):
    c = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
    c.alpha_composite(fig, ((FW - fig.width) // 2, FH - FOOT - fig.height))
    return c


def build(cid):
    """Writes chars/<cid>/ai/ and returns the variant entry, or None when there is no art."""
    art = os.path.join(SRC, 'art')
    por_src = os.path.join(art, 'cut', f'{cid}_portrait.webp')
    out = os.path.join(ROOT, 'chars', cid, 'ai')
    rel = f'chars/{cid}/ai/'
    if not os.path.exists(por_src) or load(por_src) is None:
        return None
    os.makedirs(out, exist_ok=True)
    if not fresh(os.path.join(out, 'portrait.webp'), por_src):
        shutil.copyfile(por_src, os.path.join(out, 'portrait.webp'))
    pw, ph = Image.open(os.path.join(out, 'portrait.webp')).size
    files = {'portrait': rel + 'portrait.webp'}
    v = {'style': 'ai', 'styleName': STYLE['name'], 'primary': False, 'painted': True, 'files': files,
         'sizes': {'portrait': [pw, ph]}, 'animations': []}
    # the three views
    for view in VIEWS:
        src = os.path.join(art, 'chibi', f'{cid}_{view}.png')
        dst = os.path.join(out, f'{view}.webp')
        if os.path.exists(src) and fresh(dst, src):
            continue
        im = load(src)
        fig = ai_chibi.cut(im) if im is not None else None
        if fig is None:
            continue
        if view == 'side' and cid not in ai_chibi.PAINTED_RIGHT:   # painted looking left; the gallery's side views face right
            fig = fig.transpose(Image.FLIP_LEFT_RIGHT)
        fig.save(dst, 'WEBP', quality=Q, method=6)
    if not all(os.path.exists(os.path.join(out, f'{x}.webp')) for x in VIEWS):
        for x in ('body', 'sheet'):   # an incomplete set: portrait only
            p = os.path.join(out, x + '.webp')
            if os.path.exists(p):
                os.remove(p)
        if os.path.exists(os.path.join(out, 'sheet.json')):
            os.remove(os.path.join(out, 'sheet.json'))
        return v
    files.update({'body': rel + 'body.webp', 'front': rel + 'front.webp', 'side': rel + 'side.webp',
                  'back': rel + 'back.webp', 'sheet': rel + 'sheet.webp', 'sheetJson': rel + 'sheet.json'})
    v['sizes']['frame'] = [FW, FH]
    v['animations'] = [a for a, _ in ROWS]
    sheet_p = os.path.join(out, 'sheet.webp')
    if all(fresh(sheet_p, os.path.join(out, f'{x}.webp')) for x in VIEWS) and os.path.exists(os.path.join(out, 'sheet.json')):
        return v
    figs = {x: Image.open(os.path.join(out, f'{x}.webp')).convert('RGBA') for x in VIEWS}
    sheet = Image.new('RGBA', (FW, FH * len(ROWS)), (0, 0, 0, 0))
    for r, (_, view) in enumerate(ROWS):
        sheet.alpha_composite(cell(figs[view]), (0, r * FH))
    sheet.save(os.path.join(out, 'sheet.webp'), 'WEBP', quality=Q, method=6)
    cell(figs['front']).save(os.path.join(out, 'body.webp'), 'WEBP', quality=Q, method=6)
    meta = {
        'image': 'sheet.webp', 'frameWidth': FW, 'frameHeight': FH,
        'anchor': {'x': FW // 2, 'y': FH - FOOT, 'note': 'feet centre in each cell'},
        'animations': {
            'idle': {'row': 0, 'frames': 1, 'fps': 1, 'loop': True, 'note': 'painted front view (a still)'},
            'walk': {'row': 1, 'frames': 1, 'fps': 1, 'loop': True, 'note': 'the front view again; no walk frames'},
            'walk_side': {'row': 2, 'frames': 1, 'fps': 1, 'loop': True,
                          'note': 'side view, faces right; mirror horizontally for left (a still)'},
            'walk_up': {'row': 3, 'frames': 1, 'fps': 1, 'loop': True, 'note': 'back view (a still)'},
        },
        'painted': True,
    }
    with open(os.path.join(out, 'sheet.json'), 'w', encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    return v


def main():
    path = os.path.join(ROOT, 'chars', 'index.json')
    data = json.load(open(path, encoding='utf-8'))
    data['styles']['ai'] = STYLE
    full = part = 0
    for c in data['characters']:
        v = build(c['id'])
        c['variants'] = [x for x in c['variants'] if x['style'] != 'ai']
        if v:
            c['variants'].append(v)
            full += 'sheet' in v['files']
            part += 'sheet' not in v['files']
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'ai variant: {full} with full body, {part} portrait only')


if __name__ == '__main__':
    main()
