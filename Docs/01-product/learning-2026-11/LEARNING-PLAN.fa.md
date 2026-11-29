# پلن بخش «آموزش» — درس‌نامه‌های تعاملی (Learning)

- تاریخ: ۲۸ نوامبر ۲۰۲۶
- وضعیت: **فاز ۱ پیاده شد (۲۸ نوامبر، شاخه‌های `feat/learning`)؛ §۱۵ وضعیت اجرا و §۱۶ نتیجهٔ تحقیق را دارد.**
- مخاطب: مالک (بخش‌های ۰، ۳، ۶ و ۱۳) و مدل‌های اجراکنندهٔ کوچک (بقیه). هر تسک شناسه، مسیر فایل، اسکلت و دستور تأیید دارد.
- پایه: سند [UIUX-V4-IMPLEMENTATION-PLAN.fa.md](../redesign-2026-11/UIUX-V4-IMPLEMENTATION-PLAN.fa.md). سیستم طراحی، قواعد بودجهٔ شبکه و قاعدهٔ «هر متن قابل‌دیدن از ادمین» همان سند اینجا هم برقرار است.
- تصمیم ثابت مالک: محتوا در **CMS جنگو و پنل ادمین** می‌ماند، نه در فایل‌های مخزن.

---

## ۰. خلاصه برای مالک

**چه چیزی ساخته می‌شود.** هر درس دانشگاهی یا شخصی (جبر خطی، سیستم‌های چندعاملی، علوم اعصاب شناختی و …) یک **دوره** است. هر دوره چند **فصل** دارد، هر فصل چند **درس**، و هر درس چند **گام**. هر درس متن، فرمول (LaTeX)، باکس‌های تعریف، قضیه، مثال و دام امتحانی، تمرین با راهنما و پاسخ مرحله‌ای، آزمونک، کارت مرور و ویجت تعاملی (ماتریس قابل‌کشیدن، نمودار با اسلایدر، شبیه‌ساز) دارد. هر فصل یک درس مرور، یک آزمون جامع با نمره و تحلیل نقاط ضعف، و یک جزوهٔ چاپی دارد.

**چطور می‌نویسی.** همین روش فعلی‌ات با ChatGPT یا Claude («درس ۳ را قدم‌به‌قدم یادم بده») ادامه پیدا می‌کند. فقط از مدل می‌خواهی خروجی را در قالب **درس‌نویس** (Markdown + LaTeX + چند بلوک ویژه، §۴) بدهد. خروجی را در ادمین paste می‌کنی، پیش‌نمایش را می‌بینی و منتشر می‌کنی. یک فصل کامل را هم می‌شود یک‌جا وارد کرد.

**چه چیزی از مرجع‌ها برداشته شد.**

| مرجع | برمی‌داریم | برنمی‌داریم |
|---|---|---|
| Techartist Evolution | درس به گام‌های کوچک؛ ستون روایت کنار «صحنهٔ» تعاملی که با هر گام عوض می‌شود؛ یک دست‌کاری در هر گام («بکش سمت خفاش»)؛ آزمونک روی خود شکل؛ نوار پیشرفت؛ آزمون فصل؛ واژه‌نامهٔ لمسی؛ راهنمای چاپی | اسکن سه‌بعدی، صدا، ظاهر کاغذی، فونت ۵۰KB |
| Varagh | آزمایشگاه فرمول (چیپ نماد، اسلایدر پارامتر، نمودار زنده)؛ توضیح چندسطحی (شهودی / دقیق / تشبیه)؛ کارت مرور «چرا»، «جای خالی» و «کاربرد» با زمان‌بندی تکرار؛ «اشعهٔ ایکس فصل» قبل از خواندن؛ چک فاینمن؛ حالت «فقط هسته» | معلم هوش مصنوعی روی سایت عمومی (§۳.۶) |
| CLI_to_API | در **مرحلهٔ نوشتن**، روی کامپیوتر خودت: Claude/Codex تو مثل یک API پیش‌نویس درس می‌سازد (C-L04) | اجرای آن روی سرور |
| گفت‌وگوی ChatGPT و جزوه‌های Word | ساختار ۱۲ تا ۱۴ درس در فصل، مرور، آزمون ۲۰ سؤالی با پاسخ‌نامهٔ جدا، برنامهٔ مرور، واژه‌نامهٔ فارسی‌انگلیسی، درست بودن RTL/LTR | — |

**مراحل.** فاز ۱ (درس خوانا با فرمول و آزمونک، نمونهٔ جبر خطی فصل ۴) ← فاز ۲ (ویجت‌های ریاضی، آزمون فصل، کارت مرور، جزوهٔ چاپی، ورود یک‌جای فصل) ← فاز ۳ (شبیه‌سازهای دوره‌های بعدی و خودکارسازی نوشتن). تصمیم‌هایی که با توست در §۱۳ آمده است.

---

## ۱. قواعد اجرا برای مدل اجراکننده

قواعد ۱ تا ۱۱ در §۰ پلن v4 اینجا هم برقرارند. علاوه بر آن‌ها:

1. پیشوند شناسه‌ها: `B-L` بک‌اند، `P-L` سایت عمومی، `A-L` ادمین، `C-L` محتوا و ابزار نوشتن، `Q-L` کیفیت.
2. شاخه‌ها: در هر مخزن شاخهٔ `feat/learning` را از **نوک شاخهٔ فعلی** بساز: `Front-End/public-site` از `redesign/v4`، `Back-End` از `feat/page-sections`، `Front-End/admin-panel` از `feat/page-builder`. این کار به v4 وابسته است و آن شاخه‌ها هنوز merge نشده‌اند.
3. **بودجه:** هر پاسخ در `dist/` بعد از brotli ≤ ۴۵KB است (`npm run check:budget`). درسی که بزرگ‌تر شد باید به دو درس شکسته شود، نه اینکه استثنا بگیرد. هر ویجت ≤ ۱۲KB brotli است و کتابخانهٔ زمان اجرا ندارد. Three.js، GSAP، Mermaid، Plotly و ویدیو در مسیر درس ممنوع‌اند.
4. **بدون JavaScript** کل درس خوانده می‌شود: فرمول‌ها در build رندر می‌شوند، هر ویجت یک جایگزین ایستا دارد (SVG یا متن) و پاسخ‌ها داخل `<details>` هستند.
5. **جهت:** هر فرمول، ماتریس، کد و عبارت انگلیسیِ داخل متن فارسی در ظرفی با `dir="ltr"` و `unicode-bidi: isolate` قرار می‌گیرد. فقط ویژگی‌های منطقی CSS مجازند. رقم‌های داخل فرمول لاتین می‌مانند و شمارهٔ درس و گام در فارسی با `Intl.NumberFormat('fa-IR')`.
6. **دسترس‌پذیری:** هر ویجت با کیبورد کار می‌کند، بازخورد را با `aria-live="polite"` اعلام می‌کند و `prefers-reduced-motion` را رعایت می‌کند (انیمیشن به حالت پایانی می‌پرد).
7. متن رابط ویجت‌ها (بررسی، بعدی، درست است، راهنما …) در کد نوشته نمی‌شود و از گروه کلید `learning.*` در public-copy می‌آید (B-L06).
8. محتوای درسی اختراع نکن. نمونه‌محتوای تست‌ها fixture است و در خروجی عمومی ظاهر نمی‌شود.

---

## ۲. شواهد

### ۲.۱ وضعیت فعلی کد و سایت (۲۸ نوامبر)

| موضوع | شاهد |
|---|---|
| صفحهٔ زنده خالی است | `/fa/education/` و `/en/education/` فقط «محتوای منتشرشده هنوز در دسترس نیست» نشان می‌دهند. `/api/courses/{fa,en}` و `/api/talks/{fa,en}` هر دو `{"items": [], "count": 0}` برمی‌گردانند |
| مدل دو سطحی است | `Course` → `Lesson(position)` در `Back-End/apps/content/models.py:1513` و `:1595`. فصل وجود ندارد |
| بدنهٔ درس | `Lesson.story` یک `CompositionPage` است (sections → blocks). بلوک‌ها در `Back-End/apps/composition/blocks.py:29` تعریف شده‌اند |
| فرمول | بلوک `math` فقط فیلد `html` (MathML یا متن) دارد و LaTeX رندر نمی‌شود (`StoryBlock.astro:347`) |
| تمرین و آزمونک | هیچ نوع بلوکی برای تمرین، آزمونک، کارت یا ویجت وجود ندارد |
| بخش (section) | فقط `layout` (`1col/2col/3col`)، `ratio` و `enabled` دارد و عنوان ندارد (`apps/composition/models.py:63`) |
| رندر درس | `LessonDetailContent.astro` فقط `StoryDocument` را نمایش می‌دهد. گام، پیشرفت و صحنه ندارد |
| پیوند اشتباه | کارت دوره در `TeachingPageContent.astro` به `teaching/{slug}` اشاره می‌کند، در حالی که مسیر استاندارد `education/{slug}` است |
| سایت ایستا | Astro همهٔ صفحه‌ها را در build می‌سازد، پس هر انتشار به یک build دوباره نیاز دارد (روند فعلی تولید) |
| بک‌اند | `pyproject.toml` با `uv`. PyYAML نصب نیست |

### ۲.۲ محتوای فعلی مالک

