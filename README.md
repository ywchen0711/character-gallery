# 人物圖庫 Character Gallery

A pixel-art character library for the games in this collection. Each character can come in several art styles ("variants"). Every variant has a portrait and an animated full body.

| Style id | Look (imitated, original art) | Portrait | Sprite |
|---|---|---|---|
| `nes` (**main**) | 8-bit Famicom, in the manner of 三國志 霸王の大陸 (Namco, 1992): bold black lines, flat 2-3 tone shading | 48×56 on black; only NES (2C02) palette colours, one 3-colour sub-palette per 16×16 area (max 4), sprite overlays for eye whites and lips | 16×24 NES field sprite, 3 colours + transparent, 2-frame front and side walk; Josh 20 and Jasper 16 rows tall |
| `family` | HD-2D (Octopath-like), cuter: round faces, small dark eyes, warm soft light | 72×80 painterly, bokeh background | 40×60 cell, one baseline for everyone; idle, walk in 4 directions, signature action |
| `koei` | 16-bit Three Kingdoms strategy portraits (霸王の大陸-like) × pixel-baseball chibis | 56×64, 3/4 view, side-lit | 56×64 cell, about 2.3 heads |
| `hd2d` | HD-2D (Octopath-like) | 80×104 painterly, bokeh background | 40×56 cell, about 3 heads, soft ramps, tiny dark eyes |
| `snes` | SNES JRPG (FF6-like) | 48×48 in a blue menu window | 16×24 field sprite, 4-direction walk |
| `gba` | GBA tactics (Fire Emblem-like) | 64×64, strict 16 colours, cel-shaded | 48×48 chunky battle sprite |
| `dq` | 8-bit NES (Dragon Quest-like) | 48×48 window, 4 colours per 16×16 block | 16×16, 3 colours per 8×8 sprite, 2-frame walk |
| `ai` | AI 手繪 / AI painted (Animagine XL 4.0, painted locally) | 384×384 transparent upper body, webp | front, side and back chibi paintings in a 160×184 cell, webp; stills, no animation |

Characters so far:
- The family from *Saga of Jiangdong*, drawn in the main 8-bit `nes` style, with their earlier styles kept as alternates:
  - Jeff, the father (also `family`, `hd2d` and `koei`)
  - Erin, the mother (also `family`, `snes` and `koei`)
  - Josh, 10 (also `family`, `gba` and `koei`)
  - Jasper, 8 (also `family`, `dq` and `koei`)
- 關羽 Guan Yu (`nes`, also `koei`).
- 三國志 霸王之路 (Path of the Hegemon), faction `sango`: Jeff as the main general (his `sango` style), and each stage's
  enemy general in `nes`: 程遠志, 張寶, 華雄, 紀靈, 顏良, 文醜, 張遼, 夏侯惇, 呂布 (關羽 also shows under this filter).
  Drawn in `src/nes_sango.py`. Each general's 16x24 field sprite matches his portrait: the same helmet, crown or
  head cloth, plume or pheasant feathers, beard, eye patch or glasses, armour colours and his weapon in hand (dao,
  spear, 三尖刀, 方天畫戟, talisman, jian). The sprites use two stacked NES sprite layers, the way Famicom games
  layered a second sprite over a figure: `pal` (black, skin, main colour) and `pal2` (three more colours), each
  layer at most 3 colours + transparent (checked by `nes.sprite_image`).
