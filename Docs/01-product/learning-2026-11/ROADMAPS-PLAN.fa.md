# نقشه‌های راه (Roadmaps): ایده و برنامهٔ اجرایی

| فیلد | مقدار |
|---|---|
| وضعیت | **پیشنهاد**. پیش از اجرا، مالک باید تصمیم‌های §۱۰ را بگیرد |
| تاریخ | 2026-12-11 |
| مالک‌های اجرا | مخزن دوره‌ها (`tahamohamadi-website-courses`)، `Back-End`، `Front-End/public-site`، `Front-End/admin-panel` |
| مرجع‌ها | `Docs/02-architecture/PUBLIC-LEARNING.fa.md`، `Docs/03-contracts/LMD-BUNDLE-V2.md`، `curriculum/` در مخزن دوره‌ها، `src/lib/learning/course-map.ts` |
| مخاطب | مدل‌های اجرایی کوچک‌تر. هر تسک §۸ باید جدا از بقیه قابل اجرا باشد |

---

## ۱. ایده در یک بند

کنار «دوره‌ها» در بخش آموزش، بخش **«نقشهٔ راه»** هم بیاید. هر نقشه به یک پرسش پاسخ می‌دهد: «برای رسیدن به X، چه چیزهایی را و به چه ترتیبی باید یاد بگیرم؟» X می‌تواند یک **موضوع** باشد (ریاضیات برای هوش مصنوعی) یا یک **نقش یا مهارت** (مهندس یادگیری ماشین، تحلیل‌گر داده، مهندس رباتیک). هر گره نقشه، اگر محتوایش در سایت هست، **مستقیم به درس، فصل یا دورهٔ همان موضوع پیوند دارد**. اگر نیست، صادقانه می‌گوید «هنوز در سایت نیست» و چند منبع بیرونیِ بررسی‌شده معرفی می‌کند. در جهت برعکس هم پیوند هست: هر درس و دوره نشان می‌دهد در کدام نقشه‌ها و کدام مرحله قرار دارد.

ایده از roadmap.sh گرفته شده، ولی سه چیز آن را متفاوت می‌کند:

1. **به محتوای واقعی وصل است.** roadmap.sh بیشتر به منابع بیرونی می‌فرستد. اینجا هر گره تا جای ممکن به یک درس منتشرشده با تمرین و پاسخ می‌رسد.
2. **پیشرفت خواننده را می‌شناسد.** همان پیشرفت محلی آموزش (`lx:v2`) رنگ گره‌ها را تعیین می‌کند و «گام بعدی تو» را پیشنهاد می‌دهد. حساب کاربری لازم نیست.
3. **با زبان بصری موجود هماهنگ است.** نقشهٔ فصل در صفحهٔ دوره (`course-map.ts`) یک **خط مترو** است: درس‌ها ایستگاه‌اند. نقشهٔ راه **شبکهٔ مترو** است: مرحله‌ها، ایستگاه‌ها و تقاطع‌ها میان دوره‌ها. خواننده یک استعاره را در دو مقیاس می‌بیند.

---

## ۲. آنچه الان داریم (شواهد)

ساختن این بخش از صفر شروع نمی‌شود. بیشتر مواد خام آماده است:

| دارایی | محل | چه چیزی به ما می‌دهد |
|---|---|---|
| کاتالوگ ۴۵ دوره با پیش‌نیازِ سطح دوره | `tahamohamadi-website-courses/curriculum/course-catalog.json` | گراف درس‌به‌درس در سطح دوره (مثلاً `deep-learning ← machine-learning-foundations, calculus, mathematical-optimization`). ۱۰ دوره `authored` و ۳۵ دوره `planned` |
| ۱۸ حوزه با عنوان دوزبانه | `curriculum/domains.json` | دسته‌بندی نقشه‌ها و رنگ‌نکردن بی‌دلیل |
| ۸ مسیر یادگیریِ ترتیبی | `curriculum/learning-paths/*.json` (`ai-foundations`، `mathematics-for-ai`، `wearable-intelligence`، …) | پیش‌نویس ترتیب دوره‌ها. اعتبارسنج، رعایت پیش‌نیاز را چک می‌کند (`scripts/check_curriculum.py:79`) |
| track ریاضیات برای AI | `curriculum/tracks/mathematics-for-ai/track.json` | ارجاع به roadmap.sh/machine-learning و یادداشت «UI مسیر را جدا در سایت عمومی منتشر کن». یعنی این بخش قبلاً پیش‌بینی شده است |
| پیش‌نیاز درس‌به‌درس | `Lesson.requires` (M2M در `Back-End/apps/content/models.py:1770`) و `requires` در LMD | فقط **درون یک دوره**. پیوند میان دوره‌ها وجود ندارد |
| مفاهیم هر درس | `Lesson.concepts` (JSON، فهرست slug) | پایهٔ پیشنهاد خودکار پیوند در زمان تألیف (§۳.۷) |
| نقشهٔ فصل | `Front-End/public-site/src/lib/learning/course-map.ts` | SVG ایستا در زمان build، رنگ‌آمیزی با پیشرفت. الگوی رندر نقشهٔ راه |
| گروه‌بندی دوره‌ها | `src/lib/learning/course-groups.ts` | دسته‌بندی دستی در frontend. با نقشهٔ راه، این دسته‌بندی منبع دوم پیدا می‌کند |
| پیشرفت محلی و همگام‌سازی | `src/learning/progress.ts` (`lx:v2`)، `src/learning/sync.ts` | وضعیت `done` هر درس با کلید `course/lesson`، و merge میان دستگاه‌ها |
| خط انتشار از مخزن | `Back-End/apps/api/learning_repo_sync.py` (`POST /api/learning/bundle-sync`) و workflow `sync to site` | الگوی دقیق برای همگام‌سازی نقشه‌ها |
| بازسازی سایت پس از انتشار | `Back-End/apps/rebuild/services.py::enqueue_content_invalidation` | ساخت دوبارهٔ صفحه‌ها پس از انتشار نقشه |
| دوره‌های زنده | `GET /api/courses/en` (2026-12-11) | calculus (71 درس)، cognitive-neuroscience (20)، discrete-mathematics (67)، elementary-linear-algebra (73)، english-language (75)، information-theory (8)، mathematical-optimization (52)، mathematical-prerequisites (38)، numerical-methods (53)، statistics-and-probability (93) |

**نتیجه.** برای نخستین نقشه («ریاضیات برای هوش مصنوعی») ترتیب دوره‌ها، پیش‌نیازها و بیشتر درس‌ها آماده‌اند. کار اصلی، تبدیل مسیر ترتیبیِ دوره‌ها به گراف موضوعی است که هر گره‌اش به درس مشخص پیوند دارد.

---

## ۳. ایدهٔ پخته‌شده

### ۳.۱ دو نوع نقشه

| نوع (`kind`) | پرسش | مثال | ساختار |
|---|---|---|---|
| `subject` | «این حوزه را از کجا تا کجا یاد بگیرم؟» | ریاضیات برای AI، آمار برای پژوهش | بیشتر گره‌ها به درس و فصل پیوند دارند |
| `role` | «برای این کار چه مهارت‌هایی لازم است؟» | مهندس یادگیری ماشین، پژوهشگر علوم شناختی محاسباتی، مهندس رباتیک | گره‌ها بیشتر به دوره یا **نقشهٔ دیگر** پیوند دارند. مثلاً گرهٔ «ریاضیات» در نقشهٔ ML کل نقشهٔ «ریاضیات برای AI» را باز می‌کند |

نقشه‌های نقش، نقشه‌های موضوع را تکرار نمی‌کنند. به آن‌ها پیوند می‌دهند. این کار نگه‌داری را کم می‌کند: اصلاح یک نقشهٔ موضوع در همهٔ نقشه‌های نقش دیده می‌شود.

### ۳.۲ ساختار: مرحله، گره، یال

- **مرحله (`stage`)**: ستون فقرات عمودی نقشه، مثل «پایه‌ها»، «ابزار اصلی»، «تخصص». مرحله‌ها ترتیب دارند. نویسنده مختصات نمی‌نویسد. چیدمان را یک تابع قطعی در زمان build می‌سازد (§۶.۳). این کار برای مدل کوچک و برای قرینه‌سازی RTL ساده است.
- **گره (`node`)**: یک موضوع یا مهارت. فیلد `importance` یکی از این سه است:
  - `core`: لازم است. روی خط اصلی نمایش داده می‌شود.
  - `optional`: مفید است، ولی می‌شود از آن گذشت. شاخهٔ کناری است.
  - `choice`: «یکی از این‌ها». گره‌های هم‌گروه (`choice: <group>`) در یک مرحله با برچسب «یکی را انتخاب کن» کنار هم می‌آیند. مثال: PyTorch یا JAX.
