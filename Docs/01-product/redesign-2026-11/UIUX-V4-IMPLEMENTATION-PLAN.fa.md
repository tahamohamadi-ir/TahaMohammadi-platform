# پلن اجرایی بازطراحی UI/UX نسخهٔ ۴ — «پرسش تا نما»

- تاریخ: ۱۳ نوامبر ۲۰۲۶
- وضعیت: **پلن؛ هیچ کدی با این سند تغییر نکرده است.**
- مخاطب سند: مدل‌های اجراکنندهٔ کوچک. هر تسک مستقل نوشته شده و مسیر فایل، کد اسکلت و دستور تأیید دارد.
- تصمیم‌های مالک (۱۳ نوامبر): (۱) اسناد، طراحی‌ها و قراردادهای قبلی الزام‌آور نیستند؛ (۲) محتوا در **CMS جنگو + پنل ادمین** می‌ماند؛ (۳) hero و صفحهٔ فرود مهم‌ترین نقطهٔ برخورد اول‌اند.
- **مرجع بصری و رفتاری:** نمونهٔ اجراشدنی [prototype/index.html](prototype/index.html) (§۳.۰). هر جا متن این سند با نمونه فرق داشت، نمونه مرجع است.
- این سند جایگزین بخش‌های §۵ و §۶ سند [REDESIGN-PLAN.fa.md](REDESIGN-PLAN.fa.md) است. قواعد شبکه‌ای همان سند (هیچ فایلی بزرگ‌تر از ۴۵KB، CSS درون‌خطی، بدون Three.js/GSAP در مسیر اصلی) **پابرجاست**، چون مشکل بالا نیامدن سایت از ایران واقعی و اندازه‌گیری‌شده است.

---

## ۰. قواعد اجرا برای مدل اجراکننده

1. هر تسک یک شناسه دارد (`P-..` سایت عمومی، `B-..` بک‌اند، `A-..` ادمین، `C-..` محتوا، `Q-..` کیفیت). فقط همان تسک را انجام بده و فقط فایل‌های فهرست‌شده را تغییر بده.
2. سه مخزن مستقل‌اند و هرکدام git خودش را دارد: `Front-End/public-site`، `Front-End/admin-panel`، `Back-End`. هیچ commit مشترکی وجود ندارد.
3. محتوا اختراع نکن: نام، تاریخ، ادعا، عدد و لینک فقط از دادهٔ موجود (API، فایل‌های fallback این پلن، یا متن مالک). اگر داده نبود، بخش را رندر نکن. متن «placeholder» یا «pending» هرگز در خروجی عمومی نیاید.
4. فارسی/انگلیسی و روشن/تیره همیشه با هم ساخته می‌شوند. برای جهت فقط ویژگی‌های منطقی CSS مجاز است (`margin-inline-start`، `padding-inline`، `inset-inline-end`، `text-align: start`). `left`/`right` فیزیکی ممنوع است، مگر داخل SVG.
5. هر chrome تکراری (Header، Footer، دکمه، کارت، عنوان بخش) فقط یک‌بار ساخته می‌شود و همه‌جا import می‌شود.
6. صفحه باید بدون JavaScript کامل خوانده شود. JS مجاز: تغییر تم (موجود)، جست‌وجو، و اسکریپت پنل «پرسش به نما» در hero (§۳.۴؛ درون‌خطی، ≤ ۴KB، بدون کتابخانه).
7. **هیچ متن قابل‌دیدنی در کد ثابت نوشته نشود.** هر تیتر، متن، برچسب دکمه، عنوان تب، برچسب فیلتر و پیام حالت خالی باید از ادمین قابل ویرایش باشد (نقشهٔ کامل در §۱۱.۰). تنها استثنا نام‌های فنی داخل نمودار است (مثل `Fp1` یا `d1`).
8. وابستگی npm/pip جدید اضافه نکن، مگر تسک صریحاً گفته باشد.
9. تست‌هایی که ظاهر قدیمی را قفل کرده‌اند **حذف می‌شوند، نه تطبیق** (فهرست دقیق در P-02). تست‌های رفتاری (API، SEO، a11y، no-JS، بودجه) می‌مانند و باید سبز شوند.
10. «انجام شد» یعنی دستورهای بخش «تأیید» همان تسک اجرا و خروجی‌شان گزارش شده باشد. build سبز به‌معنای پذیرش بصری نیست؛ پذیرش بصری با مالک است (Q-04).
11. اگر اسکلت کد این سند با کد واقعی نخواند (نام تابع، امضا، مسیر)، کد واقعی مرجع است؛ همان قصد را با کمترین تغییر پیاده کن و اختلاف را در گزارش تسک بنویس.

---

## ۱. تشخیص (خلاصهٔ شواهد)

| مشکل | شاهد در کد یا سایت زنده |
|---|---|
| هویت بصری عمومی و بی‌ربط | تم تیرهٔ سرمه‌ای/فیروزه‌ای با glow؛ hero فقط نام است و یک دایره. هیچ نشانی از کارهای واقعی (سیگنال حسگر، داده، داشبورد) یا پیشینهٔ طراحی ندارد |
| hero پیام ندارد | `HeroV3` نام را بزرگ نشان می‌دهد؛ جملهٔ موضع، وضعیت و CTA در نگاه اول دیده نمی‌شود |
| دیوار متن | کارت‌های Home هرکدام ۶ تا ۹ خط اصطلاح تخصصی دارند (`home.css`، `HomeFeaturedProjects.astro`) |
| جای خالی | قاب پرتره با متن «Portrait from approved CMS record»، قاب خالی در `/projects/`، footer با placeholder |
| timeline فشرده و ناخوانا | ۵ ستون باریک در `HomeJourney.astro` |
| ویرایش سخت | hero از ۵ منبع ساخته می‌شود: `LocalizedSiteSettings.brand_name/tagline`، `Profile`، بدنهٔ `Landing/home`، `ResearchTopic`ها و `managed_copy` (`src/lib/home-content.ts:108`). ترتیب بخش‌ها هم در مدل جدای `HomeModule` با ۸ کلید ثابت است؛ بخش جدید یعنی تغییر کد در سه مخزن |
| شکنندگی build | اگر API موقع build نرسد، کل سایت «Content unavailable» می‌شود (`HomeContent.astro`؛ در dist شاخهٔ phase0 دیده شد) |
| CSS انباشته | `page-families.css` با ۵۶۳۰ خط و ۱۸ فایل استایل سراسری |

زیرساخت خوب موجود که روی آن می‌سازیم: مدل `CompositionPage → CompositionSection → CompositionBlock` با کاتالوگ اعلانی بلوک و اعتبارسنجی fail-closed (`Back-End/apps/composition/blocks.py`)، API ادمین با قفل خوش‌بینانه و snapshot انتشار (`apps/api/admin_composition.py`)، و ویرایشگر schema-driven در ادمین (`src/components/editor/StoryEditor.tsx`). امروز فقط برای «story» داخل رکوردها استفاده می‌شود.

---

## ۲. تصمیم‌های ثابت این پلن

### ۲.۱ معماری محتوا: «هر صفحه = فهرست مرتب بخش‌ها»

- یک kind سوم به composition اضافه می‌شود: **`page`**. هر `CompositionSection` یک بخش بصری صفحه است و دقیقاً **یک** بلوک دارد. نوع بلوک = نوع بخش (hero، کارهای منتخب، …).
- صفحه‌های `home`، `about` و `contact` و هر صفحهٔ دلخواه جدید از همین مدل ساخته می‌شوند. کلید صفحه: `page-{slug}-{locale}` (مثل `page-home-en`).
- در ادمین یک «صفحه‌ساز» اضافه می‌شود: افزودن، حذف، جابه‌جایی، خاموش/روشن و ویرایش فیلدهای هر بخش، سپس «انتشار».
- سایت عمومی یک رندرر عمومی دارد: `sections.map(type → Component)`.
- رکوردهای خانواده‌ای (پروژه، مقاله، انتشار، …) همان مدل‌ها و ویرایشگرهای فعلی را نگه می‌دارند؛ فقط قالب نمایش‌شان عوض می‌شود.
- **افزودن یک نوع بخش جدید در آینده = ۳ تغییر کوچک** (§۹.۳): یک spec در بک‌اند، یک کامپوننت Astro، یک خط در رجیستری. ادمین تغییری لازم ندارد چون فرم از schema ساخته می‌شود.
- `HomeModule`، بدنهٔ `Landing/home` و کلیدهای hero در `managed_copy` دیگر خوانده نمی‌شوند. از بک‌اند حذف نمی‌شوند (بدون مهاجرت مخرب).

### ۲.۲ مقاوم‌سازی build

همهٔ خواندن‌های API سایت عمومی از یک تابع عبور می‌کنند. اگر API در دسترس نبود، آخرین snapshot ذخیره‌شده در مخزن استفاده می‌شود. سایت هرگز «Content unavailable» نمی‌شود و مدل اجراکننده بدون بالا آوردن جنگو می‌تواند build و بازبینی کند.

### ۲.۳ جهت بصری: «پرسش تا نما» (دور پنجم، ۱۳ نوامبر)

سه جهت قبلی رد شدند: «کاغذ و سیگنال» (کلیشهٔ کرم و سریف)، «کاشی» و «کاشی در شب» (فرم کاشی به مالک ربطی نداشت، ترکیب رنگ خوب نبود، و صفحه شلخته بود). از هیچ‌کدام چیزی در این پلن نمانده است. جهت فعلی از رزومه‌های مالک گرفته شده، که یک خط ثابت دارند: **پرسش ← دادهٔ معتبر ← نمای تحلیلی برای تصمیم** (Persian Text-to-SQL و Voice-to-Dashboard، ۹ مجموعه داشبورد و کتاب تحلیل بصری، تشخیص ناهنجاری، کیفیت دادهٔ حسگر).

اصول (به ترتیب اهمیت):

1. **نظم و آرامش.** هر بخش فقط یک کار می‌کند. شبکهٔ ثابت، خط‌های ۱px، فاصلهٔ زیاد، بدون بلوک رنگی تمام‌عرض، بدون سایه، بدون تزئین.
2. **یک رنگ تأکیدی.** زمینه و متن خنثی‌اند (گرافیتی در تیره، خاکستری خیلی روشن در روشن). سبزآبی (ادامهٔ رنگ برند فعلی) فقط برای دکمهٔ اصلی، یک واژهٔ تیتر و دادهٔ نمودار. کهربایی **فقط** برای نقطه‌های علامت‌خورده در نمودار.
3. **یک عنصر شاخص.** پنل «پرسش به نما» در hero با پنج نما که حوزه‌های مالک را نشان می‌دهند: پرسش فارسی (نمودار ستونی)، یافتن ناهنجاری (خط با بازهٔ مورد انتظار)، سیگنال مغز (چهار کانال EEG که زنده جریان دارد)، بازوی ربات (بازوی دوبندی که با سینماتیک معکوس دنبال اشاره‌گر می‌آید، مانع را دور می‌زند و «قابل دسترس / مسدود / دور از دسترس» را اعلام می‌کند)، و حسگر پوشیدنی (خط با شکاف داده). تا وقتی بازدیدکننده دست نزده، نماها هر ۷ ثانیه خودکار عوض می‌شوند.
4. **تعامل کاربردی دوم:** فیلتر حوزه روی فهرست پروژه‌ها (HCI، هوش مصنوعی در سلامت، رباتیک، …) که بدون بارگذاری مجدد ردیف‌ها را پنهان و آشکار می‌کند.
5. **تایپ معتدل.** تیتر با وزن ۶۰۰ (فارسی ۷۰۰) و اندازهٔ متوسط؛ بدون تیترهای غول‌پیکر. فونت تک‌فاصلهٔ سیستم فقط برای SQL، محور نمودار و برچسب‌های ریز.
6. **تم پیش‌فرض تیره**، تم روشن هم‌ارز. hero یک شبکهٔ نقطه‌ای محو در پس‌زمینه دارد (`.hero::before` در نمونه). ناوبری شش‌بخشی (About، Research، Projects، Gallery، Blog، Education).