- 龍門武林 (Longmen Wulin), the cast of 龍門雙奕, in `nes` only (faction `longmen`):
  - 奕叡 Yi Rui, the elder brother: indigo robe, blue headband, ring-pommel saber on his back
    - His paper doll (紙娃娃) from Longmen Quest, group `yiruiDoll`, in `chars/yirui/doll/`: the game dresses his
      16x24 sprite and 48x56 portrait at run time from small NES-palette pieces (hats, helmets, crowns, headbands,
      armour colours and patterns, cloaks, pendants, bracers, boots and weapons: dao, sword, spear, staff, fan).
      `outfits.png` has six outfits (walk frames facing down, side and up), `pieces.png` each piece's own pixels
      (front, side, back), `group-nes-doll.png` the six as an NES roster, `doll.json` the outfit and piece list.
      They are made by the game's `js/doll.js`, so `tools/export.py` keeps these files as they are.
  - 奕碩 Yi Shuo, his little brother: red headband, vermilion jacket, a mole, his football (shorter sprite)
  - 冷笑天 Leng Xiaotian, the Tyrant Dragon: silver hair, gold dragon horns, black-and-gold robe, crimson cape
  - 白先生 Mr Bai, the storyteller: square scholar's cap, goatee, grey robe, clapper block
  - 柳寒煙 Liu Hanyan, Mistress of the Cold River Pavilion: high bun with a pin, white over pale blue, a slim sword
  - 苦禪 Kuchan, abbot of the Thousand Buddhas: white brows and beard, saffron robe, red kasaya, beads, staff
  - 黑熊 Black Bear, chief of the Black Wind Fort bandits: wild hair, full black beard, bear-fur mantle, spiked club
  - 刀疤 Scar, the fort's second: shaved sides and a topknot, a long scar across his face, a broad dao
  - 瘦猴 Skinny Monkey, the fort's lackey: thin, buck-toothed grin, patched clothes, a short knife
  - 屠千秋 Tu Qianqiu, master of the Netherworld Sect: pale, long black hair with a white streak, silver ghost half-mask, violet robe, bone beads, bone fan
  - 鐵無私 Tie Wusi, Master of the Law Hall: official cap with side wings, black moustache, charcoal robe, iron chain
  - 錢萬里 Qian Wanli, the treasurer: melon-skin cap with a red knob, maroon robe, gold-beaded abacus
  - 溫如玉 Wen Ruyu, the clerk: green-wrapped bun, pale green gown, ink on the collar, the ledger
  - 小蓮 Xiaolian, Liu Hanyan's little apprentice: two buns with red ribbons, pink robe (shorter sprite)
  - 厲寒山 Li Hanshan of the Blood Saber Sect: long white hair, dark red robe, blood-red curved blade
  - 獨臂漁翁 the One-Armed Fisherman: straw hat, long white beard, knotted empty sleeve, fishing rod
  - 鬼面護法 the Ghost-mask Warden: blood-red hood, white fanged ghost mask with red eye-light
  - 蒙面人 the Masked Man: purple hood, black face cloth, purple robe edged in gold
- 龍門江湖志 (Sects of Longmen), drawn in `src/nes_sects.py` (sprites) and `src/nes_sects_busts.py` (portraits),
  exported with `tools/export_sects.py` (which merges them into chars/index.json without touching anyone else):
  - 靜慈師太 Abbess Jingci of the Mercy Cloud Nunnery (faction `longmen`): white hood, grey robe, red prayer beads,
    a horsetail whisk; and two great people, 宗師 the white-browed Grandmaster and 名匠 the Master Smith.
  - 江湖兵卒, the troops (faction `sects`): 開山弟子 Founder, 斥候 Scout, 弟子 Disciple, 弓手 Archer, 刀客 Saber,
    劍客 Swordsman, 暗器手 Dart Thrower, 槍陣 Spear Wall, 內家高手 Inner-art Adept, 劍陣 Sword Formation, 連弩手
    Repeater Crossbows, 絕頂高手 Peerless Master, 落星弓手 Star-felling Archer, 馬隊 Riders and 鐵騎 Iron Cavalry
    (mounted sprites), 鏢隊 Escort Caravan, 攻城木 Battering Ram, 投石車 Catapult, 霹靂車 Thunder Cart, 江船 River
    Boat and 樓船 Tower Ship (the sprite is the cart, engine or ship; the portrait is its crew).
  - 各派獨門弟子, each sect's own fighter: 啟程刀客, 寒江劍姬, 羅漢僧, 暴龍掌客, 幽冥刺客, 妖虎騎, 金鏢隊, 狼牙棒手,
    血刀客, 鐵鍊捕快, 素衣劍尼.
  The field sprites are built from shared hand-typed parts (heads, bodies, held weapons) so an army reads as one family.
- 龍門戰記 (Longmen Tactics), made the same way in `src/nes_tactics.py` (sprites) and `src/nes_tactics_busts.py`
  (portraits), exported with `tools/export_tactics.py` (merges into chars/index.json without touching anyone else):
  - group `tactics` (faction `longmen`): 奕長風 Yi Changfeng, master of the Longmen Sabre Manor and the brothers'
    father (grey hair and beard, deep blue robe, ring-pommel sabre), and 蕭無影 Xiao Wuying, the Alliance's Banner
    Steward unmasked (black gauze cap with wings, violet robe, sleeve darts).
  - group `tacticsJobs` (faction `sects`), the jobs of the jianghu the tactics game needed: 醫者 Physician and 女醫
    Woman Physician (medicine gourd), 神偷 Thief (dagger), 道士 Daoist (gold crown, peachwood sword with a talisman),
    琴師 Qin Player and 琴姬 Qin Maid (a qin across the chest), 毒師 Poisoner (purple hood, poison gourd), 陣法師
    Formation Master (feather fan), 說書人 Storyteller (folding fan), 書生 Scholar (great brush) and 鬼手 Phantom Hand.
  New shared held things: gourd, qin, feather fan, folding fan, brush, dagger; and a Daoist crown overlay.