- **یال (`requires`)**: پیش‌نیاز صریح میان گره‌ها. فقط به گره‌ای در همان مرحله یا مرحلهٔ قبل اشاره می‌کند و دور ندارد. ترتیب مرحله‌ها خودش ترتیب پیشنهادی است. `requires` فقط برای وابستگی‌هایی است که از ترتیب پیداست نیستند.

### ۳.۳ گره به چه چیزی پیوند دارد؟

هر گره فهرستی از `links` دارد. هر پیوند دقیقاً یکی از این پنج نوع است:

| کلید | مقدار | مقصد عمومی |
|---|---|---|
| `course` | `calculus` | `/{locale}/education/calculus/` |
| `chapter` | `calculus/ch3` | صفحهٔ دوره، لنگر فصل (`#ch-ch3`، از روی markup واقعی `CourseHome.astro` تأیید شود) |
| `lesson` | `calculus/chain-rule` | `/{locale}/education/calculus/lessons/chain-rule/` |
| `roadmap` | `mathematics-for-ai` | `/{locale}/roadmaps/mathematics-for-ai/` |
| `resources` (فهرست جدا) | URL بیرونی + نوع + زبان + رایگان یا نه | پیوند بیرونی با `rel="noopener"` |

قواعد صداقت:

- پیوند داخلی فقط وقتی **پیوند فعال** است که مقصد در همان زبان منتشر شده باشد. در غیر این صورت، گره بدون پیوند می‌ماند و برچسب «هنوز در سایت نیست» می‌گیرد. هیچ‌وقت تاریخ یا «به‌زودی» نمی‌گیرد (`AGENTS.md`: «release state را جعل نکن»).
- منبع بیرونی فقط وقتی می‌آید که مالک آن را در فایل نوشته باشد. حداکثر سه منبع برای هر گره. منبع، جایگزین درس نیست. در پنل کناری زیر عنوان «منابع بیرونی» می‌آید.
- هیچ یالی خودکار ساخته نمی‌شود. نه از روی شباهت عنوان و نه از روی `concepts`. پیشنهاد خودکار فقط **در زمان تألیف** است و نویسنده آن را می‌پذیرد یا رد می‌کند (§۳.۷). این همان اصل Knowledge Atlas است: «no inferred edges».

### ۳.۴ وضعیت گره برای خواننده

دو لایهٔ مستقل وضعیت هست. یکی برای **محتوا** است و در زمان build ثابت می‌شود. دیگری برای **خواننده** است و با JavaScript و از روی پیشرفت محلی ساخته می‌شود:

| لایه | مقدارها | منبع |
|---|---|---|
| محتوا | `on-site` (همهٔ پیوندهای داخلی منتشرشده‌اند)، `partial` (بعضی)، `external` (فقط منبع بیرونی)، `none` (هیچ پیوندی ندارد؛ فقط توضیح) | API در زمان build |
| خواننده | `todo`، `doing`، `done`، `known` («این را بلدم») | `lx:v2` |

قاعدهٔ محاسبهٔ وضعیت خواننده (`src/learning/roadmap-progress.ts`):

- `known` اگر خواننده دستی «بلدم» زده باشد. بر همه مقدم است.
- `lesson`: `done` اگر `lessons['course/lesson'].done`؛ `doing` اگر `seen.length > 0`.
- `chapter` و `course`: نسبت درس‌های `done` به درس‌های منتشرشدهٔ آن فصل یا دوره. ۱۰۰٪ یعنی `done` و بیشتر از صفر یعنی `doing`. فهرست درس‌ها در زمان build در `data-*` گره نوشته می‌شود.
- `roadmap`: نسبت گره‌های `core` آن نقشه که `done` یا `known` هستند. این نسبت در زمان build حساب نمی‌شود. فهرست کلیدهای درس آن نقشه در payload هست.
- گره با چند پیوند: از قاعدهٔ بالا روی همهٔ کلیدهای درسِ جمع‌شده.
- گرهٔ بدون پیوند داخلی: فقط `todo` یا `known`.

### ۳.۵ «گام بعدی تو»

بالای نقشه یک نوار کوچک هست: «گام بعدی پیشنهادی: [گره]». این گره، نخستین گرهٔ `core` به ترتیب مرحله است که هنوز `done` یا `known` نیست و همهٔ `requires` آن `done` یا `known` شده‌اند. اگر آن گره به درس پیوند دارد، دکمه مستقیم نخستین درسِ ناتمامش را باز می‌کند. این ویژگی همان چیزی است که نقشهٔ ایستا ندارد و خواننده را از «چه بخوانم؟» به «این را بخوان» می‌رساند.

### ۳.۶ پیوند برعکس: از درس به نقشه

درخواست مالک دو طرف دارد: بخش‌هایی از آموزش که پیش‌نیاز یا بخشی از مسیر یک مهارت‌اند، به نقشه پیوند بخورند.

- **صفحهٔ درس**: کادر کوچک «این درس در این مسیرهاست» با فهرست `نام نقشه ← مرحله ← گره`. هر مورد به `/{locale}/roadmaps/{slug}/#n-{nodeId}` می‌رود.
- **صفحهٔ دوره**: همان کادر در سطح دوره. شامل نقشه‌هایی است که به خود دوره، یکی از فصل‌ها یا یکی از درس‌هایش پیوند دارند.
- **پیش‌نیاز میان‌دوره‌ای**: اگر گرهٔ یک درس در نقشه، `requires` به گره‌ای در دورهٔ دیگر داشته باشد، کادر «پیش از این درس» در صفحهٔ درس آن را با برچسب «طبق نقشهٔ [نام]» نشان می‌دهد. این پیوند صریح است، چون نویسنده یال را نوشته. در فاز ۴، `requires` در LMD هم می‌تواند `course/lesson` بپذیرد (§۹).

این پیوندهای برعکس **در زمان build** ساخته می‌شوند: سایت همهٔ نقشه‌های منتشرشده را می‌گیرد و یک نمایه از کلید درس به گره‌ها می‌سازد. API درس تغییر نمی‌کند.

### ۳.۷ تألیف کم‌دردسر

- فایل نقشه در مخزن دوره‌ها نوشته می‌شود، کنار درس‌ها، با همان چرخهٔ PR، CI، merge و همگام‌سازی.
- ابزار `scripts/roadmapkit.py suggest <roadmap>` برای هر گره، از روی عنوان انگلیسی و `concepts` درس‌ها، درس‌های احتمالی را پیشنهاد می‌دهد. خروجی فقط چاپ می‌شود و فایل تغییر نمی‌کند.
- ابزار `roadmapkit.py check` پیوندهای شکسته را پیش از merge می‌گیرد: slug نامعتبر، درس حذف‌شده، دورهٔ `planned`.
- skill جدید `/roadmap` در Claude Code و بخش جدید در `PROMPT.md` برای ChatGPT، مثل `/lesson`.

### ۳.۸ آنچه این بخش نیست

- کپی roadmap.sh نیست. محتوای roadmap.sh مجوز خودش را دارد. فقط می‌شود از آن **به‌عنوان چک‌لیست مرجع** استفاده کرد و آن را در `reference` ثبت کرد. متن و درخت موضوع‌ها کپی نمی‌شود.
- سامانهٔ ثبت‌نام، گواهی یا رتبه‌بندی نیست. حساب کاربری لازم نیست.
- canvas، WebGL یا شبیه‌سازی فیزیکی نیست. SVG ایستا + HTML معنایی است. پیام حافظه: فایل‌های بزرگ‌تر از ~۴۵ KB از ایران گیر می‌کنند.
- تقویم یا وعدهٔ انتشار دوره‌ها نیست.

---

## ۴. قرارداد داده: Roadmap file v1

### ۴.۱ محل و نام

`tahamohamadi-website-courses/roadmaps/<slug>.yaml`، یک فایل برای هر نقشه. `slug` با الگوی `^[a-z0-9]+(-[a-z0-9]+)*$` است و با نام فایل برابر است. YAML انتخاب شد چون مالک و ChatGPT راحت‌تر آن را می‌نویسند و `pyyaml` در CI هست. `curriculum/learning-paths/*.json` دست نمی‌خورد و پیش‌نویس برنامه‌ریزی می‌ماند. نقشه‌ها منبع انتشارند.