از مرجع‌های مالک (قالب‌های uiuxlabz و MotionSites) این‌ها آمده: تم تیرهٔ فنی، یک رنگ تأکیدی، و یک پنل زنده در hero. این‌ها عمداً نیامده: ویدیوی پس‌زمینه، WebGL، GSAP و فونت‌های Google، چون با قید شبکه (هیچ فایلی > ۴۵KB، بدون شخص ثالث) نمی‌خوانند. از kelk: متن‌های بلند Markdown استاندارد (GFM) باشند و متن دوجهته با `dir="auto"` درست بنشیند.

---

## ۳. سیستم طراحی نسخهٔ ۴

### ۳.۰ نمونهٔ مرجع (منبع حقیقت بصری)

فایل [prototype/index.html](prototype/index.html) صفحهٔ Home را در دو زبان و دو تم نشان می‌دهد. در مرورگر بازبینی شده است: انگلیسی تیره و فارسی روشن در ۱۴۴۰، فارسی تیره در ۳۷۵؛ بدون خطای console و بدون سرریز افقی.

- اجرا از ریشهٔ workspace: `python -m http.server 4340 --directory Docs/01-product/redesign-2026-11/prototype` (یا پیکربندی `uiux-v4-prototype` در `.claude/launch.json`)، سپس `http://localhost:4340/?lang=fa&theme=light`.
- **همهٔ مقادیر رنگ، اندازه، فاصله و حرکت را از بلوک `<style>` نمونه کپی کن و تغییر نده.** بخش tokens → `src/styles/tokens.css`؛ بخش base → `base.css`؛ هر بخش نام‌گذاری‌شده (header، buttons، hero، question-to-view panel، sections، work rows، domains، journey، contact + footer) → `<style>` کامپوننت متناظر در P-03 تا P-05.
- توابع `mulberry32`، `seriesFor`، `sx`، `sy`، `eegPath`، `solveArm`، `segHitsObstacle`، `axesMarkup`، `marksMarkup`، `paintSql`، `panelMarkup` → `src/lib/visual/q2v.ts` (خالص، با تست واحد). تابع `initQ2V` → `src/scripts/q2v.ts`.
- دو چیز نمونه فقط برای بازبینی است و به سایت نمی‌آید: دیکشنری `COPY` (متن از CMS می‌آید) و تابع `render()`.

### ۳.۱ رنگ

سه بلوک انتخابگر فایل فعلی حفظ شود. **تم پیش‌فرض تیره است:** اسکریپت تم در `BaseLayout.astro` وقتی مقداری در `localStorage` نیست باید `dark` را اعمال کند.

| توکن | تیره | روشن | کاربرد |
|---|---|---|---|
| `--bg` | `#0B0F14` | `#F7F8FA` | زمینهٔ صفحه |
| `--surface` | `#11161D` | `#FFFFFF` | پنل، hover ردیف |
| `--surface-2` | `#161C25` | `#F1F3F6` | تب انتخاب‌شده |
| `--line` | `#212A36` | `#E1E5EB` | همهٔ مرزها (۱px) |
| `--text` | `#E8ECF1` | `#10151B` | متن و تیتر |
| `--muted` | `#8E99A8` | `#5A6574` | متن ثانوی و برچسب |
| `--accent` | `#4FD1B5` | `#0C8A75` | دکمهٔ اصلی، واژهٔ برجسته، دادهٔ نمودار |
| `--accent-ink` | `#06231D` | `#FFFFFF` | متن روی دکمهٔ اصلی |
| `--flag` | `#F2B84B` | `#B7791F` | فقط نقطه و ناحیهٔ علامت‌خورده در نمودار |

رنگ دیگری اضافه نشود. داور کنتراست تست axe است (Q-02). در `global.css` بلوک `@theme inline` همین نام‌ها را به utilityهای Tailwind وصل کند (`--color-bg: var(--bg)` و مانند آن).

### ۳.۲ حروف، فاصله و شکل

همان مقادیر بخش tokens نمونه. نکته‌های اجباری:

- فقط دو فایل فونت: `InterVariable-latin` و `Vazirmatn-Variable-arabic` (subsetهای phase0، هرکدام < ۴۵KB). `@font-face` و preload فونت‌های Newsreader و Estedad حذف شود. یک preload برای هر زبان.
- تیتر: وزن ۶۰۰ (فارسی ۷۰۰)، `letter-spacing: -0.025em` (فارسی صفر)، `text-wrap: balance`. بدنه ۴۰۰.
- `--font-mono` (پشتهٔ سیستم، بدون دانلود) فقط در SQL، محور نمودار، مقدار خوانده‌شده و کلاس `.label`؛ در فارسی `.label` با فونت بدنه می‌آید.
- گوشه‌ها: `--radius: 12px` برای پنل، `--radius-sm: 8px` برای دکمه و کنترل. سایه استفاده نشود.
- فقط ویژگی‌های منطقی CSS برای جهت. فلش‌ها در RTL با `scaleX(-1)` قرینه می‌شوند. نمودار و SQL همیشه `direction: ltr`.

### ۳.۳ مؤلفه‌های پایه — `src/components/ui/` (P-04)

| فایل | Props | کلاس متناظر در نمونه |
|---|---|---|
| `Container.astro` | `as?: string` | `.container` |
| `SectionHead.astro` | `title`، `moreLabel?`، `moreHref?` | `.section__head` |
| `Button.astro` | `href`، `variant: 'primary' \| 'quiet'`، `arrow?: boolean` | `.btn` |
| `StatusPill.astro` | — (slot) | `.status` |
| `Label.astro` | — (slot) | `.label` |
| `QuestionPanel.astro` | `views: {tab, q, sql, kind, rtl?, unit?}[]`، `labels` (همهٔ برچسب‌های پنل، §۱۱.۰) | `.q2v`؛ §۳.۴ |
| `WorkRow.astro` | `href`، `title`، `summary`، `meta?`، `areas?: number[]` | `.row` |
| `AreaFilter.astro` | `allLabel`، `areas: string[]`، `countTemplate` | `.filters` و `.chip`؛ اسکریپت کوچک درون‌خطی، بدون JS همهٔ ردیف‌ها دیده می‌شوند |
| `Timeline.astro` | `items: {when, title, org?}[]` | `.journey` |
| `Prose.astro` | — | متن بلند: `max-width: 68ch`، لینک با `--accent` |

`src/components/ui/index.ts` با نام‌های جدید به‌روز شود. مؤلفه‌های قدیمی همین پوشه که دیگر import ندارند در P-11 حذف می‌شوند.

### ۳.۴ پنل «پرسش به نما» (تنها عنصر شاخص)

پیاده‌سازی مرجع: `panelMarkup` و `initQ2V` در نمونه.

- **رندر در build (اجباری):** `QuestionPanel.astro` خروجی `panelMarkup` را برای نمای اول کامل در HTML می‌گذارد (تب‌ها، پرسش، SQL رنگ‌شده، SVG با محورها و داده، ردیف پایین). بدون JS همین نمای اول ثابت دیده می‌شود و تب‌ها بی‌اثرند.
- **پنج نوع نما (`kind`):** `bars` (۷ ستون، یکی علامت‌خورده)، `band` (خط ۲۸ نقطه‌ای با بازهٔ مورد انتظار و دو نقطهٔ بیرون از بازه)، `gaps` (خط ۲۸ نقطه‌ای با شکاف داده)، `eeg` (چهار کانال با `eegPath(channel, t)` که هر فریم دوباره رسم می‌شود)، و `arm` (بازوی دوبندی با `solveArm(x, y)`: سینماتیک معکوس، آزمون برخورد هر بند با دایرهٔ مانع، و انتخاب آرنج بالا یا پایین). همهٔ داده‌ها قطعی و **نمایشی‌اند**؛ ردیف پایین پنل باید همیشه برچسب «دادهٔ نمایشی» را نشان دهد.
- **ارتقا با JS:** کلیک روی تب، پرسش را تایپ می‌کند (هر ۲۸ms دو نویسه)، سپس SQL و نمودار می‌آیند (رسم خط ۹۰۰ms، رشد ستون‌ها با تأخیر پلکانی). حرکت اشاره‌گر روی نمودار خط‌چین عمودی، نقطه و مقدار را نشان می‌دهد؛ در نمای `arm` هدف بازو را جابه‌جا می‌کند و زاویهٔ دو مفصل و وضعیت دسترسی خوانده می‌شود. حلقهٔ `requestAnimationFrame` فقط در نماهای `eeg` و `arm` فعال است و با تعویض تب متوقف می‌شود. چرخش خودکار هر ۷ ثانیه است و با اولین ورود اشاره‌گر به پنل یا کلیک روی تب برای همیشه خاموش می‌شود.
- **دسترس‌پذیری:** تب‌ها `<button role="tab">` با `aria-selected`؛ SVG با `role="img"` و `aria-label` برابر متن پرسش. با `prefers-reduced-motion: reduce` تایپ و رسم حذف می‌شود و نما فوری عوض می‌شود.
- **بودجه:** اسکریپت درون‌خطی ≤ ۶KB فشرده؛ بدون کتابخانهٔ نمودار.
- **Gateway `/`:** صفحهٔ ساده با همین توکن‌ها: نام، یک جمله و دو دکمهٔ زبان، وسط‌چین. پنل ندارد. کل صفحه ≤ ۱۵KB.

تست واحد `src/lib/visual/q2v.test.ts`: (الف) `seriesFor` برای هر kind در دو بار فراخوانی خروجی یکسان می‌دهد؛ (ب) `bars` هفت نقطه و `band`/`gaps` بیست‌وهشت نقطه دارند؛ (ج) در `gaps` دست‌کم یک نقطه `v === null` است؛ (د) `paintSql('SELECT a FROM b')` دو تگ `<b>` دارد و `<` را escape می‌کند؛ (ه) `solveArm` برای نقطه‌ای دورتر از مجموع طول دو بند `far: true` و برای مرکز مانع `blocked: true` می‌دهد؛ (و) `eegPath(0, 0)` با `M` شروع می‌شود و برای دو زمان متفاوت خروجی متفاوت دارد.

## ۴. کاتالوگ بخش‌ها (قرارداد دادهٔ kind=`page`)

این جدول **تنها مرجع** نام نوع‌ها و فیلدهاست؛ بک‌اند (B-01)، سایت (P-05) و fallbackها (P-01) باید دقیقاً همین را پیاده کنند. انواع فیلد فقط از انواعی است که اعتبارسنج فعلی می‌شناسد: `text`، `textarea`، `number`، `select`، `media`، `relatedList`، `itemList` (فیلدهای آیتم فقط `text` و `textarea`).

