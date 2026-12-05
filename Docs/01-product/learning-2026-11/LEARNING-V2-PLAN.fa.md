# پلن اجرای نسخهٔ ۲ بخش «آموزش» — فازبندی‌شده

دامنهٔ مخاطبان، تبدیل پروژه به درس، ارجاع در کلاس و معیار پذیرش در [معماری آموزش عمومی](../../02-architecture/PUBLIC-LEARNING.fa.md) تعریف شده است.

- تاریخ: ۲۹ نوامبر ۲۰۲۶
- وضعیت: **مالک تأیید کرد (۲۹ نوامبر). فاز ۰ و فاز ۱ انجام شد (۲۹ نوامبر)؛ فاز ۲ در ۳ دسامبر منتشر شد (§۶).** گزارش فاز ۱: §۵ پایان و `PROJECT-STATUS.md`.
- پیشنهاد مادر: [LEARNING-V2-PROPOSAL.fa.md](LEARNING-V2-PROPOSAL.fa.md). پلن فاز ۱: [LEARNING-PLAN.fa.md](LEARNING-PLAN.fa.md).
- مخاطب: مالک (§۰، §۲، §۱۲) و مدل‌های اجراکنندهٔ کوچک (بقیه). هر تسک شناسه، مخزن، فایل، کار، پذیرش و دستور تأیید دارد.

---

## ۰. خلاصه برای مالک

| فاز | نام | بعد از این فاز چه داری |
|---|---|---|
| **۰** | تثبیت وضع فعلی | فصل ۳ و نسخهٔ انگلیسی روی سایت؛ ادمین درس‌ها را درست می‌شناسد |
| **۱** | خط تولید محتوا | منبع را می‌دهی → بستهٔ فصل دوزبانه → ورود از ادمین → بازبینی → «انتشار جفت» → سایت خودش به‌روز می‌شود |
| **۲** | ادمین هم‌پای سایت | هر چیزی روی سایت هست، در ادمین ساخته، ویرایش و پیش‌نمایش می‌شود؛ ویرایشگر دوستونهٔ فارسی/انگلیسی |
| **۳** | تعامل، فرمول و تصویر | «پیش‌بینی کن»، عدد قابل‌کشیدن، خطایابی، مرتب‌سازی؛ ویجت عمل سطری و تبدیل خطی؛ فرمول رنگی، اشتقاق مرحله‌ای، شکل داده‌ای |
| **۴** | gamification | XP، سطح، رشته، هدف روزانه، نقشهٔ دوره، کارنامه، جشن‌ها |
| **۵** | فصل و ارزیابی | آزمون فصل (باس)، تسلط مفاهیم، نمودار، اشعهٔ ایکس فصل، واژه‌نامه، مرور کارت‌ها، جزوهٔ چاپی، نشان‌ها |
| **۶** | تکمیل | ویجت‌های باقی‌مانده، کد همگام‌سازی پیشرفت |

ترتیب پیشنهادی: ۰ ← ۱ ← ۲ ← (۳ و ۴ موازی) ← ۵ ← ۶. هر فاز جدا قابل انتشار است.

---

## ۱. قواعد اجرا برای مدل اجراکننده

قواعد §۱ [LEARNING-PLAN.fa.md](LEARNING-PLAN.fa.md) (بودجه، بدون JS، جهت، دسترس‌پذیری، متن رابط از CMS، محتوا اختراع نکن) همه برقرارند. علاوه بر آن‌ها:

1. **پیشوند شناسه‌ها:** `F` فاز ۰، و برای بقیه `<مخزن><فاز>-<شماره>`: `B` بک‌اند، `P` سایت عمومی، `A` ادمین، `C` محتوا و ابزار نوشتن (مخزن هماهنگی)، `O` عملیات و workflow، `Q` کیفیت. مثال: `B1-02` = بک‌اند، فاز ۱، تسک ۲.
2. **شاخه‌ها:** در هر مخزن برای هر فاز یک شاخه از `main` به نام `feat/learning-v2-p<فاز>` بساز. هر تسک یک commit یا چند commit کوچک. PR در پایان فاز یا هر جا که یک برش مستقل قابل انتشار شد.
3. **پیش‌شرط شروع:** نسخهٔ محلی Back-End الان روی `feat/learning-ch2` است و کار انگلیسی commitنشده دارد. **هیچ تسک فاز ۱ بک‌اند قبل از merge شدن PR #12 (فصل ۳) و commit شدن کار انگلیسی (F-01) شروع نشود.** قبل از ساخت شاخه `git status` باید تمیز باشد.
4. **قرارداد مشترک:** هر چیزی که بین بک‌اند، سایت و ادمین مشترک است (قالب بسته، schema ویجت، فیلدهای API) اول در یک فایل قرارداد نوشته می‌شود و هر سه طرف تستی دارند که با آن مقایسه می‌کند. تغییر قرارداد = تغییر هم‌زمان هر سه.
5. **API تازه** زیر `/api/v1/admin/learning/...` در `apps/api/admin_learning.py` اضافه می‌شود و همان الگوی فایل را دارد: `_require_admin_otp(request)`، و برای نوشتن `_check_csrf(request)`، خطا با `AdminError`. بعد از هر تغییر API، OpenAPI دوباره pin شود (همان روند B-L04).
6. **هیچ کلید یا رمز در مخزن نیست.** فقط نام متغیر محیطی و محل نگه‌داری (PROJECT-STATUS §9).
7. **فرمان‌های تأیید عمومی:**
   - بک‌اند: `cd Back-End; uv run pytest tests/test_learning.py -q; uv run ruff check .; uv run ruff format --check .`
   - سایت: `cd Front-End/public-site; npm test; npm run build; npm run check:budget`
   - ادمین: `cd Front-End/admin-panel; npm test; npm run lint; npm run build`
8. هر تسک که متن قابل‌دیدن تازه اضافه می‌کند، کلیدش را در گروه `learning.*` متن رابط (B2-01) هم اضافه می‌کند. تا قبل از B2-01، در `public-site/src/lib/learning/strings.ts` با هر دو زبان.

---

## ۲. تصمیم‌های پیش‌فرض (قابل تغییر توسط مالک)

پلن با این پیش‌فرض‌ها نوشته شده است. اگر مالک چیز دیگری خواست، تسک‌های علامت‌خورده عوض می‌شوند.

| # | تصمیم | پیش‌فرض این پلن | تسک‌های وابسته |
|---|---|---|---|
| D1 | انتشار تکی یک زبان | مجاز، فقط با تأیید صریح در پنجرهٔ هشدار | B1-05، A1-03 |
| D2 | قفل پیش‌نیاز | فقط پیشنهادی؛ هیچ درسی واقعاً قفل نمی‌شود | P4-04 |
| D3 | نام سطح‌ها و نشان‌ها | پیش‌نویس در C4-01، تأیید مالک | C4-01 |
| D4 | بودجهٔ ۴۵KB | برای همهٔ صفحه‌ها، از جمله کارنامه و آزمون | همه |
| D5 | مسیر اصلی نوشتن | Claude Code با `/lesson`؛ ChatGPT مسیر دوم | C1-02، C1-03 |
| D6 | build خودکار | `repository_dispatch` از بک‌اند به workflow تولید سایت | O1-01، B1-07 |
| D7 | تصویر تزئینی هوش مصنوعی | در مسیر درس نیست | — |

---

## ۳. وابستگی‌ها

```text
فاز ۰:  F-01 → F-02 → F-03        F-04, F-05, F-06 (موازی)

فاز ۱:  C1-01 (قرارداد بسته)
          ├→ B1-01 (پارسر) → B1-02 (هم‌خوانی) → B1-03 (lint) → B1-04 (API ورود) → A1-01 (صفحهٔ ورود)
          │                                                     └→ B1-08 (فرمان محلی بررسی) → C1-02 (skill)
          ├→ C1-03 (پرامپت v2)
          B1-05 (انتشار جفت + چک‌لیست) → A1-03
          O1-01 + B1-07 (build خودکار) → A1-04 (وضعیت build)
          B1-06 (فیلدهای مفهوم/پیش‌نیاز)  ·  B1-09 + C1-04 (انتقال محتوا به CMS، آخر فاز)

فاز ۲:  P2-01 (رجیستری + schema) → P2-02 (بستهٔ ویجت) → A2-01 (پیش‌نمایش واقعی) → A2-03 (فرم ویجت)
        A2-02 (ویرایشگر دوستونه) · B2-01 → P2-03 → A2-04 (متن رابط) · Q2-01 (تست هم‌خوانی)

فاز ۳:  P3-01 (تعامل‌های quiz) · P3-02 (predict) · P3-03 (tangle) · P3-04 rowops · P3-05 matrix2d
        P3-06 (فرمول رنگی) → P3-07 (اشاره↔برجسته) · P3-08 derive · P3-09 diagram · P3-10 MathML/کپی
        هر تسک P3 یک جفت B3 (اعتبارسنج) و A3 (درج و پیش‌نمایش) دارد که در خود تسک آمده است.

فاز ۴:  P4-01 (رویدادها) → P4-02 (store v2) → P4-03 (game) → P4-04..P4-08 · B4-01 → P4-03

فاز ۵:  P5-01 chart → P5-02 آزمون → P5-03 تسلط · P5-04 xray · P5-05 واژه‌نامه · P5-06 مرور · P5-07 چاپ
```

---

## ۴. فاز ۰ — تثبیت وضع فعلی

### F-01 — commit کار انگلیسی و merge فصل ۳

- مخزن: Back-End. شاخهٔ فعلی `feat/learning-ch2` تغییرات commitنشدهٔ انگلیسی دارد (`seed_learning.py`، `tests/test_learning.py`، هشت فایل `*.en.lmd`).
- کار: (۱) کار انگلیسی را در شاخهٔ `feat/learning-en` commit و PR کن. (۲) بعد از merge شدن PR #12 (`feat/learning-ch3`)، به `EN_CHAPTER_TITLES` کلید `"ch3"` و به `EN_LESSONS` پنج درس `det-2x2`، `cofactor-expansion`، `det-row-operations`، `det-properties`، `det-applications` را اضافه کن (متن انگلیسی پنج درس = ترجمهٔ فایل‌های `.lmd` فارسی فصل ۳، با همان شناسه‌های quiz و ویجت).
- پذیرش: `uv run python manage.py seed_learning --locale en` روی پایگاه خالی بدون `KeyError` اجرا شود؛ تست تازه در `tests/test_learning.py` که هر `slug` در `LESSONS` یک مدخل در `EN_LESSONS` دارد.
- تأیید: فرمان عمومی بک‌اند.