### ۴.۲ نمونهٔ کامل

```yaml
roadmap: 1                      # نسخهٔ قالب؛ باید 1 باشد
slug: mathematics-for-ai
kind: subject                   # subject | role
domain: math                    # id از curriculum/domains.json
position: 10                    # ترتیب در فهرست نقشه‌ها (کوچک‌تر = بالاتر)
reference:                      # اختیاری؛ فقط منشأ، متن کپی نمی‌شود
  - title: "Machine Learning roadmap (roadmap.sh)"
    url: https://roadmap.sh/machine-learning
    note: "Only the five math areas were used as a checklist."
fa:
  title: ریاضیات برای هوش مصنوعی
  summary: "ریاضیاتی که برای خواندن مقاله‌ها و ساختن مدل‌های یادگیری ماشین لازم است."
  audience: "دانشجوی مهندسی یا علوم پایه که می‌خواهد وارد یادگیری ماشین شود."
en:
  title: Mathematics for AI
  summary: "The mathematics you need to read ML papers and build models."
  audience: "Engineering or science students moving into machine learning."
stages:
  - id: foundations
    fa: { title: پایه‌ها }
    en: { title: Foundations }
    nodes:
      - id: algebra-review
        importance: core
        fa: { label: مرور جبر و توابع, summary: "جبر، توابع و نمادگذاری که بقیهٔ مسیر فرض می‌گیرد." }
        en: { label: Algebra and functions, summary: "Algebra, functions and notation the rest assumes." }
        links:
          - course: mathematical-prerequisites
      - id: proofs
        importance: optional
        fa: { label: استدلال و اثبات, summary: "…" }
        en: { label: Proof and logic, summary: "…" }
        links:
          - chapter: discrete-mathematics/ch1
  - id: linear-algebra
    fa: { title: جبر خطی }
    en: { title: Linear algebra }
    nodes:
      - id: vectors
        importance: core
        requires: [algebra-review]
        fa: { label: بردارها, summary: "…" }
        en: { label: Vectors, summary: "…" }
        links:
          - lesson: elementary-linear-algebra/vectors-in-rn   # slug واقعی را از bundle بخوان
      - id: tensors
        importance: optional
        fa: { label: تانسورها, summary: "…" }
        en: { label: Tensors, summary: "…" }
        resources:
          - url: https://example.org/tensors   # فقط منبعی که مالک بررسی کرده
            kind: article                      # course | book | article | video | tool
            lang: en
            free: true
            title: "…"                         # عنوان به زبان اصلی منبع
```

> slugهای درس در این نمونه **فرضی‌اند**. اجراکننده نباید آن‌ها را در فایل واقعی بنویسد. فقط slugهای واقعی خوانده‌شده از `courses/<course>/` مجازند.

### ۴.۳ فیلدها

| سطح | فیلد | الزامی | قاعده |
|---|---|---|---|
| ریشه | `roadmap` | بله | `1` |
| | `slug` | بله | الگوی slug، برابر نام فایل |
| | `kind` | بله | `subject` یا `role` |
| | `domain` | بله | در `curriculum/domains.json` باشد |
| | `position` | نه | عدد صحیح، پیش‌فرض `100` |
| | `reference[]` | نه | `title`، `url` (https)، `note` |
| | `locales` | نه | پیش‌فرض `[fa, en]`. مقدار `[fa]` یعنی فقط فارسی (مثل LMD) |
| | `fa` / `en` | بله برای هر زبانِ `locales` | `title` (≤ ۸۰)، `summary` (≤ ۳۰۰)، `audience` (اختیاری، ≤ ۲۰۰). متن ساده |
| مرحله | `id` | بله | slug، یکتا در نقشه |
| | `fa.title` / `en.title` | بله | ≤ ۶۰ |
| گره | `id` | بله | slug، یکتا **در کل نقشه** (لنگر `#n-{id}`) |
| | `importance` | نه | `core` (پیش‌فرض)، `optional`، `choice` |
| | `choice` | اگر `importance: choice` | شناسهٔ گروه. حداقل دو گره در همان مرحله با همین مقدار |
| | `requires` | نه | id گره‌ها در همان مرحله یا مرحلهٔ قبل |
| | `fa.label` / `en.label` | بله | ≤ ۳۲ نویسه (روی نقشهٔ SVG جا شود) |
| | `fa.summary` / `en.summary` | نه | ≤ ۴۰۰، متن ساده |
| | `links[]` | نه | هر عضو دقیقاً یکی از `course`، `chapter`، `lesson`، `roadmap` |
| | `resources[]` | نه | حداکثر ۳. `url` (https)، `kind`، `lang` (`fa`/`en`/…)، `free` (bool)، `title` |
| حد کل | — | — | حداکثر ۱۲ مرحله و ۱۲۰ گره. هر مرحله حداکثر ۱۴ گره |

### ۴.۴ خطاها و هشدارها

یک مجموعه کد مشترک، در `roadmapkit.py` و در parser بک‌اند:

| کد | نوع | معنا |
|---|---|---|
| `RM_YAML` | خطا | YAML نامعتبر یا ریشه mapping نیست |
| `RM_FIELD` | خطا | فیلد الزامی نیست یا مقدارش نامعتبر است (همراه با مسیر فیلد، مثل `stages[1].nodes[0].en.label`) |
| `RM_LOCALE` | خطا | یکی از زبان‌های `locales` برای ریشه، مرحله یا گره نیامده |
| `RM_DUP_ID` | خطا | id تکراری برای مرحله یا گره |
| `RM_UNKNOWN_REQUIRES` | خطا | `requires` به گرهٔ ناموجود اشاره می‌کند |
| `RM_FORWARD_REQUIRES` | خطا | `requires` به گره‌ای در مرحلهٔ بعدی اشاره می‌کند |
| `RM_CYCLE` | خطا | دور در `requires` |
| `RM_CHOICE` | خطا | گروه `choice` با کمتر از دو گره، یا گره‌هایی در مرحله‌های مختلف |
| `RM_LINK` | خطا | پیوند بیش از یک کلید دارد یا کلیدش ناشناخته است |
| `RM_LINK_UNKNOWN` | خطا (مخزن) / هشدار (بک‌اند) | دوره، فصل، درس یا نقشهٔ مقصد وجود ندارد |
| `RM_LINK_PLANNED` | هشدار | دورهٔ مقصد در کاتالوگ `planned` است. گره «هنوز در سایت نیست» نشان داده می‌شود |
| `RM_LINK_UNPUBLISHED` | هشدار (فقط بک‌اند) | مقصد هست ولی در آن زبان منتشر نشده |
| `RM_URL` | خطا | URL غیر https یا نامعتبر |
| `RM_TOO_LONG` | خطا | طول متن یا تعداد از حد §۴.۳ بیشتر است |
| `RM_ROADMAP_CYCLE` | خطا | نقشه‌ها از طریق پیوند `roadmap` به هم دور می‌سازند (A → B → A) |
| `RM_EMPTY_NODE` | هشدار | گره نه `links` دارد و نه `resources` |

در بک‌اند، `RM_LINK_UNKNOWN` هشدار است نه خطا. دلیل: نقشه ممکن است پیش از درس همگام شود. گره بدون پیوند فعال نمایش داده می‌شود و گزارش ادمین آن را فهرست می‌کند.

---

## ۵. معماری و جریان

```text
roadmaps/<slug>.yaml  (مخزن دوره‌ها)
   │  PR → CI: roadmapkit.py check  (خطا = merge ممنوع)
   ▼ merge به main
workflow "sync to site": برای هر فایل تغییرکرده در roadmaps/**
   │  POST /api/learning/roadmap-sync?slug=<slug>&source=<repo/path>   (Bearer LEARNING_SYNC_TOKEN، بدنه = YAML)
   ▼
Back-End: parse + validate → Roadmap(row)
   • نقشهٔ جدید → status=draft
   • نقشهٔ منتشرشده → document جایگزین، version+1، انتشار دوباره، enqueue rebuild
   ▼
Admin: صفحهٔ «نقشه‌های راه» → مالک پیش‌نمایش، گزارش پیوندها، انتشار
   ▼  publish → enqueue_content_invalidation
Public site (Astro build):
   GET /api/roadmaps/{locale}            → /{locale}/roadmaps/
   GET /api/roadmaps/{locale}/{slug}     → /{locale}/roadmaps/{slug}/
   + نمایهٔ برعکس از کلید درس به گره‌ها → کادر «در این مسیرها» در صفحه‌های درس و دوره
```