- `Larson_Chapter4_Complete_Study_Guide_FA.docx`: ۱۴ درس فصل ۴ (فضاهای برداری)، **۲۱۹ معادلهٔ Word (OMML)** که با pandoc به LaTeX تبدیل‌پذیرند، ۵ جدول، جدول قضایای 4.1 تا 4.21، فرمول‌نامه و چک‌لیست خودارزیابی.
- `Larson_Chapter4_20Q_Exam_FA.docx` و `…_Answer_Key_FA.docx`: آزمون ۱۰۰ نمره‌ای در ۴ بخش با بارم ۳ تا ۷، پاسخ‌نامهٔ جدا با نمرهٔ جزئی، راهنمای تحلیل نقاط ضعف و برنامهٔ مرور پنج‌روزه.
- `Determinants_Complete_Study_Guide_FA.docx`: ۱۲ درس فصل ۳. فرمول‌ها **۸۱ تصویر** هستند و تبدیل‌پذیر نیستند، پس باید دوباره به LaTeX نوشته شوند. پیوست‌ها: پاسخ‌نامه، حل تشریحی، آزمون و واژه‌نامهٔ فارسی‌انگلیسی.
- الگوی گفت‌وگو: «درس N را مطابق بخش X صفحات Y کتاب با توضیح شهودی، مثال‌های کتاب، اثبات ساده و تمرین تعاملی شروع کن». در پایان: مرور جامع (نقشهٔ مفهومی، فرمول‌ها، تشخیص روش)، سپس آزمون شبیه‌سازی‌شده بدون نمایش پاسخ، نمره، تحلیل ضعف و برنامهٔ مرور.

از این شواهد قالب ثابت هر درس به دست می‌آید: **شهود ← تعریف یا قضیه ← مثال حل‌شدهٔ مرحله‌ای ← دام رایج ← بررسی کوتاه (آزمونک) ← تمرین با راهنما و پاسخ ← خلاصه و کارت مرور**.

---

## ۳. تصمیم‌های ثابت

### ۳.۱ ساختار

| سطح | مدل | مسیر عمومی |
|---|---|---|
| دوره | `Course` (موجود، + فیلدهای B-L01) | `/{locale}/education/{course}/` |
| فصل | `Chapter` (جدید، B-L01) | داخل صفحهٔ دوره؛ چاپ: `/{locale}/education/{course}/print/{chapter}/` |
| درس | `Lesson` (موجود، + `chapter`، `lesson_kind` و …) | `/{locale}/education/{course}/lessons/{lesson}/` (مسیر موجود، بدون تغییر) |
| گام | هر سرتیتر `##` داخل متن درس | `#step-{n}` داخل صفحهٔ درس |

- `lesson_kind`: `lesson` (عادی)، `review` (مرور فصل)، `exam` (آزمون جامع، §۶.۴) و `lab` (فقط ویجت یا شبیه‌ساز).
- دوره دو نوع دارد (`course_kind`): `study` (درسی که خودت می‌خوانی؛ پیش‌فرض) و `teaching` (درسی که درس می‌دهی). صفحهٔ آموزش این دو را جدا نشان می‌دهد.
- هر دوره به یک زبان است (قاعدهٔ موجود `Lesson.locale == Course.locale`). دورهٔ فقط‌فارسی مجاز است و دکمهٔ زبان برایش «در دسترس نیست» می‌شود.

### ۳.۲ قالب نوشتن: «درس‌نویس» (LMD) داخل یک بلوک composition

- یک نوع بلوک جدید به نام `lesson_text` به `STORY_BLOCK_TYPES` اضافه می‌شود و یک فیلد اصلی `body` دارد که متن LMD است (§۴).
- **هر درس معمولاً = یک story با یک section و یک بلوک `lesson_text`.** بلوک‌های موجود (`figure`، `video`، `table` …) همچنان قابل افزودن‌اند، ولی برای درس لازم نیستند.
- **چرا متن و نه بلوک‌به‌بلوک:** درس فصل ۴ حدود ۳۰۰ پاراگراف و ۲۰۰ فرمول دارد. ساختن آن با فرم بلوکی ساعت‌ها طول می‌کشد، ولی متن LMD را مدل هوش مصنوعی مستقیم تولید می‌کند و یک‌جا paste می‌شود. محتوا همچنان در CMS است: نسخه، پیش‌نویس، انتشار و قفل خوش‌بینانه همان سازوکار composition است.
- بک‌اند متن را **ذخیره و اعتبارسنجی** می‌کند (B-L02) و سایت عمومی آن را **در build به HTML** تبدیل می‌کند (P-L01).

### ۳.۳ رندر در build، نه در مرورگر

- زنجیرهٔ build: `remark-parse` → `remark-gfm` → `remark-math` → `remark-directive` → افزونهٔ اختصاصی `lmd` → `remark-rehype` → `rehype-katex` → `rehype-stringify`.
- KaTeX با `output: 'html'` در build اجرا می‌شود. در مرورگر فقط CSS و فونت‌های woff2 آن بارگذاری می‌شوند (هر فونت < ۳۰KB) و اسکریپت KaTeX اصلاً ارسال نمی‌شود.
- این بسته‌ها فقط devDependency هستند و صفر بایت به کاربر می‌رسد.

### ۳.۴ ویجت‌ها: عنصرهای سفارشی سبک

- هر ویجت یک custom element با نام `lx-{name}` است که در `src/learning/widgets/{name}.ts` نوشته می‌شود و پیکربندی‌اش در یک `<script type="application/json">` فرزند قرار دارد.
- رسم هر ویجت یک **تابع خالص** است (`renderXSvg(config, state) → string`). همین تابع در build جایگزین ایستا را می‌سازد و در مرورگر اولین فریم را، پس صفحه بدون JS هم شکل درست را دارد.
- یک loader کوچک (≤ ۱.۵KB) فقط ماژول ویجت‌هایی را که در صفحه هستند و نزدیک دید قرار گرفته‌اند (IntersectionObserver) با `import()` بار می‌کند.
- انیمیشن یعنی SVG و `requestAnimationFrame` یا transition با CSS، و همیشه با یک اسلایدر `t` که می‌شود جلو و عقب برد. ویدیوی از پیش رندرشده ممنوع است، چون با بودجهٔ شبکه نمی‌خواند و تعاملی هم نیست.

### ۳.۵ پیشرفت بدون حساب کاربری

پیشرفت (گام‌های دیده‌شده، نتیجهٔ آزمونک، کارت‌های مرور و نتیجهٔ آزمون) در `localStorage` با کلید `lx:v1` نگه داشته می‌شود و هر خواندن و نوشتن داخل try/catch است. صفحهٔ دوره دکمهٔ «خروجی و ورود پیشرفت» (فایل JSON) دارد تا بتوانی آن را بین دستگاه‌ها جابه‌جا کنی. سایت عمومی ورود کاربر ندارد و این پلن هم چنین چیزی اضافه نمی‌کند.

### ۳.۶ هوش مصنوعی فقط در مرحلهٔ نوشتن

معلم سقراطی زنده روی سایت عمومی (مثل Varagh) به کلید API روی سرور، هزینهٔ هر بازدیدکننده، جلوگیری از سوءاستفاده و اتصال پایدار از ایران نیاز دارد. پس در این پلن نیست. به‌جایش:

- **زمان نوشتن:** مدل‌های خودت از طریق CLI_to_API پیش‌نویس درس، توضیح چندسطحی، کارت‌ها و سؤال‌ها را می‌سازند (C-L04).
- **زمان خواندن:** همان خروجی‌ها به‌صورت ایستا نمایش داده می‌شوند (توضیح چندسطحی، چک فاینمن با چک‌لیست خودارزیابی، کارت‌ها).

### ۳.۷ ظاهر

- توکن‌ها و مؤلفه‌های v4 استفاده می‌شوند: سطوح خنثی، **یک رنگ تأکید**، اندازهٔ متن معتدل و یک عنصر شاخص در هر صفحه (اینجا: صحنهٔ تعاملی گام).
- باکس‌های تعریف، قضیه، مثال و دام با **آیکون، برچسب و یک خط کناری** از هم جدا می‌شوند، نه با هفت رنگ.
- قبل از ساخت سیستم، یک نمونهٔ ایستای اجراشدنی از یک درس واقعی (P-L00) به تأیید تو می‌رسد. پذیرش بصری با توست، نه با build سبز.

### ۳.۸ حق نشر

جزوه‌ها بر پایهٔ کتاب Larson هستند. انتشار عمومی متن، مثال یا تمرین کتاب به‌صورت کلمه‌به‌کلمه برای سایت ریسک حقوقی دارد. قاعدهٔ پیش‌فرض این پلن: توضیح با زبان خودت، ارجاع به بخش و صفحه (`source_ref`)، مثال با اعداد خودت یا اعداد کتاب **فقط** با ارجاع و بدون تصویر صفحهٔ کتاب، و مجوز `all-rights-reserved` برای دوره‌های مبتنی بر کتاب (نه CC). انتخاب نهایی با توست (§۱۳).

---

## ۴. قرارداد درس‌نویس (LMD v1)

این بخش مرجع واحد است: کامپایلر سایت (P-L01)، اعتبارسنج بک‌اند (B-L02)، پیش‌نمایش ادمین (A-L03) و راهنمای نوشتن (C-L01) همه از آن پیروی می‌کنند. نمونه‌های آزمون در `Docs/03-contracts/learning/lmd-fixtures/` قرار می‌گیرند (B-L00).

### ۴.۱ متن و فرمول