### F-02 — انتشار فصل ۳ (فارسی)

- عملیات، با مالک. workflow «Deploy backend and admin» (`Front-End/public-site/.github/workflows/deploy-platform.yml`) با `backend_ref: main` و `seed_learning: true`، سپس انتشار درس‌ها از ادمین یا `seed_learning --publish`، سپس deploy سایت.
- پذیرش: `/fa/education/elementary-linear-algebra/` چهار فصل نشان دهد.

### F-03 — انتشار نسخهٔ انگلیسی

- همان روند F-02 با `--locale en`. امروز `/en/education/elementary-linear-algebra/` پاسخ 404 می‌دهد.
- پذیرش: صفحهٔ انگلیسی 200، و دکمهٔ تغییر زبان در هر درس به همتای درست برود (بررسی با `curl -s -o /dev/null -w "%{http_code}"` برای هر مسیر و بازدید دستی یک درس).

### F-04 — انتخاب فصل در ادمین با منوی کشویی

- مخزن: admin-panel. فایل: `src/components/editor/lesson-fields.tsx` (فیلد `chapterId` الان ورودی متنی است با توضیح «ids are listed on the course page»).
- کار: فیلد را به `<select>` تبدیل کن که از `GET /api/v1/admin/learning/courses/{courseId}/chapters` پر می‌شود. گزینهٔ اول «بدون فصل». برچسب گزینه: `position + 1`، عنوان فصل. اگر درس دوره ندارد، select غیرفعال با توضیح.
- پذیرش: تست در `lesson-fields.test.tsx`: فصل‌ها بار می‌شوند، انتخاب مقدار `chapterId` را عوض می‌کند، حالت بدون دوره.
- تأیید: فرمان عمومی ادمین.

### F-05 — ویجت `lines` در ادمین

- مخزن: admin-panel. فایل‌ها: `src/components/editor/lesson-text-editor.tsx` (آرایهٔ `SNIPPETS`)، `src/lib/lmd-preview.ts`.
- کار: قطعهٔ «Lines stage» به `SNIPPETS` اضافه شود (همان پیکربندی fixture سایت در `public-site/src/learning/widgets/lines-model.test.ts`). پیش‌نمایش برای `widget lines` همان کارت «پیکربندی معتبر است» را نشان دهد که برای `vectors` نشان می‌دهد.
- پذیرش: تست `lmd-preview.test.ts` برای یک بلوک `lines`.
- این تسک موقت است؛ P2-02 آن را با رجیستری مشترک جایگزین می‌کند.

### F-06 — رفع ناهماهنگی نوع‌های quiz

- شاهد: بک‌اند (`apps/composition/lmd.py`، `QUIZ_TYPES`) نوع‌های `order` و `match` را می‌پذیرد، ولی `public-site/src/learning/widgets/quiz.ts` فقط `mcq`، `multi`، `tf`، `numeric`، `vector`، `matrix`، `text` را پیاده کرده است.
- کار: تا P3-01، بک‌اند برای `order` و `match` **خطا** بدهد («not supported yet») تا درسی با آن‌ها منتشر نشود. P3-01 آن‌ها را پیاده می‌کند و خطا را برمی‌دارد.
- پذیرش: تست در `tests/test_learning.py`.

---

## ۵. فاز ۱ — خط تولید محتوا

### C1-01 — قرارداد بستهٔ فصل دوزبانه (LMD Bundle v2)

- مخزن: هماهنگی. فایل تازه: `Docs/03-contracts/LMD-BUNDLE-V2.md` به‌علاوهٔ fixtureها در `Docs/03-contracts/fixtures/lmd-bundle-v2/` (`valid-minimal.txt`، `valid-full.txt`، و برای هر خطای §۵-ب یک فایل `invalid-<code>.txt`).
- این قرارداد **قبل از هر کد** نوشته و توسط مالک دیده می‌شود. متن قرارداد:

**الف. ساختار**

```text
@@@ bundle
version: 2
course: elementary-linear-algebra        # slug دورهٔ فارسی؛ دورهٔ انگلیسی از translation_key پیدا می‌شود
@@@
@@@ chapter
slug: ch3
position: 3
source_ref: "Larson 8e, Ch. 3"
@@@
@@@ fa
title: دترمینان‌ها
summary: "…LMD کوتاه…"
@@@
@@@ en
title: Determinants
summary: "…"
@@@
@@@ lesson
slug: cofactor-expansion
chapter: ch3
kind: lesson                 # lesson | review | exam
minutes: 25
source_ref: "§3.1, pp. 112–115"
concepts: [minor, cofactor, determinant]
requires: [det-2x2]          # slug درس‌های پیش‌نیاز در همین دوره
@@@
@@@ fa
title: بسط هم‌عامل
summary: "…"
objectives:
  - "…"
@@@
## شهود
…بدنهٔ LMD فارسی…
@@@ en
title: Cofactor expansion
summary: "…"
objectives:
  - "…"
@@@
## Intuition
…بدنهٔ LMD انگلیسی…
```

- خط `@@@ <نوع>` آغاز سربرگ YAML، `@@@` تنها پایان آن. بعد از سربرگ `fa` یا `en` یک درس، بدنهٔ LMD تا `@@@` بعدی است. `@@@` داخل fence کد شمرده نمی‌شود.
- نوع‌ها: `bundle` (یک بار، اول)، `chapter`، `lesson`، و `fa`/`en` که بلافاصله پس از `chapter` یا `lesson` می‌آیند. هر `chapter` و `lesson` باید **هر دو** `fa` و `en` را داشته باشد، مگر سربرگ `bundle` شامل `locales: [fa]` باشد (فقط فارسی).
- ترتیب درس‌ها در بسته = ترتیب `position` در فصل.

**ب. داده‌های مستقل از زبان**

- در بدنهٔ **فارسی** هر fence کامل است (`quiz`، `cards`، `widget`، `conceptmap`، و fenceهای فاز ۳).
- در بدنهٔ **انگلیسی** همان fence با همان `id` فقط **فیلدهای ترجمه‌پذیر** را دارد. ورودکننده فیلدهای دیگر را از نسخهٔ فارسی کپی می‌کند و بدنهٔ انگلیسی ذخیره‌شده کامل است. پس کامپایلر سایت عوض نمی‌شود.
- فیلدهای ترجمه‌پذیر:

| fence | ترجمه‌پذیر | مستقل از زبان (فقط در fa) |
|---|---|---|
| `quiz` | `prompt`، `choices`، `explain`، `feedback`، `model_answer`، `rubric`، `labels` | `id`، `type`، `answer`، `tol`، `points`، `tags`، `review`، `why` |
| `cards` (هر کارت) | `q`، `a` | `id`، `kind` |
| `widget *` | `caption`، `alt`، `labels`، `steps[].note` | بقیه |
| `conceptmap` | `nodes[].label` | `nodes[].id`، `edges` |

- اگر نسخهٔ انگلیسی یک فیلد مستقل را بنویسد و با فارسی فرق کند → خطا `NEUTRAL_MISMATCH`. اگر عین فارسی باشد → پذیرفته.

**پ. قواعد هم‌خوانی (parity)** — برای هر درس بین fa و en:

| کد خطا | قاعده |
|---|---|
| `STEP_COUNT` | تعداد سرتیترهای `##` برابر |
| `CONTAINER_SEQ` | دنبالهٔ نام directiveهای container (`intuition`، `definition`، …) به ترتیب برابر |
| `FENCE_SEQ` | دنبالهٔ (نوع fence، `id`) به ترتیب برابر |
| `NEUTRAL_MISMATCH` | بند ب |
| `MISSING_LOCALE` | `fa` یا `en` درس یا فصل نیست |
| `LMD_INVALID` | بدنهٔ هر زبان از `validate_lmd` خطا گرفت (با زبان و شمارهٔ خط) |
| `UNKNOWN_CHAPTER` | `chapter` درس در بسته یا دوره نیست |
| `UNKNOWN_REQUIRES` | slug پیش‌نیاز نه در بسته است نه در دوره |
| `DUP_SLUG` | slug تکراری درس یا فصل در بسته |
| `DUP_ID` | `id` تکراری fence در کل بسته (هر زبان جدا) |

**ت. هشدارهای جذابیت** (هشدار، نه خطا؛ کد `LINT_*`؛ فقط برای `kind: lesson`):

| کد | قاعده |
|---|---|
| `LINT_NO_STAGE` | دست‌کم یک `:::stage` با یک `widget` |
| `LINT_NO_PREDICT` | دست‌کم یک `:::predict` (از فاز ۳؛ قبل از آن غیرفعال) |
| `LINT_FEW_QUIZ` | دست‌کم ۳ `quiz` |
| `LINT_QUIZ_VARIETY` | دست‌کم ۲ مقدار متفاوت `type` |
| `LINT_NO_STEPS` | هر `::::example` یک `:::solution` با فهرست شماره‌دار دارد |
| `LINT_NO_HINT` | هر `::::exercise` دست‌کم یک `:::hint` دارد |
| `LINT_NO_PITFALL` | دست‌کم یک `:::pitfall` |
| `LINT_NO_SUMMARY` | یک `:::summary` |
| `LINT_FEW_CARDS` | دست‌کم ۳ کارت |
| `LINT_NO_ALT` | هر `widget` و `::figure` یک `alt` یا `caption` دارد |
| `LINT_LONG_TEXT` | بیش از ۳ پاراگراف متنی پشت سر هم بدون directive، فرمول جدا یا fence |

**ث. خروجی مشترک بررسی** (همان شکل برای API و فرمان محلی):