| نوع (`blockType`) | برچسب فارسی | فیلدها (`*` = اجباری) | نمایش |
|---|---|---|---|
| `page_meta` | متادیتای صفحه | `seoTitle` text، `seoDescription` textarea، `socialImageId` media | رندر نمی‌شود؛ برای `<title>` و description. حداکثر یکی در هر صفحه |
| `page_hero` | هیرو | `title*` text، `titleAccent` text، `eyebrow` text، `lead` textarea، `statusLine` text، `primaryLabel`، `primaryUrl`، `secondaryLabel`، `secondaryUrl` (همه text)، `mediaId` media، `variant` select `statement\|portrait\|compact`، `panelNote` text، `panelChecked` text، `views` itemList ۱ تا ۶ `{tab* text, question* text, sql* textarea, kind* text}` (kind یکی از `bars`، `band`، `gaps`، `eeg`، `arm`)، `labelReachable`، `labelBlocked`، `labelOutOfReach`، `labelLive`، `labelNoData`، `labelFlagged` (همه text) | §۵.۱ |
| `featured_work` | کارهای منتخب | `records*` relatedList، `heading`، `lead` textarea، `layout` select `feature\|grid\|list`، `moreLabel`، `moreUrl`، `filterAllLabel` text، `filterCountTemplate` text (با `{n}` و `{total}`)، `filterAreas` itemList ۰ تا ۸ `{label* text, slugs* textarea}` (هر خط `slugs` یک slug رکورد) | §۵.۲ |
| `domains` | علاقه‌های پژوهشی | `items*` itemList ۲ تا ۶ `{title* text, body textarea, url text}`، `heading` | شبکهٔ سه‌ستونه با خط بالا که با hover به رنگ `--accent` درمی‌آید (`.cols` در نمونه)؛ هر خط `body` یک مورد فهرست است |
| `focus_areas` | محورهای تمرکز | `items*` itemList ۲ تا ۸ `{title* text, url text}`، `heading` | فهرست ساده با همان الگوی `.cols`؛ در Home پیش‌فرض استفاده نمی‌شود |
| `journey` | مسیر حرفه‌ای | `heading`، `lead`، `limit` number، `moreLabel`، `moreUrl` | داده از `/api/v1/site/{locale}/journey`؛ با `Timeline` |
| `publications_list` | انتشارات | `records*` relatedList، `heading`، `lead`، `moreLabel`، `moreUrl` | ردیف‌های متنی: سال، عنوان، وضعیت با `Label` |
| `writing_list` | نوشته‌ها | `heading`، `lead`، `limit` number، `moreLabel`، `moreUrl` | آخرین مقاله‌های منتشرشده؛ ردیف تاریخ + عنوان |
| `rich_text` | متن | `body*` textarea، `heading`، `width` select `prose\|wide` | `Prose` |
| `pull_quote` | نقل‌قول | `body*` textarea، `source` text | متن `--text-2xl` با خط عمودی ۲px به رنگ `--accent` در سمت شروع |
| `media_split` | تصویر و متن | `mediaId*` media، `heading`، `body` textarea، `caption` text، `mediaSide` select `start\|end` | دو ستون ۶/۶ |
| `cta_band` | دعوت به اقدام | `title*` text، `body` textarea، `primaryLabel`، `primaryUrl`، `secondaryLabel`، `secondaryUrl` | پنل مرزدار با تیتر و دو دکمه (`.contact` در نمونه) |
| `contact_links` | راه‌های تماس | `heading`، `lead` | داده از `/api/site` (`contact`): ایمیل، LinkedIn، ORCID، مکان؛ هر مورد فقط اگر مقدار دارد |

قواعد مشترک: هر فیلدی که نامش به `Url` ختم می‌شود باید خالی، مسیر نسبی با یک `/` آغازین، یا `http(s)://` باشد. اگر فیلد اختیاری خالی بود، عنصرش رندر نمی‌شود. اگر دادهٔ بخشی خالی شد (مثلاً هیچ رکورد منتشرشده‌ای resolve نشد)، کل بخش رندر نمی‌شود.

شکل پاسخ عمومی `GET /api/v1/pages/{locale}/{slug}`:

```json
{
  "slug": "home",
  "locale": "en",
  "title": "Home",
  "updatedAt": "2026-11-13T10:00:00Z",
  "meta": { "seoTitle": "", "seoDescription": "", "socialImage": null },
  "sections": [
    { "type": "page_hero", "settings": { "title": "…", "variant": "statement" } },
    { "type": "featured_work", "settings": { "heading": "…", "records": [ { "family": "project", "id": "3" } ] } }
  ]
}
```

`media` در خروجی مثل story به‌صورت شیء `{url, …}` زیر کلید `media` می‌آید (رفتار فعلی `_project_settings`). `records` فقط شامل رکوردهای منتشرشدهٔ همان زبان است.

---

## ۵. نقشهٔ صفحه‌ها

### ۵.۱ Hero (مهم‌ترین بخش)

هدف: در ۵ ثانیه معلوم شود «چه کسی، چه کاری، چه می‌خواهد». مرجع: بخش `.hero` در نمونه.

ساختار `page_hero` با `variant="statement"`: شبکهٔ دو ستونهٔ مساوی، وسط‌چین عمودی، روی همان زمینهٔ صفحه (بدون بلوک رنگی).

1. **ستون متن:** `statusLine` در `StatusPill`؛ `<h1>` با `--text-display` که اگر `titleAccent` زیررشتهٔ `title` بود همان تکه با `<em>` به رنگ `--accent` می‌آید (اگر نبود نادیده گرفته شود)؛ `lead` با `max-width: 46ch` و رنگ `--muted`؛ دو CTA (`Button primary` با فلش، `Button quiet`).
2. **ستون پنل:** اگر `views` داده شده بود، `QuestionPanel` (§۳.۴). اگر نبود و `media` (پرتره) بود، همان تصویر با گوشهٔ `--radius`، ابعاد ذاتی، `loading="eager"` و `fetchpriority="high"`. اگر هیچ‌کدام نبود، متن تک‌ستونه می‌شود. هیچ قاب خالی رندر نشود.

- `variant="portrait"` (برای About): همان شبکه با پرتره در ستون دوم.
- `variant="compact"` (برای Contact و صفحه‌های ساده): تک‌ستونه، تیتر `--text-2xl`، بدون پنل.
- موبایل (< ۹۴۰): تک‌ستونه؛ متن و سپس پنل.
- فقط یک `<h1>` در صفحه؛ بقیهٔ بخش‌ها `<h2>`. `eyebrow` استفاده نمی‌شود.

### ۵.۲ کارهای منتخب (`featured_work`)

- همهٔ حالت‌ها با `WorkRow` ساخته می‌شوند (بخش `.rows` در نمونه): ردیف سه‌ستونه با عنوان و برچسب ریز، خلاصهٔ یک‌جمله‌ای و فلش؛ مرز ۱px؛ با hover زمینهٔ ردیف `--surface` می‌شود. `layout` هر سه مقدار همین ردیف‌ها را می‌دهد.
- دادهٔ هر ردیف: `title`، `summary`، `routeFamily`/`slug` از resolve رکورد (تابع موجود `resolveStoryReferences` در `src/lib/story-content.ts`).
- اگر `filterAreas` داده شده بود، بالای فهرست `AreaFilter` می‌آید و هر ردیف `data-areas` می‌گیرد (اندیس حوزه‌هایی که slug آن رکورد در `slugs`شان هست). نام حوزه‌ها در برچسب ریز هر ردیف هم می‌آید.

### ۵.۳ ترتیب پیش‌فرض بخش‌ها

| صفحه | بخش‌ها به ترتیب |
|---|---|
| `home` | `page_meta` · `page_hero`(statement) · `featured_work`(list) · `domains` · `journey`(limit 7) · `publications_list` · `writing_list`(limit 3) · `cta_band` |
| `about` | `page_meta` · `page_hero`(portrait) · `rich_text` · `journey` · `focus_areas` · `media_split` · `cta_band` |
| `contact` | `page_meta` · `page_hero`(compact) · `contact_links` · `cta_band` |

بخش‌هایی که داده ندارند خودکار پنهان می‌شوند؛ مالک هر ترتیب دیگری را از ادمین می‌چیند.

### ۵.۴ پوستهٔ سایت

- **Header** (بخش `.site-header` در نمونه؛ ارتفاع ۶۴px، چسبان، زمینهٔ صفحه با شفافیت و blur، مرز ۱px): نام در شروع؛ ناوبری شش‌بخشی در وسط؛ جست‌وجو، زبان و تم در پایان.
- ناوبری: اگر `navLinks` در `/api/v1/site/{locale}` غیرخالی بود همان؛ وگرنه پیش‌فرض شش‌بخشی: About (`about`)، Research (`research`)، Projects (`projects`)، Gallery (`gallery`)، Blog (`blog`)، Education (`education`). پیوند Contact در footer و دکمهٔ CTA است. هیچ بخشی خودکار حذف نمی‌شود (§۲.۴).
- موبایل (< ۱۰۰۰): ناوبری داخل `<details class="nav-drawer">` بومی (بدون JS)؛ پنل تمام‌عرض زیر header.
- **Footer** (بخش `.site-footer` در نمونه): یک ردیف؛ نام و شهر در شروع، پیوندهای تماس (فقط موارد دارای مقدار) در پایان. هیچ متن «pending» وجود نداشته باشد.
- **Gateway `/`**: طبق §۳.۴.

### ۵.۵ قالب‌های خانواده‌ای

| قالب | صفحه‌ها | ساختار |
|---|---|---|
| `IndexLayout` | `projects/`، `blog/`، `publications/`، `research/` و بقیهٔ فهرست‌ها | hero فشرده (تیتر `--text-2xl` + lead) → فیلترها به‌صورت لینک‌های `Label` (بدون JS) → ردیف‌ها. بدون قاب تزئینی خالی |
| `CaseStudyLayout` | `projects/[slug]` | سربرگ: برچسب ریز نوع و سال، تیتر `--text-display`، خلاصهٔ یک‌پاراگرافی، وضعیت شاهد به‌صورت `Label`، لینک‌های artifact؛ رسانهٔ شاخص فقط اگر تصویر واقعی هست؛ سپس دو ستون: ستون چسبان فهرست مطالب (۳ ستون) + بدنهٔ StoryDocument (۸ ستون)؛ پایان: «پروژهٔ بعدی» |
| `ArticleLayout` | `blog/[slug]`، `writing/[slug]`، statement، publication detail | ستون prose تک، متا در بالا، TOC تاشو در موبایل |
| `SectionsPage` | `home`، `about`، `contact`، صفحهٔ دلخواه | فقط `SectionRenderer` |

---

## ۶. ترتیب اجرا و وابستگی

```
P-00 → P-01 → P-02 → P-03 → P-04 → P-05 → P-06 → P-07 → P-08 → P-09 → P-10 → P-11
                                      ↑ (با fallback کار می‌کند؛ منتظر بک‌اند نیست)
B-01 → B-02 → B-03 → B-04 → B-05
                        ↓
              A-01 → A-02 → A-03 → A-04 → A-05
C-01 (بعد از B-05 و A-03) → Q-01..Q-04 → انتشار
```

مسیر P و مسیر B/A موازی‌اند. سایت عمومی تا وقتی API صفحه‌ها مستقر نشده، از فایل‌های fallback مخزن می‌خواند (P-01).

---

## ۷. تسک‌های سایت عمومی — مخزن `Front-End/public-site`

دستورهای تأیید مشترک (در ریشهٔ همین مخزن): `npm run lint`، `npm test`، `npm run build`، `npm run check:budget`.

### P-00 — شاخهٔ پایه

پیش‌نیاز مالک: کار شاخهٔ `perf/phase0-resilience` در worktree `D:/Project/.atlas-worktrees/public-site-phase0` هنوز commit نشده است. این تسک آن را commit می‌کند؛ اگر مالک نخواست، متوقف شو و گزارش بده.

