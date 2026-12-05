# پرامپت‌های تصویر درس‌های علوم اعصاب شناختی

این فایل برای ساختن تصویرهای دوبعدی درس‌ها با ChatGPT (یا هر مدل تصویر) است.
تصویرها خودِ شکل‌اند، بدون هیچ نوشته‌ای. نام‌ها، نکته‌ها، کلیک، رنگ‌گذاری
هنگام انتخاب و انیمیشنِ جدا شدن اجزا را سایت روی تصویر می‌گذارد، به هر دو
زبان. برای همین هر بخش باید رنگ مشخص خودش را داشته باشد: سایت اجزا را از
روی رنگ جدا می‌کند.

## روش کار

1. اول «سبک مشترک» زیر را بفرست، بعد پرامپت هر تصویر را جدا بده. اگر
   تصویر خمیری و براقی که دوست داشتی (مدل انفجاری رنگی) را هم پیوست کنی،
   سبک یکدست‌تر می‌شود.
2. هر تصویر را **PNG** با اندازهٔ گفته‌شده ذخیره کن، با همان نام فایل، در
   پوشهٔ `D:\Project\neuro-art\`.
3. اگر تصویر نوشته، فلش، خط راهنما یا سایه روی زمینه داشت، همان را دوباره
   بخواه: «remove all text, labels, arrows and background shadows».
4. وقتی چند تصویر آماده شد بگو. من اجزا را خودکار جدا می‌کنم، به لایه‌های
   WebP شفاف تبدیل می‌کنم و جای شکل‌های فعلی می‌گذارم. حجم هر لایه زیر
   سقف ۴۵ کیلوبایتی صفحه می‌ماند.

دو زبان: یک تصویر برای هر دو زبان کافی است. تصویرها نوشته ندارند و نام‌ها را
سایت به فارسی یا انگلیسی رویشان می‌گذارد؛ جهت آناتومی هم در صفحهٔ فارسی برعکس
نمی‌شود. در حالت تیره هم زمینهٔ سفید حذف می‌شود، چون هر بخش جدا و با زمینهٔ
شفاف بریده می‌شود.

این تصویرها جای نمودارها و شکل‌های دقیق را نمی‌گیرند: سیگنال EEG، باندها،
ERP، نورون LIF، نمودارهای آستانه و وبر، خطای دید مولر-لایر و نقشهٔ روش‌ها با
کد کشیده می‌شوند، چون باید با عدد درس بخوانند یا هندسه‌شان دقیق باشد.

نکته‌ها:

- اگر رنگ یک بخش خیلی به همسایه‌اش نزدیک شد، بخواه دقیقاً همان کد رنگ
  جدول را بگیرد. دو بخش هم‌رنگ از هم جدا نمی‌شوند.
- آناتومی باید درست باشد. اگر جای چیزی اشتباه بود (مثلاً هیپوکامپ بالای
  تالاموس)، همان را اصلاح بخواه.
- هیچ تصویری از اسلاید استاد یا کتاب به مدل نده؛ فقط همین پرامپت‌ها و
  تصویرهای خودت.

## سبک مشترک (اول این را بفرست)

```text
You will make a series of educational neuroscience illustrations for a
bilingual course website. Keep ONE consistent style across all of them:

- Soft, glossy, clay-like 3D illustration (like a premium medical
  infographic), smooth lighting from the top left, gentle ambient occlusion.