```json
{
  "ok": false,
  "chapters": [{"slug": "ch3", "action": "create|update|unchanged", "locales": ["fa","en"]}],
  "lessons": [
    {"slug": "cofactor-expansion", "chapter": "ch3", "action": "create|update|unchanged|blocked",
     "locales": {"fa": {"id": 41, "status": "draft"}, "en": {"id": null, "status": null}},
     "errors": [{"code": "FENCE_SEQ", "locale": "en", "line": 88, "message": "…"}],
     "warnings": [{"code": "LINT_FEW_QUIZ", "locale": "fa", "line": null, "message": "…"}]}
  ],
  "errors": [{"code": "DUP_SLUG", "line": 12, "message": "…"}]
}
```

`line` شمارهٔ خط در **فایل بسته** است، نه در بدنهٔ درس.

- پذیرش: مالک قرارداد را می‌خواند. fixtureها هر کد خطا را دست‌کم یک بار پوشش می‌دهند.

### B1-01 — پارسر بسته

- مخزن: Back-End. فایل تازه: `apps/composition/lmd_bundle.py`.
- اسکلت:

```python
@dataclass
class LocalePart:
    meta: dict            # title, summary, objectives
    body: str             # بدنهٔ LMD (خالی برای فصل)
    line: int             # خط شروع بدنه در فایل بسته

@dataclass
class BundleLesson:
    meta: dict            # slug, chapter, kind, minutes, source_ref, concepts, requires
    parts: dict[str, LocalePart]   # "fa" / "en"
    line: int

@dataclass
class Bundle:
    meta: dict
    chapters: list[BundleChapter]
    lessons: list[BundleLesson]

def parse_bundle(text: str) -> tuple[Bundle | None, list[BundleIssue]]: ...
```

- YAML با `yaml.safe_load` (اگر PyYAML نیست، از همان روشی استفاده کن که `validate_lmd` برای fenceها به‌کار می‌برد؛ dependency تازه فقط با ذکر در PR).
- تشخیص fence: همان `_FENCE_OPEN` در `lmd.py` (import کن، کپی نکن).
- پذیرش: `tests/test_lmd_bundle.py` همهٔ fixtureهای C1-01 را می‌خواند؛ فایل‌های `valid-*` بدون خطای ساختاری، فایل‌های `invalid-<code>` دقیقاً همان کد.

### B1-02 — هم‌خوانی و ادغام داده‌های مستقل

- فایل: `apps/composition/lmd_bundle.py`، تابع‌های `merge_neutral(fa_body, en_body) -> (en_body_full, issues)` و `check_parity(fa_body, en_body) -> issues`.
- `merge_neutral`: هر fence انگلیسی را با `id` پیدا می‌کند، فیلدهای مستقل را از fa می‌گذارد و YAML را دوباره می‌نویسد. ترتیب کلیدها: اول `id`، بعد `type`، بعد بقیه به ترتیب نسخهٔ فارسی.
- `check_parity`: قواعد جدول C1-01 بند پ.
- پذیرش: fixtureهای `invalid-STEP_COUNT`، `invalid-CONTAINER_SEQ`، `invalid-FENCE_SEQ`، `invalid-NEUTRAL_MISMATCH`؛ و تستی که بدنهٔ انگلیسی ادغام‌شده از `validate_lmd` بدون خطا رد شود.

### B1-03 — lint جذابیت

- فایل تازه: `apps/composition/lmd_lint.py`، تابع `lint_lesson(body: str, kind: str) -> list[LmdIssue]` با کدهای `LINT_*` بند ت.
- آستانه‌ها ثابت‌های بالای فایل باشند (`MIN_QUIZ = 3` و …).
- پذیرش: برای هر کد یک تست مثبت و یک منفی. `LINT_NO_PREDICT` پشت پرچم `LINT_PREDICT_ENABLED = False` تا P3-02.

### B1-04 — API ورود فصل

- فایل: `apps/api/admin_learning.py`. دو endpoint:
  - `POST /courses/{course_id}/import/preview` بدنه `{"bundle": "<text>"}` → خروجی بند ث. **هیچ نوشتنی ندارد.**
  - `POST /courses/{course_id}/import/commit` همان بدنه + `{"acceptWarnings": true}` → همان خروجی با `id` واقعی. اگر هر `errors` غیرخالی باشد → 422 و هیچ نوشتنی. اگر هشدار هست و `acceptWarnings` نیست → 409.
- `course_id` دورهٔ فارسی است. دورهٔ انگلیسی = `Course` با همان `translation_key` و `locale="en"`. اگر نیست و بسته انگلیسی دارد، commit یک دورهٔ پیش‌نویس انگلیسی می‌سازد با همان `slug` و `translation_key` (الگو: `profile_create_sibling_locale` در `apps/api/admin_content.py`، خط ~۲۱۶۳).
- فصل‌ها: جفت‌شدن فصل fa و en با `slug` در دو دورهٔ جفت. نبود → ساخت. بود → به‌روزرسانی `title`، `summary`، `source_ref`، `position`.
- درس‌ها: جست‌وجو با (`course`، `slug`) در هر زبان. نبود → ساخت درس پیش‌نویس + `CompositionPage` + یک section + یک بلوک `lesson_text` (الگو: `seed_learning.py`). بود → به‌روزرسانی فیلدها و بدنهٔ بلوک `lesson_text`. **وضعیت انتشار عوض نمی‌شود.** درس fa و en یک `translation_key` مشترک می‌گیرند (اگر یکی موجود است، دیگری همان را می‌گیرد؛ الگو: `uuid5` در `seed_learning.py`).
- **درس منتشرشده:** قبل از نوشتن، بررسی کن ویرایش رکورد منتشرشده در composition روی نسخهٔ عمومی اثر فوری می‌گذارد یا تا انتشار بعدی روی snapshot (`PublicationSnapshot`) می‌ماند. اگر اثر فوری دارد، commit برای درس منتشرشده `blocked` با پیام «اول درس را به پیش‌نویس برگردان» برمی‌گرداند. نتیجهٔ بررسی را در PR بنویس.
- همهٔ commit در یک `transaction.atomic()`.
- `action: unchanged` وقتی هیچ فیلد و بدنه‌ای فرق نکند (مقایسهٔ متن نرمال‌شده).
- پذیرش: تست‌ها در `tests/test_learning_import.py`: preview بدون نوشتن (تعداد رکوردها قبل و بعد برابر)، commit ساخت کامل، commit دوباره = همه `unchanged`، به‌روزرسانی یک درس، 422 روی خطا، 409 روی هشدار، ساخت دورهٔ انگلیسی، رفتار درس منتشرشده، نیاز به OTP و CSRF.
- OpenAPI دوباره pin شود.

### B1-05 — انتشار جفت و چک‌لیست بازبینی

- مدل: `Lesson` فیلد تازهٔ `review_checks = models.JSONField(default=dict, blank=True)` با کلیدهای `solutions`، `answers`، `translation` (bool). migration.
- API: `PATCH /lessons/{lesson_id}/review-checks` بدنه `{"solutions": true, ...}`.
- API: `POST /lessons/{lesson_id}/publish-pair` بدنه `{"confirmSingle": false}`:
  - همتای زبان دیگر را با `translation_key` پیدا می‌کند.
  - هر دو را با همان سرویس `apps/content/services/lifecycle.py` (`transition_item`) منتشر می‌کند، در یک تراکنش.
  - نبود همتا یا خطای `validate_lmd` در همتا → 409 با `{"code": "PAIR_INCOMPLETE"}`، مگر `confirmSingle: true` (پیش‌فرض D1).
  - خروجی: وضعیت هر دو رکورد و `reviewChecks` هر دو.
- انتشار فصل‌ها: فصل وضعیت ندارد (با اولین درس منتشرشده دیده می‌شود)، پس کاری لازم نیست.
- پذیرش: تست‌ها برای جفت کامل، همتای ناقص، `confirmSingle`، و اینکه پس از انتشار هر دو `published_at` و snapshot دارند.

### B1-06 — فیلدهای مفهوم و پیش‌نیاز

- مدل `Lesson`: `concepts = JSONField(default=list)` (فهرست slug مفهوم)، `requires = models.ManyToManyField("self", symmetrical=False, blank=True, related_name="required_by")`. migration.
- B1-04 این‌ها را از سربرگ درس پر می‌کند؛ `requires` بعد از ساخت همهٔ درس‌ها وصل می‌شود.
- API عمومی درس (projection B-L03) هر دو را برمی‌گرداند: `concepts: string[]`، `requires: string[]` (slug).
- پذیرش: تست projection.

### B1-07 — اعلان build بعد از انتشار

- فایل تازه: `apps/rebuild/github_dispatch.py`.
- تابع `request_site_build(reason: str) -> None`: `POST https://api.github.com/repos/{owner}/{repo}/dispatches` با بدنه `{"event_type": "content-published", "client_payload": {"reason": reason}}`. مقادیر از `settings.SITE_BUILD_DISPATCH` (`owner`، `repo`، `token` از متغیر محیطی `SITE_BUILD_DISPATCH_TOKEN`). اگر token تنظیم نیست → فقط log و بازگشت (محیط محلی و تست).
- timeout ۵ ثانیه، بدون تکرار؛ خطا فقط log می‌شود و انتشار را شکست نمی‌دهد.
- با `transaction.on_commit` بعد از هر انتشار یا لغو انتشار `Course` و `Lesson` (در `apply_lifecycle_side_effects` در `apps/content/services/lifecycle.py` یا در B1-05) صدا زده شود.
- API: `GET /learning/build-status` → آخرین ۵ اجرای workflow تولید سایت از `GET /repos/{owner}/{repo}/actions/workflows/deploy-production.yml/runs?per_page=5` با همان token: `[{status, conclusion, createdAt, htmlUrl}]`. اگر token نیست → `{"configured": false}`.
- token: fine-grained، فقط مخزن سایت عمومی، دسترسی `Contents: write` (لازم برای dispatch) و `Actions: read`. محل: `.env.prod` روی سرور (فقط نام متغیر در مستندات).
- پذیرش: تست با mock شبکه: درخواست درست، بی‌اثر بودن بدون token، شکست نکردن انتشار با خطای شبکه.

### O1-01 — workflow تولید سایت با `repository_dispatch`