- Markdown معمولی به‌علاوهٔ جدول GFM.
- `## عنوان` = **یک گام**. `###` به پایین زیرعنوان داخل گام است. `#` مجاز نیست، چون عنوان درس از فیلد `title` می‌آید.
- فرمول درون‌خطی `$A\mathbf{x}=\mathbf{b}$`، فرمول جدا `$$ … $$`. داخل فرمول فقط LaTeX پشتیبانی‌شدهٔ KaTeX مجاز است. ماکروهای مجاز سراسری: `\R`→`\mathbb{R}`، `\span`→`\operatorname{span}`، `\rank`، `\nullity`، `\proj`.
- `:en[Linear Combination]` عبارت انگلیسی داخل متن فارسی را جدا می‌کند و به `<bdi lang="en" dir="ltr">` تبدیل می‌شود.
- `:term[مولد]{#spanning-set}` واژه‌ای از واژه‌نامهٔ دوره است: پیوند به `glossary/#spanning-set` با تعریف popover.
- `::figure{media=123 caption="…" alt="…"}` تصویری از کتابخانهٔ رسانه است.

### ۴.۲ باکس‌ها (container directive)

| directive | کاربرد | در حالت «فقط هسته» |
|---|---|---|
| `:::intuition[عنوان؟]` | شهود و تشبیه | پنهان |
| `:::definition[عنوان]` | تعریف | دیده |
| `:::theorem[قضیهٔ 4.8]` | قضیه | دیده |
| `:::proof` | اثبات (بسته‌شدنی) | پنهان |
| `:::example[مثال ۶]` | مثال حل‌شده | پنهان |
| `:::pitfall` | دام امتحانی | دیده |
| `:::note` | نکتهٔ جانبی | پنهان |
| `:::summary` | جمع‌بندی گام یا درس | دیده |
| `:::xray` | «اشعهٔ ایکس»: پرسش‌های کلیدی، کجا آهسته بخوانی | دیده |
| `:::stage` | محتوای **صحنه** در گام فعلی (ستون کناری چسبان در دسکتاپ) | دیده |
| `:::depth` + فرزندان `:::level[شهودی]`، `:::level[دقیق]`، `:::level[تشبیه]` | توضیح چندسطحی؛ تب‌ها با JS، همه پشت‌سرهم بدون JS | سطح اول |
| `::::exercise[عنوان]{#id points=4 tags="span"}` با فرزندان `:::hint` (چندتایی، پله‌ای) و `:::solution` | تمرین | دیده |
| `:::feynman[مفهوم]` با فهرست چک‌لیست | «با زبان خودت توضیح بده» و خودارزیابی با چک‌لیست | دیده |

برای تودرتو کردن، باکس بیرونی یک `:` بیشتر دارد (`::::exercise` دور `:::hint`).

### ۴.۳ بلوک‌های داده (fenced، با YAML)

**آزمونک:**

````md
```quiz
id: ch4-l03-q1
type: mcq            # mcq | multi | tf | numeric | vector | matrix | order | match | text
prompt: "آیا $\mathbf{w}=(1,1,1)$ ترکیب خطی $\mathbf{u}=(1,0,1)$ و $\mathbf{v}=(0,1,0)$ است؟"
choices: ["بله، $\mathbf{w}=\mathbf{u}+\mathbf{v}$", "نه"]
answer: 0
explain: "مؤلفه‌به‌مؤلفه: $1=c_1$، $1=c_2$، $1=c_1$ پس $c_1=c_2=1$."
points: 2
tags: [linear-combination]
review: ch4-l03-linear-combination   # درسی که در صورت خطا پیشنهاد می‌شود
```
````

قواعد نوع‌ها: `numeric` فیلد `answer` (عدد یا کسر «2/3») و `tol` دارد و ورودی رقم فارسی هم پذیرفته می‌شود. `vector` و `matrix` جواب را به‌صورت آرایه می‌گیرند. `tf` با `why: true` بعد از انتخاب، توضیح نشان می‌دهد. `text` و اثبات‌ها `model_answer` و `rubric: [..]` دارند و خودت با تیک زدن رابریک نمره می‌دهی.

**کارت مرور:**

````md
```cards
- id: ch4-l03-c1
  kind: why          # why | cloze | apply
  q: "چرا بررسی ترکیب خطی همان حل یک دستگاه خطی است؟"
  a: "چون $c_1\mathbf{u}+c_2\mathbf{v}=\mathbf{w}$ مؤلفه‌به‌مؤلفه یک دستگاه با مجهول‌های $c_i$ است."
- id: ch4-l03-c2
  kind: cloze
  q: "مجموعهٔ همهٔ ترکیب‌های خطی $S$ را {{span}} آن می‌نامیم."
```
````

**ویجت:**

````md
```widget matrix2d
id: ch3-l01-area
matrix: [[2, 1], [0, 1]]
editable: true
show: [grid, unit-square, det]
animate: true
caption: "قدرمطلق دترمینان = ضریب تغییر مساحت"
```
````

**نقشهٔ مفهومی** (در خلاصهٔ فصل یا درس مرور؛ در build به SVG تبدیل می‌شود):

````md
```conceptmap
nodes: [{id: lc, label: "ترکیب خطی"}, {id: span, label: "Span"}, {id: li, label: "استقلال خطی"}, {id: basis, label: "پایه"}]
edges: [[lc, span], [span, basis], [li, basis]]
```
````

### ۴.۴ بستهٔ فصل (برای ورود یک‌جا، B-L05)

```text
@@@ chapter
slug: ch4
title: فضاهای برداری
source_ref: "Larson 8e, Ch. 4, §4.1–4.8"
@@@
@@@ lesson
slug: ch4-l03-linear-combination
chapter: ch4
title: ترکیب خطی
kind: lesson
minutes: 25
source_ref: "§4.1, pp. 158–160"
summary: "…"
objectives:
  - "تشخیص اینکه یک بردار ترکیب خطی بردارهای دیگر هست یا نه"
@@@
## شهود
…متن LMD درس…
@@@ lesson
…
```

خط `@@@ نوع` شروع متادیتا (YAML) است، `@@@` تنها پایان آن، و از آنجا تا `@@@` بعدی بدنهٔ درس است. `@@@` داخل fence کد به‌حساب نمی‌آید.

---

## ۵. کاتالوگ ویجت‌ها

| ویجت | فاز | کار | پیکربندی اصلی | جایگزین بدون JS |
|---|---|---|---|---|
| `quiz` | ۱ | همهٔ نوع‌های §۴.۳ | بلوک `quiz` | پرسش، گزینه‌ها و پاسخ در `<details>` |
| `steps` | ۱ | حل مرحله‌ای: هر بار یک گام («گام بعد») | فهرست شماره‌دار داخل `:::solution` | همهٔ گام‌ها |
| `hints` | ۱ | راهنمای پله‌ای | چند `:::hint` | همه در `<details>` |
| `depth` | ۱ | تب سطح توضیح | `:::depth` | همهٔ سطح‌ها |
| `plot` | ۲ | نمودار تابع با اسلایدر پارامتر | `fns: ["a*x^2+b"]`، `params: {a:[-3,3,1]}`، `x: [-5,5]`، `points` | SVG با مقدار پیش‌فرض |
| `formula` | ۲ | آزمایشگاه فرمول: چیپ هر نماد با معنی، اسلایدر و پیوند به `plot` | `tex`، `symbols: {"\\lambda": "…"}`، `link: plot-id` | فرمول و فهرست نمادها |
| `matrix2d` | ۲ | تبدیل خطی دوبعدی: کشیدن $\hat\imath,\hat\jmath$، شبکهٔ تبدیل‌شده، مساحت = \|det\|، تغییر جهت، اسلایدر $t$ از $I$ تا $A$ | `matrix`، `editable`، `show`، `presets` | SVG حالت نهایی |
| `vectors` | ۲ | ترکیب خطی $a\mathbf{u}+b\mathbf{v}$ با اسلایدر، سایهٔ span، چالش «به $\mathbf{w}$ برس» | `u`، `v`، `target?`، `range` | SVG |
| `rowops` | ۲ | کاهش سطری با دکمهٔ هر عمل مقدماتی، دنبال کردن ضریب دترمینان، تشخیص REF/RREF | `matrix`، `goal: ref\|rref\|det` | ماتریس و حل نوشته‌شده |
| `hotspot` | ۲ | «روی خود شکل جواب بده»: کلیک روی ناحیه‌ای از تصویر یا SVG | `media`، `regions: [{id, poly:[[x%,y%]…]}]`، `answer` | تصویر و پاسخ متنی |
| `conceptmap` | ۲ | نقشهٔ مفهومی | بلوک `conceptmap` | خودش SVG ایستاست (چیدمان در build با `@dagrejs/dagre`) |
| `gridworld` | ۳ (MAS) | عامل‌ها روی شبکه، سیاست تصادفی یا حریصانه، گام و پخش | `size`، `agents`، `goals`، `policy` | SVG حالت اولیه |
| `payoff` | ۳ (MAS) | ماتریس بازی دونفره، بهترین پاسخ، تعادل نش | `rows`، `cols`، `payoffs` | جدول |
| `consensus` | ۳ (MAS) | گراف عامل‌ها و میانگین‌گیری یا gossip تا همگرایی | `nodes`، `edges`، `values`، `rule` | SVG حالت اولیه و نهایی |
| `lif` | ۳ (اعصاب) | نورون Leaky Integrate-and-Fire: اسلایدر جریان، نمودار پتانسیل غشا، اسپایک‌ها | `tau`، `vth`، `vreset`، `I` | SVG یک اجرای پیش‌فرض |
| `brainmap` | ۳ (اعصاب) | SVG مغز با نواحی نام‌دار، حالت آزمونک «ناحیهٔ X را نشان بده» | `media` (SVG)، `regions` | تصویر و فهرست نواحی |
| `signal` | ۳ (اعصاب) | سیگنال نمونه‌برداری‌شده، فیلتر و طیف | `samples` یا `fn`، `fs`، `filters` | SVG |