این جریان دقیقاً همان مدل درس‌هاست. CMS دروازهٔ انتشار می‌ماند (حافظه: content-source-stays-django-cms). نقشهٔ جدید فقط با تأیید مالک عمومی می‌شود.

### ۵.۱ مدل بک‌اند

یک ردیف برای هر نقشه، **مستقل از زبان**. ساختار گره‌ها و یال‌ها در هر دو زبان یکی است و فقط متن فرق دارد، پس سند دوزبانه در `JSONField` می‌ماند. جدول جدا برای گره‌ها لازم نیست: گره‌ها فقط با هم خوانده و نوشته می‌شوند و جست‌وجوی تکی ندارند.

```python
# Back-End/apps/content/models.py  (کنار Lesson)
class RoadmapKind(models.TextChoices):
    SUBJECT = "subject", "Subject"
    ROLE = "role", "Role"


class Roadmap(LifecycleMixin):
    """Learning roadmap (ROADMAP-V1). One locale-neutral row; text for both
    locales lives in ``document``. Authored in the courses repo and synced."""

    slug = models.SlugField(max_length=120, unique=True)
    kind = models.CharField(max_length=16, choices=RoadmapKind.choices)
    domain = models.CharField(max_length=60, blank=True)
    position = models.IntegerField(default=100)
    locales = models.JSONField(default=list)          # ["fa", "en"]
    document = models.JSONField(default=dict)         # canonical, validated (normalised YAML)
    version = models.PositiveIntegerField(default=1)
    source = models.CharField(max_length=300, blank=True)
    synced_at = models.DateTimeField(null=True, blank=True)
    link_report = models.JSONField(default=list, blank=True)  # warnings from last sync

    class Meta:
        db_table = "content_roadmap"
        ordering = ["position", "slug"]

    def title(self, locale: str) -> str:
        return (self.document.get(locale) or {}).get("title", self.slug)
```

پیش از نوشتن، اجراکننده باید تأیید کند که `LifecycleMixin` (`models.py:83`) فیلد locale نمی‌خواهد و `ContentManager().public()` برای مدل بدون locale کار می‌کند. اگر کار نکرد، فیلتر `status=published, published_at<=now` را مستقیم بنویسد.

### ۵.۲ API عمومی

`GET /api/roadmaps/{locale}`، که فقط نقشه‌های منتشرشده‌ای را برمی‌گرداند که `locale` در `locales` آن‌ها هست:

```json
{"items": [{"slug": "mathematics-for-ai", "kind": "subject", "domain": "math",
  "title": "Mathematics for AI", "summary": "…", "stageCount": 6, "nodeCount": 34,
  "onSiteCount": 27, "version": 3, "updatedAt": "2026-12-20T10:00:00Z"}]}
```

`GET /api/roadmaps/{locale}/{slug}`، که پیوندها را **در لحظهٔ پاسخ** با وضعیت انتشار همان زبان resolve می‌کند:

```json
{
  "slug": "mathematics-for-ai", "kind": "subject", "domain": "math", "version": 3,
  "title": "…", "summary": "…", "audience": "…",
  "alternateAvailable": true,
  "reference": [{"title": "…", "url": "…", "note": "…"}],
  "stages": [{"id": "foundations", "title": "Foundations", "nodes": [{
     "id": "algebra-review", "importance": "core", "choice": null,
     "label": "Algebra and functions", "summary": "…", "requires": [],
     "contentState": "on-site",
     "links": [{"kind": "course", "ref": "mathematical-prerequisites",
                "title": "Mathematical Prerequisites",
                "href": "/en/education/mathematical-prerequisites/",
                "published": true,
                "lessonKeys": ["mathematical-prerequisites/…", "…"]}],
     "resources": []
  }]}]
}
```

- `href` فقط وقتی پر است که `published: true` باشد. در غیر این صورت `null` است و `title` از slug ساخته می‌شود.
- `lessonKeys`: کلیدهای پیشرفت (`course/lesson`، با همان قالب `src/learning/events.ts::lessonKey`) برای درس‌های منتشرشدهٔ آن پیوند. برای `lesson` یک کلید است. برای `chapter` و `course` همهٔ درس‌های منتشرشده. برای `roadmap` درس‌های گره‌های `core` آن نقشه، فقط یک سطح.
- `contentState` طبق §۳.۴ است.
- `404` با پاکت خطای استاندارد (`Docs/03-contracts/ERROR-CONTRACT.md`) برگردانده می‌شود اگر نقشه نباشد یا در این زبان منتشر نشده باشد.

### ۵.۳ مسیرهای عمومی

| مسیر | محتوا |
|---|---|
| `/{locale}/roadmaps/` | فهرست نقشه‌ها، دسته‌بندی‌شده با `kind` و سپس `domain` |
| `/{locale}/roadmaps/{slug}/` | یک نقشه. لنگر گره `#n-{nodeId}` |

مسیر سطح بالا انتخاب شده و نه `/education/roadmaps/`، چون `/{locale}/education/{slug}/` الان مال دوره‌هاست و `roadmaps` با slug دوره تداخل می‌کند. در ناوبری، نقشه‌ها **زیرمجموعهٔ آموزش** دیده می‌شوند (تصمیم D1).

---

## ۶. طراحی صفحه (UX)

پیش از هر کار بصری: `Docs/references/frontend-design-authority/README.md` و skill `frontend-design` را بخوان. حافظهٔ مالک: یک رنگ تأکیدی، سطح‌های خنثی، آرام و منظم، یک نمایش اصلی در هر صفحه، بی هیچ موتیف تزئینی. هر دو پوسته (روشن و تیره) و هر دو زبان (RTL و LTR) هم‌ارز باشند.

### ۶.۱ صفحهٔ فهرست `/{locale}/roadmaps/`

- عنوان، یک جمله توضیح، و دو گروه: «مسیرهای موضوعی» و «مسیرهای شغلی و مهارتی».
- کارت هر نقشه: عنوان، خلاصه، `nodeCount` گام، «`onSiteCount` گام با درس در سایت»، و یک **مینیاتور خطی** (نوار افقی با یک نقطه برای هر مرحله، SVG کمتر از ۱ KB). اگر خواننده پیشرفت داشته باشد، JS درصد پیشرفت را روی کارت می‌نویسد.
- در صفحهٔ `/{locale}/education/` یک نوار تب «دوره‌ها | نقشه‌های راه» بالای فهرست دوره‌ها اضافه می‌شود (D1). تب‌ها لینک ساده‌اند، نه tabpanel با JS، تا بدون JS هم کار کنند.

### ۶.۲ صفحهٔ نقشه `/{locale}/roadmaps/{slug}/`

ترتیب بخش‌ها:

1. **سرصفحه**: عنوان، `audience`، خلاصه، سه عدد (مرحله‌ها، گام‌ها، گام‌های داخل سایت)، راهنمای نمادها (`core`، `optional`، `choice`، «در سایت»، «بیرونی»).
2. **نوار «گام بعدی تو»** (فقط با JS، در غیر این صورت نمایش داده نمی‌شود) + دکمهٔ «نمایش فقط گام‌های اصلی».
3. **نقشه (SVG در زمان build)**: فقط از عرض ۷۲۰px به بالا نمایش داده می‌شود. هر گره یک `<a href="#n-{id}">` درون SVG است.
4. **فهرست مرحله‌ها (HTML معنایی)**: همیشه در DOM هست. در موبایل همین فهرست به‌شکل خط زمانی عمودی، خودِ نقشه است:
   ```html
   <ol class="rm-stages">
     <li class="rm-stage" id="s-foundations">
       <h2>پایه‌ها</h2>
       <ul class="rm-nodes">
         <li class="rm-node" id="n-algebra-review" data-importance="core"
             data-content="on-site" data-keys="mathematical-prerequisites/a mathematical-prerequisites/b">
           <h3>مرور جبر و توابع</h3>
           <p>…summary…</p>
           <p class="rm-req">پیش‌نیاز: <a href="#n-…">…</a></p>
           <ul class="rm-links"><li><a href="/fa/education/mathematical-prerequisites/">پیش‌نیازهای ریاضی</a> <span>دوره</span></li></ul>
           <details class="rm-res"><summary>منابع بیرونی (۲)</summary>…</details>
           <button class="rm-known" hidden>این را بلدم</button>  <!-- JS نمایانش می‌کند -->
         </li>
       </ul>
     </li>
   </ol>
   ```
   در دسکتاپ، کلیک روی گرهٔ SVG به `#n-{id}` می‌رود. JS به‌جای پرش، همان `<li>` را در یک **پنل کناری** (drawer، سمت end) نشان می‌دهد و hash را به‌روز می‌کند. بدون JS، پرش ساده به آیتم فهرست انجام می‌شود که همان محتوا را دارد. در نتیجه پنل کناری محتوای تکراری نمی‌سازد: همان گره `<li>` را جابه‌جا یا clone می‌کند.