- مخزن: public-site. فایل: `.github/workflows/deploy-production.yml`.
- کار: به `on:` اضافه کن `repository_dispatch: { types: [content-published] }`. شرط job استقرار (الان `if: github.event_name == 'workflow_dispatch'`) بشود `if: github.event_name == 'workflow_dispatch' || github.event_name == 'repository_dispatch'`. `concurrency` موجود (`deploy-production-public-site`) بماند تا چند انتشار پشت سر هم به یک اجرای در انتظار جمع شوند؛ `cancel-in-progress: false` باشد.
- پذیرش: اجرای آزمایشی با `gh api repos/<owner>/<repo>/dispatches -f event_type=content-published` توسط مالک؛ ثبت شناسهٔ اجرا در PROJECT-STATUS.
- ریسک: استقرار با SSH است و SSH گاهی قطع است (PROJECT-STATUS). این تسک آن را حل نمی‌کند؛ A1-04 شکست را نشان می‌دهد.

### B1-08 — فرمان محلی بررسی بسته

- فایل تازه: `apps/content/management/commands/lmd_bundle_check.py`.
- `uv run python manage.py lmd_bundle_check <path> [--json]`: همان پارسر، هم‌خوانی و lint، **بدون پایگاه داده** (فقط خطاهایی که پایگاه نمی‌خواهند؛ `UNKNOWN_REQUIRES` فقط درون بسته). خروجی متنی خوانا یا JSON بند ث. کد خروج ۰ بدون خطا، ۱ با خطا.
- پذیرش: تست روی fixtureها.

### C1-02 — skill `/lesson` برای Claude Code

- مخزن: هماهنگی. فایل تازه: `.claude/skills/lesson/SKILL.md` و `Content-Inbox/README.md`. `Content-Inbox/` به `.gitignore` اضافه شود به‌جز `README.md`.
- محتوای skill (گام‌ها، همان ترتیب):
  1. ورودی: `/lesson <course-slug> <chapter-slug> [مسیر منبع]`. اگر مسیر نیست، `Content-Inbox/<course>/<chapter>/` را بخوان.
  2. منبع را بخوان (Word با pandoc اگر نصب است؛ PDF؛ تصویر مستقیم). شمارهٔ صفحه‌ها را نگه دار.
  3. **نقشهٔ فصل** را به مالک نشان بده و منتظر تأیید بمان: جدول درس‌ها (slug، عنوان fa/en، بخش و صفحه، مفاهیم، پیش‌نیاز، ویجت پیشنهادی، تعداد آزمونک). قبل از تأیید چیزی ننویس.
  4. بسته را طبق `Docs/03-contracts/LMD-BUNDLE-V2.md` و قالب درس [پیشنهاد §۳](LEARNING-V2-PROPOSAL.fa.md) در `Content-Inbox/<course>/<chapter>/out/<chapter>.bundle.txt` بنویس.
  5. `cd Back-End; uv run python manage.py lmd_bundle_check <path> --json` را اجرا کن؛ هر خطا را درست کن و دوباره اجرا کن تا خطا صفر شود. هشدارها را تا جای ممکن برطرف کن؛ باقی‌مانده‌ها را با دلیل گزارش کن.
  6. قواعد حق نشر §۳.۸ پلن: متن کتاب را کپی نکن، اعداد مثال‌ها را عوض کن، ارجاع بخش و صفحه بده.
  7. گزارش نهایی: مسیر فایل، تعداد درس، هشدارهای باقی‌مانده، و فهرست «جاهایی که مطمئن نیستم» (حل‌ها، پاسخ‌ها، اصطلاح‌ها).
  8. فرمان آپلود را به مالک بده (مالک خودش اجرا می‌کند، چون ورود رمز و کد OTP می‌خواهد):
     `cd Back-End; uv run python scripts/cms_bridge.py --plan <plan.json> --apply --interactive`
     و `plan.json` را خودش بسازد: یک عملیات `POST /learning/courses/<id>/import/preview` و در صورت موفقیت یک عملیات `.../import/commit`. شناسهٔ دوره را با `--get /learning/courses?...` یا از مالک بگیرد؛ حدس نزند.
  9. **هرگز** انتشار نکند. انتشار با مالک در ادمین است.
- پیش‌نیاز: B1-10.
- پذیرش: اجرای آزمایشی روی یک منبع کوتاه (یک صفحه) که بستهٔ بدون خطا تولید کند.

### B1-10 — گسترش allowlist پل CMS

- فایل: `Back-End/scripts/cms_bridge.py` (فهرست‌های `READS` و `WRITES`).
- افزودن: `GET /learning/courses/\d+/chapters`، `POST /learning/courses/\d+/import/preview`، `POST /learning/courses/\d+/import/commit`، `GET /learning/build-status`. **انتشار (`publish-pair`، `transition`) اضافه نشود.**
- محدودیت حجم بدنه: بسته تا ۲MB.
- پذیرش: `tests/test_cms_bridge.py`: مسیرهای تازه پذیرفته، `publish-pair` رد.

### C1-03 — پرامپت v2 برای ChatGPT

- فایل تازه: `Docs/01-product/learning-2026-11/LMD-PROMPT-V2.fa.md`. پایه: `LMD-PROMPT.fa.md` موجود.
- افزوده‌ها: قالب بستهٔ دوزبانه (C1-01 بند الف و ب، با یک نمونهٔ کوتاه کامل)، قالب درس v2 (قلاب، پیش‌بینی، چالش)، حداقل‌های lint (بند ت)، قاعدهٔ «در انگلیسی فقط فیلدهای ترجمه‌پذیر fence را بنویس»، دو حالت «یک درس» و «یک فصل»، و «فقط خروجی بسته، هیچ توضیح بیرون از آن».
- پذیرش: خروجی یک گفت‌وگوی آزمایشی با `lmd_bundle_check` بدون خطا (مالک اجرا می‌کند؛ نتیجه در PROJECT-STATUS).

### A1-01 — صفحهٔ «ورود فصل» در ادمین

- مخزن: admin-panel. فایل تازه: `src/pages/content-edit/LearningImportPanel.tsx` که در ویرایشگر دوره (کنار `chapter-manager.tsx`) به‌صورت بخش «ورود فصل» باز می‌شود. client: `src/lib/api/learning.ts` (توابع `previewImport`، `commitImport`).
- رفتار:
  1. textarea (تک‌فاصله، `dir="auto"`) + دکمهٔ «انتخاب فایل» (`.txt`، `.md`).
  2. «بررسی» → `preview`. جدول: فصل‌ها، سپس درس‌ها با ستون‌های slug، عنوان fa، عنوان en، عمل (ساخت/به‌روزرسانی/بدون تغییر/مسدود) با رنگ و آیکون، تعداد خطا، تعداد هشدار. کلیک روی ردیف = فهرست خطا و هشدار با شمارهٔ خط فایل؛ کلیک روی شمارهٔ خط = پرش به آن خط در textarea.
  3. «ثبت به‌صورت پیش‌نویس» فقط وقتی خطا صفر است. اگر هشدار هست، یک تیک «هشدارها را دیدم» لازم است (`acceptWarnings`).
  4. بعد از ثبت: پیوند به ویرایشگر هر درس ساخته‌شده.
- پذیرش: تست‌های `LearningImportPanel.test.tsx` با mock API برای هر حالت؛ تست a11y.

### A1-02 — فیلدهای مفهوم و پیش‌نیاز در ادمین

- `src/components/editor/lesson-fields.tsx`: `concepts` (ورودی برچسب، هر برچسب یک slug)، `requires` (انتخاب چندتایی از درس‌های همان دوره).

### A1-03 — چک‌لیست بازبینی و «انتشار جفت»

- در ویرایشگر درس، بالای دکمه‌های انتشار: سه تیک «حل‌ها چک شد»، «پاسخ آزمونک‌ها چک شد»، «ترجمه چک شد» (B1-05). وضعیت همتا: «نسخهٔ انگلیسی: پیش‌نویس / منتشرشده / وجود ندارد» با پیوند.
- دکمهٔ «انتشار» برای درسی که همتا دارد → `publish-pair`. اگر تیک‌ها کامل نیست، پنجرهٔ هشدار (انتشار ممکن است). اگر 409 `PAIR_INCOMPLETE` → پنجره با «فقط همین زبان را منتشر کن» (`confirmSingle`).
- پذیرش: تست‌ها برای هر حالت.

### A1-04 — نوار وضعیت build

- مؤلفهٔ تازه `src/components/learning/BuildStatus.tsx` در سربرگ ویرایشگر دوره و درس: آخرین اجرا از `GET /learning/build-status` با برچسب «در صف / در حال ساخت / روی سایت / خطا» و پیوند. هر ۲۰ ثانیه فقط وقتی اجرایی در جریان است دوباره می‌پرسد؛ در غیر این صورت هیچ.
- اگر `configured: false` → «build خودکار تنظیم نشده است».

### B1-09 — خروجی گرفتن از درس‌های موجود به بسته

- فرمان تازه: `uv run python manage.py export_learning_bundle --course elementary-linear-algebra --chapter ch1 > ch1.bundle.txt` که از پایگاه داده (نه از فایل‌های seed) بستهٔ دوزبانهٔ همان فصل را می‌سازد. بدنهٔ انگلیسی کامل خروجی داده می‌شود (فیلدهای مستقل تکراری مجازند).
- پذیرش: رفت‌وبرگشت: export ← import روی پایگاه خالی ← export دوباره = همان متن.

### C1-04 — انتقال منبع محتوا به CMS

- با مالک، آخر فاز ۱.
- (۱) روی تولید، درس‌های موجود قبلاً از seed آمده‌اند؛ پس فقط از این به بعد، **ویرایش درس از ادمین یا ورود بسته** است. (۲) در Back-End، فایل‌های `apps/content/seeds/learning/*.lmd` به `tests/fixtures/learning/` منتقل شوند و `seed_learning` فقط برای پایگاه محلی و تست بماند؛ ورودی `seed_learning` از workflow `deploy-platform.yml` حذف شود. (۳) در `LEARNING-PLAN.fa.md` و `AGENTS.md`/راهنمای نشست‌ها بنویس: «درس تازه = بسته + ورود، نه فایل seed».
- پذیرش: workflow بدون ورودی `seed_learning`؛ تست‌های بک‌اند سبز.

### Q1 — پذیرش فاز ۱

- یک فصل واقعی (۴.۱ و ۴.۲ که هنوز نوشته نشده‌اند) با `/lesson` نوشته، با پل وارد، در ادمین بازبینی و جفت منتشر شود، و بدون دخالت در کد روی هر دو زبان سایت بیاید.