ویجت‌های فاز ۳ وقتی ساخته می‌شوند که آن دوره شروع شود. پیکربندی‌شان اینجا فقط برای ثابت ماندن نام‌هاست.

---

## ۶. صفحه‌ها و تجربهٔ کاربر

### ۶.۱ `/education/` — فهرست

سرصفحهٔ خانوادهٔ v4، سپس دو گروه «درس‌هایی که می‌خوانم» (`study`) و «تدریس» (`teaching`). هر کارت دوره عنوان، منبع (کتاب و ویرایش)، تعداد فصل و درس و نوار پیشرفت (با JS) دارد. سخنرانی‌ها مثل امروز پایین صفحه می‌مانند. اگر هیچ دوره‌ای نبود، حالت خالی v4 نمایش داده می‌شود.

### ۶.۲ `/education/{course}/` — خانهٔ دوره

- سر: عنوان، توضیح، منبع، پیش‌نیازها، اهداف، «ادامه از جایی که ماندی» (با JS).
- فصل‌ها: فهرست بازشونده. هر فصل `summary` (LMD کوتاه، شامل `conceptmap` یا `xray`)، درس‌ها با آیکون نوع، دقیقه و تیک انجام‌شده، و پیوندهای «مرور فصل»، «آزمون فصل» و «جزوهٔ چاپی».
- پیوندها: «واژه‌نامه»، «کارت‌های مرور امروز (N)» و «خروجی/ورود پیشرفت».

### ۶.۳ `/education/{course}/lessons/{lesson}/` — خوانندهٔ درس

```text
┌───────────────────────────────────────────────────────────────┐
│ دوره › فصل ۴ › درس ۳        ۲۵ دقیقه · §4.1 ص۱۵۸   [گام‌به‌گام|کامل] [فقط هسته] │
│ ترکیب خطی                                  ●●●○○○ پیشرفت درس   │
├────────────┬──────────────────────────────────────────────────┤
│ گام‌ها      │ گام ۲ — ترکیب خطی چیست؟                           │
│ ✓ شهود     │ ┌ روایت ─────────────┐ ┌ صحنه (چسبان) ───────────┐ │
│ ● تعریف    │ │ متن، تعریف، فرمول   │ │ lx-vectors: اسلایدر a,b │ │
│ ○ مثال ۶   │ │ «اسلایدر b را تا    │ │ و سایهٔ span           │ │
│ ○ بررسی    │ │ ۲ ببر»              │ └────────────────────────┘ │
│ ○ تمرین    │ └─────────────────────┘                          │
│            │             [ قبلی ]  [ بعدی ]                   │
├────────────┴──────────────────────────────────────────────────┤
│ ← درس قبلی                                        درس بعدی → │
└───────────────────────────────────────────────────────────────┘
```

- **حالت گام‌به‌گام** (پیش‌فرض وقتی JS هست): در هر لحظه یک گام دیده می‌شود و «بعدی» گام را دیده‌شده علامت می‌زند. **حالت کامل:** همهٔ گام‌ها پشت‌سرهم، با فهرست گام‌ها که با اسکرول برجسته می‌شود. انتخاب در `localStorage` می‌ماند. بدون JS همیشه حالت کامل است.
- گامی که `:::stage` دارد در عرض ≥ ۱۰۲۴px دوستونه است (روایت ۴۰٪، صحنهٔ چسبان ۶۰٪). در موبایل صحنه بالای روایت با حداکثر `60vh` قرار می‌گیرد. ستون گام‌ها در موبایل به ردیف چیپ افقی تبدیل می‌شود.
- **فقط هسته:** باکس‌هایی را که در جدول §۴.۲ «پنهان» علامت خورده‌اند مخفی می‌کند (برای مرور شب امتحان).
- انتهای درس: `:::summary`، کارت‌های این درس («افزودن به مرور»)، دکمهٔ «درس را تمام کردم».

### ۶.۴ درس `exam` — آزمون فصل

- قبل از شروع: تعداد سؤال، بارم، زمان پیشنهادی (`minutes`) و دکمهٔ «شروع». با JS، پاسخ‌ها تا ثبت پنهان‌اند. بدون JS همه داخل `<details>` هستند.
- بعد از ثبت: نمرهٔ خودکار سؤال‌های بسته، رابریک خودارزیابی برای سؤال‌های تشریحی و اثباتی، نمرهٔ کل، **نمودار نمره به تفکیک `tags`**، فهرست درس‌هایی که باید مرور شوند (از `review`، مرتب‌شده بر اساس نمرهٔ ازدست‌رفته) و افزودن کارت‌های همان درس‌ها به مرور امروز. نتیجه با تاریخ ذخیره می‌شود تا روند چند تلاش دیده شود.
- **این آزمون امن نیست:** پاسخ‌ها در HTML ایستا هستند. برای خودآزمایی ساخته شده است.

### ۶.۵ صفحه‌های دیگر

- `/education/{course}/glossary/`: واژه‌ها به ترتیب الفبا، واژهٔ معادل زبان دیگر، تعریف، و «در کدام درس‌ها آمده».
- `/education/{course}/review/`: کارت‌های موعدرسیده. سیستم **لایتنر ۵ جعبه‌ای** (فاصله‌ها ۱، ۳، ۷، ۱۴ و ۳۰ روز) با دکمه‌های «دوباره / سخت / خوب / آسان». کار با کیبورد: فاصله برای نمایش پاسخ و ۱ تا ۴ برای امتیاز. ارتقا به FSRS بعداً و بدون تغییر قالب داده (`lx:v1.cards`) ممکن است.
- `/education/{course}/print/{chapter}/`: جزوهٔ چاپی فصل با همهٔ درس‌های غیرآزمون، ویجت‌ها به‌صورت جایگزین ایستا، تمرین‌ها بدون پاسخ و پیوست پاسخ‌نامه در انتها، A4، RTL و شکست صفحه بین درس‌ها. «ذخیره به PDF» با چاپ مرورگر انجام می‌شود.
- `/education/{course}/print/{chapter}/exam/` و `…/exam-key/`: برگهٔ آزمون و پاسخ‌نامهٔ جدا، مثل سه فایل Word فعلی.

---

## ۷. ترتیب اجرا و وابستگی

```text
فاز ۱ ─ B-L00 → B-L01 → B-L02 → B-L03 → B-L04 → B-L06
          P-L00 (نمونه؛ تأیید مالک) ──┐
          B-L04 → P-L01 → P-L02 → P-L03 → P-L04 → P-L05 → P-L06(quiz/steps/hints/depth) → P-L13
          B-L04 → A-L01 → A-L02 → A-L03 → A-L04
          C-L01 ؛ C-L02 (نمونه‌درس‌ها، بعد از P-L03 و A-L03)
          Q-L01..Q-L04
فاز ۲ ─ P-L07 (پیشرفت) → P-L08 (ویجت‌های ریاضی) → P-L09 (آزمون) → P-L10 (واژه‌نامه) → P-L11 (چاپ) → P-L12 (مرور)
          B-L05 → A-L05 ؛ A-L06 ؛ C-L03
فاز ۳ ─ P-L14 (MAS) ؛ P-L15 (اعصاب) ؛ C-L04 (نوشتن خودکار)
```

P-L00 یک کار طراحی است و بهتر است با مدل قوی‌تر انجام شود. بقیهٔ تسک‌ها برای مدل کوچک نوشته شده‌اند.

---

## ۸. تسک‌های بک‌اند — مخزن `Back-End`، شاخهٔ `feat/learning`

### B-L00 — fixtureهای قرارداد

- مسیر: `Docs/03-contracts/learning/lmd-fixtures/` در مخزن هماهنگی (ریشه).
- فایل‌ها: `01-text-math.md`، `02-boxes.md`، `03-quiz-all-types.md`، `04-cards.md`، `05-widgets.md`، `06-bundle.txt`، `invalid/*.md` (هر فایل یک خطای عمدی و خط اولش `<!-- expect: <error-code> -->`).
- محتوا: نمونه‌های §۴ با اعداد ساختگی (نه متن کتاب).
- تأیید: فایل‌ها وجود دارند و هر نمونهٔ §۴ دست‌کم یک‌بار پوشش داده شده است.

### B-L01 — فصل و فیلدهای جدید