5. **پانوشت منشأ**: `reference`، با عبارت «این فهرست مرجع بررسی بوده؛ متن و ساختار نقشه نوشتهٔ نویسنده است.»

### ۶.۳ الگوریتم چیدمان SVG (`src/lib/learning/roadmap-layout.ts`)

تابع خالص و قطعی. ورودی ثابت باید همیشه خروجی ثابت بدهد (snapshot test).

```ts
export interface LayoutNode { id: string; label: string; importance: 'core' | 'optional' | 'choice'; choice?: string | null; requires: string[] }
export interface LayoutStage { id: string; title: string; nodes: LayoutNode[] }
export interface Placed { id: string; x: number; y: number; w: number; h: number; side: 'spine' | 'start' | 'end' }

export const COL_W = 168, NODE_H = 36, ROW_GAP = 14, STAGE_GAP = 40, SPINE_X = 0 // x نسبت به محور

export function layoutRoadmap(stages: LayoutStage[], rtl: boolean): { width: number; height: number; nodes: Placed[]; stageY: Record<string, number> }
```

قاعده‌ها:

1. محور عمودی در وسط است. مرحله‌ها از بالا به پایین می‌آیند. سرتیتر مرحله روی محور است.
2. در هر مرحله، گره‌های `core` روی محور زیر هم قرار می‌گیرند (ستون ۰). گره‌های `choice` هم‌گروه **کنار هم** در یک ردیف روی محور قرار می‌گیرند، در یک قاب نقطه‌چین با برچسب «یکی را انتخاب کن».
3. گره‌های `optional` به‌ترتیب یکی در میان به ستون `start` (−1) و `end` (+1) می‌روند. ستون‌های ±2 فقط وقتی استفاده می‌شوند که یک مرحله بیش از ۶ گره اختیاری داشته باشد. هر گره اختیاری با یک خط افقی کوتاه به محور وصل است.
4. `rtl` محور x را قرینه می‌کند: `x → -x`. `start` همیشه سمت شروع خواندن است.
5. یال‌های `requires` میان گره‌های غیرمجاور (فاصلهٔ بیش از یک ردیف یا ستون متفاوت) به‌صورت مسیر عمودی و افقی با گوشهٔ گرد کشیده می‌شوند، با رنگ کم‌رنگ. پیش‌نیاز ضمنیِ ترتیب محور کشیده نمی‌شود، چون خود محور آن را نشان می‌دهد.
6. برچسب گره با `label` تا ۳۲ نویسه است و در صورت نیاز در دو خط شکسته می‌شود (تابع `wrapLabel(label, maxChars=18)`). از `foreignObject` استفاده نمی‌شود.
7. بودجه: SVG خروجی هر نقشه gzip ≤ ۱۸ KB و کل HTML صفحه gzip ≤ ۴۵ KB. تست P10 این را اندازه می‌گیرد.

نمادها و رنگ‌ها (توکن‌ها از `contracts/design-authority/tokens.json`؛ رنگ تازه ساخته نمی‌شود):

| حالت | نشانه |
|---|---|
| `core` | قاب پر با رنگ سطح، حاشیهٔ پررنگ |
| `optional` | حاشیهٔ نازک، متن ثانویه |
| `choice` | قاب گروهی نقطه‌چین |
| `contentState: on-site` / `partial` | نقطهٔ کوچک تأکیدی در گوشه (کامل / نیمه) |
| `external` / `none` | بدون نقطه، نماد پیوند بیرونی کوچک برای `external` |
| خواننده `done` / `known` | پر شدن با رنگ تأکیدی و تیک |
| خواننده `doing` | حلقهٔ پیشرفت نازک دور گره |
| «گام بعدی» | حلقهٔ تأکیدی ضخیم + برچسب |

تنها رنگ تأکیدی برای «پیشرفت تو» و «گام بعدی» است. حوزه‌ها رنگ نمی‌گیرند.

### ۶.۴ دسترس‌پذیری و رفتار

- `<svg role="img" aria-labelledby>` با عنوانی مثل «نمای کلی نقشه؛ همین محتوا در فهرست پایین آمده است». گره‌ها `<a>` با `aria-label` کامل‌اند.
- فهرست HTML منبع اصلی screen reader است. ترتیب DOM همان ترتیب مرحله و گره است.
- پنل کناری: `role="dialog" aria-modal="false"`، دکمهٔ بستن، `Esc`، و بازگشت فوکوس به گره. باز کردن با hash، بازگشت با back.
- `prefers-reduced-motion`: هیچ انیمیشنی جز تغییر رنگ نیست.
- لنگر‌ها پایدارند: `#n-{nodeId}` و `#s-{stageId}`. id گره عوض نمی‌شود، و در `AUTHORING-ROADMAPS.md` نوشته می‌شود که id قرارداد عمومی است.

### ۶.۵ سئو

- `<title>`: «{title} | نقشهٔ راه»؛ `description` از `summary`.
- JSON-LD از نوع `ItemList` (مرحله‌ها) با `ListItem`های تودرتو برای گره‌هایی که `href` دارند. `Course` نیست، چون نقشه دوره نیست.
- alternate زبان فقط اگر `alternateAvailable` باشد (`ROUTE-REGISTRY.md`).
- هر دو مسیر در sitemap موجود اضافه می‌شوند (`src/lib/seo-route-registry.ts`).

---

## ۷. پیشرفت و «بلدم»

افزایشی به `LxStore` (`src/learning/progress.ts`)، بدون تغییر `v: 2`:

```ts
export interface LxStore {
  // …موجود…
  /** «بلدم» دستی: roadmapSlug → nodeId → زمان (ms). */
  known: Record<string, Record<string, number>>
}
```

- `empty()` باید `known: {}` بدهد. `normalize()` باید شیء را بپذیرد و مقادیر غیرعددی را دور بریزد (الان کلیدهای ناشناخته را حذف می‌کند، پس این تغییر لازم است). `merge()` اجتماع دو طرف را می‌گیرد و کمترین زمان را نگه می‌دارد.
- لغو «بلدم» در این نسخه با حذف کلید محلی انجام می‌شود. merge با دستگاه دیگر ممکن است آن را برگرداند. این محدودیت پذیرفته است و در تست ثبت می‌شود (tombstone در فاز بعد).
- بک‌اند همگام‌سازی، store را به‌صورت blob نگه می‌دارد. اجراکننده باید در `sync.ts` و endpoint سرور تأیید کند که کلید تازه حذف نمی‌شود و سقف اندازه کافی است. اگر سرور schema را چک می‌کند، تسک B8 اضافه شود.
- «بلدم» XP نمی‌دهد و روی streak اثر ندارد. بازی‌سازی فقط برای یادگیری واقعی است.

---

## ۸. تسک‌ها

قالب هر تسک: **شناسه — مخزن — وابستگی**. سپس فایل‌ها، کار، اسکلت و راستی‌آزمایی. هر تسک یک PR در مخزن خودش است. طبق `AGENTS.md`، اول تست شکست‌خورده و بعد پیاده‌سازی.

### فاز ۰: قرارداد و تصمیم (هماهنگ‌کننده)