- Each anatomical part is a clearly separate object with its OWN solid colour
  from the palette I give (use these exact colours as the base tone; shading
  may lighten or darken them, but never mix two parts' colours).
- Pure white background (#FFFFFF). No cast shadows or glow on the background,
  no gradient, no vignette, no floor.
- ABSOLUTELY NO TEXT: no labels, letters, numbers, titles, legends, icons,
  arrows, leader lines, callout boxes or watermarks anywhere.
- Anatomically correct proportions and positions, simplified for teaching.
- Landscape PNG, exactly the size I ask for, nothing cropped at the edges,
  at least 40 px of white margin around everything.

Palette (part: hex):
frontal lobe #3B7DDD, parietal lobe #F2B632, temporal lobe #9B6BD6,
occipital lobe #4DB86A, cerebellum #E0705E, midbrain #2FB3A0,
pons #3FA3E0, medulla #8C7BE0, corpus callosum #EBD3A0,
thalamus #5A6CE0, hypothalamus #F28C38, pituitary #E8C140,
amygdala #E04B62, hippocampus #B060D0, cingulate cortex #6FC3D9,
spinal cord #B9A6E8, reticular formation #F06FA8,
primary visual cortex V1 #1F9E5A, inferior temporal cortex #6B3FB8,
posterior parietal cortex #C98A10, primary motor cortex #2456B0,
somatosensory cortex #E8A020, prefrontal cortex #7FB0F0,
Broca's area #2E9CE0, Wernicke's area #C07CF0,
primary auditory cortex #8A5AE0.

Reply "ready" and wait for the first picture.
```

## ۱. مدل انفجاری مغز — `deep-exploded.png`

جای درس: «نقشهٔ مغز؛ لوب‌ها و ساختارهای زیرقشری» (نمای `deep`).

```text
Picture 1 — file deep-exploded.png, 2000 × 1400 px.

An exploded side view of the LEFT cerebral hemisphere, front of the brain
facing LEFT. The four lobes are lifted away from the centre so the deep
structures are visible, like a museum exploded model. Every part floats
separately with at least 30 px of white between any two parts.

Layout (keep it):
- Frontal lobe: upper left, a thick curved slab with gyri and sulci.
- Parietal lobe: top centre.
- Occipital lobe: far right, a crescent.
- Temporal lobe: lower left, elongated, pointing forward.
- Cerebellum: lower right, with fine parallel folia.
- In the middle, top to bottom: the corpus callosum as an arch; the thalamus
  (egg shape) under it; the hypothalamus small, in front of and below the
  thalamus; the pituitary hanging below it on a thin stalk; the amygdala a
  small almond in front of the hippocampus; the hippocampus curving backward
  like a seahorse; the brainstem below: midbrain, then the round pons, then
  the medulla tapering down.
- The lobes show realistic folded cortex on the outer surface and a smooth
  cut face where they were separated.

Use the palette colours: each lobe and each deep structure in its own
colour. No text of any kind.
```

## ۲. مغز کامل، نمای کناری — `lateral.png`

جای درس: «نقشهٔ مغز…» و «مسیر چه و کجا» (نمای `lateral`). همین تصویر حالت
«سرهم‌شده» مدل انفجاری هم هست، پس جای لوب‌ها باید با تصویر ۱ بخواند.

```text
Picture 2 — file lateral.png, 2000 × 1400 px.

The whole brain seen from the LEFT side, front facing LEFT, as one intact
object (not exploded). Same style and colours as picture 1.

- The four lobes are coloured: frontal, parietal, temporal, occipital, with
  clear boundaries along the central sulcus, the lateral (Sylvian) fissure
  and the parieto-occipital line. Realistic gyri and sulci.
- Cerebellum below the occipital lobe, brainstem going down from under the
  temporal lobe (midbrain hidden, pons and medulla visible).
- The brain fills about 80% of the width, centred, slightly above centre so
  the brainstem fits.

No text of any kind.
```

## ۲ب. مغز کامل با نواحی کارکردی — `lateral-areas.png`

جای درس: «مسیر چه و کجا» و هر درسی که نواحی را نشان می‌دهد (V1، IT، PPC،
حرکتی، حسی، بروکا، ورنیکه، شنوایی، پیش‌پیشانی). این تصویر **همان تصویر ۲**
است، فقط با نواحی رنگی؛ برای همین در همان گفت‌وگو و پشت سر تصویر ۲ بخواه.

```text
Picture 2b — file lateral-areas.png, 2000 × 1400 px.

EXACTLY the same brain as picture 2 (same pose, size, position, lighting and
folds), but now the functional areas are painted on the cortex in their own
palette colours, each a clear patch following the gyri:

prefrontal cortex (front of the frontal lobe), primary motor cortex (the
strip just in front of the central sulcus), somatosensory cortex (the strip
just behind it), Broca's area (lower back part of the frontal lobe, above the
lateral fissure), primary auditory cortex (upper edge of the temporal lobe,
inside the lateral fissure, visible as a small patch), Wernicke's area (back
of the upper temporal lobe), posterior parietal cortex (upper back of the
parietal lobe), inferior temporal cortex (lower part of the temporal lobe),
V1 (the occipital pole at the very back).

The rest of each lobe keeps its lobe colour, a little paler so the areas
stand out. No text of any kind.
```

## ۳. برش میانی مغز — `medial.png`

جای درس: «نقشهٔ مغز…» (نمای `medial`).

```text
Picture 3 — file medial.png, 2000 × 1400 px.

A midsagittal cut through the RIGHT hemisphere, seen from the cut side,
front of the brain facing LEFT. Same style and colours.

- The medial cortex coloured by lobe (frontal, parietal, occipital,
  temporal), with the cingulate gyrus as a band above the corpus callosum in
  its own colour.
- Corpus callosum as a cream arch; thalamus in the centre below it;
  hypothalamus in front of and below the thalamus; pituitary on its stalk.
- The amygdala and hippocampus shown as if seen through the temporal lobe
  (slightly translucent outline is fine), hippocampus behind the amygdala.
- Brainstem: midbrain, pons, medulla, continuing into the top of the spinal
  cord. Cerebellum behind the brainstem, its cut surface showing the
  tree-like white matter (arbor vitae).