- `apps/content/models.py`:
  - `Course`: `course_kind` (choices `study`/`teaching`، پیش‌فرض `teaching` برای سازگاری)، `source_title` (`CharField(300, blank)`)، `source_authors` (`CharField(300, blank)`)، `source_edition` (`CharField(60, blank)`)، `institution` (`CharField(200, blank)`)، `term` (`CharField(60, blank)`).
  - مدل جدید:
    ```python
    class Chapter(models.Model):
        course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="chapters")
        position = models.PositiveIntegerField(default=0)
        slug = models.SlugField(max_length=120, allow_unicode=False)
        title = models.CharField(max_length=300)
        summary = models.TextField(blank=True, help_text="LMD کوتاه؛ conceptmap و xray مجاز")
        source_ref = models.CharField(max_length=200, blank=True)
        class Meta:
            db_table = "content_chapter"
            ordering = ["course", "position", "slug"]
            constraints = [models.UniqueConstraint(fields=["course", "slug"], name="content_chapter_unique_course_slug")]
    ```
    فصل وضعیت انتشار جدا ندارد و فقط وقتی دیده می‌شود که دست‌کم یک درس منتشرشده داشته باشد.
  - `Lesson`: `chapter = FK(Chapter, null=True, blank=True, on_delete=SET_NULL, related_name="lessons")`، `lesson_kind` (`lesson`/`review`/`exam`/`lab`، پیش‌فرض `lesson`)، `minutes` (`PositiveSmallIntegerField(null=True, blank=True)`)، `source_ref` (`CharField(200, blank)`)، `objectives` (`TextField(blank)`، هر خط یک هدف). در `clean()`: اگر `chapter` داده شده، `chapter.course_id == course_id`.
  - مدل جدید `GlossaryTerm(course FK related_name="glossary", slug, term, term_alt, definition)` با `definition` به‌صورت LMD درون‌خطی و یکتایی `(course, slug)`.
- migration فقط افزودنی است (بدون حذف یا تغییر نوع ستون موجود).
- تست‌ها در `tests/test_learning_models.py`: یکتایی، `clean()` فصل از دورهٔ دیگر را رد می‌کند، پیش‌فرض‌ها.
- تأیید: `uv run python manage.py makemigrations --check` (بعد از ساخت migration)، `uv run pytest tests/test_learning_models.py -q`.

### B-L02 — بلوک `lesson_text` و اعتبارسنج LMD

- `uv add pyyaml`.
- `apps/composition/blocks.py`: `"lesson_text"` را به `STORY_BLOCK_TYPES` و برچسب فارسی «متن درس» اضافه کن. spec فیلدها: `body` (textarea، الزامی، حداکثر ۸۰۰۰۰ نویسه).
- ماژول جدید `apps/composition/lmd.py`:
  ```python
  CONTAINERS = {"intuition","definition","theorem","proof","example","pitfall","note","summary",
                "xray","stage","depth","level","exercise","hint","solution","feynman"}
  LEAVES = {"figure"}; TEXT_DIRECTIVES = {"en","term"}
  FENCES = {"quiz","cards","widget","conceptmap"}
  WIDGETS = {"plot","formula","matrix2d","vectors","rowops","hotspot",
             "gridworld","payoff","consensus","lif","brainmap","signal"}
  QUIZ_TYPES = {"mcq","multi","tf","numeric","vector","matrix","order","match","text"}

  @dataclass
  class LmdIssue: line: int; code: str; message: str

  def validate_lmd(body: str) -> list[LmdIssue]: ...
  def extract_media_ids(body: str) -> set[int]: ...
  def parse_bundle(text: str) -> list[dict]: ...   # برای B-L05
  ```
  بررسی‌ها و کدهای خطا: `heading-h1`، `unknown-directive`، `unbalanced-container`، `unknown-fence`، `yaml-error`، `quiz-missing-field` (`id`، `type`، `prompt` و برای نوع‌های بسته `answer`)، `quiz-bad-type`، `duplicate-id` (شناسهٔ quiz، کارت یا ویجت داخل درس)، `unknown-widget`، `math-unbalanced` (`$$` فرد، بیرون از fence کد)، `media-missing`. اعتبارسنج fail-closed است: هر خطا ذخیره را رد می‌کند و شمارهٔ خط برمی‌گرداند.
- اعتبارسنج را به همان جایی وصل کن که بقیهٔ تنظیمات بلوک‌ها اعتبارسنجی می‌شوند (تابع validate بلوک در `blocks.py`، با `graft callers` پیدا کن).
- تست‌ها در `tests/test_lmd_validate.py`: همهٔ fixtureهای B-L00؛ فایل‌های معتبر بدون خطا و هر فایل `invalid/` دقیقاً با کد مورد انتظار.
- تأیید: `uv run pytest tests/test_lmd_validate.py tests/test_composition*.py -q`.

### B-L03 — projection عمومی

- `apps/api/api.py`:
  - `StorySectionOut` بدون تغییر می‌ماند، چون گام‌ها از `##` داخل متن می‌آیند.
  - برای بلوک `lesson_text` در projection داستان، `settings.media` را بیفزا: `{ "<id>": {url, alt, width, height} }` فقط برای رسانه‌های فعال (با `public_media_ref`). شناسه‌ها از `extract_media_ids`.
  - `CourseDetailOut` + `course_kind`، `source_title`، `source_authors`، `source_edition`، `institution`، `term`، `chapters: list[ChapterOut]`، `glossary: list[GlossaryTermOut]`.
  - `ChapterOut {slug, title, summary, source_ref, position, lessons: list[LessonCardOut]}` شامل فقط درس‌های منتشرشدهٔ همان locale و مرتب بر اساس `position`. درس‌های بدون فصل در یک `ChapterOut` مجازی با `slug=""` در انتها می‌آیند.
  - `LessonCardOut` + `lesson_kind`، `minutes`. `LessonDetailOut` + `chapter: ChapterRefOut | None` (`slug`، `title`)، `lesson_kind`، `minutes`، `source_ref`، `objectives: list[str]`.
  - `CourseListOut` + `course_kind`، `lesson_count`، `chapter_count`.
- تست‌ها در `tests/test_learning_public_api.py`: پیش‌نویس‌ها دیده نمی‌شوند، ترتیب درست است، رسانهٔ غیرفعال حذف می‌شود، locale جدا می‌ماند.
- تأیید: `uv run pytest tests/test_learning_public_api.py -q`.

### B-L04 — قرارداد OpenAPI

- snapshot OpenAPI و تست drift را به همان روشی به‌روز کن که commit `82b9dc0` انجام داد (`re-pin the OpenAPI drift test`).
- در سایت عمومی: `npm run generate:api-types`.
- تأیید: تست drift سبز و diff فایل `src/generated/public-api.ts` فقط شامل فیلدهای بالا.

### B-L05 — ورود بستهٔ فصل (فاز ۲)

- `apps/api/admin_learning.py` (روتر جدید، همان الگوی CSRF و OTP در `admin_composition.py`):
  - `POST /api/v1/admin/learning/courses/{id}/import/preview` با بدنهٔ `{text}` → `{chapters:[…], lessons:[{slug, title, action: "create"|"update"|"blocked", issues:[…]}]}`. هیچ چیزی نوشته نمی‌شود.
  - `POST …/import/commit` با همان بدنه و `If-Match` بر اساس revision دوره، داخل یک تراکنش: فصل‌ها را بر اساس slug بساز یا به‌روز کن. هر درس **پیش‌نویس** را بساز یا به‌روز کن (story با kind `story`، یک section و یک بلوک `lesson_text`). درس منتشرشده `blocked` می‌شود و دست نمی‌خورد.
- تست‌ها: preview چیزی نمی‌نویسد، commit اتمی است و با هر خطای اعتبارسنجی هیچ چیزی نوشته نمی‌شود، درس منتشرشده دست نمی‌خورد.

### B-L06 — متن رابط `learning.*`

- `apps/siteconfig/seeds/public-copy.json`: کلیدهای fa و en برای `learning.check`، `learning.next`، `learning.prev`، `learning.correct`، `learning.incorrect`، `learning.showHint`، `learning.showSolution`، `learning.nextStep`، `learning.stepMode`، `learning.fullMode`، `learning.coreOnly`، `learning.finishLesson`، `learning.addToReview`، `learning.again`/`hard`/`good`/`easy`، `learning.startExam`، `learning.submitExam`، `learning.score`، `learning.reviewThese`، `learning.exportProgress`، `learning.importProgress`، `learning.minutes`، `learning.glossary`، `learning.print`، `learning.continue`، `learning.studyCourses`، `learning.teachingCourses`.
- متن فارسی و انگلیسی ساده و کوتاه (مثل «بررسی کن» / “Check”).
- تأیید: تست seed موجود public-copy سبز است.

---

## ۹. تسک‌های سایت عمومی — مخزن `Front-End/public-site`، شاخهٔ `feat/learning`

### P-L00 — نمونهٔ ایستای یک درس (طراحی؛ تأیید مالک)

- مسیر: `Docs/01-product/learning-2026-11/prototype/index.html` در مخزن هماهنگی، یک فایل HTML با CSS و JS درون‌خطی، با KaTeX از cdnjs فقط در نمونه.
- محتوا: درس «ترکیب خطی» (فصل ۴) با زبان خودِ نمونه: ۵ گام، یکی با `stage` و ویجت `vectors`، یک `quiz` عددی، یک تمرین با دو راهنما و حل مرحله‌ای، کارت‌ها، حالت گام‌به‌گام و کامل، «فقط هسته»، تم روشن و تیره، و fa و en.
- پیش از شروع: `frontend-design` را بارگذاری کن و §۲.۳ و §۳ پلن v4 و نمونهٔ `redesign-2026-11/prototype/` را بخوان.
- راه‌اندازی: یک پیکربندی `learning-prototype` در `.claude/launch.json` (مثل `uiux-v4-prototype`، پورت 4341).
- تأیید: مالک نمونه را در مرورگر می‌بیند و تأیید یا اصلاح می‌کند. تا تأیید نشده، P-L03 به بعد ظاهر نهایی ندارند (منطق و ساختار می‌توانند جلو بروند).