---

## ۶. فاز ۲ — ادمین هم‌پای سایت

### P2-01 — رجیستری ویجت و schema

- مخزن: public-site. فایل تازه: `src/learning/registry.ts` و خروجی ساخته‌شدهٔ `contracts/lx-widgets.schema.json`.
- برای هر ویجت: `name`، `phase`، `label: {fa, en}`، `schema` (JSON Schema پیکربندی، شامل `translatable: [...]` برای C1-01 بند ب)، `snippet` (YAML نمونهٔ معتبر)، `render` (تابع خالص SVG موجود، مثل `lines-model.ts`).
- همین‌طور برای fenceها (`quiz` با هر `type`، `cards`، `conceptmap`) و directiveها (فهرست نام‌ها با برچسب و قطعه).
- اسکریپت `npm run contracts:widgets` فایل JSON را از رجیستری می‌سازد؛ تست بررسی می‌کند فایل commitشده با خروجی برابر است.
- پذیرش: تست؛ build.

### P2-02 — بستهٔ ویجت برای ادمین

- public-site: `npm run build:widgets` (Vite library mode) همهٔ ویجت‌ها + `renderLmd` (کامپایلر `src/lib/learning/lmd.ts`) + CSS درس را در `dist-widgets/lx-widgets.js` و `lx-widgets.css` می‌سازد، با یک `version` (hash محتوا).
- admin-panel: اسکریپت `npm run sync:widgets -- <مسیر public-site>` فایل‌ها را در `src/vendor/lx-widgets/` کپی می‌کند و `version.json` می‌نویسد. فایل‌های vendor در git ادمین commit می‌شوند.
- بک‌اند: `contracts/lx-widgets.schema.json` در `Back-End/apps/composition/contracts/` کپی می‌شود (همان روش pin کردن OpenAPI) و `lmd.py` فهرست `WIDGETS`، `CONTAINERS`، `QUIZ_TYPES` را از آن می‌خواند؛ ثابت‌های دستی حذف می‌شوند.
- پذیرش: تست بک‌اند که هر ویجت schema در `WIDGETS` است؛ تست ادمین که `version.json` موجود است.

### A2-01 — پیش‌نمایش با ویجت واقعی

- admin-panel: `src/lib/lmd-preview.ts` به‌جای زنجیرهٔ جداگانه، `renderLmd` بستهٔ vendor را صدا بزند و ویجت‌ها را با همان custom elementها اجرا کند. پیش‌نمایش در یک `<iframe srcdoc>` جدا با CSS درس رندر شود تا CSS ادمین قاطی نشود و تم روشن/تیره قابل انتخاب باشد.
- حذف کارت جایگزین «پیکربندی معتبر است».
- پذیرش: fixtureهای B-L00 و C1-01 بدون خطا رندر شوند؛ تست اینکه یک `lx-vectors` در iframe ساخته می‌شود.
- ریسک ثبت‌شده در پلن قبلی («دو پیاده‌سازی کامپایلر») با این تسک برطرف می‌شود.

### A2-02 — ویرایشگر دوستونهٔ fa | en

- `src/components/editor/lesson-text-editor.tsx`: اگر درس همتا دارد، حالت «دو زبان»: ستون فارسی و ستون انگلیسی (هر کدام textarea + پیش‌نمایش؛ در عرض کم، تب). پیمایش هم‌زمان بر اساس سرتیتر `##` (اسکرول یکی، دیگری را به همان گام می‌برد).
- نوار هم‌خوانی بالای ویرایشگر: همان بررسی parity (یک endpoint تازهٔ `POST /learning/parity` با `{fa, en}` → issues، یا اجرای سمت کاربر با بستهٔ vendor؛ پیش‌فرض: endpoint، تا یک منبع حقیقت باشد).
- ذخیره هر زبان جدا با قفل خوش‌بینانهٔ موجود.
- پذیرش: تست حالت تک‌زبان و دوزبان، نمایش خطای parity.

### A2-03 — فرم‌ساز ویجت

- مؤلفهٔ تازه `src/components/editor/widget-builder.tsx`: از منوی «درج» یک ویجت انتخاب می‌شود → فرمی ساخته‌شده از `schema` (عدد، آرایه، ماتریس با جدول کوچک، enum با select، bool با تیک) + پیش‌نمایش زنده → «درج» YAML را در محل caret می‌گذارد. ویرایش: caret داخل یک fence ویجت + «ویرایش ویجت» فرم را با مقدار فعلی باز می‌کند.
- منوی «درج» (`SNIPPETS`) از رجیستری ساخته شود؛ آرایهٔ دستی حذف.
- پذیرش: تست برای `vectors` و `lines`؛ رفت‌وبرگشت YAML.

### A2-04 — پیوند زبان دیگر

- در ویرایشگر دوره و درس: بخش «نسخهٔ زبان دیگر»: نمایش همتا (با `translation_key`)، یا دکمهٔ «ساخت نسخهٔ انگلیسی» (پیش‌نویس با همان `translation_key`؛ برای درس، بدنهٔ `lesson_text` خالی) یا «وصل به درس موجود» (انتخاب از درس‌های دورهٔ همتا).
- بک‌اند (همین تسک): `POST /learning/lessons/{id}/link-translation` بدنه `{"targetId": 55}` و `POST /learning/lessons/{id}/sibling` (الگوی `profile_create_sibling_locale`). معادل برای دوره.
- فصل‌ها با `slug` جفت می‌شوند؛ در `chapter-manager.tsx` ستون «en» با ✓ یا «ساخت».

### B2-01 / P2-03 / A2-04ب — متن رابط درس از CMS (همان B-L06)

- بک‌اند: گروه `learning.*` در سازوکار متن مدیریت‌شدهٔ موجود (`seed_managed_copy.py` و مدل‌های `apps/siteconfig`) با همهٔ کلیدهای فعلی `public-site/src/lib/learning/strings.ts` و `src/learning/reader-strings.ts`، هر دو زبان.
- سایت: آن دو فایل فقط پیش‌فرض باشند و مقدار از API متن مدیریت‌شده در build خوانده شود (همان مسیری که بقیهٔ متن‌های سایت می‌آیند).
- ادمین: گروه «آموزش» در صفحهٔ متن‌های سایت (`src/pages/settings/`) دیده شود.
- پذیرش: تغییر یک کلید در ادمین، پس از build روی سایت دیده شود.

### Q2-01 — تست هم‌خوانی سایت و ادمین

- تست در ادمین: هر `name` در `lx-widgets.schema.json` یک ورودی در منوی «درج» و یک فرم دارد؛ هر directive و نوع quiz یک قطعه دارد.
- تست در بک‌اند: `WIDGETS`، `CONTAINERS`، `QUIZ_TYPES` = schema.
- تست در سایت: هر ورودی رجیستری یک loader در `src/learning/reader.ts` (آرایهٔ `loaders`) دارد.

---