1. در worktree phase0: `git add -A` سپس `git commit -m "perf(resilience): inline CSS, static hero, font subsets, size budget"`.
2. در `Front-End/public-site` (شاخهٔ فعلی `chore/locale-routes`): `git switch -c redesign/v4`.
3. `git merge perf/phase0-resilience`. این دو شاخه فایل مشترک تغییریافته ندارند (بررسی‌شده در ۱۳ نوامبر). اگر تعارض دیدی متوقف شو و گزارش بده.
4. تأیید: `npm ci`، `npm run lint`، `npm test`، `PUBLIC_API_BASE_URL=https://tahamohamadi.ir npm run build`، `npm run check:budget`. شکست‌های موجود را فقط گزارش کن؛ در این تسک چیزی اصلاح نشود.

### P-01 — درگاه واحد محتوا + snapshot

هدف: build بدون API هم محتوای واقعی داشته باشد.

1. فایل جدید `src/lib/api/public-fetch.ts`:

```ts
import { readFile } from 'node:fs/promises'
import { join } from 'node:path'
import { buildPublicApiUrl, canFetchPublicApi } from './resolve-url'

const SNAPSHOT_DIR = join(process.cwd(), 'content-snapshot')
const TIMEOUT_MS = 10_000

/** '/api/v1/site/en' -> 'api__v1__site__en.json' */
export function snapshotFileName(path: string): string {
  return (
    path.replace(/^\/+/, '').replace(/[?#].*$/, '').replace(/\//g, '__') + '.json'
  )
}

async function readSnapshot<T>(path: string): Promise<T | null> {
  try {
    const raw = await readFile(join(SNAPSHOT_DIR, snapshotFileName(path)), 'utf8')
    return JSON.parse(raw) as T
  } catch {
    return null
  }
}

/** Build-time read: live API first (unless PUBLIC_CONTENT_SOURCE=snapshot), then snapshot. */
export async function publicFetchJson<T>(path: string): Promise<T | null> {
  const source = String(import.meta.env.PUBLIC_CONTENT_SOURCE ?? 'live')
  if (source !== 'snapshot' && canFetchPublicApi()) {
    const controller = new AbortController()
    const timer = setTimeout(() => controller.abort(), TIMEOUT_MS)
    try {
      const response = await fetch(buildPublicApiUrl(path), {
        headers: { Accept: 'application/json' },
        signal: controller.signal,
      })
      if (response.ok) return (await response.json()) as T
      if (response.status === 404) return readSnapshot<T>(path)
    } catch {
      /* fall through to snapshot */
    } finally {
      clearTimeout(timer)
    }
  }
  return readSnapshot<T>(path)
}
```

2. اسکریپت جدید `scripts/refresh-content-snapshot.mjs`: با `PUBLIC_API_BASE_URL` فهرست مسیرها را می‌خواند و هر پاسخ ۲۰۰ را با `JSON.stringify(data, null, 2)` در `content-snapshot/<snapshotFileName>` می‌نویسد. فهرست مسیرها: برای هر `locale` در `['en','fa']`: `/api/v1/site/{l}`، `/api/site`، `/api/v1/site/{l}/journey`، `/api/profiles/{l}`، `/api/landings/{l}`، `/api/articles/{l}`، `/api/series/{l}`، `/api/tags/{l}`، `/api/research/topics/{l}`، `/api/research/statements/{l}`، `/api/projects/{l}`، `/api/publications/{l}`، `/api/books/{l}`، `/api/talks/{l}`، `/api/downloads/{l}`، `/api/courses/{l}`، `/api/creative-works/{l}`، `/api/v1/collections/{l}`، `/api/v1/pages/{l}`؛ سپس برای هر آیتم فهرست‌ها مسیر جزئیات `{list}/{slug}`. همان تابع `snapshotFileName` را در اسکریپت تکرار کن (اسکریپت Node خالص است). اسکریپت timeout ده‌ثانیه‌ای داشته باشد و مسیرهای ناموفق را در پایان فهرست کند (exit code صفر).
3. در `package.json`: `"snapshot:refresh": "node scripts/refresh-content-snapshot.mjs"`.
4. یک‌بار اجرا: `PUBLIC_API_BASE_URL=https://tahamohamadi.ir npm run snapshot:refresh` و پوشهٔ `content-snapshot/` را commit کن (فقط JSON عمومی و منتشرشده است).
5. جایگزینی مکانیکی: در همهٔ فایل‌های `src/lib/*-content.ts`، `src/lib/hero-graph-content.ts` و `src/lib/site-settings-content.ts` هر الگوی `fetch(buildPublicApiUrl(PATH), …)` + `parseJsonResponse` را با `publicFetchJson<T>(PATH)` جایگزین کن. شرط‌های `canFetchPublicApi()` قبل از آن حذف شوند (درگاه خودش بررسی می‌کند). نتیجهٔ `null` همان مسیر «داده نیست» فعلی را طی کند. برای یافتن همهٔ موارد: `grep -rn "buildPublicApiUrl" src --include=*.ts --include=*.astro`. فراخوانی‌های سمت مرورگر (`analytics.ts`، فرم تماس) دست نخورند.
6. فایل‌های fallback صفحه‌ها (تا استقرار B-03): `content-snapshot/api__v1__pages__en__home.json`، `…__fa__home.json`، `…__about.json`، `…__contact.json` با شکل §۴ و ترتیب §۵.۳. متن‌ها **فقط** از snapshot همین تسک برداشته شود: `title` hero = جملهٔ اول فعلی صفحهٔ Home (در `api__landings__{l}__home.json`)، `lead` = پاراگراف معرفی فعلی، `statusLine` خالی، `views` همان سه نمای نمونه (با `panelNote` = «illustrative data» / «دادهٔ نمایشی»)، `records` = همان ۳ پروژهٔ منتشرشده.
7. تست واحد `src/lib/api/public-fetch.test.ts`: (الف) `snapshotFileName('/api/v1/site/en') === 'api__v1__site__en.json'`؛ (ب) با `PUBLIC_CONTENT_SOURCE=snapshot` فایل موجود خوانده می‌شود؛ (ج) مسیر ناموجود `null` می‌دهد.
8. تأیید: `PUBLIC_CONTENT_SOURCE=snapshot npm run build` موفق شود و `grep -c "Content unavailable" dist/en/index.html` برابر `0` باشد.

### P-02 — توکن‌ها، پایه و بازنشستگی قفل‌های طراحی قدیم

1. `src/styles/tokens.css` را با بخش tokens نمونه (§۳.۰ تا §۳.۲) بازنویسی کن. نام‌های قدیمی (`--color-*`، `--primitive-*`، `--shadow-atlas-*`، `--gradient-*`) حذف شوند.
2. `src/styles/global.css`: بلوک `@theme inline` به نام‌های جدید وصل شود:

```css
@theme inline {
  --color-bg: var(--bg); --color-surface: var(--surface); --color-surface-2: var(--surface-2);
  --color-line: var(--line); --color-text: var(--text); --color-muted: var(--muted);
  --color-accent: var(--accent); --color-accent-ink: var(--accent-ink); --color-flag: var(--flag);
  --font-sans: var(--font-body); --font-mono: var(--font-mono);
}
```

3. `src/styles/base.css` را با بخش base نمونه جایگزین کن و `@view-transition { navigation: auto; }` را داخل `@media (prefers-reduced-motion: no-preference)` اضافه کن. در `src/styles/fonts.css` و preloadهای `BaseLayout.astro` فونت‌های Newsreader و Estedad حذف شوند (§۳.۲).
4. `BaseLayout.astro`: کلاس body به `min-h-screen bg-bg text-text antialiased`؛ اسکریپت `data-glow-card` (پایین فایل) حذف شود. اسکریپت تم دست نخورد.
5. حذف قفل‌های طراحی قدیم (فایل‌ها و ارجاع‌هایشان): `contracts/design-authority/`، `scripts/validate-design-authority.mjs`، اسکریپت `validate:design` در `package.json` و گام آن در `.github/workflows/ci.yml`، `src/design-system.contract.test.ts`، `src/foundation.contract.test.ts`، `src/public-060.font-tokens.test.ts`، `src/public-270*.test.ts`، `src/public-280.responsive-matrix.test.ts`، `scripts/page-family-visual-compare.mjs`، `scripts/generate-visual-compare-report.mjs`، `scripts/extract-visual-signoff-hashes.mjs`، `scripts/review-visual.mjs` و اسکریپت‌های npm مربوط (`report:*`، `extract:*`، `review:visual`، `test:visual`)، و e2eهای `tests/e2e/ca*.e2e.ts`، `public-270-*.visual.e2e.ts`، `public-280-*.visual.e2e.ts`، `wp10-foundation.*.e2e.ts`، `scene-polish.e2e.ts`، `wp40-*.e2e.ts`. اگر `src/public-011.toolchain.test.ts` فقط وجود فایل‌های حذف‌شده را بررسی می‌کند، همان assertionها حذف شوند.
6. قاعده برای بقیهٔ تست‌های واحد: اگر تستی به نام کلاس CSS، `data-visual-id` یا توکن قدیمی وابسته است حذف شود؛ اگر رفتار داده را می‌سنجد (مثل `seo.test.ts`، `routes.test.ts`، `*-content.test.ts`) باید سبز بماند.
7. در این تسک صفحه‌ها هنوز ظاهر قدیمی و شکسته دارند؛ طبیعی است. تأیید: `npm run lint`، `npm test`، build با snapshot.

### P-03 — پوستهٔ سایت

فایل‌ها: `src/components/Header.astro`، `Footer.astro`، `LanguageToggle.astro`، `ThemeToggle.astro`، `src/lib/navigation.ts`، `src/styles/shell.css` (بازنویسی، هدف ≤ ۲۵۰ خط)، `src/components/gateway/GatewayPortal.astro` → نام جدید `Gateway.astro`، `src/styles/gateway.css` (بازنویسی، ≤ ۱۲۰ خط)، `src/pages/index.astro`.

1. تابع جدید در `navigation.ts`:

```ts
export interface ResolvedNavItem { href: string; label: string; slug: string }

/** CMS nav links when published; otherwise the default six. */
export async function resolvePrimaryNav(locale: Locale): Promise<ResolvedNavItem[]>
```

منطق: `fetchLocalizedSiteSettings(locale)`؛ اگر `navLinks` غیرخالی بود آن را map کن (به شکل `LocalizedNavLinkOut` در `src/generated/public-api.ts` نگاه کن). وگرنه همان شش مورد `primaryNav` فعلی (`about`، `research`، `projects`، `gallery`، `blog`، `education`) با همان برچسب‌ها. هیچ موردی حذف نشود. در `IndexLayout` اگر فهرست خالی بود، یک حالت خالی طراحی‌شده رندر شود: یک جمله از managed copy (یا «به‌زودی» / «Coming soon») و پیوند به Projects و About.
2. `primaryNav` و `footerResourceNav` ثابت حذف و همهٔ مصرف‌کننده‌ها به `resolvePrimaryNav` منتقل شوند. کلیدهای `footer*Placeholder` و `footerSocialPendingNote` از `shellCopy` حذف شوند.
3. Header و Footer طبق §۵.۴. منوی موبایل با `<details>`؛ فایل `src/lib/header-drawer.ts` و اسکریپتش حذف شود.
4. Gateway طبق §۵.۴؛ هیچ `<img>` یا PNG/GLB نداشته باشد. پوشهٔ `public/portal/` و `src/assets/media/art/portal-*` حذف شوند.
5. تأیید: build؛ `dist/index.html` ≤ ۱۵KB؛ در `dist/en/index.html` رشته‌های `pending` و `placeholder` نباشد؛ تست e2e موجود `@nojs` سبز (`npm run test:nojs`). انتخابگرهای قدیمی در تست‌های `public-150-shell` و `pw2-language-entry` با انتخابگر نقش‌محور (`getByRole('navigation')`، `getByRole('link', { name })`) جایگزین شوند.