### P-L01 — کامپایلر LMD

- devDependency: `unified`، `remark-parse`، `remark-gfm`، `remark-math`، `remark-directive`، `remark-rehype`، `rehype-katex`، `rehype-stringify`، `katex`، `yaml`، `@dagrejs/dagre`. نسخه‌ها را با `npm view <pkg> version` بگیر و دقیق pin کن.
- فایل‌ها:
  - `src/lib/learning/lmd.ts`:
    ```ts
    export interface LmdContext {
      locale: Locale
      glossary: Record<string, { term: string; href: string; definitionHtml: string }>
      media: Record<string, { url: string; alt: string; width: number; height: number }>
      courseSlug: string
      lessonSlug: string
    }
    export interface LmdStep { id: string; title: string; html: string; hasStage: boolean }
    export interface LmdResult {
      steps: LmdStep[]           // اگر هیچ ## نبود، یک گام بی‌عنوان
      quizzes: QuizSpec[]        // برای آزمون و پیشرفت
      cards: CardSpec[]
      widgets: string[]          // نام ویجت‌های به‌کاررفته برای loader
      issues: { line: number; code: string; message: string }[]
    }
    export async function compileLmd(body: string, ctx: LmdContext): Promise<LmdResult>
    ```
  - `src/lib/learning/lmd-directives.ts`: نگاشت هر directive به HTML. نمونه: `definition` → `<aside class="lx-box lx-box--definition" data-core="1"><p class="lx-box__label">{برچسب}</p>…</aside>`. برچسب‌ها از `learning.*` (B-L06) می‌آیند.
  - `src/lib/learning/lmd-fences.ts`: پارس YAML و تولید `<lx-quiz id=… ><script type="application/json">…</script><div class="lx-fallback">…</div></lx-quiz>`. جایگزین هر ویجت از `src/learning/widgets/{name}.render.ts` (تابع خالص) می‌آید.
  - `src/lib/learning/bidi.ts`: پیچیدن خروجی KaTeX در `<span class="lx-math" dir="ltr">` (درون‌خطی) و `<div class="lx-math-display" dir="ltr">`.
  - ماکروهای KaTeX طبق §۴.۱ با `throwOnError: false`. خطای فرمول در `issues` ثبت می‌شود و در خروجی یک `<code>` ساده می‌گذارد.
- تست‌ها در `src/lib/learning/lmd.test.ts`: همهٔ fixtureهای B-L00 (با مسیر نسبی `../../../../Docs/03-contracts/learning/lmd-fixtures/`). snapshot ساختاری (تعداد گام، کلاس‌ها، وجود `dir="ltr"` دور هر `.katex`)، `issues` برای فایل‌های invalid.
- تأیید: `npm test -- lmd`، `npm run lint`.

### P-L02 — دارایی‌های KaTeX

- اسکریپت `scripts/vendor-katex.mjs`: از `node_modules/katex/dist/` فقط `katex.min.css` و فونت‌های `*.woff2` را به `src/styles/vendor/katex.css` و `public/katex/fonts/` کپی کن. در CSS، `src` هر `@font-face` را به فقط woff2 با مسیر `/katex/fonts/` بازنویسی کن.
- `package.json`: اسکریپت `"vendor:katex": "node scripts/vendor-katex.mjs"`. خروجی‌ها commit می‌شوند.
- `katex.css` فقط در صفحه‌های درس، فصل چاپی و واژه‌نامه import می‌شود.
- تأیید: `npm run build && npm run check:budget`. هیچ فونت ttf یا woff در `dist/` نیست و هر woff2 ≤ ۴۵KB است.

### P-L03 — خوانندهٔ درس

- بازنویسی `src/components/teaching/LessonDetailContent.astro`، اجزای جدید در `src/components/learning/`: `LessonHeader.astro`، `StepRail.astro`، `LessonStep.astro` (اگر `hasStage` بود، دوستونه)، `LessonNav.astro`، `LessonEnd.astro`.
- `src/pages/[locale]/education/[courseSlug]/lessons/[lessonSlug].astro`: علاوه بر درس، جزئیات دوره را هم بگیر (برای واژه‌نامه و فصل) و `compileLmd` را روی همهٔ بلوک‌های `lesson_text` اجرا کن. بلوک‌های دیگر story با `StoryBlock` موجود رندر می‌شوند.
- `src/learning/reader.ts` (≤ ۶KB): حالت گام‌به‌گام و کامل، «فقط هسته» (`[data-core="0"]` پنهان)، برجسته‌سازی گام با IntersectionObserver، کلید `←`/`→` (در RTL برعکس) و ثبت گام دیده‌شده (P-L07؛ تا آن زمان no-op).
- CSS در `src/styles/learning.css` با توکن‌های v4 و ظاهر نهایی طبق P-L00.
- اگر `issues` غیرخالی بود، build **شکست نمی‌خورد**: هشدار در لاگ build و خروجی سالم بقیهٔ درس. (بک‌اند جلوی ذخیرهٔ متن نامعتبر را گرفته است.)
- تأیید: `npm test`، `npm run build`، `npm run check:budget`، `npm run test:nojs` (درس بدون JS کامل خوانده شود)، و مشاهده با `public-site-dev-fixtured` در fa/en و روشن/تیره.

### P-L04 — خانهٔ دوره

- `src/components/teaching/TeachingDetailContent.astro` برای `kind === 'course'` به `src/components/learning/CourseHome.astro` واگذار شود (سخنرانی دست نمی‌خورد).
- `ChapterList.astro` با `<details>` برای هر فصل؛ اولین فصل ناتمام باز است (با JS). `summary` فصل با `compileLmd` رندر می‌شود.
- پیوندها با `canonicalPath` در `src/lib/routes.ts` ساخته می‌شوند (مسیرهای جدید glossary، review و print را آنجا اضافه کن).
- تأیید: تست کامپوننت با fixture دوره با دو فصل و یک درس بدون فصل، و build.

### P-L05 — فهرست آموزش

- `TeachingPageContent.astro`: دو بخش `study` و `teaching` (عنوان از `learning.studyCourses` و `learning.teachingCourses`)، کارت دوره با منبع و شمارش، و سخنرانی‌ها مثل قبل.
- تأیید: تست موجود `public-220.behavior.test.ts` به‌روز و سبز.

### P-L06 — ویجت‌های فاز ۱: `quiz`، `steps`، `hints`، `depth`

- `src/learning/widgets/base.ts`: کلاس `LxElement extends HTMLElement` (خواندن config، `strings()` از `<script id="lx-strings">` صفحه، `reducedMotion`، رویداد `lx:progress`).
- `src/learning/widgets/loader.ts`:
  ```ts
  const modules: Record<string, () => Promise<unknown>> = {
    quiz: () => import('./quiz'), steps: () => import('./steps'),
    hints: () => import('./hints'), depth: () => import('./depth'),
    // فاز ۲: plot, formula, matrix2d, vectors, rowops, hotspot
  }
  ```
  هر عنصر `lx-*` را پیدا می‌کند و وقتی به دید نزدیک شد ماژولش را بار می‌کند.
- `quiz.ts`: همهٔ نوع‌های §۴.۳. ورودی عددی: نرمال‌سازی رقم فارسی و عربی به لاتین، پذیرش کسر `a/b`، مقایسه با `tol` (پیش‌فرض `1e-9`). ماتریس: شبکهٔ input با `dir="ltr"`. بعد از پاسخ: درست یا نادرست، `explain` و دکمهٔ «دوباره».
- تأیید: تست vitest با jsdom برای هر نوع، `npm run check:budget` (هر chunk ویجت ≤ ۱۲KB brotli)، و تست a11y (`npm run test:a11y`) روی یک درس fixture.

### P-L07 — پیشرفت (فاز ۲)

- `src/learning/progress.ts`: نوع زیر، همهٔ دسترسی‌ها در try/catch، و اگر storage در دسترس نبود حالت در حافظه.
  ```ts
  interface LxStore { v: 1; courses: Record<string, {
    lessons: Record<string, { seen: string[]; done: boolean; quiz: Record<string, { ok: boolean; tries: number; at: number }> }>
    cards: Record<string, { box: 1|2|3|4|5; due: number; last: number; lapses: number }>
    exams: Record<string, { at: number; score: number; max: number; byTag: Record<string, [number, number]> }[]>
  }> }
  ```
- نوار پیشرفت در فهرست، دوره و درس. «ادامه از جایی که ماندی». خروجی و ورود JSON با اعتبارسنجی شکل داده.

### P-L08 — ویجت‌های ریاضی (فاز ۲): `plot`، `formula`، `matrix2d`، `vectors`، `rowops`، `hotspot`، `conceptmap`

- برای هر ویجت دو فایل: `{name}.render.ts` (خالص، بدون DOM، تولید رشتهٔ SVG، قابل استفاده در build) و `{name}.ts` (رفتار).
- `src/learning/math/expr.ts`: پارسر امن عبارت (بدون `eval` و `Function`) با `+ - * / ^ ( )`، `sin cos tan exp log ln sqrt abs`، `pi e` و پارامترها.
- `matrix2d`: درون‌یابی $(1-t)I + tA$ برای انیمیشن، مساحت علامت‌دار و رنگ متفاوت وقتی det < 0. `rowops`: کسرها با کلاس `Fraction` گویا تا خطای اعشار رخ ندهد.
- `conceptmap`: فقط build-time با dagre و خروجی SVG ایستا، بدون JS.
- تأیید: تست واحد برای `expr.ts` و `Fraction` و render خالص هر ویجت (snapshot)، بودجه، و a11y (اسلایدرها `input[type=range]` با برچسب).