- 怪物與野獸 (Monsters & Beasts), original creatures in `nes` only (faction `beast`, `kind: "monster"` in index.json):
  a front-view NES battle picture (64x64 or 64x56, transparent backdrop) and a 16x16 / 16x24 field sprite
  with one two-frame animation `move` (idle and move): 白猿 White Ape, 吊睛白額虎 White-Browed Tiger, 鎮宅石獅
  Stone Guardian Lion, 符咒殭屍 Talisman Jiangshi, 山魈 Shanxiao, 九尾狐 Nine-Tailed Fox, 江蛟 River Jiao,
  三足火鴉 Fire Crow, 毒蟾 Venom Toad. Monsters have `habitat` instead of `weapon`; people have `kind: "person"`.
- 小怪 (Common Foes), 50 small regular monsters (faction `foe`, `kind: "monster"`, `tier` 1-5 from early to late areas,
  `habitat`, `base`): 26 base designs with NES-style palette swaps (灰狼 -> 血狼 -> 霜狼 ...), colours in
  `src/nes_foes_art.py`. Since 2026-11-19 they are drawn in the 霸王之路 style (`src/foe_busts.py`,
  `foe_busts_people.py`, `foe_busts_animals.py`): 48x56 busts on the black NES panel like the generals - people
  and the undead as head-and-shoulders busts with the generals' robe and armour shapes, hand-typed faces and
  iconic gear; animals, bugs and spirits as head-and-forequarters close-ups. The bust is also the battle picture
  in Longmen Quest. Higher-tier swaps change a detail or two (a scar, nails in the club and an eye patch, frost,
  a brow jewel, riveted plates, glowing eyes, a skull rosary ...). The 16x16 field sprite (`src/nes_foes_fields.py`)
  uses the bust's slot letters, so it has the same colours, spread over two stacked sprite layers
  (`field_pals()`), with a two-frame `move`. Group picture `chars/foes/group-nes.png` (10 per row, by tier, in NES
  window frames) and `group-nes-5col.png`.
- How the beasts are drawn (redrawn 2026-11-19 to get rid of crooked shapes, then refined to the level
  of the people portraits): each design is a Python function built with the helper `src/mondraw.py` (ellipses,
  limbs, tubes and polygons rasterised on pixel centres, so fronts mirror exactly; one light from the top-left in
  three tones per material; separation lines between parts; a traced 1-px black outline), then finished by hand:
  faces with brows, eye strokes and glints, noses, teeth and fangs; fur strokes, bristles, chitin plates, bark
  grain, rivets and cloth folds; rim light; props and costume details. `mon_b.py`: the beasts (drawn bigger
  through `mondraw.Scaled`; `nes_beasts_art.APPROVED` pins the few pixels that moved when mondraw's ties became
  sorted, so the beasts stay exactly as approved). mondraw breaks every tie by sorting, so all pictures come out
  the same on every run and re-exports are stable. `mondraw.famicom()` splits a picture into the background layer and a sprite overlay (skin, glints and
  accents; any attribute area that would need a fourth colour has that colour lifted onto sprites) and finds the
  sub-palettes that keep every 16x16 area and 8x8 sprite tile legal. Field sprites are one hand-typed frame each
  (`src/nes_foes_fields.py`, `SPRITES` in `src/nes_beasts_art.py`); `src/nes_walk_mon.py` makes frame 2 so only
  what should move moves (a step over planted feet, a hop, or a float). `python -P tools/lint.py` checks every
  picture for orphan pixels, broken or doubled outlines, jaggies in the silhouette and mirror symmetry (busts are
  cut by their panel, so pixels beyond the picture edge count as filled).

Group pictures in `chars/family/`: `group-nes.png` (the main-style roster: four framed portraits with their sprites on one baseline) and `group-nes-2x2.png` for narrow screens; the older `group.png` (transparent) and `group-scene.png`. Each also at 4x.

Longmen group pictures in `chars/longmen/`: `group-nes.png` (the six heroes in a row) and `group-nes-3x2.png` for narrow screens; `group-nes-foes.png` (Black Bear, Scar, Skinny Monkey, Tu Qianqiu) and `group-nes-foes-2x2.png`; each also at 4x. The gallery shows the roster that matches the faction filter.

`compare.html` lays the styles side by side so you can pick one.

**Style note:** all art is original, drawn *in the style of* those games. Nothing is traced, copied or downloaded from them. The main style is 8-bit: the Famicom portraits are hand-typed palette-indexed grids (`src/nes_portraits.py`), and `src/nes.py` checks the Famicom colour rules on every export.