### P-04 — مؤلفه‌های پایه

همهٔ فایل‌های جدول §۳.۳، `src/lib/visual/q2v.ts` و `src/scripts/q2v.ts` از §۳.۴ (کد مرجع در نمونه). استایل هر مؤلفه در بلوک `<style>` خودش. یک صفحهٔ نمونه فقط برای توسعه بساز: `src/pages/[locale]/kit.astro` که همهٔ مؤلفه‌ها را با دادهٔ نمونه نشان می‌دهد، `robots="noindex, nofollow"` و `searchIndexable={false}` دارد، در sitemap نمی‌آید (به `filter` در `astro.config.mjs` شرط `!pathname.includes('/kit/')` اضافه شود) و در P-11 حذف می‌شود.

تست واحد `src/lib/visual/q2v.test.ts` طبق §۳.۴.

تأیید: lint، test، build؛ بازبینی `/en/kit/` و `/fa/kit/` در هر دو تم با مرورگر.

### P-05 — رندرر بخش‌ها

1. `src/lib/pages-content.ts`:

```ts
import { publicFetchJson } from './api/public-fetch'
import type { Locale } from './navigation'

export interface PageSection { type: string; settings: Record<string, unknown> }
export interface PageDocument {
  slug: string; locale: string; title: string; updatedAt?: string
  meta?: { seoTitle?: string; seoDescription?: string; socialImage?: { url?: string } | null }
  sections: PageSection[]
}

export async function fetchPage(locale: Locale, slug: string): Promise<PageDocument | null> {
  const page = await publicFetchJson<PageDocument>(`/api/v1/pages/${locale}/${slug}`)
  return page && page.locale === locale && Array.isArray(page.sections) ? page : null
}

export async function listPageSlugs(locale: Locale): Promise<string[]> {
  const items = await publicFetchJson<{ slug: string }[]>(`/api/v1/pages/${locale}`)
  return Array.isArray(items) ? items.map((item) => item.slug) : []
}

export const str = (v: unknown): string => (typeof v === 'string' ? v.trim() : '')
export const list = <T,>(v: unknown): T[] => (Array.isArray(v) ? (v as T[]) : [])
```

2. `src/components/sections/registry.ts`:

```ts
import PageHero from './PageHero.astro'
import FeaturedWork from './FeaturedWork.astro'
import Domains from './Domains.astro'
import FocusAreas from './FocusAreas.astro'
import Journey from './Journey.astro'
import PublicationsList from './PublicationsList.astro'
import WritingList from './WritingList.astro'
import RichText from './RichText.astro'
import PullQuote from './PullQuote.astro'
import MediaSplit from './MediaSplit.astro'
import CtaBand from './CtaBand.astro'
import ContactLinks from './ContactLinks.astro'

export const sectionRegistry = {
  page_hero: PageHero, featured_work: FeaturedWork, domains: Domains,
  focus_areas: FocusAreas, journey: Journey, publications_list: PublicationsList,
  writing_list: WritingList, rich_text: RichText, pull_quote: PullQuote,
  media_split: MediaSplit, cta_band: CtaBand, contact_links: ContactLinks,
} as const
```

3. `src/components/sections/SectionRenderer.astro`:

```astro
---
import { sectionRegistry } from './registry'
import type { PageDocument } from '../../lib/pages-content'
import type { Locale } from '../../lib/navigation'
interface Props { page: PageDocument; locale: Locale }
const { page, locale } = Astro.props
const visible = page.sections.filter((s) => s.type in sectionRegistry)
---
{visible.map((section) => {
  const Component = sectionRegistry[section.type as keyof typeof sectionRegistry]
  return <Component settings={section.settings} locale={locale} />
})}
```

4. هر کامپوننت بخش همین امضا را دارد: `interface Props { settings: Record<string, unknown>; locale: Locale }`. مقادیر با `str()` و `list()` خوانده شوند؛ اگر دادهٔ اجباری نبود کامپوننت هیچ چیز رندر نکند. به‌جز `PageHero`، بقیه داخل `<section class="section">` با `Container` و `SectionHead` قرار می‌گیرند.
5. منبع دادهٔ بخش‌های پویا:
   - `Journey`: `publicFetchJson('/api/v1/site/' + locale + '/journey')` (شکل `JourneyMilestoneOut` در `src/generated/public-api.ts`)، سپس `slice(0, limit)` اگر `limit > 0`.
   - `WritingList`: loader موجود در `writing-content.ts`، مرتب نزولی بر اساس `published_at`، `slice(0, limit || 3)`.
   - `FeaturedWork` و `PublicationsList`: تبدیل `records` به کارت با همان منطق resolve در `src/lib/story-content.ts` (`resolveStoryReferences`)؛ اگر امضای آن تابع فقط `StoryDocument` می‌پذیرد، یک تابع کوچک `resolveRecords(records, locale)` کنار آن استخراج کن و هر دو از آن استفاده کنند.
   - `ContactLinks`: `fetchPublicSiteSettings()` از `site-settings-content.ts`.
6. تست واحد `src/components/sections/registry.test.ts`: کلیدهای `sectionRegistry` دقیقاً برابر فهرست §۴ منهای `page_meta` باشد (دوازده کلید).
7. تأیید: lint، test، build.

### P-06 — صفحهٔ Home

`src/pages/[locale]/index.astro` به این شکل:

```astro
---
import SiteLayout from '../../layouts/SiteLayout.astro'
import SectionRenderer from '../../components/sections/SectionRenderer.astro'
import { localeStaticPaths, type Locale } from '../../lib/locale-paths'
import { fetchPage } from '../../lib/pages-content'
import { shellCopy } from '../../lib/navigation'

export function getStaticPaths() { return localeStaticPaths() }
const locale = Astro.params.locale as Locale
const other: Locale = locale === 'en' ? 'fa' : 'en'
const [page, alternate] = await Promise.all([fetchPage(locale, 'home'), fetchPage(other, 'home')])
if (!page) throw new Error(`Home page document missing for ${locale}; run snapshot:refresh or publish it.`)
---
<SiteLayout
  title={page.meta?.seoTitle || shellCopy.brandName[locale]}
  description={page.meta?.seoDescription || ''}
  socialImage={page.meta?.socialImage?.url}
  locale={locale}
  alternateAvailable={Boolean(alternate)}
>
  <SectionRenderer page={page} locale={locale} />
</SiteLayout>
```

نکته: خطای build به‌جای صفحهٔ «unavailable» عمدی است؛ انتشار سایت خالی نباید ممکن باشد. `import '../../styles/home.css'` حذف شود.

تأیید: build با snapshot؛ `dist/en/index.html` و `dist/fa/index.html` هرکدام دقیقاً یک `<h1>` داشته باشند؛ `npm run check:budget` سبز؛ بازبینی مرورگر در ۳۹۰، ۷۶۸ و ۱۴۴۰ در هر دو تم و هر دو زبان.

### P-07 — About، Contact و صفحه‌های دلخواه

1. `src/pages/[locale]/about/index.astro` و `contact/index.astro`: همان الگوی P-06 با slugهای `about` و `contact`. کامپوننت‌های `AboutPageContent`، `AboutAtlasPreview`، `ContactPageContent` دیگر import نشوند.
2. فرم تماس: اگر `isContactFormAvailable(contact)` درست بود، `ContactLinks` فرم موجود را (همان endpoint و `contact-form-adapter.ts`) زیر لینک‌ها نشان دهد؛ وگرنه فقط لینک‌ها.
3. صفحهٔ دلخواه: فایل جدید `src/pages/[locale]/[page].astro`:

```astro
---
import SiteLayout from '../../layouts/SiteLayout.astro'
import SectionRenderer from '../../components/sections/SectionRenderer.astro'
import { fetchPage, listPageSlugs } from '../../lib/pages-content'
import type { Locale } from '../../lib/navigation'

const RESERVED = new Set(['home','about','contact','projects','research','blog','writing',
  'publications','books','talks','resources','collections','creative','gallery','education',
  'teaching','cv','search','atlas'])

export async function getStaticPaths() {
  const paths = []
  for (const locale of ['en', 'fa'] as const) {
    for (const slug of await listPageSlugs(locale)) {
      if (!RESERVED.has(slug)) paths.push({ params: { locale, page: slug } })
    }
  }
  return paths
}
const locale = Astro.params.locale as Locale
const slug = Astro.params.page as string
const other: Locale = locale === 'en' ? 'fa' : 'en'
const [page, alternate] = await Promise.all([fetchPage(locale, slug), fetchPage(other, slug)])
---
{page && (
  <SiteLayout title={page.meta?.seoTitle || page.title} description={page.meta?.seoDescription || ''}
    locale={locale} alternateAvailable={Boolean(alternate)}>
    <SectionRenderer page={page} locale={locale} />
  </SiteLayout>
)}
```

4. تأیید: build؛ `dist/en/about/index.html` و `dist/en/contact/index.html` وجود داشته و متن «Awaiting» یا «unavailable» نداشته باشند.

### P-08 — Work: فهرست و case study

فایل‌ها: `src/components/templates/IndexLayout.astro` (جدید)، `CaseStudyLayout.astro` (جدید)، `src/components/projects/ProjectsPageContent.astro`، `ProjectDetailContent.astro`.

1. `IndexLayout`: Props `{ eyebrow?, title, lead?, filters?: {label, href, active}[] }` + slot. ساختار §۵.۵.
2. `ProjectsPageContent`: دادهٔ همان loader فعلی (`projects-content.ts`)؛ خروجی = `IndexLayout` + فهرست `WorkRow`. عنوان و lead از همان کلیدهای managed copy که الان استفاده می‌شود. قاب تزئینی خالی حذف شود.
3. `ProjectDetailContent`: `CaseStudyLayout` طبق §۵.۵. فیلدهای موجود پروژه (نوع، سال/تاریخ، وضعیت، لینک‌ها، شواهد) را از props فعلی همین کامپوننت بردار؛ هر فیلد خالی رندر نشود. بدنه همان `StoryDocument` موجود است.
4. `src/styles/story.css`: فقط رنگ‌ها و فونت‌ها به توکن‌های جدید نگاشت شوند (`--color-brand` → `--accent`، `--color-surface` → `--surface`، `--color-canvas` → `--bg`، `--color-border-subtle` → `--line`، `--color-ink` → `--text`، `--color-ink-secondary` → `--muted` و مانند آن)؛ ساختار دست نخورد.
5. تأیید: build؛ بازبینی `/en/projects/` و یک صفحهٔ جزئیات در هر دو زبان و تم.

### P-09 — Research، Publications، Writing، CV

همان روش P-08:

- `ResearchPageContent`، `PublicationsPageContent`، `WritingPageContent` → `IndexLayout`. انتشارات به‌صورت ردیف متنی (سال، عنوان، محل، `Label` وضعیت). نوشته‌ها ردیف تاریخ + عنوان + خلاصهٔ یک‌خطی.
- `ArticleLayout.astro` جدید برای `WritingDetailContent`، `PublicationDetailContent`، `ResearchStatementDetailContent`، `ResearchTopicDetailContent`.
- `CvPageContent`: hero فشرده + دکمهٔ دانلود PDF (اگر `downloads` دارد) + `Timeline` تجربه و تحصیل از همان دادهٔ فعلی.
- تأیید: build و بازبینی هر صفحه.