### P-L09 — آزمون (فاز ۲)

- `src/components/learning/ExamRunner.astro` و `src/learning/exam.ts` طبق §۶.۴. نمره بر اساس `points` و تجمیع `tags`. پیشنهاد مرور از `review`.
- تأیید: تست jsdom (ثبت، نمره، byTag) و no-JS (همه در details).

### P-L10 — واژه‌نامه (فاز ۲)

- صفحهٔ `src/pages/[locale]/education/[courseSlug]/glossary.astro`، و `:term` با پیوند لنگر و `popover` بومی (بدون JS).

### P-L11 — چاپ (فاز ۲)

- `src/pages/[locale]/education/[courseSlug]/print/[chapterSlug]/index.astro`، `exam.astro` و `exam-key.astro`. CSS چاپ در `src/styles/learning-print.css` با `@page { size: A4; margin: 18mm }` و `break-before: page` برای هر درس.
- تأیید: چاپ به PDF در Chromium با Playwright (`page.pdf`) برای fixture و بازبینی چشمی RTL و فرمول‌ها.

### P-L12 — مرور کارت‌ها (فاز ۲)

- صفحهٔ `review.astro` و `src/learning/review.ts` با لایتنر طبق §۶.۵ و کارت cloze (`{{…}}` → جای خالی).

### P-L13 — اصلاح پیوند کارت دوره

- در `TeachingPageContent.astro` کارت دوره به `canonicalPath('course', locale, slug)` اشاره کند، نه `teaching/{slug}`. تستی اضافه کن که مسیر درست را قفل کند.

### P-L14 و P-L15 — ویجت‌های MAS و اعصاب (فاز ۳)

- طبق §۵، با همان الگوی render + رفتار. فقط وقتی دورهٔ مربوطه شروع شد.
- `lif`: انتگرال‌گیری اویلر با `dt` ثابت در render خالص، تا جایگزین ایستا و اجرای زنده یکی باشند.

---

## ۱۰. تسک‌های ادمین — مخزن `Front-End/admin-panel`، شاخهٔ `feat/learning`

### A-L01 — دوره و فصل‌ها

- `src/components/editor/course-fields.tsx`: فیلدهای B-L01 (`course_kind` به‌صورت select، منبع، مؤسسه، ترم).
- مؤلفهٔ جدید `src/components/editor/chapter-manager.tsx` در ویرایشگر دوره: فهرست فصل‌ها، افزودن، تغییر نام، جابه‌جایی (بالا/پایین) و حذف (فقط فصل بدون درس). نیازمند endpointهای CRUD فصل در `admin_learning.py` (به B-L05 بیفزا یا در B-L01 بساز).
- تأیید: `npm test -- course-fields chapter-manager`، `npm run lint`.

### A-L02 — فیلدهای درس

- `lesson-fields.tsx`: انتخاب فصل (فقط فصل‌های همان دوره)، `lesson_kind`، `minutes`، `source_ref`، `objectives` (textarea، هر خط یک هدف).

### A-L03 — ویرایشگر `lesson_text` با پیش‌نمایش

- `StoryEditor.tsx` برای نوع `lesson_text` مؤلفهٔ اختصاصی `LessonTextEditor.tsx` را نشان دهد: textarea تک‌فاصله با `dir="auto"` در سمت شروع و پیش‌نمایش در سمت پایان (در عرض کم، زیر هم).
- منوی «درج» با قطعه‌های آماده برای هر directive و fence در §۴.
- `src/lib/lmd-preview.ts`: همان زنجیرهٔ unified و KaTeX (dependency عادی ادمین، چون محدودیت بودجه ندارد). directiveها به باکس ساده تبدیل می‌شوند و ویجت‌ها به کارت جایگزین «ویجت matrix2d — پیکربندی معتبر است». پیش‌نمایش با debounce ۳۰۰ms.
- خطاهای بک‌اند (B-L02) با شمارهٔ خط کنار متن نمایش داده شوند.
- تست هم‌خوانی: fixtureهای B-L00 در پیش‌نمایش بدون خطا رندر شوند.
- تأیید: `npm test -- LessonTextEditor lmd-preview`.

### A-L04 — ساخت سریع درس

- در فهرست درس‌های یک دوره، دکمهٔ «درس جدید» که درس پیش‌نویس، story و یک بلوک خالی `lesson_text` را یک‌جا بسازد و ویرایشگر را باز کند.

### A-L05 — ورود بستهٔ فصل (فاز ۲)

- صفحهٔ «ورود فصل» در ویرایشگر دوره: textarea یا آپلود `.txt`/`.md` → `preview` (جدول درس‌ها با create/update/blocked و خطاها) → «ثبت» با `commit`.

### A-L06 — ویرایشگر واژه‌نامه (فاز ۲)

- جدول واژه‌ها با افزودن، ویرایش و حذف، و ورود CSV (`slug,term,term_alt,definition`).

---

## ۱۱. محتوا و ابزار نوشتن

> **قاعده از ۲۹ نوامبر ۲۰۲۶ (Learning v2 C1-04):** درس تازه = **بستهٔ LMD v2 + ورود** (ادمین «Import chapter»، پل CMS، یا `manage.py lmd_bundle_import` روی سرور)، نه فایل seed. فایل‌های `.lmd` قدیمی در `Back-End/tests/fixtures/learning/` فقط دادهٔ تست‌اند. قرارداد: [`LMD-BUNDLE-V2.md`](../../03-contracts/LMD-BUNDLE-V2.md)؛ پرامپت: [`LMD-PROMPT-V2.fa.md`](LMD-PROMPT-V2.fa.md)؛ Claude Code: `/lesson`.

### C-L01 — راهنمای نوشتن و پرامپت

- `Docs/01-product/learning-2026-11/LMD-AUTHORING-GUIDE.fa.md`: §۴ به زبان ساده با یک درس نمونهٔ کامل، به‌علاوهٔ قالب ثابت درس (§۲.۲)، قاعدهٔ حق نشر (§۳.۸) و چک‌لیست قبل از انتشار.
- `Docs/01-product/learning-2026-11/LMD-PROMPT.fa.md`: پرامپتی که به ChatGPT یا Claude می‌دهی. شامل نقش (مدرس صبور)، قالب ثابت درس، قواعد LMD، «فقط خروجی LMD بده، بدون توضیح اضافه»، و دو حالت: «یک درس» و «بستهٔ فصل».

### C-L02 — نمونه‌درس‌های فاز ۱ (با مالک)

- دورهٔ «جبر خطی مقدماتی» (`course_kind=study`)، فصل ۴. درس‌های ۳ (ترکیب خطی) و ۷ (استقلال خطی)، به‌علاوهٔ یک آزمون کوتاه ۵ سؤالی.
- منبع: جزوهٔ Word فصل ۴ و پرامپت C-L01. متن نهایی را مالک تأیید می‌کند و تا آن زمان در وضعیت پیش‌نویس می‌ماند.

### C-L03 — تبدیل Word به LMD (فاز ۲، اختیاری)

- پیش‌نیاز روی کامپیوتر مالک: `winget install --id JohnMacFarlane.Pandoc`.
- اسکریپت `scripts/learning/docx-to-lmd.mjs` در مخزن هماهنگی: `pandoc -f docx -t markdown+tex_math_dollars-raw_html --wrap=none` → تبدیل `Heading1` «درس N» به `@@@ lesson` و `Heading2` به `##` → خروجی `.txt` بستهٔ فصل برای A-L05.
- جزوهٔ فصل ۳ فرمول تصویری دارد و این ابزار فقط برای فصل ۴ مفید است.

### C-L04 — پیش‌نویس خودکار با CLI_to_API (فاز ۳، اختیاری، فقط محلی)

- `scripts/learning/draft-lesson.mjs`: ورودی (عنوان درس، بخش و صفحهٔ کتاب، یادداشت‌های تو یا متن مجازی که داری) + پرامپت C-L01 → `POST http://127.0.0.1:8787/v1/chat/completions` (CLI_to_API روی کامپیوتر خودت) → اعتبارسنجی با `compileLmd` → فایل بستهٔ فصل برای A-L05.
- هیچ کلید یا سرویس هوش مصنوعی روی سرور اضافه نمی‌شود.

---

## ۱۲. کیفیت

- **Q-L01 بودجه:** `npm run check:budget` بعد از هر تسک P-L. درس نمونه، فصل چاپی و هر chunk ویجت گزارش شود.
- **Q-L02 بدون JS و a11y:** `npm run test:nojs` و `npm run test:a11y` روی یک درس fixture شامل همهٔ باکس‌ها، quiz، steps و یک ویجت فاز ۲.
- **Q-L03 ماتریس جهت و تم:** اسکرین‌شات درس نمونه در fa/en × روشن/تیره × ۳۹۰px/۱۴۴۰px. بررسی کن که هیچ فرمول، ماتریس یا عبارت انگلیسی جابه‌جا نشده باشد (علامت منفی، ترتیب درایه‌ها، پرانتز).
- **Q-L04 بازبینی مالک:** نمونه‌درس‌های C-L02 روی سرور محلی. تا امضای مالک، پذیرش بصری باز می‌ماند.