## Longmen redraw (now the main `nes` art)

Since 2026-11-20 the whole Longmen cast (77 people: the six heroes, the Longmen Quest I and II casts, the Tactics story
people, the Mercy Cloud abbess, every Sects of Longmen troop and leader and the Tactics jobs) is drawn to the
霸王之路 quality bar, and that redraw IS their `nes` style (`chars/<id>/nes/`, with a `walk_up` back-view row). Their
previous drawings are kept as the `nes_old` variant (`chars/<id>/nes_old/`). `compare-longmen.html` compares old and
new in grouped tabs; `chars/longmen/compare-nes-<group>.png` (heroes, lq, lq2, sects, jobs) and `town-nes.png`
show the same as pictures.

- Portraits: 48x56 busts with shading on face, hair, cloth and gear over a dithered dark backdrop in a colour the
  figure already uses near the top; tiny dark eyes without whites; the nose is only a soft skin-shadow stroke (no
  dark nostril pixels). The six heroes are drawn one by one (`src/nes2_longmen.py`, `src/nes2_longmen_more.py`);
  everyone else from a short spec per character (`src/nes2_cast_lq.py`, `nes2_cast_lq2.py`, `nes2_cast_sects.py`)
  using the shared parts in `src/nes2_kit.py`: hand-typed head tops (topknot, headband, shaved, wild, spiky, long,
  bun, twin buns, bald, official cap, melon cap, scholar cap, straw hat, hood, helmet, kerchief, crown, flat hat,
  feather crown, tiger hood), five face shapes (adult, kid, wide, thin, fat), eyes and mouths, beards (moustache,
  goatee, full, bushy, long) and masks (cloth, half, ghost, dark round glasses), robe / armour / vest / fur bodies
  with a crossed collar, and props drawn with mondraw shapes. `nes2.fit()` picks the 4 background sub-palettes, lifts
  the rest onto sprites and proves the Famicom rules.
- Field sprites: 16x24 cells, rows idle, walk, walk_side, walk_up; two sprite layers (k, skin, cloth + cloth shade,
  hair, headgear/accent). The heroes' are hand-typed (`src/nes2_longmen_sprites.py`), the rest come from the kit's
  sprite heads and body templates (`src/nes2_cast_sprites.py`). Carts, engines, ships and mounted troops keep their
  old field sprite (the vehicle); their portrait is the crew.
- `src/nes_variant.NESVariant` draws these ids from the nes2 sources (`nes2_ids()`), and `tools/export.py` adds a
  `NESOldVariant` (`nes_old`) for each of them, so a full export keeps both. `python -P tools/export_nes2.py`
  re-exports only the redrawn cast; `python -P tools/lint_nes2.py` lints it (pixel lint + Famicom proof);
  `python -P tools/compare_longmen.py` rebuilds the comparison; `python -P tools/export_ids.py <id> ...` re-exports
  any characters; `python -P tools/export_foes.py` re-exports the common foes (their human busts got the soft nose).
- 龍門鎮民 Longmen townsfolk (group `longmenTown`, `src/nes2_cast_town.py`, `src/chars/tf_*.py`): the unnamed people of
  the Longmen Quest towns (man, woman, old man, old woman, child, guard, merchant, innkeeper, monk, Daoist nun,
  boatman, bandit, cultist, scholar, blacksmith, fisherman, dancer, beggar), in the same style; the games' NPC id is
  the gallery id without `tf_`.
- 奕碩 and Jasper have a mole just to their own right of the philtrum (the viewer's left of the groove under the
  nose); Jasper's is in every portrait style (nes grid; koei, family and dq via `src/chars/jasper.py` MOLE).

## AI-painted variant (`ai`)

The Longmen Tactics characters also come as AI paintings: the style `ai` (「AI 手繪」, "AI painted"). They were
painted locally with **Animagine XL 4.0** (licence: CreativeML Open RAIL++-M) in the Longmen Tactics repo
(`C:/LongmenTactics`, `tools/ai_art.py` and `tools/ai_chibi.py`): an upper-body portrait, and a chibi full body
from the front, the side and the back (the chibis without the pixel LoRA), each on a flat background that is cut away.

- `chars/<id>/ai/portrait.webp`: 384×384, transparent.
- `chars/<id>/ai/front.webp`, `side.webp`, `back.webp`: the cut-out views (at most 156×176, soft edges); the side view
  faces right, like every sheet here (it is painted looking left and flipped).