### P-10 — بقیهٔ خانواده‌ها

`books`، `talks`، `resources`، `collections`، `series`، `creative`/`gallery`، `teaching`/`education`، `search`: هر `CollectionPage.astro` به `IndexLayout` و هر `DetailPage.astro` به `ArticleLayout` منتقل شود. این صفحه‌ها فقط وقتی رکورد دارند ساخته می‌شوند (رفتار فعلی `getStaticPaths` حفظ شود). صفحهٔ `atlas` و پیش‌نمایش آن: از ناوبری بیرون بماند؛ استایلش فقط نگاشت توکن بگیرد.

### P-11 — پاک‌سازی

پس از سبز شدن P-06 تا P-10:

1. حذف: `src/components/home/` (همه)، `src/components/hero/`، `src/components/page-family/`، `src/components/about/`، `src/components/contact/` (اگر دیگر import ندارند)، `src/components/templates/*Template.astro` و `template-base.css`، `src/lib/home-content.ts`، `home-hero-v3.ts`، `hero-graph-content.ts`، `home-published-links.ts`، `page-family-empty-chrome.ts`، `src/lib/visual/` به‌جز `q2v.ts` و پوشهٔ `atlas/`، `src/styles/home.css`، `hero-v3.css`، `hero-graph.css`، `page-families.css`، `pf05-alignment.css`، `pf06-alignment.css`، `research-universe.css`، `product-*.css`، `generic-collection.css`، صفحهٔ `kit`.
2. قبل از هر حذف: `grep -rn "<نام فایل بدون پسوند>" src tests` و فقط اگر مصرف‌کننده‌ای نمانده حذف کن؛ تست‌های همان فایل‌ها هم حذف شوند.
3. `package.json`: حذف `gsap`؛ `three` و `@types/three` فقط اگر `src/lib/visual/atlas` دیگر import نمی‌شود. `npm install` برای به‌روز شدن lockfile.
4. تأیید: lint، test، build، `check:budget`، `npm run test:nojs`، `npm run test:a11y`.

---

## ۸. تسک‌های بک‌اند — مخزن `Back-End` (شاخهٔ جدید `feat/page-sections` از `main`)

دستورهای تأیید مشترک: `uv run pytest -q` و `uv run ruff check .`

### B-01 — kind=`page` و کاتالوگ بخش‌ها

فایل‌ها: `apps/composition/blocks.py`، `apps/composition/models.py`، migration جدید.

1. در `blocks.py`: `KIND_PAGE = "page"`؛ `VALID_KINDS = (KIND_LANDING, KIND_STORY, KIND_PAGE)`.
2. `PAGE_BLOCK_TYPES: list[str]` = سیزده نوع §۴ به همان ترتیب جدول.
3. `PAGE_BLOCK_FIELD_SPECS: list[dict]` دقیقاً مطابق §۴ و با همان قالب specهای موجود. نمونهٔ دو مورد (بقیه به همین الگو):

```python
{
    "type": "page_hero",
    "required": ["title"],
    "fields": [
        {"key": "eyebrow", "label": "سرخط", "type": "text"},
        {"key": "title", "label": "تیتر اصلی", "type": "text"},
        {"key": "titleAccent", "label": "عبارت برجسته (بخشی از تیتر)", "type": "text"},
        {"key": "lead", "label": "متن معرفی", "type": "textarea"},
        {"key": "statusLine", "label": "خط وضعیت", "type": "text"},
        {"key": "primaryLabel", "label": "برچسب دکمهٔ اصلی", "type": "text"},
        {"key": "primaryUrl", "label": "پیوند دکمهٔ اصلی", "type": "text"},
        {"key": "secondaryLabel", "label": "برچسب دکمهٔ دوم", "type": "text"},
        {"key": "secondaryUrl", "label": "پیوند دکمهٔ دوم", "type": "text"},
        {"key": "mediaId", "label": "تصویر (پرتره)", "type": "media"},
        {"key": "variant", "label": "چیدمان", "type": "select",
         "options": ["statement", "portrait", "compact"]},
        {"key": "panelChecked", "label": "برچسب اعتبارسنجی پنل", "type": "text"},
        {"key": "panelNote", "label": "یادداشت پنل (مثلاً «دادهٔ نمایشی»)", "type": "text"},
        {"key": "views", "label": "نماهای پنل پرسش", "type": "itemList", "minItems": 1, "maxItems": 6,
         "itemFields": [
             {"key": "tab", "label": "عنوان تب", "type": "text", "required": True},
             {"key": "question", "label": "پرسش", "type": "text", "required": True},
             {"key": "sql", "label": "پرس‌وجو", "type": "textarea", "required": True},
             {"key": "kind", "label": "نوع نما (bars/band/gaps/eeg/arm)", "type": "text", "required": True},
         ]},
    ],
    "mediaFamily": "image",
},
{
    "type": "featured_work",
    "required": ["records"],
    "fields": [
        {"key": "heading", "label": "عنوان بخش", "type": "text"},
        {"key": "lead", "label": "توضیح کوتاه", "type": "textarea"},
        {"key": "records", "label": "رکوردها", "type": "relatedList"},
        {"key": "layout", "label": "چیدمان", "type": "select", "options": ["feature", "grid", "list"]},
        {"key": "moreLabel", "label": "برچسب پیوند بیشتر", "type": "text"},
        {"key": "moreUrl", "label": "پیوند بیشتر", "type": "text"},
    ],
},
```

4. برچسب‌های §۴ به `BLOCK_TYPE_LABELS_FA` اضافه شوند.
5. `allowed_block_types`، `_catalog` و `composition_schema` شاخهٔ `KIND_PAGE` بگیرند (الان فقط story/landing را تشخیص می‌دهند؛ `composition_schema` برای kind ناشناخته به landing برمی‌گردد و باید page را بپذیرد).
6. در `validate_block_settings`، داخل شاخهٔ `ftype in ("text", "textarea")` اضافه شود: اگر `key.endswith("Url")` و مقدار غیرخالی بود، باید با `/` (و نه `//`) یا `http://`/`https://` شروع شود؛ وگرنه `BlockValidationError(f"Setting '{key}' must be a site-relative or http(s) URL.")`.
7. `models.py`: `KIND_PAGE = "page"` و افزودن `(KIND_PAGE, "Page")` به `KIND_CHOICES`؛ سپس `uv run python manage.py makemigrations composition` (فقط تغییر choices).
8. تست جدید `tests/test_page_blocks.py`: (الف) schema برای `kind="page"` سیزده نوع برمی‌گرداند؛ (ب) `page_hero` بدون `title` رد می‌شود؛ (ج) کلید ناشناخته رد می‌شود؛ (د) `primaryUrl="javascript:alert(1)"` رد و `"/en/projects/"` پذیرفته می‌شود؛ (ه) `focus_areas` با یک آیتم رد می‌شود؛ (و) `page_hero.views` با هفت آیتم رد می‌شود.

### B-02 — قواعد ساختاری صفحه در API ادمین

فایل: `apps/api/admin_composition.py`.

1. در `_validate_sections` وقتی `kind == KIND_PAGE`: هر section باید `layout == "1col"`، `ratio == ""` و دقیقاً یک بلوک داشته باشد؛ و در کل صفحه حداکثر یک بلوک `page_meta` و حداکثر یک `page_hero`. خطاها با همان قالب `AdminError(400, "VALIDATION", …, fields={…})`.
2. `composition_create`: اگر `kind == "page"`، کلید باید با الگوی `^page-[a-z0-9-]+-(fa|en)$` بخواند و پسوند زبان با `payload.locale` یکی باشد.
3. `composition_list`: پارامتر اختیاری `kind: str | None = None` با اعتبارسنجی `VALID_KINDS` و فیلتر `qs.filter(kind=kind)`.
4. `composition_update`: پس از ساخت `PublicationSnapshot`، اگر `page.kind == KIND_PAGE` یک job بازسازی ثبت شود (import از `apps.rebuild.services`، همان الگوی `apps/api/admin_home.py:248`):

```python
slug = page.key[len("page-"):-len(f"-{page.locale}")]
path = f"/{page.locale}/" if slug == "home" else f"/{page.locale}/{slug}/"
enqueue_publication_job(
    locale=page.locale,
    requested_revision=_serialize_updated_at(page.updated_at),
    affected_paths=[path],
    removal_state="not_requested",
)
```

5. تست‌ها در `tests/test_admin_composition_api.py` (با fixtureهای موجود همان فایل): ساخت صفحه با کلید نادرست → ۴۰۰؛ دو بلوک در یک section → ۴۰۰؛ دو `page_hero` → ۴۰۰؛ فیلتر `?kind=page` فقط صفحه‌ها را می‌دهد؛ انتشار یک `PublicationJob` می‌سازد.

### B-03 — projection و API عمومی صفحه‌ها

فایل‌ها: `apps/composition/projection.py`، `apps/api/api.py`.

1. `public_story_document` پارامتر `kind: str = KIND_STORY` بگیرد و شرط `page.kind != KIND_STORY` به `page.kind != kind` تغییر کند. رفتار story عوض نشود.
2. در `_project_settings` دو شرطی که `block_type == "related"` را برای کلید `records` بررسی می‌کنند به `block_type in RECORD_BLOCK_TYPES` تغییر کنند؛ `RECORD_BLOCK_TYPES = {"related", "featured_work", "publications_list"}`.
3. کلید `socialImageId` به `_MEDIA_KEYS` اضافه شود و در حلقهٔ نگاشت media یک زوج `("socialImageId", "socialImage")` بیاید؛ توابع `_collect_media_ids` و `_collect_snapshot_media_ids` هم این کلید را جمع کنند (همان‌جا که `mediaId` خوانده می‌شود).
4. تابع جدید:

```python
def public_page_document(page: CompositionPage | None, locale: str, request=None) -> dict | None:
    """Published page as a flat ordered list of sections (one block each)."""
    doc = public_story_document(page, locale, request, kind=KIND_PAGE)
    if doc is None:
        return None
    meta = {"seoTitle": "", "seoDescription": "", "socialImage": None}
    sections = []
    for section in doc["sections"]:
        if not section["blocks"]:
            continue
        block = section["blocks"][0]
        settings = block["settings"]
        if block["blockType"] == "page_meta":
            meta = {
                "seoTitle": settings.get("seoTitle", ""),
                "seoDescription": settings.get("seoDescription", ""),
                "socialImage": settings.get("socialImage"),
            }
            continue
        sections.append({"type": block["blockType"], "settings": settings})
    return {"locale": doc["locale"], "title": doc["title"], "meta": meta, "sections": sections}
```

5. در `api.py` (کنار endpoint `home-composition`): schemaهای `PageSectionOut {type: str, settings: dict}`، `PageMetaOut`، `PageDocumentOut {slug, locale, title, updatedAt, meta, sections}`، `PageListItemOut {slug, title, updatedAt}` و دو endpoint:
   - `GET /v1/pages/{locale}` → فهرست صفحه‌های `kind=page`، همان locale، که `public_page_document` برایشان `None` نیست.
   - `GET /v1/pages/{locale}/{slug}` → صفحهٔ `key=f"page-{slug}-{locale}"`؛ اگر locale نامعتبر، صفحه ناموجود یا projection برابر `None` بود → `HttpError(404, "page not found")`. `slug` باید با `^[a-z0-9-]+$` بخواند.