وضعیت (۳ دسامبر): فاز ۲ ساخته و منتشر شد (سایت PR #37 و #38، بک‌اند PR #22، ادمین PR #11).

- انجام‌شده: P2-01 (رجیستری + `contracts/lx-widgets.schema.json` با تست)، A2-01 (پیش‌نمایش با کد خود سایت در iframe، روشن/تیره)، A2-03 (فرم‌ساز ویجت با درج و ویرایش fence زیر نشانگر)، A2-04 بخش اصلی (نمایش، ساخت و پیوند نسخهٔ زبان دیگر برای دوره و درس)، B2-01/P2-03 (۲۲۹ کلید `learning.*` در هر زبان seed شد؛ سایت مقدار منتشرشده را روی پیش‌فرض‌ها می‌گذارد؛ ادمین فیلتر گروه دارد)، Q2-01 (تست هم‌خوانی در هر سه مخزن)، `POST /learning/parity`.
- تغییر نسبت به پلن در P2-02: بستهٔ ویجت در ادمین vendor نمی‌شود. build سایت آن را در `/lx-widgets/` (با `index.json`) منتشر می‌کند و ادمین، که هم‌مبدأ است، همان را بار می‌کند؛ پس پیش‌نمایش همیشه با سایت زنده یکی است و اسکریپت `sync:widgets` لازم نیست. اگر بار نشود، پیش‌نمایش ساده قبلی نشان داده می‌شود.
- تکمیل (۳ دسامبر، ادمین PR #12): A2-02 ساخته شد: در بخش نسخه‌ها، دکمهٔ «ویرایش فارسی و انگلیسی کنار هم» دو متن را در دو ستون باز می‌کند؛ اسکرول هر طرف همان گام را در طرف دیگر نگه می‌دارد، «رفتن به گام» هر دو را جابه‌جا می‌کند، نوار هم‌خوانی هنگام نوشتن دوباره بررسی می‌شود و هر زبان با بررسی تعارض جدا ذخیره می‌شود. ستون زبان دیگر در `chapter-manager.tsx` هم ساخته شد (جفت با `slug`، دکمهٔ «ساخت» و «ساخت همهٔ فصل‌های مانده»). آزمون سرتاسری B2-01 (۳ دسامبر): سه متن انگلیسی `learning.meStreakNow`، `learning.meStreakBest` و `learning.reviewDays` در CMS تولید تغییر کرد و منتشر شد و پس از build روی سایت دیده شد (از shell سرور، نه از صفحهٔ ادمین).

## ۷. فاز ۳ — تعامل، فرمول و تصویر

قاعدهٔ هر تسک P3: (۱) مدل و رسم خالص در `src/learning/widgets/<name>-model.ts` با تست، (۲) custom element `lx-<name>` در `<name>.ts`، (۳) جایگزین بدون JS در build، (۴) ورودی رجیستری (P2-01) با schema و قطعه، (۵) کیبورد و `aria-live`، (۶) `prefers-reduced-motion`، (۷) ≤ ۱۲KB brotli، (۸) fixture در `src/lib/learning/__fixtures__/`. بک‌اند و ادمین خودکار از schema پیروی می‌کنند (P2-02، A2-03). اگر فاز ۲ هنوز نیست، به `WIDGETS` بک‌اند و `SNIPPETS` ادمین دستی اضافه کن.

### P3-01 — نوع‌های تازهٔ آزمونک

- فایل: `src/learning/widgets/quiz.ts`. نوع‌ها:

| type | پیکربندی | ورودی | بدون JS |
|---|---|---|---|
| `order` | `items: [...]`، `answer: [2,0,1]` (ترتیب درست اندیس‌ها) | کشیدن یا دکمهٔ بالا/پایین (کیبورد) | فهرست به‌هم‌ریخته + پاسخ در `<details>` |
| `match` | `left: [...]`، `right: [...]`، `answer: [[0,2],[1,0],…]` | انتخاب جفت با کلیک یا select | دو فهرست + پاسخ |
| `sort` | `bins: ["…","…"]`، `items: [...]`، `answer: [0,1,1,0]` | کشیدن به ستون یا select | فهرست + پاسخ |
| `spot` | `lines: ["…$…$", …]` (خط‌های یک حل)، `answer: 3` | کلیک روی خط | خط‌ها + پاسخ |
| `fill` | `tex: "\\begin{bmatrix}1&\\square\\\\0&1\\end{bmatrix}"`، `answer: [[-2]]` | ورودی عدد جای هر `\square` | فرمول + پاسخ |

- `feedback` (برای همهٔ نوع‌ها): نگاشت پاسخ غلط رایج → توضیح، مثلاً `feedback: {"1": "علامت هم‌عامل را فراموش کردی."}`.
- بک‌اند: نوع‌های تازه در `QUIZ_TYPES`، بررسی فیلدهای لازم؛ خطای موقت F-06 برداشته شود.

### P3-02 — «پیش‌بینی کن» (`:::predict`)

```md
:::predict[اگر دو سطر را جابه‌جا کنیم، دترمینان چه می‌شود؟]
```quiz
id: ch3-l03-p1
type: mcq
choices: ["همان", "قرینه", "دو برابر"]
answer: 1
```
:::reveal
```widget rowops
id: ch3-l03-reveal
matrix: [[1,2],[3,4]]
script: [swap 1 2]
```
:::
:::
```

- رفتار: تا کاربر انتخاب نکند، `:::reveal` پنهان است (با JS). پس از انتخاب، درست یا غلط، reveal باز می‌شود و ویجتش اجرا. پاسخ پیش‌بینی XP نمی‌دهد مگر درست (P4).
- بدون JS: همه نمایش داده می‌شود.
- بک‌اند: `predict` و `reveal` در `CONTAINERS`؛ `predict` باید دقیقاً یک `quiz` و یک `reveal` داشته باشد. `LINT_PREDICT_ENABLED = True`.

### P3-03 — عدد قابل‌کشیدن درون متن (`tangle`)

- نحو: `:num[2]{#k min=1 max=5 step=1}` یک متغیر؛ `:out{= "k*k"}` یک مقدار محاسبه‌شده؛ و هر ویجت می‌تواند پارامتر را به متغیر ببندد: `bind: {scale: k}`.
- ارزیاب عبارت: فایل `src/learning/expr.ts`، پارسر کوچک برای `+ - * / ^ ( )`، عدد، نام متغیر و `abs sqrt min max round`. **بدون `eval` و `Function`.** تست کامل.
- کنترل: کشیدن افقی، کلیدهای جهت، و ورودی عدد با Enter؛ `role="slider"` با `aria-valuenow`.
- بدون JS: مقدار پیش‌فرض و مقدار محاسبه‌شدهٔ پیش‌فرض (در build محاسبه شود).
- بک‌اند: text directiveهای `num` و `out` در `TEXT_DIRECTIVES`؛ بررسی نحو عبارت و تعریف متغیر قبل از استفاده.

### P3-04 — ویجت `rowops`

- پیکربندی: `matrix` (تا ۴×۴، عدد یا کسر به‌صورت رشته `"2/3"`)، `goal: ref | rref | det | none`، `script` (اختیاری، دنبالهٔ عمل‌ها برای نمایش: `swap i j`، `scale i k`، `add i j k` یعنی Rᵢ ← Rᵢ + k·Rⱼ)، `track_det: bool`، `max_moves` (برای چالش).
- رفتار: ماتریس با کسرهای دقیق (کلاس `Fraction` در مدل، بدون float)؛ دکمه‌های عمل با انتخاب سطرها و ضریب؛ تاریخچه و «برگرد»؛ اگر `track_det`، نوار «ضریب دترمینان تاکنون: −۲»؛ تشخیص رسیدن به REF/RREF و اعلام موفقیت (رویداد `widget-goal`، P4-01)؛ اگر `script` هست، دکمهٔ «گام بعد» برای پخش.
- رسم: جدول HTML با ستون‌های جهت‌دار LTR، برجسته شدن سطرهای تغییرکرده.
- بدون JS: ماتریس آغازین و (اگر `script` هست) همهٔ گام‌ها پشت سر هم.

### P3-05 — ویجت `matrix2d`

- پیکربندی: `matrix` ۲×۲، `editable`، `show: [grid, unit-square, basis, det, eigen]`، `presets: [{label, matrix}]`، `animate`، `goal: {matrix: [[…]], tol}` (اختیاری).
- رفتار: صفحهٔ SVG با شبکهٔ پایه و شبکهٔ تبدیل‌شده؛ کشیدن سر $\hat\imath$ و $\hat\jmath$ (اشاره‌گر و کیبورد: Tab برای انتخاب بردار، جهت‌ها برای جابه‌جایی با گام ۰٫۵)؛ اسلایدر $t$ از $I$ تا $A$ (درون‌یابی خطی درایه‌ها)؛ مربع واحد با مساحت = $|\det A|$ و رنگ متفاوت وقتی $\det<0$ (تغییر جهت)؛ نمایش زندهٔ ماتریس و det با KaTeX از پیش رندرشده نیست، پس اعداد با متن ساده در قالب ماتریس CSS.
- بدون JS: SVG حالت $t=1$.

### P3-06 — فرمول رنگی

- LMD: سربرگ درس (در بسته) `colors: {i: 1, j: 2, det: 3}` (حداکثر ۴). در فرمول: `\cl{i}{\hat\imath}`.
- کامپایلر (`src/lib/learning/lmd.ts`): پیش از KaTeX، `\cl{name}{tex}` را به `\htmlClass{lx-c-<n> lx-sym-<name>}{tex}` تبدیل کند؛ KaTeX با `trust: (ctx) => ctx.command === '\\htmlClass'` و `strict: 'ignore'` برای همین فرمان.
- CSS (`src/styles/learning.css`): `--lx-c-1..4` برای تم روشن و تیره با کنتراست ≥ ۴٫۵:۱ روی پس‌زمینهٔ درس؛ کلاس‌های `.lx-c-1..4 { color: var(--lx-c-n) }`. ویجت‌ها همان متغیرها را برای بردارها و ناحیه‌ها بخوانند (`data-sym="i"`).
- متن: `:sym[بردار i]{i}` همان رنگ را در متن فارسی می‌دهد.
- بک‌اند: `\cl` با نام تعریف‌نشده در `colors` → خطا.
- رنگ هرگز تنها حامل معنا نیست: نماد و برچسب هم هست.

### P3-07 — اشاره ↔ برجسته

- اسکریپت کوچک `src/learning/symlink.ts` (≤ ۱KB): اشاره یا focus روی هر `.lx-sym-<name>` همهٔ عنصرهای `[data-sym="<name>"]` و `.lx-sym-<name>` صفحه را کلاس `is-hl` می‌دهد؛ ویجت‌ها هنگام اشاره روی بردار خودشان رویداد `lx-sym` می‌فرستند که همین را برعکس انجام می‌دهد.
- فقط وقتی صفحه `\cl` دارد بار می‌شود.

### P3-08 — اشتقاق مرحله‌ای (`derive`)

```md
```derive
id: ch3-l02-d1
steps:
  - tex: "\\det A = a_{11}C_{11} + a_{12}C_{12} + a_{13}C_{13}"
    note: "بسط روی سطر اول"
  - tex: "= 2\\cdot \\hl{(-1)^{1+1}M_{11}} + …"
    note: "هر هم‌عامل = علامت × کهاد"
```
```

- `\hl{…}` جزء تغییرکرده را برجسته می‌کند (به `\htmlClass{lx-hl}{…}`).
- با JS: یک خط در هر بار با «گام بعد» و اسلایدر؛ خط جدید با محوشدن کوتاه (یا فوری با reduced-motion). بدون JS: همهٔ خط‌ها با توضیح.
- KaTeX همهٔ خط‌ها را در build رندر می‌کند؛ JS فقط نمایش را کنترل می‌کند (≤ ۲KB).
- `note` ترجمه‌پذیر (C1-01).

### P3-09 — شکل داده‌ای (`diagram`)

```md
```diagram
id: ch1-l01-fig1
view: [-1, 5, -1, 4]            # xmin xmax ymin ymax
items:
  - {grid: 1}
  - {vector: [3, 1], sym: u, label: "u"}
  - {vector: [1, 2], sym: v, label: "v"}
  - {vector: [4, 3], from: [0,0], dashed: true, label: "u+v"}
  - {polygon: [[0,0],[3,1],[4,3],[1,2]], fill: 3, opacity: 0.15}
  - {point: [4, 3], label: "w"}
alt: "متوازی‌الاضلاع جمع دو بردار"
```
```

- ابتداها: `grid`، `axis`، `vector`، `point`، `segment`، `line` (از معادله `a*x+b*y=c`)، `polygon`، `circle`، `arc` (زاویه)، `label`، `brace`.
- رندر: تابع خالص `src/lib/learning/diagram.ts` → SVG در build. **صفر بایت JS.** رنگ از `sym` یا `fill: n` با همان متغیرهای P3-06.
- برچسب‌ها با فونت سایت؛ برچسب فرمول‌دار (`label: "$\\hat\\imath$"`) با KaTeX در `foreignObject`، و اگر مشکل‌ساز شد، فقط متن.
- `alt` و `label`ها ترجمه‌پذیرند.
- بک‌اند: `diagram` در `FENCES`؛ بررسی schema.

### P3-10 — دسترس‌پذیری و کپی فرمول

- KaTeX با `output: 'htmlAndMathml'`. **اول اندازه بگیر:** حجم brotli درس ۲.۳ و ۳.۲ قبل و بعد را در PR بنویس. اگر هر صفحه از ۴۵KB گذشت، MathML فقط برای فرمول‌های جدا (`$$`).
- دکمهٔ کوچک «کپی LaTeX» روی فرمول جدا (نمایش با hover و focus)؛ متن LaTeX در `data-tex` (حجمش هم اندازه‌گیری شود).

### C3-01 — به‌روزرسانی پرامپت و skill

- `LMD-PROMPT-V2.fa.md` و `.claude/skills/lesson/SKILL.md`: نحو و نمونهٔ هر عنصر فاز ۳، و قاعدهٔ «هر درس دست‌کم یک `predict`، یک `diagram` یا ویجت، و فرمول رنگی برای نمادهای اصلی».

### C3-02 — ارتقای درس‌های موجود

- با skill: برای فصل‌های ۱ تا ۳، `export_learning_bundle` ← افزودن predict، diagram، derive، rowops/matrix2d ← بررسی ← ورود ← بازبینی مالک ← انتشار جفت. هر فصل یک PR محتوایی نیست؛ فقط ثبت در PROJECT-STATUS.

---

## ۸. فاز ۴ — gamification

### P4-01 — گذرگاه رویداد

- فایل تازه `src/learning/events.ts`: `emit(type, detail)` و `on(type, fn)` روی `document` با `CustomEvent` و پیشوند `lx:`.
- رویدادها و جزئیات:

| رویداد | detail | فرستنده |
|---|---|---|
| `lx:step-seen` | `{lesson, step}` | `reader.ts` |
| `lx:lesson-done` | `{lesson}` | `reader.ts` |
| `lx:quiz-answered` | `{lesson, id, ok, tries, type, tags}` | `quiz.ts` |
| `lx:predict-answered` | `{lesson, id, ok}` | P3-02 |
| `lx:widget-goal` | `{lesson, id, moves}` | ویجت‌ها |
| `lx:card-reviewed` | `{id, grade, onTime}` | مرور کارت |
| `lx:exam-finished` | `{chapter, score, max, byTag}` | P5-02 |

- ویجت‌ها و آزمونک فقط رویداد می‌فرستند و از gamification خبر ندارند.

### P4-02 — store نسخهٔ ۲

- `src/learning/progress.ts`: کلید `lx:v2`. افزوده به `LxStore`:

```ts
game: {
  xp: number
  days: Record<string, number>     // 'YYYY-MM-DD' → دقیقه یا XP آن روز
  streak: { current: number; best: number; last: string; freezeWeek: string }
  badges: Record<string, number>   // slug → زمان باز شدن
  goal: 10 | 20 | 30               // دقیقهٔ هدف روزانه
  celebrate: boolean               // خاموش/روشن جشن‌ها
  ledger: Record<string, true>     // کلید رویدادهای پاداش‌گرفته، برای جلوگیری از XP دوباره
}
exams: Record<string, { at: number; score: number; max: number; byTag: Record<string, [number, number]> }[]>
```

- مهاجرت خودکار از `lx:v1` (کپی و افزودن `game` خالی؛ `lx:v1` تا یک نسخه نگه داشته شود).
- خروجی و ورود: `exportProgress(): string` (JSON) و `importProgress(text)` با اعتبارسنجی شکل؛ ادغام با بیشینه (XP بیشتر، نشان‌ها اجتماع).
- همه داخل try/catch، مثل امروز.
- پذیرش: تست مهاجرت، ورود فایل خراب، ادغام.

### B4-01 — تنظیمات بازی در CMS

- بک‌اند: مدل `LearningGameSettings` (یکی برای هر locale، الگوی singleton موجود در `apps/siteconfig`): `xp_rules` (JSON: `step`، `quiz_first`، `quiz_later`، `exercise`، `predict`، `goal`، `lesson`، `card`)، `level_names` (فهرست)، `level_step` (پیش‌فرض ۱۰۰)، `celebrations` (متن‌ها).
- مدل `LearningBadge`: `locale`، `translation_key`، `slug`، `title`، `description`، `icon` (نام از مجموعهٔ آیکون `LxIcons.astro`)، `rule` (JSON، §P4-05)، `position`، `enabled`.
- API عمومی: `GET /api/learning/game/{locale}` → `{rules, levels, badges}`. سایت در build آن را می‌خواند و در صفحه به‌صورت `<script type="application/json" id="lx-game">` می‌گذارد.
- API ادمین: CRUD نشان و ویرایش تنظیمات، زیر `/learning/game/...`.
- seed پیش‌فرض: محتوای C4-01.

### A4-01 — ادمین بازی

- صفحهٔ «آموزش › بازی»: فرم قواعد XP، فهرست نام سطح‌ها (fa و en کنار هم)، جدول نشان‌ها با ویرایشگر شرط (فرم بر اساس `rule.type`).

### P4-03 — موتور بازی

- فایل تازه `src/learning/game.ts` (≤ ۶KB brotli همراه P4-04 تا P4-06).
- XP: برای هر رویداد، کلید یکتا (مثلاً `quiz:<lesson>:<id>`) در `ledger`؛ اگر هست، XP نمی‌دهد. مقدارها از `rules`. `quiz_first` فقط وقتی `ok && tries === 1`.
- سطح: `level = floor(xp / level_step) + 1`، نام از `level_names` (آخرین برای سطح‌های بالاتر).
- رشته: روزی «فعال» است که دست‌کم یک `lesson-done` یا ۵ `card-reviewed` یا ۱۰ دقیقه گام داشته باشد. روز محلی کاربر. اگر دیروز فعال نبوده و `freezeWeek` این هفته مصرف نشده، رشته نمی‌شکند و `freezeWeek` = این هفته (یک روز استراحت در هفته).
- زمان: «دقیقه» = جمع فاصلهٔ بین رویدادها، هر فاصله حداکثر ۲ دقیقه (برای جلوگیری از شمارش زمان بی‌کاری).
- بعد از هر تغییر، رویداد `lx:game-changed` برای رابط.

### P4-04 — نقشهٔ دوره

- فایل: `src/components/learning/CourseHome.astro` و اسکریپت کوچک.
- هر فصل یک ردیف ایستگاه؛ هر درس یک گره SVG با حالت: «پیشنهاد نمی‌شود هنوز» (پیش‌نیاز تمام نشده؛ فقط ظاهر کم‌رنگ، کلیک‌پذیر، D2)، «در حال»، «تمام»، «مسلط» (همهٔ آزمونک‌های درس در تلاش اول درست، یا آزمون فصل ≥ ۸۰٪ در تگ‌های آن درس). خط بین گره‌ها از `requires`.
- بدون JS: همان فهرست فعلی فصل‌ها و درس‌ها.
- «ادامه از جایی که ماندی»: اولین درس «در حال» یا اولین «تمام‌نشده».

### P4-05 — نشان‌ها

- شرط‌ها (`rule.type`): `quiz_streak {n}` (n پاسخ درست پشت سر هم)، `lessons_done {n}`، `chapter_mastered {chapter}`، `streak_days {n}`، `goals_reached {n}` (چالش ویجت)، `spot_correct {n}`، `exam_score {chapter, min}`، `cards_reviewed {n}`.
- بعد از هر رویداد بررسی، و در صورت باز شدن: ثبت در `badges` و جشن (P4-07).

### P4-06 — نوار بازی در سربرگ درس و دوره

- مؤلفه در `LessonDetailContent.astro` و `CourseHome.astro`: XP و سطح، شعلهٔ رشته با عدد، حلقهٔ هدف روزانه (SVG). کلیک → `/education/me/`. با JS پر می‌شود؛ بدون JS پنهان.

### P4-07 — جشن‌ها

- CSS فقط: پاسخ درست = تیک با یک پالس کوتاه؛ پایان درس = نوار «+۳۰ XP» و چند ذرهٔ SVG (حداکثر ۱۲، ۸۰۰ms)؛ نشان تازه = کارت کوچک پایین صفحه با `aria-live="polite"` به مدت ۴ ثانیه.
- `prefers-reduced-motion` و `celebrate: false` → فقط متن.
- هیچ صدا، هیچ اعلان مرورگر.

### P4-08 — کارنامه

- صفحهٔ تازه `src/pages/[locale]/education/me.astro`: ایستا، با JS پر می‌شود. بخش‌ها: سطح و XP، تقویم فعالیت ۱۲ هفتهٔ اخیر (شبکهٔ SVG ۷×۱۲ از `days`)، رشتهٔ فعلی و بهترین، نشان‌ها (بازشده و قفل با شرط)، تسلط مفاهیم (P5-03)، تاریخچهٔ آزمون‌ها، تنظیم هدف روزانه، خاموش کردن جشن، «خروجی پیشرفت» و «ورود پیشرفت».
- بدون JS: «این صفحه برای نشان دادن پیشرفت به JavaScript نیاز دارد» + پیوند به دوره‌ها.
- `noindex`.

### C4-01 — پیش‌نویس نام‌ها و نشان‌ها

- فایل `Docs/01-product/learning-2026-11/GAME-COPY.fa.md`: ۱۰ نام سطح (fa و en) از خود جبر خطی و دوره‌های بعدی، ۱۲ نشان با عنوان، توضیح، آیکون و شرط، و متن جشن‌ها. **تأیید مالک (D3)** قبل از seed.

### Q4 — پذیرش فاز ۴

- یک سناریوی Playwright: خواندن یک درس کامل، پاسخ آزمونک‌ها، بررسی XP، نشان «اولین درس»، رشته = ۱، کارنامه، خروجی و ورود دوباره در مرورگر تمیز.
- `npm run check:budget` برای درس، دوره و کارنامه.
- وضعیت (۳ دسامبر، سایت PR #40): سناریو در `tests/e2e/learning-q4.e2e.ts` نوشته شد و دو بار روی سایت تولید گذشت (`LX_SITE_URL=https://tahamohamadi.ir npm run test:learning`). `check:budget` روی build منتشرشده گذشت (۲۴۷ صفحه؛ درس ۳۰ تا ۳۵KB، دوره ۳۲ تا ۳۳KB، کارنامه ۱۳KB). Q2-01 سمت ادمین هم در ادمین PR #13 اضافه شد.

---

## ۹. فاز ۵ — فصل و ارزیابی

### P5-01 — نمودار داده (`chart`)

```md
```chart
id: ch4-exam-tags
kind: bar                 # bar | line | scatter | histogram
x: ["ترکیب خطی", "span", "استقلال", "پایه"]
series:
  - {name: "نمره", values: [80, 65, 40, 90]}
y: {min: 0, max: 100, unit: "%"}
alt: "…"
```
```

- رندر: تابع خالص `src/lib/learning/chart.ts` → SVG در build با رنگ‌های توکن و تم روشن/تیره؛ محور، برچسب، مقدار روی ستون. **صفر JS.** tooltip اختیاری با اسکریپت مشترک ≤ ۲KB.
- همین تابع در سمت کاربر برای نمودارهای پویا (کارنامه، نتیجهٔ آزمون) استفاده می‌شود.
- جهت: نمودار همیشه LTR، برچسب‌ها با `dir="auto"`.

### P5-02 — آزمون فصل (باس)

- همان §۶.۴ پلن فاز ۱ (P-L09) به‌علاوه: صفحهٔ شروع با تعداد سؤال، بارم و زمان پیشنهادی؛ زمان‌سنج **اختیاری** و نرم (فقط نمایش، بدون پایان اجباری)؛ پس از ثبت: نمره، نمودار تگ‌ها (P5-01)، فهرست درس‌های مرور، افزودن کارت‌ها به مرور، رویداد `lx:exam-finished`.
- درس `kind: exam` در بسته.

### P5-03 — تسلط مفاهیم

- از `quiz` و `exam` به تفکیک `tags`: درصد درست در آخرین ۵ پاسخ هر تگ. نمایش در کارنامه و خانهٔ دوره با نمودار میله‌ای افقی (P5-01؛ نمودار ستاره‌ای فقط اگر تگ‌ها ≥ ۵ و ≤ ۸).

### P5-04 — اشعهٔ ایکس فصل

- در build از `concepts` و `requires` درس‌های فصل (B1-06): یک SVG یک‌صفحه‌ای (مفاهیم به‌صورت گره، درس‌ها به‌صورت گروه، پیش‌نیازها به‌صورت پیکان؛ چیدمان با `@dagrejs/dagre` در build) بالای فصل در خانهٔ دوره و در درس اول فصل.
- اگر فصل `xray` دستی در `summary` دارد، همان اولویت دارد.
- اجرا (۲۰۲۶-۱۲-۰۳): به‌جای dagre چیدمان شبکه‌ای سه‌ستونه به ترتیب خواندن؛ فصل‌ها زنجیره‌های کوتاه‌اند و شبکه خواناتر است. SVG فایل جداست (`xray/{chapter}.svg`) و با باز شدن پنل درج می‌شود. xray دستی در `summary` (۳ دسامبر، سایت PR #42): جعبهٔ `:::xray` (یا `::::xray` اگر جعبهٔ دیگری درونش است) در خلاصهٔ فصل جای شکل ساخته‌شده را می‌گیرد؛ خانهٔ دوره خود خلاصه را نشان می‌دهد و درس اول فصل همان جعبه را.

### P5-05 — واژه‌نامه

- همان P-L10 پلن فاز ۱. API ادمین واژه‌نامه موجود است (`/courses/{id}/glossary`). ادمین: جدول با ورود CSV (A-L06). سایت: `/education/{course}/glossary/` و directive `:term[...]` که تعریف را در popover نشان می‌دهد.
- بستهٔ فصل بخش اختیاری `@@@ glossary` با فهرست `{slug, fa, en, def_fa, def_en}`.

### P5-06 — مرور کارت‌ها

- همان P-L12 پلن فاز ۱ (`/education/{course}/review/`، لایتنر). رویداد `lx:card-reviewed`. شمارهٔ «امروز N کارت» در نوار بازی.

### P5-07 — جزوهٔ چاپی

- همان P-L11 پلن فاز ۱. `diagram` و `chart` در چاپ همان SVG هستند؛ ویجت‌ها جایگزین ایستا.

---

## ۱۰. فاز ۶ — تکمیل

| تسک | کار |
|---|---|
| P6-01 | `matmul`: ضرب سطر × ستون با برجسته‌سازی، و حالت «ترکیب دو تبدیل» روی `matrix2d` |
| P6-02 | `cofactor`: انتخاب سطر یا ستون بسط، حذف سطر و ستون، علامت شطرنجی، جمع‌زدن |
| P6-03 | `planes3d`: سه صفحه در فضا با تصویر ایزومتریک SVG و چرخش با اسلایدر (بدون WebGL) |
| P6-04 | `plot` و `formula` (پلن فاز ۱ §۵) با پیوند به `tangle` |
| P6-05 | `hotspot` و `conceptmap` تعاملی |
| P6-06 | کد همگام‌سازی پیشرفت: endpoint عمومی بی‌نام `POST /api/learning/sync` که JSON پیشرفت را با یک کد تصادفی ۱۲ نویسه‌ای نگه می‌دارد؛ محدودیت نرخ، حداکثر ۶۴KB، پاک شدن پس از ۱۸۰ روز بی‌استفاده. **نیاز به تصمیم جدا مالک** (نگه‌داری داده روی سرور). |
| P6-07 | ویجت‌های دوره‌های بعدی (پلن فاز ۱ §۵، فاز ۳) — **انجام شد** (۴ دسامبر): `brainmap`، `signal`، `lif` |

وضعیت (۳ دسامبر): P3-03 و P6-01 تا P6-05 انجام و منتشر شد (سایت PR #35، بک‌اند PR #20). نخستین استفاده در درس‌ها: `planes3d` با `:num` در ۱.۱، `matmul` در ۲.۱، `cofactor` در ۳.۲. P6-06 با تأیید مالک (۳ دسامبر) ساخته و منتشر شد: بک‌اند PR #21، سایت PR #36؛ بخش «همگام‌سازی بین دستگاه‌ها» در صفحهٔ کارنامه.

وضعیت (۴ دسامبر): مالک دورهٔ بعدی را «علوم اعصاب شناختی» انتخاب کرد. دوره در مخزن درس‌ها ساخته شد (PR #5؛ ۴ فصل و ۲۰ درس فارسی و انگلیسی) و به‌صورت پیش‌نویس در CMS همگام شد. درس‌ها فعلاً با `plot` و `hotspot` ساخته شده‌اند. P6-07 (ویجت‌های `brainmap`، `signal` و `lif`) حالا مشخص است ولی هنوز ساخته نشده؛ بعد از ساخت، درس‌های فصل ۳ و ۴ به آن‌ها ارتقا پیدا می‌کنند.

وضعیت (۴ دسامبر، عصر): P6-07 انجام و منتشر شد (سایت PR #48، بک‌اند PR #25). `brainmap` (نقشهٔ مغز با سه نما: جانبی، میانی و الکترودهای ۱۰–۲۰؛ حالت گردش و حالت آزمونک)، `signal` (سیگنال از جمع سینوس‌ها با نویز، فیلتر و باند، آرتیفکت و نمونه‌برداری و aliasing) و `lif` (نورون LIF با جریان ورودی، ردّ پتانسیل غشا و نمودار f–I). هر سه بدون JS کامل رسم می‌شوند و بک‌اند همان قاعده‌ها را چک می‌کند؛ نسخهٔ انگلیسی فقط برچسب‌ها را دارد. مدیر به تغییر کد نیاز نداشت (منو و سازندهٔ ویجت از رجیستری می‌آیند). درس‌های فصل ۳ (نقشهٔ قشر، چه و کجا) و فصل ۴ (تاریخچهٔ ثبت، سیستم ۱۰–۲۰، باندهای EEG، فوریه و qEEG، آرتیفکت‌ها) در مخزن درس‌ها ارتقا یافتند.

---

## ۱۱. کیفیت در هر فاز

| کد | چه | کی |
|---|---|---|
| Q-budget | `npm run check:budget`؛ گزارش حجم درس نمونه، دوره، کارنامه و هر ویجت | هر PR سایت |
| Q-nojs | `npm run test:nojs` روی fixture شامل همهٔ عنصرهای فاز | پایان هر فاز |
| Q-a11y | `npm run test:a11y`؛ کیبورد برای هر ویجت و هر نوع آزمونک | پایان هر فاز |
| Q-visual | اسکرین‌شات fa/en × روشن/تیره × ۳۹۰px/۱۴۴۰px برای درس نمونه؛ بررسی جهت فرمول، ماتریس و علامت منفی | پایان فاز ۳ و ۴ |
| Q-parity | تست‌های Q2-01 | هر PR که ویجت یا directive اضافه می‌کند |
| Q-owner | بازبینی مالک روی سایت محلی یا تولید | پایان هر فاز |
| Q-status | ثبت در PROJECT-STATUS §6 با تاریخ و ساعت | هر انتشار و هر تصمیم |

---

## ۱۲. ریسک‌ها و موارد تأییدنشده

- **ویرایش درس منتشرشده** (B1-04): رفتار snapshot composition باید در کد بررسی شود؛ این پلن آن را فرض نکرده است.
- **build خودکار** به SSH پایدار وابسته است و امروز SSH گاهی قطع است. dispatch کار می‌کند ولی استقرار ممکن است شکست بخورد؛ A1-04 فقط آن را نشان می‌دهد.
- **token گیت‌هاب روی سرور** دسترسی نوشتن به مخزن سایت دارد (لازمهٔ `repository_dispatch`). محدود به همان یک مخزن است.
- **بستهٔ vendor ویجت در ادمین** (P2-02) باید با هر تغییر ویجت دوباره sync شود؛ تست نسخه تنها محافظ است.
- **KaTeX `trust`** برای `\htmlClass` (P3-06) فقط برای همان یک فرمان باز می‌شود؛ محتوا از ادمین می‌آید نه از کاربر عمومی.
- **MathML** حجم را بالا می‌برد؛ P3-10 اول اندازه می‌گیرد.
- **gamification فقط روی یک مرورگر** است تا P6-06.
- **درستی محتوای هوش مصنوعی** با چک‌لیست B1-05 و بازبینی مالک کنترل می‌شود، نه با کد.
- **ترجمه:** اصطلاح‌های انگلیسی باید با واژه‌نامه (P5-05) یکی باشند؛ تا آن زمان skill باید فهرست اصطلاح‌های هر فصل را در گزارش بدهد.