---

## ۱۳. تصمیم‌هایی که با مالک است

1. **عمومی یا خصوصی برای دوره‌های مبتنی بر کتاب.** پیشنهاد: عمومی، با توضیح به زبان خودت، ارجاع به بخش و صفحه، اعداد مثال خودت و مجوز `all-rights-reserved`. گزینهٔ امن‌تر: `availability=private` تا وقتی که بازنویسی شود (در این حالت صفحه ساخته نمی‌شود و فقط خودت در پیش‌نمایش ادمین می‌بینی).
2. **حالت پیش‌فرض خواندن:** گام‌به‌گام (مثل Techartist، پیشنهاد این پلن) یا کامل.
3. **اولین دورهٔ پس از جبر خطی:** سیستم‌های چندعاملی یا علوم اعصاب شناختی؟ ویجت‌های فاز ۳ همان دوره زودتر ساخته می‌شود.
4. **انگلیسی:** دوره‌ها فقط فارسی باشند یا نسخهٔ انگلیسی هم لازم است؟ (پیشنهاد: فعلاً فقط فارسی.)
5. **قبول ظاهر:** بعد از P-L00.

---

## ۱۴. ریسک‌ها و موارد تأییدنشده

- **انتشار هر درس به build دوباره نیاز دارد.** سایت ایستاست و امروز به‌روزرسانی تولید دستی است (PROJECT-STATUS §8). تا خودکار شدن deploy، درس منتشرشده بلافاصله روی سایت نمی‌آید.
- **وابستگی به v4:** این کار روی شاخه‌های merge‌نشدهٔ v4 بنا می‌شود. اگر v4 تغییر کند، کلاس‌ها و قالب‌ها باید هم‌خوان شوند.
- **دو پیاده‌سازی کامپایلر** (سایت و پیش‌نمایش ادمین) ممکن است از هم فاصله بگیرند. fixtureهای مشترک B-L00 تنها محافظ است و پیش‌نمایش ادمین ویجت‌ها را اجرا نمی‌کند.
- **اندازهٔ HTML درس:** KaTeX HTML پرحجم است. درس با بیش از حدود ۲۰۰ فرمول ممکن است از ۴۵KB brotli بگذرد و باید شکسته شود. این عدد اندازه‌گیری نشده است و Q-L01 آن را روی درس واقعی می‌سنجد.
- **فونت‌های KaTeX** روی اتصال ضعیف ایران آزموده نشده‌اند. هر فایل زیر ۴۵KB است، ولی تعدادشان (۶ تا ۱۰ فایل) زیاد است.
- **آزمون قابل تقلب است:** پاسخ‌ها در HTML هستند (عمدی؛ خودآزمایی).
- **پیشرفت روی هر مرورگر جداست** تا وقتی که خروجی و ورود دستی انجام نشود.
- **اعتبار محتوای تولیدشده با هوش مصنوعی:** گفت‌وگوی ChatGPT خودش هشدار خطا دارد. هر درس قبل از انتشار باید توسط مالک خوانده شود (Q-L04)، به‌خصوص حل‌ها و پاسخ‌نامه‌ها.
- پاسخ‌های مدل در لینک اشتراکی ChatGPT دیده نمی‌شد و فقط پیام‌های مالک خوانده شد. ساختار درس‌ها از آن پیام‌ها و از فایل‌های Word استخراج شده است.

---

## ۱۵. وضعیت اجرا (۲۸ نوامبر ۲۰۲۶)

| تسک | وضعیت | جای کار |
|---|---|---|
| P-L00 نمونهٔ ایستا | انجام شد | `prototype/index.html` (پیکربندی `learning-prototype`، پورت 4341، مسیر `/learning-2026-11/prototype/`) |
| B-L01..B-L04 | انجام شد | Back-End `feat/learning`: `Chapter`، `GlossaryTerm`، فیلدهای دوره و درس، `lesson_text`، `apps/composition/lmd.py`، `apps/api/admin_learning.py`، OpenAPI re-pin |
| B-L05 ورود بستهٔ فصل | انجام نشده | فاز ۲ |
| B-L06 متن رابط در public-copy | انجام نشده | فعلاً `public-site/src/lib/learning/strings.ts` |
| C-L02 درس نمونه | پیش‌نویس | `seed_learning` درس «ترکیب خطی» را به‌صورت draft می‌سازد؛ انتشار با مالک |
| نسخهٔ انگلیسی جبر خطی، ۲۹ نوامبر | آمادهٔ بازبینی محلی | فرادادهٔ دوره و سه فصل و ترجمهٔ کامل درس‌های ۱.۱ تا ۱.۳، ۲.۱ تا ۲.۴ و ۴.۳ موجود است. `python manage.py seed_learning --locale en` پیش‌نویس‌ها را می‌سازد و رکوردهای همتا را برای تغییر زبان به هم وصل می‌کند. انتشار پس از بازبینی با `--publish` و ساخت مجدد سایت انجام می‌شود. |
| P-L01..P-L06، P-L13 | انجام شد | public-site `feat/learning`: `src/lib/learning/lmd.ts`، `src/learning/*`، `src/styles/learning.css`، `CourseHome.astro`، خوانندهٔ درس |
| P-L07 پیشرفت | بخشی | گام‌های دیده‌شده، پایان درس، نتیجهٔ آزمونک و کارت‌ها در `localStorage`؛ خروجی و ورود JSON نیست |
| P-L08 ویجت‌ها | فقط `vectors` | بقیهٔ فاز ۲ |
| P-L09..P-L12 | انجام نشده | فاز ۲ |
| A-L01..A-L03 | انجام شد | admin-panel `feat/learning`: فیلدهای دوره و درس، `chapter-manager`، `lesson-text-editor` با پیش‌نمایش |
| C-L01 | انجام شد | `LMD-PROMPT.fa.md` |

شواهد: بک‌اند ۱۴۴۰ تست سبز (یک تست atlas که روی ویندوز به `/tmp` وابسته است، قبل از این تغییر هم شکست می‌خورد)؛ سایت ۶۲۰ تست سبز، build و `check:budget` سبز (ویجت‌ها ۰٫۷ تا ۶KB، فونت‌های KaTeX هرکدام زیر ۳۰KB)؛ ادمین ۳۸۵ تست سبز و build سبز. ظاهر نهایی هنوز بازبینی مالک را لازم دارد.

انحراف‌ها از پلن: (۱) بستهٔ npm کامپایلر در `dependencies` سایت است، نه devDependencies، تا build سرور حتماً آن را داشته باشد؛ (۲) شمارهٔ درس `position + 1` است (قرارداد قبلی سایت)؛ (۳) فصل‌های مفهومی و `conceptmap` فعلاً فهرست متنی‌اند، نه SVG.

## ۱۶. نتیجهٔ تحقیق (ساختار، تجربه، تعامل، کتابخانه)

- **الگوی تعامل:** بررسی ۴۳ توضیح تعاملی ریاضی سه راهبرد مشترک نشان داد: مقدار مشخص به‌جای نماد، نمودار تعاملی و متحرک، و راهنما و تمرین در جای خودش. اسلایدر و عدد قابل‌کشیدن رایج‌ترین کنترل بود (۲۷ از ۴۳). این همان سه ستون خوانندهٔ درس است: صحنه با اسلایدر، حل مرحله‌ای و راهنمای پله‌ای. منبع: [Augmented Math, arXiv 2307.16112](https://arxiv.org/pdf/2307.16112).
- **دروازه‌گذاری (gating):** Nicky Case پیشنهاد می‌کند خواننده پیش از داشتن پیش‌نیاز به بخش بعدی نرسد. حالت «گام‌به‌گام» همین است و حالت «کامل» برای مرور. منبع: [Explorable Explanations](https://blog.ncase.me/explorable-explanations).
- **فرمول:** KaTeX در build (بدون اسکریپت در مرورگر) انتخاب شد. Temml (LaTeX → MathML Core) کوچک‌تر است و فونت نمی‌خواهد، ولی کیفیتش به فونت ریاضی دستگاه بستگی دارد و روی گوشی‌های اندرویدی آزموده نشده است. اگر وزن فونت‌های KaTeX از ایران مشکل شد، Temml گزینهٔ بعدی است. منبع: [Temml](https://www.github.com/ronkok/Temml)، [KaTeX discussion #3788](https://www.github.com/KaTeX/KaTeX/discussions/3788).
- **کتابخانهٔ نمودار تعاملی:** JSXGraph حدود ۱۶۰KB است و Mafs به React وابسته است؛ هر دو با بودجهٔ ۴۵KB نمی‌خوانند. ویجت‌ها با SVG دست‌نویس ساخته می‌شوند (vectors: ۶KB). منبع: [JSXGraph](https://jsxgraph.uni-bayreuth.de/home/)، [Mafs (vue-mafs README)](https://cdn.jsdelivr.net/npm/vue-mafs@0.3.1/README.md).
- **تکرار فاصله‌دار:** femto-fsrs پیاده‌سازی بدون وابستگی FSRS 4.5 است و ts-fsrs کامل‌تر ولی سنگین‌تر. برای فاز ۲ لایتنر می‌ماند و ارتقا به femto-fsrs بدون تغییر قالب داده ممکن است. منبع: [femto-fsrs](https://github.com/RickCarlino/femto-fsrs)، [ts-fsrs](https://open-spaced-repetition.github.io/ts-fsrs).