6. تست جدید `tests/test_api_pages.py`: پیش‌نویس → ۴۰۴؛ منتشرشده → ۲۰۰ با ترتیب درست؛ section خاموش حذف می‌شود؛ `page_meta` به `meta` می‌رود و در `sections` نیست؛ ویرایش بعد از انتشار بدون انتشار مجدد، خروجی عمومی را عوض نمی‌کند (snapshot)؛ رکورد منتشرنشده در `featured_work.records` حذف می‌شود؛ locale اشتباه → ۴۰۴.

### B-04 — قرارداد OpenAPI

1. اجرای `scripts/export_openapi.py` طبق docstring خودش، سپس `scripts/verify_openapi_export.py`.
2. به‌روزرسانی pinها: `docs/contracts/openapi/current/ACCEPTANCE.json` (بک‌اند)، `Front-End/public-site/contracts/openapi.public.sha256` و `src/generated/openapi-hash.json` (سایت)، و فایل pin متناظر در ادمین (`Front-End/admin-panel/src/generated/openapi-hash.json`). سپس در هر دو فرانت `npm run generate:api-types`.
3. تأیید: `tests/test_admin_openapi.py` و `tests/test_contract_fixtures.py` سبز. این تسک سه commit جدا در سه مخزن دارد.

### B-05 — دستور seed صفحه‌ها

فایل جدید `apps/composition/management/commands/seed_pages.py` (پوشه‌های `management/commands/` با `__init__.py` ساخته شوند) و `apps/composition/seeds/pages.json`.

- `pages.json`: شش صفحه (`home`، `about`، `contact` × `fa`، `en`) با همان محتوای فایل‌های fallback تسک P-01 (گام ۶)، به شکل `{key, locale, title, sections: [{blockType, settings}]}`. به‌جای `id` رکوردها از `{family, slug}` استفاده شود و دستور آن را به id تبدیل کند (id در محیط‌ها فرق دارد).
- رفتار: برای هر صفحه اگر کلید وجود ندارد، با وضعیت `draft` ساخته شود؛ اگر وجود دارد **دست نخورد** (مگر با `--force`). همهٔ بلوک‌ها از `validate_block_settings(..., kind="page")` عبور کنند. گزینهٔ `--dry-run` فقط گزارش دهد. هرگز `published` نکند.
- تست `tests/test_seed_pages.py`: اجرای اول ۶ صفحهٔ draft می‌سازد؛ اجرای دوم چیزی عوض نمی‌کند؛ slug ناموجود رکورد را از فهرست حذف می‌کند و خطا نمی‌دهد.

---

## ۹. تسک‌های ادمین — مخزن `Front-End/admin-panel` (شاخهٔ `feat/page-builder` از `main`)

دستورهای تأیید مشترک: `npm run lint`، `npm test`، `npm run build`.

### A-01 — کلاینت و هوک مشترک

1. `src/lib/api/composition.ts`: `CompositionListParams` فیلد `kind?: string` بگیرد و در `compositionListPath` به query اضافه شود.
2. منطق پیش‌نویس/ذخیره/تعارض که الان داخل `StoryAttachedEditor` در `src/pages/content-edit/StorySection.tsx:172` است به یک هوک منتقل شود: `src/lib/composition/useCompositionDraft.ts`

```ts
export function useCompositionDraft(pageId: number, kind: 'story' | 'page'): {
  page: CompositionDetailOut | undefined
  schema: CompositionSchemaOut | null
  draft: CompositionSectionUpdateIn[]
  setDraft: (sections: CompositionSectionUpdateIn[]) => void
  dirty: boolean
  save: (status?: 'draft' | 'published') => Promise<void>
  saveState: StorySaveState
  autosaveState: StoryAutosaveState
  conflictDetail: string | null
  serverError: string | null
  resolveConflict: (choice: 'mine' | 'theirs') => Promise<void>
}
```

بدنه همان کد فعلی است (state، `handleSave`، `handleResolve`، تبدیل detail به draft) با دو تفاوت: schema با `fetchCompositionSchema(kind)` گرفته شود و `save('published')` وضعیت `published` بفرستد. `StoryAttachedEditor` از همین هوک استفاده کند؛ رفتار و تست‌های `StoryEditor.test.tsx` و `ContentEditPage.test.tsx` نباید تغییر کنند.
3. در `StoryEditor.tsx` تابع `FieldInput` export شود (فقط افزودن `export`).

### A-02 — فهرست صفحه‌ها

1. `src/pages/PagesListPage.tsx`، مسیر `pages` در `src/app/router.tsx`، و آیتم ناوبری در `src/components/Nav.tsx` (گروه `content`، بالای «Landings»): `{ to: '/pages', label: 'Pages', labelFa: 'صفحه‌ها', group: 'content', requiresStaff: true }`.
2. داده: `useCompositionList({ kind: 'page', pageSize: 100 })`. ردیف‌ها بر اساس slug گروه‌بندی شوند (slug = کلید منهای پیشوند `page-` و پسوند `-fa`/`-en`). ستون‌ها: slug، نسخهٔ فارسی (وضعیت + پیوند ویرایش یا دکمهٔ «ساخت»)، نسخهٔ انگلیسی (همان)، آخرین تغییر.
3. دکمهٔ «صفحهٔ جدید»: دیالوگ با `slug` (اعتبارسنجی `^[a-z0-9-]+$`)، `title`، `locale`؛ فراخوانی `createComposition({ key: 'page-' + slug + '-' + locale, locale, title, kind: 'page', status: 'draft' })` و رفتن به `/pages/:id`.
4. تست `PagesListPage.test.tsx`: گروه‌بندی fa/en، دکمهٔ ساخت برای زبان ناموجود، اعتبارسنجی slug.

### A-03 — صفحه‌ساز

`src/pages/PageBuilderPage.tsx` (مسیر `pages/:id`) و `src/components/page-builder/SectionList.tsx`، `SectionCard.tsx`، `SectionPicker.tsx`.

رفتار:

- داده و ذخیره با `useCompositionDraft(id, 'page')`. جهت فرم بر اساس `page.locale` (`rtl` برای fa).
- نوار بالا: عنوان صفحه، نشان وضعیت (پیش‌نویس/منتشرشده)، وضعیت ذخیرهٔ خودکار، دکمهٔ «ذخیرهٔ پیش‌نویس»، دکمهٔ «انتشار» (`save('published')` با دیالوگ تأیید)، پیوند «مشاهده در سایت» (فقط وقتی منتشر شده).
- `SectionList`: هر section یک `SectionCard`. سربرگ کارت: شمارهٔ ترتیب، برچسب فارسی نوع (از schema)، خلاصهٔ یک‌خطی (اولین مقدار از `title`، `heading`، `body`)، دکمه‌های بالا/پایین (با `aria-label`)، کلید روشن/خاموش (`section.enabled`)، «تکثیر»، «حذف» (با تأیید)، و تاشو. بدنه: برای هر field در spec همان نوع، یک `<label>` + `FieldInput` (import از StoryEditor). فیلدهای اجباری با ستاره.
- `SectionPicker`: دیالوگ با کارت هر نوع (برچسب فارسی + توضیح یک‌خطی از یک نگاشت ثابت در همین فایل). انتخاب، یک section جدید `{ layout: '1col', ratio: '', enabled: true, blocks: [{ blockType, enabled: true, settings: {} }] }` به انتها اضافه می‌کند. `page_meta` و `page_hero` اگر از قبل هستند غیرفعال نشان داده شوند.
- اعتبارسنجی سمت کلاینت با تابع موجود `validateStoryDraft` در `src/components/editor/story-validation.ts`؛ خطای ۴۰۰ سرور (`fields`) کنار کارت همان section نمایش داده شود (کلید `sections[i]…`).
- ذخیرهٔ خودکار با همان تأخیر `AUTOSAVE_DELAY_MS`؛ تعارض ۴۰۹ با همان دو گزینهٔ «نسخهٔ من / نسخهٔ سرور».
- دسترس‌پذیری: همهٔ کنترل‌ها با صفحه‌کلید؛ جابه‌جایی با دکمه است (drag لازم نیست).

تست `PageBuilderPage.test.tsx`: افزودن بخش، جابه‌جایی، خاموش کردن، حذف، ویرایش فیلد و ارسال payload درست، انتشار با `status: 'published'`، نمایش خطای فیلد سرور.

### A-04 — کپی از زبان دیگر

در `PagesListPage`، دکمهٔ «ساخت از روی نسخهٔ …» برای زبان ناموجود: detail نسخهٔ موجود را می‌گیرد، صفحهٔ جدید می‌سازد و همان sections را با `updateComposition` (با `ifMatch` = `updatedAt` صفحهٔ تازه) می‌نویسد. متن‌ها همان متن مبدأ می‌مانند تا مالک ترجمه کند؛ `records` خالی شود (id رکوردها بین زبان‌ها فرق دارد). صفحه `draft` می‌ماند.

### A-05 — ساده‌سازی ناوبری ادمین

پس از C-01: آیتم‌های «Home composition» (`/home`) و «Landings» از `Nav.tsx` حذف شوند (مسیرها و صفحه‌ها بمانند). تست‌های Nav به‌روز شوند.

---

## ۱۰. محتوا و کیفیت

### C-01 — جابه‌جایی محتوا (با مالک)

1. استقرار بک‌اند و ادمین؛ اجرای `manage.py seed_pages`.
2. مالک در ادمین → «صفحه‌ها»: تکمیل hero (تیتر ≤ ۱۴ کلمه، `titleAccent`، `statusLine`، دو CTA)، انتخاب کارهای منتخب، محورهای تمرکز، پرتره (اختیاری)؛ سپس «انتشار» برای هر شش صفحه.
3. در سایت عمومی: `npm run snapshot:refresh` و commit پوشهٔ `content-snapshot/`.

### Q-01 — بودجه و کارایی

`npm run check:budget` سبز (هیچ پاسخ > ۴۵KB)؛ Home ≤ ۱۵۰KB انتقال اولین بازدید؛ JS لازم Home = صفر؛ `npm run test:performance`.

### Q-02 — دسترس‌پذیری و بدون JS

`npm run test:a11y` و `npm run test:nojs` سبز برای `/`، `/{l}/`، `/{l}/about/`، `/{l}/contact/`، `/{l}/projects/` و یک جزئیات. کنتراست طبق axe.

### Q-03 — ماتریس تصویر

اسکریپت `scripts/capture-matrix.mjs` (با Playwright موجود): برای مسیرهای Q-02 × `{en, fa}` × `{light, dark}` × عرض‌های `{390, 768, 1440}` تصویر تمام‌صفحه در `test-results/matrix/` می‌گیرد (تم با `localStorage['tm-theme']` قبل از بارگذاری تنظیم شود). خروجی فقط برای بازبینی است و commit نمی‌شود.

### Q-04 — بازبینی مالک

سرور محلی `dist` (پیکربندی `public-site-phase0-dist` در `.claude/launch.json` الگوی آماده است) + تصاویر Q-03. بدون تأیید صریح مالک، هیچ انتشار production انجام نشود.

---

## ۱۱. راهنمای ویرایش بعد از اجرا (پاسخ به «ویرایش راحت و اصولی»)

### ۱۱.۰ نقشهٔ ویرایش‌پذیری: هر چیز روی صفحه کجای ادمین است

خواستهٔ مالک (۱۳ نوامبر): هر بخش، تیتر و متن باید از پنل ادمین قابل ویرایش باشد. قاعدهٔ ۷ در §۰ همین را الزامی می‌کند. مدل اجراکننده برای هر متن تازه باید یک فیلد یا کلید در یکی از این سه جا داشته باشد:

| چیزی که روی صفحه دیده می‌شود | کجای ادمین | ذخیره |
|---|---|---|
| تیتر، متن، دکمه‌ها و وضعیت hero؛ تب‌ها، پرسش‌ها و پرس‌وجوهای پنل؛ برچسب‌های پنل («قابل دسترس»، «دادهٔ نمایشی»، …) | صفحه‌ها ← صفحه ← بخش «هیرو» | فیلدهای `page_hero` (§۴) |
| عنوان هر بخش، پیوند «بیشتر»، فهرست پروژه‌های منتخب و ترتیبشان، نام حوزه‌های فیلتر، برچسب «همه» و متن شمارش | صفحه‌ها ← صفحه ← همان بخش | فیلدهای همان نوع بخش (§۴) |
| علاقه‌های پژوهشی، محورها، نقل‌قول، متن آزاد، بلوک تماس | صفحه‌ها ← صفحه ← همان بخش | `domains`، `focus_areas`، `pull_quote`، `rich_text`، `cta_band` |
| افزودن، حذف، جابه‌جایی و خاموش/روشن کردن بخش‌ها؛ ساخت صفحهٔ تازه | صفحه‌ها (صفحه‌ساز، A-02 و A-03) | `CompositionPage` با kind=`page` |
| عنوان و توضیح صفحه برای موتور جست‌وجو، تصویر اشتراک‌گذاری | صفحه‌ها ← صفحه ← بخش «متادیتای صفحه» | `page_meta` |
| نام سایت، آیتم‌های منو و ترتیبشان، متن footer، راه‌های تماس، فایل رزومه | تنظیمات ← تنظیمات زبان و تنظیمات سایت (موجود) | `LocalizedSiteSettings` و `SiteSettings` |
| برچسب‌های مشترک رابط: «رفتن به محتوا»، «منو»، «جست‌وجو»، نام دکمهٔ تم و زبان، پیام حالت خالی فهرست‌ها، عنوان صفحه‌های فهرست | تنظیمات ← متن‌های مدیریت‌شده (موجود) | `managed_copy` با کلیدهای `ui.*` و `index.<family>.*` |
| خودِ پروژه‌ها، نوشته‌ها، انتشارات، خط زمانی تجربه و تحصیل | محتوا ← همان خانواده، و «خط زمانی» (موجود) | مدل‌های موجود |

دو کار برای کامل شدن این نقشه لازم است:

1. **P-03 (تکمیل):** هر رشته‌ای که الان در `shellCopy` (`src/lib/navigation.ts`) ثابت است با `getManagedCopy(locale)['ui.<name>']` خوانده شود و مقدار ثابت فقط پیش‌فرضِ وقتی باشد که کلید در CMS خالی است. فهرست کلیدها در همان فایل به‌صورت یک ثابت `UI_COPY_KEYS` نگه داشته شود.
2. **B-05 (تکمیل):** دستور `seed_pages` کلیدهای `ui.*` و `index.<family>.title|lead|empty` را هم، اگر وجود ندارند، با مقدار پیش‌فرض دو زبان به `managed_copy` اضافه کند (بدون بازنویسی مقدار موجود).

تست پذیرش (Q-02): اسکریپت `scripts/check-hardcoded-copy.mjs` در `src/components` و `src/pages` دنبال متن فارسی یا جملهٔ انگلیسیِ درون markup بگردد (به‌جز `aria-hidden` و نام‌های فنی نمودار) و اگر چیزی یافت build را رد کند.

### ۱۱.۱ تغییر متن، ترتیب یا حذف یک بخش

ادمین → «صفحه‌ها» → صفحه و زبان → ویرایش فیلدها، دکمه‌های بالا/پایین، کلید خاموش/روشن یا حذف → «انتشار». بازسازی سایت خودکار در صف می‌رود.

### ۱۱.۲ صفحهٔ جدید

ادمین → «صفحه‌ها» → «صفحهٔ جدید» (مثلاً slug = `now`) → افزودن بخش‌ها → «انتشار». نشانی: `/{locale}/now/`. برای آمدن در منو، در تنظیمات سایت به `navLinks` اضافه شود.

### ۱۱.۳ نوع بخش جدید (کار توسعه‌دهنده؛ ۳ تغییر)

1. بک‌اند `apps/composition/blocks.py`: نام نوع به `PAGE_BLOCK_TYPES`، یک dict به `PAGE_BLOCK_FIELD_SPECS`، یک برچسب به `BLOCK_TYPE_LABELS_FA`؛ یک تست در `tests/test_page_blocks.py`.
2. سایت `src/components/sections/<Name>.astro` با امضای `{ settings, locale, index }`.
3. سایت `src/components/sections/registry.ts`: یک خط. تست registry به‌روز شود.

ادمین تغییری لازم ندارد (فرم از schema ساخته می‌شود)؛ فقط توضیح یک‌خطی در `SectionPicker` اضافه شود.

### ۱۱.۴ تغییر ظاهر سراسری

رنگ، فونت و فاصله فقط در `src/styles/tokens.css`. ظاهر هر بخش فقط در فایل همان بخش. Header/Footer فقط در دو فایل خودشان.

---

## ۱۲. ورودی‌های لازم از مالک

1. تأیید commit کار phase0 (P-00).
2. عکس پرتره (عکس رزومهٔ انگلیسی مالک در دسترس است؛ برای variant `portrait` صفحهٔ About؛ ترجیحاً ۴:۵، حداقل ۱۲۰۰px عرض؛ خروجی به AVIF/WebP ≤ ۴۰KB تبدیل می‌شود).
3. جملهٔ hero و خط وضعیت (C-01).
4. تصویر یا نمودار واقعی برای پروژه‌ها (اختیاری؛ نبودش مشکلی نیست؛ ردیف‌ها بدون تصویر طراحی شده‌اند).
5. تأیید جهت بصری روی نمونهٔ محلی (Q-04).
6. پوشهٔ `D:\ACADEMIA` خوانده شد (§۱۴). طبق گفتهٔ مالک فقط برای آشنایی با کارها و شرایط جدید است و محتوای آن روی صفحهٔ اول نمی‌آید.

## ۱۳. ریسک‌ها و موارد تأییدنشده

| مورد | وضعیت |
|---|---|
| نسبت‌های کنتراست §۳.۱ | تقریبی محاسبه شده؛ داور axe است (Q-02) |
| ادغام `perf/phase0-resilience` با `chore/locale-routes` | فقط نبودِ فایل مشترک بررسی شد؛ خودِ merge و تست‌ها اجرا نشده |
| نام دقیق فیلدهای `LocalizedNavLinkOut` و `JourneyMilestoneOut` | در `src/generated/public-api.ts` موجود است؛ در این سند بازنویسی نشده |
| امضای `resolveStoryReferences` | ممکن است به استخراج تابع کمکی نیاز داشته باشد (P-05 گام ۵) |
| پیش‌نمایش پیش‌نویس در سایت عمومی | در این پلن نیست؛ مالک پس از انتشار نتیجه را می‌بیند. اگر لازم شد، تسک جدا با endpoint پیش‌نمایش توکن‌دار |
| دسترسی به ادمین و استقرار از شبکهٔ ایران | مشکل شبکه‌ای جداست (سند [REDESIGN-PLAN.fa.md](REDESIGN-PLAN.fa.md) §۷)؛ این پلن با snapshot فقط وابستگی build را کم می‌کند |
| حجم CSS درون‌خطی هر صفحه | هدف ≤ ۱۸KB br؛ با `check:budget` سنجیده می‌شود |

---

## ۱۴. زمینهٔ تازه از `D:\ACADEMIA` (فقط برای شناخت؛ منبع محتوای سایت نیست)

مالک صریحاً گفت محتوای این پوشه نباید صفحهٔ اول شود. مدل اجراکننده هیچ متن، عدد، تصویر یا اسلایدی از آن را وارد سایت، fallbackها یا seed نکند. آنچه از آن فهمیده شد و فقط بر **جهت طراحی** اثر گذاشت:

- کارهای تازهٔ مالک حول داده، حسگر، ارزیابی مدل، دستیار فارسی داده، تشخیص عیب بصری و ROS 2 است؛ پنل «پرسش به نما» همین مسیر را نشان می‌دهد.
- مالک در معرفی کارها میان «ساخته‌شده»، «آزموده‌شده» و «در انتظار نتیجه» دقیق فرق می‌گذارد؛ برچسب ریز هر ردیف همین را نشان می‌دهد و متنش همیشه از CMS می‌آید.
- پروژه‌های سازمانی (EAM/همراه اول) محرمانگی دارند: هیچ داده، تصویر داشبورد یا عدد سازمانی بدون تأیید مکتوب مالک منتشر نشود.

## ۱۵. کدام تسک‌ها برای مدل کوچک سخت‌اند

| تسک | چرا سخت است | وضعیت |
|---|---|---|
| طراحی بصری hero، Home و پوسته (P-02 تا P-06) | به قضاوت طراحی نیاز دارد | **انجام شد** به‌صورت نمونهٔ مرجع؛ مدل کوچک فقط CSS و markup را به کامپوننت‌های Astro منتقل می‌کند |
| پنل «پرسش به نما» (§۳.۴) | نمودار SVG دستی، EEG زنده، سینماتیک معکوس بازو، تایپ، خوانش مقدار، دوجهته بودن | **انجام شد** در نمونه (`panelMarkup`، `initQ2V`)؛ فقط انتقال به `q2v.ts` و رندر نمای اول در build مانده |
| P-00 ادغام شاخه‌ها | به تصمیم مالک و حل تعارض احتمالی نیاز دارد | **انجام شد** (۱۳ نوامبر): phase0 در `b15be2e` commit و در شاخهٔ `redesign/v4` ادغام شد؛ ۶۶۰ تست، build و بودجهٔ حجم سبز |
| A-01 استخراج `useCompositionDraft` | بازآرایی کد حساس به رقابت ذخیره/تعارض، با تست‌های موجود | **انجام شد** در شاخهٔ `feat/page-builder` (commit‌نشده): `src/lib/composition/useCompositionDraft.ts`؛ ۳۷۰ تست سبز |
| B-03 projection و B-04 قرارداد OpenAPI | چند مخزن و pinهای hash؛ اشتباه کوچک build هر سه را می‌شکند | **انجام شد** در شاخهٔ `feat/page-sections` (commit‌نشده)، همراه B-01 و B-02: ۱۴۰۵ تست سبز، قرارداد و pinهای هر سه مخزن هماهنگ |
| **انجام شد** (۱۴ نوامبر): B-05 (`seed_pages` در بک‌اند، commit `596e9dd`) و A-02 تا A-04 (فهرست صفحه‌ها، صفحه‌ساز، ساخت از زبان دیگر) در ادمین؛ A-05 (برداشتن آیتم‌های «Home composition» و «Landings» از ناوبری) عمداً تا بعد از انتقال محتوا (C-01) مانده |
| **انجام شد** (۱۴ نوامبر): P-01 در شاخهٔ `redesign/v4` (commit `ad38cd4`): `publicFetch` و `content-snapshot/` و `npm run snapshot:refresh`؛ build فقط از snapshot هر ۷۶ صفحه را با محتوای واقعی می‌سازد؛ ۶۶۵ تست سبز |
| **انجام شد** (۱۴ نوامبر، commit `b77f5d7`): P-02 تا P-06 به‌صورت یک برش عمودی: توکن‌ها، پوسته، gateway، پنل پرسش، رندر بخش‌ها و Home جدید. صفحه‌های About و Contact و خانواده‌ها هنوز قالب قدیمی‌اند (با پالت جدید) |
| بقیه (P-07 تا P-11) | مکانیکی و با اسکلت کد | مناسب مدل کوچک |