**RM-D1 — ریشه — بدون وابستگی**
- فایل‌ها: `Docs/03-contracts/ROADMAP-V1.md` (تازه)، `Docs/09-decisions/ADR-0014-LEARNING-ROADMAPS.md` (تازه)، `Docs/02-architecture/ROUTE-REGISTRY.md`، `PROJECT-STATUS.md` §7.
- کار: §۴ و §۵.۲ این سند را به قرارداد انگلیسی منتقل کن (فیلدها، کدهای خطا، شکل پاسخ API). ADR تصمیم‌های §۱۰ را ثبت می‌کند. یک ردیف `Roadmaps | /{locale}/roadmaps/ | /{locale}/roadmaps/{slug}/` به جدول مسیرها اضافه کن.
- fixture: `Docs/03-contracts/fixtures/roadmap-v1/valid-minimal.yaml`، `valid-full.yaml` و یک فایل برای هر کد خطای §۴.۴ (`err-cycle.yaml`، …) همراه با `expected.json` (فهرست کدهای مورد انتظار برای هر فایل). همین fixtureها بعداً byte-identical در مخزن دوره‌ها و بک‌اند کپی می‌شوند، مثل fixtureهای LMD.
- راستی‌آزمایی: بازبینی مالک. هیچ تغییر runtime ندارد.

### فاز ۱: نقشهٔ ایستا با پیوندها (MVP)

**RM-C1 — مخزن دوره‌ها — RM-D1**
- فایل‌ها: `scripts/roadmapkit.py` (تازه)، `scripts/test_roadmapkit.py` (تازه)، `tests/fixtures/roadmap-v1/` (کپی).
- کار: `check [slug]`، `suggest <slug>` و `json <slug>` (خروجی نرمال‌شده برای اشکال‌زدایی).
  ```python
  CODES = {...}  # §4.4
  def load_roadmap(path: Path) -> tuple[dict | None, list[Issue]]: ...
  def validate_structure(doc: dict, slug: str) -> list[Issue]: ...      # RM_FIELD..RM_TOO_LONG
  def validate_links(doc: dict, catalog: dict, lessons: dict[str, set[str]], chapters: dict[str, set[str]], roadmaps: set[str]) -> list[Issue]: ...
  def detect_cycle(nodes: dict[str, list[str]]) -> list[str] | None: ...
  ```
  `lessons` و `chapters` را با parser موجود `scripts/lmdkit.py` از `courses/<slug>/` بخوان. تابع درست را با `graft skeleton scripts/lmdkit.py` پیدا کن و parser تازه ننویس. دوره‌ای که در کاتالوگ `planned` است: `RM_LINK_PLANNED` (هشدار).
- `suggest`: برای هر گره، درس‌هایی که در عنوان انگلیسی یا `concepts` با `en.label` یا `id` گره دست‌کم یک واژهٔ معنادار مشترک دارند (حذف stopwordها، حداکثر ۵ پیشنهاد). فقط چاپ می‌کند.
- راستی‌آزمایی: `python -m unittest scripts/test_roadmapkit.py` روی همهٔ fixtureها با `expected.json` و `python scripts/roadmapkit.py check`.

**RM-C2 — مخزن دوره‌ها — RM-C1**
- فایل‌ها: `.github/workflows/check.yml` (یک گام `python scripts/roadmapkit.py check`)، `.github/workflows/<sync to site>.yml`.
- کار sync: به `paths` مقدار `roadmaps/**` اضافه کن. برای هر `roadmaps/*.yaml` تغییرکرده در push (و برای همه در `workflow_dispatch`):
  `curl --fail -X POST -H "Authorization: Bearer $LEARNING_SYNC_TOKEN" --data-binary @roadmaps/$s.yaml "$SITE/api/learning/roadmap-sync?slug=$s&source=$REPO/roadmaps/$s.yaml"`
  و حالت `dry_run` موجود را با `&dryRun=1` حفظ کن. نقشه‌ها **پس از** دوره‌ها همگام می‌شوند تا درس‌های تازه پیش از resolve وجود داشته باشند.
- راستی‌آزمایی: اجرای `workflow_dispatch` با `dry_run` پس از استقرار RM-B3.

**RM-C3 — مخزن دوره‌ها — RM-C1**
- فایل‌ها: `AUTHORING-ROADMAPS.md` (تازه)، بخش تازه در `PROMPT.md`، `README.md` (یک خط).
- کار: راهنمای نوشتن نقشه با نمونهٔ کوتاه. قواعد صداقت (§۳.۳). «id گره پس از انتشار عوض نمی‌شود». roadmap.sh فقط مرجع است. منبع بیرونی را باید خودت باز و بررسی کنی.
- skill `/roadmap` برای Claude Code در همان مخزن، با الگوبرداری از skill `/lesson` (محل skill موجود را پیدا کن): ورودی موضوع، خروجی پیش‌نویس YAML + اجرای `roadmapkit.py check` و `suggest`.

**RM-B1 — Back-End — RM-D1**
- فایل‌ها: `apps/content/models.py` (`RoadmapKind`، `Roadmap` §۵.۱)، migration تازه، `tests/content/test_roadmap_model.py`.
- راستی‌آزمایی: `uv run pytest tests/content/test_roadmap_model.py` و `uv run python manage.py makemigrations --check`.

**RM-B2 — Back-End — RM-B1**
- فایل‌ها: `apps/content/roadmap_doc.py` (تازه)، `tests/content/test_roadmap_doc.py`، `tests/fixtures/roadmap-v1/` (کپی byte-identical).
- کار: پورت `validate_structure` و `detect_cycle` از RM-C1 با همان کدها. ورودی متن YAML و خروجی `(normalized_doc, errors, warnings)`. نرمال‌سازی شامل پیش‌فرض‌های `importance=core`، `position=100`، `locales=[fa,en]`، `requires=[]`، `links=[]` و `resources=[]` است. resolve پیوند در RM-B4 است، نه اینجا. فقط `RM_LINK_UNKNOWN` به‌صورت هشدار در `link_report` ثبت می‌شود (دوره با slug و زبان، و درس با `course/slug`، در DB جست‌وجو می‌شوند).
- تست: همهٔ fixtureها و `expected.json`. یک تست هم چک می‌کند fixtureها با `Docs/03-contracts/fixtures/roadmap-v1/` byte-identical باشند (مثل تست موجود LMD؛ با `graft grep "byte-identical"` پیدایش کن).

**RM-B3 — Back-End — RM-B2**
- فایل‌ها: `apps/content/roadmap_repo_sync.py` (تازه، `sync_roadmap(slug, text, source, dry_run) -> (status, data)`)، `apps/api/learning_repo_sync.py` (تابع `learning_roadmap_sync` کنار `learning_bundle_sync` با همان بررسی token)، `config/urls.py` (`path("api/learning/roadmap-sync", ...)`)، `tests/api/test_roadmap_sync.py`.
- رفتار:
  - خطای ساختاری → `422 {"ok": false, "errors": [...]}` بدون هیچ تغییری در DB.
  - `slug` در query با `slug` فایل برابر نیست → `400`.
  - نقشهٔ تازه → `status=draft`، `version=1`.
  - نقشهٔ موجود draft → جایگزینی `document` و `version += 1`.
  - نقشهٔ موجود published → جایگزینی، `version += 1`، `published` می‌ماند و `enqueue_content_invalidation("roadmap", row, action="publish")` پس از commit صدا زده می‌شود. باید `compute_affected_paths` را برای entity تازهٔ `roadmap` گسترش دهی: صفحهٔ نقشه، فهرست نقشه‌ها و صفحه‌های دوره و درس‌هایی که به آن‌ها پیوند دارد. حداقل باید فهرست دوره‌های پیوندشده را برگرداند.
  - `dryRun=1` → همان پاسخ با `action` (`create`، `update`، `unchanged`) بدون نوشتن.
  - پاسخ موفق: `{"ok": true, "action": "...", "version": n, "warnings": [...]}`.
- تست: token غلط یا کوتاه → 403. YAML خراب → 422. ایجاد، به‌روزرسانی، unchanged، dry-run. نقشهٔ منتشرشده job بازسازی می‌سازد.

**RM-B4 — Back-End — RM-B2**
- فایل‌ها: `apps/content/roadmap_public.py` (تازه، `public_roadmap_list(locale)` و `public_roadmap_detail(locale, slug)`)، `apps/api/api.py` (دو route کنار `/courses/{locale}` در خط ~۲۰۷۳، با schemaهای Ninja)، `tests/api/test_roadmap_public.py`.
- resolve: برای هر پیوند، دوره را با `Course.objects.public().filter(locale=locale, slug=...)` و درس را با `Lesson.objects.public()` همان دوره پیدا کن. فصل وقتی منتشرشده حساب می‌شود که درس منتشرشده داشته باشد (طبق docstring `Chapter`). همهٔ queryها **دسته‌ای** باشند: یک query برای همهٔ دوره‌های نقشه و یک query برای همهٔ درس‌ها، بدون N+1 (تست با `django_assert_max_num_queries(6)`).
- مسیرهای `href` را از تابع مسیر موجود بساز، اگر در بک‌اند هست. در غیر این صورت قالب ثابت §۵.۲.
- Cache: همان سیاست header درس‌ها.
- تست: پیوند منتشرشده، منتشرنشده و ناموجود. `contentState` هر چهار حالت. نقشهٔ draft → 404. زبان خارج از `locales` → 404. `lessonKeys` برای `chapter` و `roadmap`.