- `chars/<id>/ai/body.webp`, `sheet.webp`, `sheet.json`: the same views in 160×184 cells, rows `idle` and `walk`
  (the front view), `walk_side` and `walk_up` (the back); one still frame each, as there are no animation frames.
- The variant and its style entry have `"painted": true`: the site draws them smooth (not pixelated) at any scale,
  and the detail view shows the three views side by side instead of the sprite player. Characters whose chibis are
  not painted yet have a portrait-only `ai` variant (no `sheet` in `files`).

`python -P tools/ai_variant.py` (re)builds it for every character with art and merges it into `chars/index.json`,
leaving everything else untouched. Re-run it when more paintings are done: views already cut are skipped (`--force`
redoes them), and paintings still being written are skipped until the next run. `--src <path>` points at another
Longmen Tactics checkout. A full `tools/export.py` rewrites index.json without the `ai` variant, so run
`tools/ai_variant.py` again after it.

## Using the assets in a game

```
chars/index.json                    styles, and every character: id, names (zh/en), faction, bio, variants[]
chars/<id>/<style>/portrait.png     the portrait, plus portrait@4x.png
chars/<id>/<style>/body.png         first idle frame, plus body@4x.png
chars/<id>/<style>/sheet.png        sprite sheet, one animation per row, plus sheet@4x.png
chars/<id>/<style>/sheet.json       frameWidth/Height, anchor (feet), animations {row, frames, fps, loop, note}
chars/<id>/ai/*.webp                the AI-painted variant (see above): webp, no @4x copies
```

- Animation names include:
  - `idle`
  - `walk` (front; in `nes` frame 2 keeps the body of frame 1 and only the bottom leg rows change, see src/nes_walk.py)
  - `move` (monsters: two frames for idle and move)
  - `walk_side` (faces right; mirror it for left)
  - `walk_down`, `walk_up`, `walk_left`, `walk_right`
  - `action` / `guard` (signature moves)
- Each variant's `animations` list in `index.json` says which names it has.
- Draw with nearest-neighbour scaling (`image-rendering: pixelated`, `imageSmoothingEnabled = false`) at whole-number scales.

## Editing or adding a character

The pixels live as text grids in Python under `src/`. Each character is one per pixel. `.` is transparent, and letters are colour slots.

- `src/nes.py`: the NES palette table and the Famicom rule checker; `src/nes_portraits.py`: the 8-bit portraits (rows of exactly 48 pixels ending in `|`); `src/nes_sprites.py`: the 16x24 field sprites; `src/nes_longmen.py`: the 龍門武林 portraits and sprites (merged into both), with the bandits and the sect master in `src/nes_longmen2.py` and more of the cast in `src/nes_longmen3.py` (merged into nes_longmen); `src/nes_walk.py`: walk frame 2 (legs only); `src/nes_beasts_art.py` + `src/nes_beasts.py`: the monsters and their encounter-screen group picture; `src/nes_variant.py`: the variant and the roster picture
- `src/pixlib.py`: grids, run-length rows, layers, palettes, strand/stroke/rotation helpers
- `src/paint.py`: soft per-material shading used by the HD-2D styles
- `src/family.py`, `src/family_portraits.py`: family portraits; `src/family_sprites.py`, `src/family_members.py`: family sprites (heads, body sizes, props, actions); `src/family_variant.py`: the variant and group picture
- `src/faces.py`: the hand-drawn portrait heads (male and female templates, jaw/age overlays)
- `src/portrait.py`, `src/chibi.py`: the `koei` portrait and chibi builders
- `src/variants.py`: what a variant provides; `src/styles.py`: style names and descriptions
- `src/chars/<id>.py`: one file per character, holding metadata, palettes, grids and `variants()`
- `src/roster.py`: the characters to export

To add a character:
1. Copy the file of the character whose style you want, e.g. `src/chars/guanyu.py` for `koei`.
2. Change `META`, `FACTION` (`wu`, `shu`, `wei`, `qun`, `west` or `longmen`), the palettes and the grids.
3. Add the id to `ROSTER` in `src/roster.py`.
4. Run `python tools/export.py`. It writes `chars/<id>/<style>/` and rebuilds `chars/index.json`.

Helpers (Python 3 with Pillow):
- `python tools/look.py <id> <style> out.png 6`: one variant zoomed
- `python tools/contact.py out.png`: every variant at 4x
- `python tools/preview.py in.png out.png 12`: zoomed grid for editing
- `python tools/thumb.py`: lobby thumbnail

## Licence

Art and code © the repository owner (ywchen0711), released under **CC BY 4.0**: you may reuse and adapt them with credit. This is a default chosen for you; change it here if you prefer another licence.