- The reticular formation as a narrow pink core running up the middle of the
  brainstem, from the medulla through the pons into the midbrain.

No text of any kind.
```

## ۴. برش چشم — `eye.png`

جای درس: «چشم و شبکیه» (نمای `eye`).

```text
Picture 4 — file eye.png, 2000 × 1400 px.

A horizontal cross-section of the RIGHT eyeball seen from above. Light
enters from the LEFT; the optic nerve leaves to the RIGHT. Same clay style.
Each part a distinct colour (choose clearly different hues and keep them):

cornea (clear blue-white), aqueous humour (very light cyan), iris (brown,
cut in two halves above and below the pupil), the pupil gap, lens (pale
yellow, biconvex), ciliary body (pink, holding the lens), vitreous body
(very light lavender, filling the eye), retina (orange-red thin layer lining
the back), the fovea (a small pit in the retina directly opposite the lens),
choroid (dark red layer outside the retina), sclera (white-grey outer wall),
optic nerve (yellow, leaving slightly to the nose side of the fovea).

The eyeball is centred and fills about 70% of the height. No text.
```

## ۵. برش گوش — `ear.png`

جای درس: «شنوایی» (نمای `ear`).

```text
Picture 5 — file ear.png, 2000 × 1400 px.

A coronal section of the RIGHT ear, outer ear on the LEFT, inner ear on the
RIGHT. Same clay style. Each part a distinct colour:

pinna (skin tone), ear canal (light pink tube), eardrum (thin translucent
membrane at the end of the canal), malleus, incus and stapes (three small
bones in a chain, each its own shade of ivory/beige/sand), middle-ear cavity
(pale blue air space), Eustachian tube (going down and forward from the
middle ear), vestibule (small chamber), three semicircular canals (loops,
light green), cochlea (snail spiral, coral), auditory nerve (yellow, leaving
the cochlea to the right).

Leave white space between the outer, middle and inner ear so each can be
separated. No text.
```

## ۶. مسیر بینایی از زیر — `visual-pathway.png`

جای درس: «مسیر بینایی» (نمای `pathway`).

```text
Picture 6 — file visual-pathway.png, 2000 × 1400 px.

The visual pathway seen from BELOW the brain, eyes at the TOP of the
picture, back of the head at the BOTTOM. The brain is a faint pale-grey
silhouette; only the pathway is coloured. Same clay style.

Each structure is ONE solid colour (the website draws the moving signals
and the crossing fibres on top, so do not colour fibres by eye):

- Two eyeballs at the top; the retina inside them orange-red.
- Optic nerves (yellow) going back from each eye, meeting at the optic
  chiasm (an X shape, coral).
- Optic tracts (light blue) from the chiasm to the lateral geniculate nucleus
  on each side (LGN, a small knee-shaped body, purple).
- A thin branch to the superior colliculus (two small bumps near the
  midline, teal).
- Optic radiations (pale violet, fanning) from each LGN back to the primary
  visual cortex at the occipital pole (V1, green #1F9E5A, one patch each
  side).

Symmetric, centred. No text.
```

## ۷. سر از بالا برای سیستم ۱۰–۲۰ — `eeg-head.png`

جای درس: «سیستم ۱۰–۲۰» (نمای `eeg1020`). جای الکترودها را سایت با هندسهٔ
دقیق روی تصویر می‌گذارد، پس اندازهٔ دایره مهم است.

```text
Picture 7 — file eeg-head.png, 2000 × 1400 px.

A head seen from DIRECTLY ABOVE, nose pointing UP, ears on the left and
right. Clean, bald, smooth scalp in a soft skin tone, same clay style.

Strict geometry: the head outline is a perfect circle with its centre at
x = 1000, y = 740 and a radius of 575 px. The nose is a small bump at the
top of the circle; the ears are small ovals touching the left and right
edges of the circle at the centre height.

No electrodes, no lines, no grid, no hair, no text.
```

## ۸. نردبان سطح‌های تحلیل — `levels.png`

جای درس: «نقشهٔ علوم اعصاب شناختی» (پرسش «الکترود EEG کدام سطح را جمع
می‌کند؟»).

```text
Picture 8 — file levels.png, 2400 × 1600 px.

Six square tiles in a grid of 3 columns × 2 rows, each tile exactly
800 × 800 px, each object centred in its tile on white, all in the same clay
style (choose harmonious colours, one main colour per tile):

1. top left: a molecule — an ion channel protein in a cell membrane;
2. top middle: a synapse — an axon terminal with vesicles facing a dendrite;
3. top right: a single pyramidal neuron with dendrites and an axon;
4. bottom left: a local circuit — a small cortical column with a few
   connected neurons;
5. bottom middle: a brain region — a patch of folded cortex lifted out;
6. bottom right: the whole brain, side view.

No text, no numbers, no borders between tiles.
```