**RM-B5 — Back-End — RM-B1**
- فایل‌ها: `apps/api/admin_learning.py` (یا فایل admin هم‌سایه)، `tests/api/test_admin_roadmaps.py`.
- endpointها: `GET /api/v1/admin/learning/roadmaps` (فهرست: slug، عنوان fa و en، status، version، synced_at، تعداد هشدارها)، `GET …/roadmaps/{slug}` (سند + `link_report` + پیش‌نمایش resolve برای هر دو زبان، با استفاده از RM-B4 بدون فیلتر publish روی خود نقشه)، `POST …/roadmaps/{slug}/publish` و `…/unpublish`. انتشار `published_at=now` می‌گذارد و بازسازی را صف می‌کند. دسترسی همان مجوز ادمین درس‌هاست.
- ویرایش متن در ادمین **وجود ندارد**. منبع، مخزن است.

**RM-B6 — Back-End — RM-B4, RM-B5**
- فایل‌ها: artifact OpenAPI طبق `Docs/03-contracts/OPENAPI-ARTIFACT-CONTRACT.md`، fixture پاسخ در `Docs/03-contracts/fixtures/` و `CONTRACT-FIXTURE-PATHS.md`.
- راستی‌آزمایی: دستور تولید OpenAPI موجود. diff فقط routeهای تازه را نشان دهد.

**RM-A1 — admin-panel — RM-B5**
- فایل‌ها: `src/pages/RoadmapsPage.tsx`، `src/pages/RoadmapsPage.test.tsx`، ثبت route و آیتم منو کنار `LearningGamePage` (الگوی ثبت را از همان صفحه بردار)، کلاینت API تولیدشده.
- صفحه: جدول نقشه‌ها. با کلیک، جزئیات باز می‌شود: هشدارهای `link_report`، فهرست گره‌ها با وضعیت پیوند در هر زبان (سبز = منتشر، خاکستری = منتشرنشده، قرمز = ناموجود)، و دکمه‌های انتشار و لغو انتشار با تأیید. یادداشت ثابت: «متن نقشه در مخزن دوره‌ها ویرایش می‌شود.»
- راستی‌آزمایی: `npm test -- RoadmapsPage` و `npm run build`.

**RM-P1 — public-site — RM-B4 (یا fixture RM-B6)**
- فایل‌ها: `src/lib/roadmaps-content.ts` + `.test.ts`، `content-snapshot/api__roadmaps__{fa,en}.json` و یک detail برای تست.
- کار: `getRoadmaps(locale)`، `getRoadmap(locale, slug)` و `buildRoadmapBacklinks(locale): Map<lessonKey | courseSlug, Backlink[]>`، با الگوبرداری از `lessons-content.ts` (همان fetch زمان build، همان رفتار در نبود API). `Backlink = { roadmapSlug, roadmapTitle, stageTitle, nodeId, nodeLabel }`. نمایه از روی `links[].lessonKeys` (برای `lesson` و `chapter`) و `links[].ref` (برای `course`) ساخته می‌شود. پیوند `roadmap` backlink درس نمی‌سازد.
- تست: نمایه از fixture، و نبود API به فهرست خالی می‌انجامد و build نمی‌شکند.

**RM-P2 — public-site — بدون وابستگی (فقط ورودی تایپ‌شده)**
- فایل‌ها: `src/lib/learning/roadmap-layout.ts` + `.test.ts`، `src/lib/learning/roadmap-svg.ts` + `.test.ts`.
- کار: `layoutRoadmap` طبق §۶.۳، و `roadmapSvg(layout, stages, { rtl, label }) => string` به سبک `course-map.ts` (escape، رشتهٔ SVG، کلاس‌ها برای CSS، `data-node` روی هر گره).
- تست: snapshot برای fixture کوچک در LTR و RTL. قرینه بودن xها در RTL. هیچ دو گره‌ای هم‌پوشانی ندارند. اندازهٔ gzip رشته برای fixture ۱۲۰ گره‌ای کمتر از ۱۸ KB (`zlib.gzipSync`).

**RM-P3 — public-site — RM-P1, RM-P2**
- فایل‌ها: `src/pages/[locale]/roadmaps/index.astro`، `src/pages/[locale]/roadmaps/[slug].astro`، `src/components/learning/RoadmapCard.astro`، `RoadmapStages.astro` (فهرست §۶.۲ بند ۴)، `RoadmapLegend.astro`، CSS در فایل سبک موجود learning.
- کار: `getStaticPaths` از `getRoadmaps` برای هر دو زبان. `lang`، `dir`، canonical و alternate طبق `ROUTE-REGISTRY`. حالت خالی صادقانه (`src/components/state/`) وقتی نقشه‌ای نیست. header و footer مشترک بمانند (ترجیح مالک: chrome یک‌بار تعریف شود).
- راستی‌آزمایی: `npm run build`. صفحه با JavaScript خاموش خوانا باشد (Playwright با `javaScriptEnabled: false`).

**RM-P4 — public-site — RM-P3**
- فایل‌ها: `src/lib/learning/strings.ts` یا `learning-copy.ts` (همهٔ برچسب‌ها دوزبانه در یک جا)، `src/lib/navigation.ts`، `src/pages/[locale]/education/index.astro`.
- کار: نوار تب «دوره‌ها | نقشه‌های راه» در صفحهٔ آموزش و صفحهٔ فهرست نقشه‌ها (یک کامپوننت `EducationTabs.astro` برای هر دو). اگر D1 = «آیتم جدا در منو»، به‌جای آن یک `NavItem` به `primaryNav` اضافه شود. در غیر این صورت `primaryNav` دست نمی‌خورد و آیتم «آموزش» در صفحه‌های `/roadmaps/` فعال (`aria-current`) نشان داده می‌شود.

**RM-P5 — public-site — RM-P1**
- فایل‌ها: `src/components/learning/RoadmapBacklinks.astro`، `src/pages/[locale]/education/[courseSlug]/lessons/[lessonSlug].astro`، `src/components/learning/CourseHome.astro`.
- کار: کادر «این درس در این مسیرهاست» (§۳.۶) پس از هدف‌های درس یا پیش از پانوشت، فقط اگر backlink وجود داشته باشد. در صفحهٔ دوره، کادر «مسیرهایی که از این دوره می‌گذرند». کادر «پیش از این درس، طبق نقشه»: گره‌های `requires` گرهٔ این درس که پیوند داخلی به دورهٔ **دیگری** دارند.
- راستی‌آزمایی: تست واحد برای انتخاب backlinkها، و build با fixture.

**RM-P6 — public-site — RM-P3**
- فایل‌ها: `src/components/learning/RoadmapSeo.astro` یا گسترش `src/lib/seo.ts`، `src/lib/seo-route-registry.ts` + تست.
- کار: §۶.۵.

### فاز ۲: پیشرفت، «بلدم» و «گام بعدی»

**RM-P7 — public-site — RM-P3**
- فایل‌ها: `src/learning/progress.ts` (فیلد `known`، `empty`، `normalize`، `merge`)، `src/learning/progress.test.ts`، `src/learning/roadmap-progress.ts` + `.test.ts`.
  ```ts
  export type ReaderState = 'todo' | 'doing' | 'done' | 'known'
  export function nodeState(store: LxStore, roadmap: string, nodeId: string, keys: string[]): ReaderState
  export function nextStep(order: { id: string; importance: string; requires: string[] }[], state: (id: string) => ReaderState): string | null
  export function setKnown(roadmap: string, nodeId: string, on: boolean): void  // save() را صدا می‌زند
  ```
- تست: همهٔ قاعده‌های §۳.۴ و §۳.۵. merge دو store با `known`. normalize روی ورودی خراب.

**RM-P8 — public-site — RM-P7**
- فایل‌ها: `src/learning/roadmap-page.ts` (island، بودجه gzip ≤ ۸ KB)، اسکریپت در `[slug].astro`.
- کار: هنگام load، برای هر `.rm-node` و گرهٔ SVG هم‌نام، `data-state` را بگذار. نوار «گام بعدی» را پر کن. دکمه‌های «بلدم» را نمایان کن. فیلتر «فقط اصلی‌ها» گره‌های `optional` را با کلاس پنهان می‌کند و نتیجه را در `prefs` ذخیره نمی‌کند. پنل کناری §۶.۲ و §۶.۴. به رویداد `game-changed` موجود گوش بده تا پس از sync دوباره رنگ کند. روی کارت‌های صفحهٔ فهرست، درصد `core` انجام‌شده را نشان بده.
- راستی‌آزمایی: Playwright در `tests/` با config `playwright.learning.config.ts`: درسی را در localStorage `done` کن ← گره `done` شود و «گام بعدی» جابه‌جا شود. «بلدم» ← reload ← حالت بماند. Esc پنل را ببندد و فوکوس برگردد. اجرا در RTL و LTR و هر دو پوسته.

### فاز ۳: محتوا و پذیرش

**RM-C4 — مخزن دوره‌ها — RM-C1 — نویسنده: مالک (یا با `/roadmap` زیر بازبینی مالک)**
- `roadmaps/mathematics-for-ai.yaml`: از `curriculum/learning-paths/mathematics-for-ai.json` و `tracks/mathematics-for-ai/` شروع کن. هر دوره را به گره‌های موضوعی بشکن و به فصل‌ها و درس‌های **واقعی** پیوند بده (`suggest` کمک می‌کند). دوره‌های `planned` (stochastic-processes، spatial-geometry) به‌صورت گره بی‌پیوند یا با منبع بیرونی بررسی‌شده می‌آیند.
- نقشهٔ دوم (طبق D3)، نوع `role`، که به نقشهٔ اول پیوند `roadmap` دارد.
- محتوای واقعی نقشه (برچسب‌ها، خلاصه‌ها، منابع) را مدل اجرایی **نمی‌سازد**. مدل فقط پیش‌نویس می‌دهد و مالک تأیید می‌کند (`AGENTS.md`: محتوا، ادعا و پیوند جعل نکن).

**RM-Q1 — ریشه — همه**
- پذیرش روی سایت محلی یا staging: (۱) باز کردن نشانی نقشه در مرورگر تازه بدون JS ← همه چیز خوانا و پیوندها درست. (۲) هر پیوند فعال به درس منتشرشدهٔ همان زبان برسد (اسکریپت: همهٔ `href`های صفحه را بخزد، با 200 و بدون redirect غیرمنتظره). (۳) درس پیوندشده کادر backlink داشته باشد. (۴) اندازه‌ها در بودجه باشند. (۵) RTL و LTR و دو پوسته.
- **پذیرش بصری فقط با بازبینی مالک** روی برش محلی (ترجیح ثبت‌شدهٔ مالک). build سبز کافی نیست.
- پس از پذیرش: `PROJECT-STATUS.md` §7 و جدول‌ها، و `PUBLIC-LEARNING.fa.md` (یک بند دربارهٔ نقشه‌ها).

---

## ۹. ترتیب اجرا و فازها

```text
فاز ۰  RM-D1 ──┬─► RM-C1 ─► RM-C2, RM-C3 ─► RM-C4 (محتوا، مالک)
               ├─► RM-B1 ─► RM-B2 ─► RM-B3
               │                 └─► RM-B4 ─┐
               │          RM-B1 ─► RM-B5 ───┴─► RM-B6 ─► RM-A1
               └─► RM-P2 (موازی، بی‌وابستگی)
فاز ۱  RM-P1 (با fixture) ─► RM-P3 ─► RM-P4, RM-P5, RM-P6
فاز ۲  RM-P7 ─► RM-P8
فاز ۳  RM-C4 + همگام‌سازی + انتشار مالک ─► RM-Q1
```

موازی‌پذیر پس از RM-D1: RM-C1، RM-B1 و RM-P2. این سه فایل مشترک ندارند.

**فازهای بعدی (این برنامه آن‌ها را اجرا نمی‌کند، فقط ثبت می‌کند):**

- **فاز ۴، پیش‌نیاز میان‌دوره‌ای در LMD:** `requires: [calculus/chain-rule]` در bundle. نیازمند تغییر `LMD-BUNDLE-V2.md` (کد `UNKNOWN_REQUIRES` برای مرجع بیرونی)، parser بک‌اند و M2M `Lesson.requires` (الان محدود به همان دوره است). نقشه‌ها تا آن زمان این نیاز را پوشش می‌دهند.
- **فاز ۵، نقشهٔ شخصی برای منتورینگ:** منتور یک نقشه و چند گره را انتخاب می‌کند و پیوندی با `?focus=a,b,c` می‌سازد که فقط آن گره‌ها را برجسته می‌کند. state فقط در URL است و هیچ دادهٔ شخصی ذخیره نمی‌شود (`mentoring-paths/README.md`).
- **فاز ۶، tombstone برای لغو «بلدم»** میان دستگاه‌ها.
- **جایگزینی `course-groups.ts`:** پس از چند نقشه، دسته‌بندی دوره‌ها در صفحهٔ آموزش می‌تواند از `domain` در کاتالوگ بیاید. تصمیمی جدا است.

---

## ۱۰. تصمیم‌های باز (مالک)

| # | پرسش | گزینه‌ها | پیشنهاد |
|---|---|---|---|
| D1 | نقشه‌ها کجای ناوبری باشند؟ | (الف) زیر «آموزش» با تب؛ (ب) آیتم جدا در منوی اصلی | **ب — تصمیم مالک (۲۰ آذر ۱۴۰۵ / 2026-12-11)**: آیتم «نقشهٔ راه» درست بعد از «آموزش» در منوی اصلی؛ مسیر `/{locale}/roadmaps/`. نگاه کنید به ADR-0014 |
| D2 | دوره‌های `planned` در نقشه چطور دیده شوند؟ | (الف) گره با برچسب «هنوز در سایت نیست» + منبع بیرونی؛ (ب) پنهان شوند | **الف**، بدون تاریخ و «به‌زودی» |
| D3 | دو نقشهٔ اول کدام باشند؟ | «ریاضیات برای AI» (داده آماده است) + یکی از: مهندس یادگیری ماشین، پژوهشگر علوم شناختی محاسباتی، مهندس رباتیک، تحلیل‌گر داده | ریاضیات برای AI + **مهندس یادگیری ماشین** (بیشترین هم‌پوشانی با دوره‌های زنده) |
| D4 | منبع بیرونی مجاز است؟ | بله (حداکثر ۳، بررسی‌شده) / نه | **بله**، وگرنه نقشه‌های نقش تا سال‌ها نیمه‌خالی می‌مانند |
| D5 | انتشار نقشهٔ تازه | مثل درس: draft و انتشار دستی مالک / انتشار خودکار پس از merge | **مثل درس** |
| D6 | «بلدم» و پیشرفت در فاز ۱ هم باشد؟ | فاز ۱ فقط ایستا / با پیشرفت | ایستا در فاز ۱. پیشرفت بلافاصله در فاز ۲ |

---

## ۱۱. ریسک‌ها و پاسخ

| ریسک | پاسخ |
|---|---|
| کپی‌برداری از roadmap.sh | فیلد `reference` و قاعدهٔ نگارش در `AUTHORING-ROADMAPS.md`. بازبینی مالک پیش از انتشار |
| پیوند شکسته پس از تغییر slug درس | `roadmapkit.py check` در CI مخزن، `link_report` در بک‌اند، و پیوند منتشرنشده به‌جای 404 بی‌پیوند نمایش داده می‌شود |
| نقشهٔ بزرگ از ایران دیر بارگذاری شود | بودجهٔ ۴۵ KB صفحه و ۱۸ KB SVG با تست. بدون فونت یا کتابخانهٔ تازه |
| نابرابری فارسی و انگلیسی | `RM_LOCALE` و ساختار مشترک (فقط متن ترجمه می‌شود) |
| رشد دامنه به LMS | §۳.۸ و فازهای ۴ تا ۶ جدا ثبت شده‌اند. بدون حساب، نمره یا گواهی |
| تداخل با Knowledge Atlas | Atlas گراف پژوهش است و نقشه گراف یادگیری. کد renderer مشترک نیست (Atlas سه‌بعدی است و نقشه SVG ایستا) و هر کدام endpoint جدا دارد. پیوند میان این دو در این برنامه وجود ندارد |
