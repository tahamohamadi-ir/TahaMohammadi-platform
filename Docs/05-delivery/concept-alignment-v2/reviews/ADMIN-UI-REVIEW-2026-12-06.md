# بازبینی ظاهری و فنی پنل مدیریت — ۲۰۲۶-۱۲-۰۶

منبع: ده اسکرین‌شات مالک (ویرایشگر گراف، ویرایش مقاله، ویرایش دوره، فهرست دوره‌ها و درس‌ها، صفحهٔ عمومی «آموزش»، بازی آموزش، کاربران، صف تأیید، کارهای انتشار).
هر یافته به فایل و خط کد وصل شده است. این سند فقط برنامه است و کدی را تغییر نمی‌دهد. هر بسته (packet) جدا اجرا می‌شود، فایل‌های مشخص خودش را دارد و یک معیار پذیرش.

مالکیت مخزن‌ها: `A` = `Front-End/admin-panel`، `P` = `Front-End/public-site`، `B` = `Back-End`.
اولویت: **P0** رفتار را خراب می‌کند یا داده را در خطر می‌گذارد · **P1** ابزار را برای کار روزمره کُند یا گیج‌کننده می‌کند · **P2** ظاهر و پرداخت.

---

## پیشرفت

| بسته | وضعیت |
|---|---|
| ADMIN-UIR-01 | انجام و دیپلوی شد — [PR #17](https://github.com/tahamohamadi-ir/TahaMohammadi-platform-FrontEnd-adminPanel/pull/17)، `4a7ed6d`. دکمهٔ Status در فرم اصلی هنوز هست (به UIR-02 واگذار شد). |
| ADMIN-UIR-03 | انجام و دیپلوی شد — همان PR. |
| ADMIN-UIR-05a و 06 | انجام و دیپلوی شد — [PR #18](https://github.com/tahamohamadi-ir/TahaMohammadi-platform-FrontEnd-adminPanel/pull/18)، `7a5fa43`. تأیید زنده انجام شد. |
| ADMIN-UIR-02 | بخش اصلی انجام و دیپلوی شد — [PR #19](https://github.com/tahamohamadi-ir/TahaMohammadi-platform-FrontEnd-adminPanel/pull/19)، `b9a8fb3`. هر فیلد یک بار نمایش داده می‌شود و تأیید زنده شد. باز: دو دکمهٔ ذخیره هنوز جدا هستند و فیلد Status حذف نشده (تست موجود عمداً آن را نگه می‌دارد). |
| ADMIN-UIR-02b | دو دکمهٔ ذخیره یکی شد — [PR #21](https://github.com/tahamohamadi-ir/TahaMohammadi-platform-FrontEnd-adminPanel/pull/21)، `e0c07da`. تأیید زنده انجام شد (ذخیرهٔ واقعی روی سایت زنده زده نشد). |
| ADMIN-UIR-07 و 08 | انجام و دیپلوی شد — [PR #20](https://github.com/tahamohamadi-ir/TahaMohammadi-platform-FrontEnd-adminPanel/pull/20)، `242cc61`. تأیید زنده انجام شد. |
| ADMIN-UIR-04 (بخش رابط)، 10، 11 | بنر سراسری وقتی build خودکار خاموش است، صفحه‌بندی ۲۵تایی کارهای انتشار با شناسهٔ کوتاه و مسیرهای جمع‌شونده، «—» برای سلول‌های خالی صف تأیید — [PR #22](https://github.com/tahamohamadi-ir/TahaMohammadi-platform-FrontEnd-adminPanel/pull/22)، `d9b24a7`، دیپلوی شد؛ بررسی زندهٔ مرورگر انجام نشد. اصلاحیه: بنر در [PR #24](https://github.com/tahamohamadi-ir/TahaMohammadi-platform-FrontEnd-adminPanel/pull/24) برداشته شد، چون ورک‌فلو «Rebuild on content change» هر ۱۵ دقیقه بدون توکن بیلد می‌زند و دیپلوی روی هر merge هم فعال شد. باز: UIR-09 به فیلتر بک‌اند نیاز دارد. |
| ADMIN-UIR-09، 12 | فیلتر و ستون دوره و برچسب‌های خوانا — Backend PR #41 و Admin PR #28؛ دیپلوی شد. |
| ADMIN-UIR-15 | بخشی انجام شد (PR #29): نوار ذخیرهٔ چسبان، هشدار تغییرات ذخیره‌نشده، دکمه‌های جهت‌دار، پیام اعتبارسنجی بعد از اجرا. باز: جمع کردن هر گره در یک ردیف. |
| PUBLIC-UIR-16 | از قبل روی main انجام شده بود. |
| ADMIN-UIR-17 | بخشی انجام شد (PR #28). باز: ویرایشگر Body و picker رکوردهای مرتبط. |
| ADMIN-UIR-05b | دور اول (فهرست، ویرایشگر، چرخهٔ عمر) با متن تأییدشدهٔ مالک اعمال و دیپلوی شد — Admin PR #30. باز: بقیهٔ صفحه‌ها. |
| بقیه | باز (۰۵b ترجمهٔ رابط هنوز باز است) |

در پنل زنده تأیید شد (۲۰۲۶-۱۲-۰۶): مقالهٔ منتشرشدهٔ #2 فقط Archive دارد؛ نسخهٔ فعال گراف #1 از ۸۳ کنترل فقط «Run validation» را فعال دارد.

## خلاصه

| # | یافته | اولویت | مخزن |
|---|---|---|---|
| 1 | دکمهٔ Publish روی رکوردِ منتشرشده فعال است و خطای «Invalid transition from published to published» می‌دهد | P0 | A |
| 2 | صفحهٔ ویرایش هر فیلد را دو بار نشان می‌دهد (فرم اصلی + بخش «… details») با دو دکمهٔ ذخیره | P0 | A |
| 3 | نسخهٔ فعالِ گراف «فقط‌خواندنی» اعلام شده ولی همهٔ ورودی‌ها و دکمه‌های Add/Remove/Nudge فعال‌اند | P0 | A |
| 4 | دورهٔ «حساب دیفرانسیل و انتگرال» منتشر شده ولی در صفحهٔ عمومی «آموزش» نیست؛ ۸۲۳ کار انتشار همه `not_requested` | P0 | B / A |
| 5 | متن انگلیسی در رابط فارسی (RTL) با نقطه‌گذاری وارونه: «.Bulk archive is disabled…» | P1 | A |
| 6 | داده‌های چپ‌به‌راست در ورودی‌های RTL خراب نمایش داده می‌شوند: «76-»، «ashboard Design Framework» | P1 | A |
| 7 | تاریخ‌ها به‌صورت ISO خام (`2026-12-06T16:11:24.409Z`) | P1 | A |
| 8 | وضعیت‌ها و کدهای داخلی خام (`published`، `not_requested`، `lessons_done (n=1)`) | P1 | A |
| 9 | فهرست ۵۶۰ درس بدون ستون یا فیلتر «دوره» | P1 | A (+B) |
| 10 | صفحهٔ کارهای انتشار: ۸۲۳ ردیف بدون صفحه‌بندی، ستون‌های باریک و ناخوانا | P1 | A (+B) |
| 11 | صف تأیید: ستون‌های Title / Approval / Publication خالی، «blocked» بدون دلیل | P1 | A / B |
| 12 | برچسب‌های ساخته‌شده از نام فیلد: «Featured Image Id»، «Seo Title»، «Story Id» | P1 | A / B |
| 13 | کاربران: پیام خالی «No member matches these filters» در حالی که فیلتری اعمال نشده | P1 | A |
| 14 | بازی آموزش: دکمهٔ Delete قرمزِ پُر و اول ردیف؛ `window.confirm`؛ آیکون‌ها به‌صورت متن | P1 | A |
| 15 | چیدمان ویرایشگر گراف: جدول فشرده، textareaهای دوخطی با اسکرول داخلی، دکمهٔ Save زیر «Groups» | P1 | A |
| 16 | صفحهٔ عمومی: زبان انگلیسی و آمار همان تصویر «جبر خطی» را گرفته‌اند | P2 | P |
| 17 | جزئیات ظاهری: کارت‌های آمار، کپشن «Courses rows»، نیمهٔ خالی فرم بازی، Body به‌صورت HTML خام | P2 | A |

---

## P0

### ADMIN-UIR-01 — اقدام‌های چرخهٔ عمر به وضعیت فعلی وابسته نیستند
**شاهد:** اسکرین‌شات «Edit course»: «Action failed — Invalid transition from published to published». در «Edit article» هم دکمهٔ Publish سبز و پررنگ است در حالی که مقاله منتشر شده.
**علت:** `LifecycleSection` اصلاً وضعیت فعلی را نمی‌گیرد. در `src/pages/ContentEditPage.tsx:336` فقط `busy`، `approvalBlocked` و `onTransition` پاس داده می‌شود. همهٔ دکمه‌ها در `src/pages/content-edit/LifecycleSection.tsx:36-66` همیشه نمایش داده می‌شوند.
**جدول مرجع (بک‌اند، تغییر نکند):** `Back-End/apps/content/services/lifecycle.py:24-30`
```
draft     → review, scheduled, published, archived
review    → draft, scheduled, published, archived
scheduled → draft, published, archived
published → archived
archived  → draft
```
**کار:**
1. یک ثابت `ALLOWED_TRANSITIONS` با همین مقدارها در `src/pages/content-edit/lifecycle-transitions.ts` بسازید. در توضیحش بنویسید که آینهٔ فایل بک‌اند است و سرور مرجع نهایی می‌ماند.
2. `currentStatus` را به `LifecycleSection` بدهید. فقط دکمه‌های مجاز را نشان دهید. وضعیت فعلی را بالای پنل به‌صورت badge نمایش دهید.
3. برای وضعیت `published` فقط Archive بماند، با دیالوگ تأیید (الان Archive تأیید ندارد و این خلاف قاعدهٔ «destructive نیاز به تأیید» در `admin-panel/AGENTS.md` است).
4. در هر حالت فقط یک دکمه primary باشد: draft→Submit for review، review→Publish.
**تست:** یک تست جدول‌محور در `LifecycleSection.test.tsx` بنویسید: برای هر وضعیت، دکمه‌های نمایش‌داده‌شده دقیقاً برابر مجموعهٔ مجاز باشند. یک تست هم برای اینکه روی رکورد published دکمهٔ Publish وجود نداشته باشد.
**پذیرش:** هیچ دکمه‌ای در پنل وجود ندارد که سرور با «Invalid transition» رد کند.

### ADMIN-UIR-02 — دو سطح ویرایش برای یک رکورد
**شاهد:** در «Edit article»، فیلدهای Excerpt، Body، License، Reading time، Accessibility notes، SEO، Translation key و Related records یک بار در فرم اصلی (دکمهٔ «Save») و دوباره در بخش «Article details» (دکمهٔ «Save article details») آمده‌اند. نسخهٔ دوم هم استایل ندارد (ورودی‌ها حاشیه ندارند و textareaها کوچک و اسکرول‌دارند). در «Edit course» همین تکرار برای «Course details» دیده می‌شود.
**علت:** `ContentEditPage.tsx:290-296` روی همهٔ `schema.entities[entity].fields` حلقه می‌زند (`SchemaField`). بعد در `:327-333` کامپوننت `FamilyEditor` همان کلیدها را با یک فرم و ذخیرهٔ جدا دوباره رندر می‌کند (`src/pages/content-edit/FamilyEditorSection.tsx:171-185`).
**خطر:** دو ذخیره با `If-Match` روی یک `updatedAt`. ذخیرهٔ دوم یا با conflict رد می‌شود یا مقدار قدیمی فرم دیگر را بازنویسی می‌کند.
**کار (پیشنهاد):** فرم اصلی فقط فیلدهای مشترک را نگه دارد (title، slug، locale، و هر فیلد schema که در هیچ `*-fields.tsx` نیامده). ویرایشگر نوع‌دار مالک بقیهٔ کلیدها باشد.
1. هر `*-fields.tsx` در `src/components/editor/` فهرست کلیدهایش را export کند (`export const ARTICLE_FIELD_KEYS = [...]`).
2. در `ContentEditPage.tsx:62` کلیدهایی را که ویرایشگر نوع‌دار پوشش می‌دهد از `entityFields` حذف کنید.
3. هر دو بخش را در یک کارت و با یک دکمهٔ ذخیره یکی کنید، یا اگر جدا می‌مانند فرم پایینی همان کلاس‌های `.admin-field` را بگیرد.
4. فیلد `Status` را از فرم متادیتا بردارید (`ContentEditPage.tsx:283-288`). وضعیت فقط از پنل چرخهٔ عمر عوض شود. الان دو راه برای تغییر یک چیز وجود دارد.
**تست:** برای هر نوع، هیچ `name`/`id` ورودی‌ای دو بار در DOM تکرار نشود.
**پذیرش:** هر فیلد در صفحه دقیقاً یک بار دیده می‌شود و صفحه فقط یک دکمهٔ ذخیرهٔ محتوا دارد.

### ADMIN-UIR-03 — نسخهٔ فقط‌خواندنی گراف قابل ویرایش به نظر می‌رسد
**شاهد:** «Graph version #1 · active» با اعلان «Read-only version» ولی همهٔ ورودی‌ها، Add child، Remove، Up/Down/Left/Right، Add node، Add edge، Add related record و Add reverse direction فعال‌اند.
**علت:** `GraphEditPage.tsx:435-440` فقط اعلان را نشان می‌دهد. تنها دکمه‌ای که غیرفعال می‌شود «Save payload» است (`:920`). کاربر ویرایش می‌کند و تغییرش بی‌صدا ذخیره‌نشده می‌ماند.
**کار:**
1. `const readOnly = data.status !== 'draft'`.
2. جدول گره‌ها و فرم‌های افزودن را در `<fieldset disabled={readOnly}>` بپیچید. دکمه‌های حذف و افزودن را در حالت فقط‌خواندنی پنهان کنید.
3. در اعلان یک اقدام بگذارید: «ساخت پیش‌نویس از این نسخه»، به شرطی که API آن وجود داشته باشد. اول در `src/generated/admin-api.ts` بررسی کنید و اگر نیست اقدامی اختراع نکنید و فقط لینک به `AtlasVersionsPage` بدهید.
**تست:** با `status: 'active'` هیچ `input`، `textarea` یا `button` جهش‌زا فعال نیست.

### PLATFORM-UIR-04 — محتوای منتشرشده به سایت نمی‌رسد
**شاهد:** «حساب دیفرانسیل و انتگرال» و «Calculus» در فهرست دوره‌ها `published` هستند (۲۰۲۶-۱۲-۰۶ ساعت ۱۶:۱۰) ولی صفحهٔ عمومی «آموزش» فقط چهار دوره نشان می‌دهد. در صفحهٔ دوره نوشته شده «Automatic site build is not set up». صفحهٔ کارهای انتشار ۸۲۳ ردیف دارد و همه `not_requested`.
**علت احتمالی:** `Back-End/apps/content/services/lifecycle.py:111` (`request_site_build_on_commit`) در محیط فعلی پیکربندی نشده است.
**کار (B، بررسی پیش از کد):**
1. تنظیمات `apps/rebuild` را در محیط live بررسی کنید (متغیرهای محیطی GitHub dispatch). مقدار secretها را در لاگ یا سند ننویسید.
2. اگر عمداً خاموش است، این یک تصمیم مالک است: این مورد را متوقف کنید و از مالک بپرسید.
3. (A) وقتی build خودکار خاموش است، یک بنر سراسری در `AppShell` نشان دهید: «انتشار، سایت عمومی را به‌روز نمی‌کند تا build اجرا شود». یک لینک به صفحهٔ کارهای انتشار هم بگذارید. الان این پیام فقط در انتهای صفحهٔ دوره و در یک خط کوچک آمده است.
**پذیرش:** یا انتشار یک دوره ظرف چند دقیقه در سایت دیده می‌شود، یا رابط صریحاً می‌گوید که دیده نخواهد شد.

---

## P1 — زبان، جهت و خوانایی داده

### ADMIN-UIR-05 — متن انگلیسی در رابط RTL
**شاهد:** عنوان‌ها («Courses»، «Members»، «Edit article») و برچسب‌ها انگلیسی‌اند در حالی که منو فارسی است. نقطه‌ها به ابتدای جمله پریده‌اند: «.Bulk archive is disabled…»، «.Only draft versions are editable;»، «.of 28 records still need owner input (0 approved) 28».
**علت:** `PreferencesProvider.tsx:76-86` روی ریشهٔ صفحه `dir="rtl"` می‌گذارد، ولی فقط `Nav.tsx` (`labelFa`) ترجمه دارد. بقیهٔ متن‌ها در کد هاردکد انگلیسی‌اند.
**کار — دو مرحله:**
- **۵a (فوری، یک فایل CSS):** در `src/styles/` برای `[dir=rtl]` روی `p, li, td, th, label, legend, .notice, h1, h2, h3` مقدار `unicode-bidi: plaintext` بگذارید. با این کار جهت هر پاراگراف از اولین حرف قوی آن گرفته می‌شود و نقطه‌گذاری درست می‌شود، بدون اینکه چیدمان RTL عوض شود. با `Rtl.test.tsx` و یک اسکرین‌شات قبل/بعد بررسی کنید.
- **۵b (تدریجی):** یک واژه‌نامهٔ کوچک `src/lib/i18n/copy.ts` بسازید (`{ en, fa }` برای هر کلید) و یک هوک `useCopy()` که `locale` را از `PreferencesProvider` بخواند. صفحه به صفحه مهاجرت کنید، به این ترتیب: AppShell و حالت‌های مشترک (`ui/states.tsx`) ← ContentList ← ContentEdit ← Members ← ApprovalQueue ← PublicationJobs ← LearningGame ← GraphEdit. متن فارسی را مالک تأیید کند؛ مدل اجراکننده فقط پیش‌نویس بنویسد.
**پذیرش (۵a):** هیچ جملهٔ انگلیسی‌ای در حالت فارسی با نقطه در ابتدای خط دیده نمی‌شود.

### ADMIN-UIR-06 — داده‌های LTR در ورودی‌های RTL
**شاهد (ویرایشگر گراف):** مختصات «76-» و «96.995-» با علامت منفی در سمت اشتباه. برچسب‌ها از ابتدا بریده شده‌اند: «ashboard Design Framework»، «al Communication Research». slugها و Translation key هم راست‌چین شده‌اند.
**کار:** در primitives (`src/components/ui/primitives.tsx`):
- `type="number"`، slug، id، URL، JSON، تاریخ ← `dir="ltr"` و `text-align: start`.
- متن آزاد (title، label، summary، excerpt) ← `dir="auto"`.
- یک prop به نام `dataDir?: 'ltr' | 'auto'` به `TextField` و `TextareaField` اضافه کنید و پیش‌فرض را بر اساس `type` بگذارید.
- در `GraphEditPage.tsx:534,543,590` و در ستون‌های `slug` و `contentId` جدول‌ها (`<td dir="ltr">`) اعمال کنید.
**پذیرش:** «-76» و «Dashboard Design Framework» کامل و درست دیده می‌شوند.

### ADMIN-UIR-07 — قالب تاریخ
**شاهد:** ستون «Updated» در دوره‌ها و درس‌ها، «published 2026-08-16T13:18:19.026Z» در ویرایش مقاله.
**کار:** `formatDate` و `formatDateTime` را از `MembersPage.tsx:19` و `MemberDetailPage.tsx:33` به `src/lib/format.ts` منتقل کنید و از `Intl.DateTimeFormat(locale === 'fa' ? 'fa-IR' : 'en-GB', …)` استفاده کنید. تاریخ کامل را در `title` / `<time dateTime>` نگه دارید. جاهای استفاده: `ContentListPage.tsx:222`، `ContentEditPage.tsx:243`، PublicationJobsPage. برای جدول‌ها از قالب نسبی کوتاه («۳ ساعت پیش») با tooltip تاریخ کامل استفاده کنید.

### ADMIN-UIR-08 — وضعیت‌ها و کدهای خام
**شاهد:** ستون Status فهرست‌ها متن ساده `published`/`draft` است (در صفحهٔ ویرایش badge دارد). `not_requested` در کارها. `lessons_done (n=1)` در قوانین نشان.
**کار:** یک کامپوننت `StatusBadge` در `ui/` با رنگ و متن (رنگ تنها نشانه نباشد) برای همهٔ وضعیت‌های محتوا و کار. در `ContentListPage.tsx:221` و PublicationJobsPage از آن استفاده کنید. قوانین نشان را با تابع `describeBadgeRule()` به جمله تبدیل کنید («۵ درس تمام‌شده»).

### ADMIN-UIR-09 — فهرست درس‌ها بدون دوره
**شاهد:** «Page 1 of 28 (560 rows)». ستون یا فیلتر دوره وجود ندارد و هر درس دو ردیف fa/en دارد.
**کار:**
1. (B، بررسی) آیا endpoint فهرست درس‌ها پارامتر `course` یا `chapter` می‌پذیرد؟ در `admin-openapi.json` بگردید. اگر نه، یک بستهٔ جداگانهٔ بک‌اند همراه تست لازم است.
2. (A) برای `entity === 'lesson'` در `ContentListPage.tsx` یک فیلتر «دوره» و یک ستون «دوره / فصل» اضافه کنید. وضعیت فیلترها را در URL نگه دارید (`?course=calculus&locale=fa`) تا با «بازگشت» از بین نروند.
3. (P2) گزینهٔ «گروه‌بندی بر اساس translation key»: یک ردیف برای هر درس با دو نشان fa و en.

### ADMIN-UIR-10 — صفحهٔ کارهای انتشار
**شاهد:** ۸۲۳ ردیف یک‌جا، ستون‌های باریک با متن شکسته در چند خط، شناسه‌های UUID کامل.
**کار:** صفحه‌بندی ۲۵تایی (اگر API پشتیبانی نمی‌کند، صفحه‌بندی سمت کلاینت به‌عنوان راه موقت). UUID به ۸ نویسه کوتاه شود با دکمهٔ کپی. `affectedPaths` در یک `<details>` («۳ مسیر»). فیلتر پیش‌فرض «همه به جز not_requested». جدول در یک `overflow-x:auto` با `min-width` برای هر ستون.

### ADMIN-UIR-11 — صف تأیید
**شاهد:** ستون‌های Title، Approval و Publication برای هر ۲۸ ردیف خالی‌اند. «blocked» بدون دلیل. Content ID قابل کلیک نیست.
**کار:**
1. پاسخ واقعی `GET` صف تأیید را در محیط محلی ببینید. فیلدها در `admin-api.ts:1518-1534` تعریف شده‌اند. اگر مقدارها رشتهٔ خالی‌اند، مشکل از importer seed است (B). اگر پُرند، مشکل از رندر است (A).
2. برای مقدار خالی «—» نشان دهید.
3. دلیل blocked را (اگر API می‌دهد) کنار وضعیت بیاورید. Content ID را به صفحهٔ ویرایش رکورد لینک کنید، به شرطی که نگاشت موجود باشد.

### ADMIN-UIR-12 — برچسب فیلدها
**شاهد:** «Featured Image Id»، «Story Id»، «Seo Title»، «Social Image Id»، «Reading Time Minutes».
**کار:** منبع `spec.label` را پیدا کنید (schema بک‌اند یا ساخت خودکار در کلاینت). یک نگاشت برچسب انسانی با en و fa اضافه کنید («تصویر شاخص»، «عنوان سئو»). ID را از برچسب حذف کنید، چون کاربر از picker انتخاب می‌کند نه با شناسه. اگر ADMIN-UIR-02 این فیلدها را از فرم اصلی حذف کند، این کار کوچک‌تر می‌شود.

### ADMIN-UIR-13 — پیام خالیِ کاربران
**شاهد:** همهٔ شمارنده‌ها صفر و پیام «No member matches these filters.» در حالی که فیلتری فعال نیست.
**کار:** در `MembersPage.tsx:170`، اگر هیچ فیلتری فعال نیست بنویسید «هنوز کسی حساب یادگیری نساخته است» با توضیح کوتاه. پیام فعلی را فقط وقتی فیلتر فعال است نشان دهید و دکمهٔ «پاک کردن فیلترها» کنارش بگذارید.

### ADMIN-UIR-14 — بازی آموزش
**شاهد:** Delete قرمزِ پُر، اول ردیف و هم‌وزن با Edit. ستون Icon متن («book»). ستون On یک چک‌باکس ریز. ورودی‌های عددی تمام‌عرض هستند و نیمهٔ دیگر صفحه خالی است.
**کار:**
1. در `LearningGamePage.tsx:304-310` ترتیب را Edit و سپس Delete کنید. Delete از نوع `ghost` با متن قرمز باشد. `window.confirm` با `ui/dialog.tsx` عوض شود (عنوان نشان در دیالوگ بیاید).
2. در ستون Icon خودِ آیکون (lucide) را با نامش در `title` نشان دهید.
3. ستون «On» را switch با برچسب دسترس‌پذیر کنید (`aria-label="فعال بودن نشان …"`).
4. قوانین XP را در شبکهٔ دوستونه بچینید (`max-width` هر ورودی عددی حدود 10rem) و توضیح کوتاه هر قانون را زیر برچسب بیاورید.

### ADMIN-UIR-15 — چیدمان ویرایشگر گراف
**شاهد:** جدول ۶ستونه که هر سلولش چند ورودی دارد. textareaهای Summary دوخطی با اسکرول داخلی. دکمه‌های «Right →» و «Left ←» در RTL. «Save payload» زیر بخش Groups و دور از ویرایش‌ها. پیام «Validator reports no issues.» پیش از اجرای اعتبارسنجی دیده می‌شود.
**کار:**
1. هر گره یک ردیف خلاصه شود (ID، Label، Type، Color) با دکمهٔ «ویرایش» که یک پنل کناری یا `<details>` با بقیهٔ فیلدها باز کند.
2. textareaها با `rows={3}` و رشد خودکار (`field-sizing: content` با fallback).
3. دکمه‌های nudge: آیکون جهت (lucide `ArrowUp/Down/Left/Right`) با `aria-label` به زبان رابط. چون مختصات در فضای گراف است، فلش‌ها در RTL آینه نشوند (`dir="ltr"` روی گروه دکمه‌ها).
4. Save / Activate در یک نوار چسبان پایین صفحه بیاید که تعداد تغییرات ذخیره‌نشده را نشان دهد. پیش از ترک صفحه با تغییرات ذخیره‌نشده هشدار داده شود (قاعدهٔ «Preserve unsaved work»).
5. پیام اعتبارسنجی فقط بعد از اجرا نمایش داده شود (`GraphEditPage.tsx:960`).

---

## P2 — پرداخت ظاهری

### PUBLIC-UIR-16 — تصویر تکراری دوره‌ها در صفحهٔ عمومی
**شاهد:** «زبان انگلیسی» و «آمار و احتمال» همان تصویر بردارهای «جبر خطی» را دارند. سرصفحهٔ «آموزش» هم همان تصویر را دارد.
**علت:** `Front-End/public-site/src/lib/learning/emblem.ts:29-34`: `subjectOf` فقط `network | neuro` را می‌شناسد و هر چیز دیگری را `algebra` حساب می‌کند.
**کار:** موضوع‌های `statistics` (توزیع یا هیستوگرام)، `calculus` (منحنی با ناحیهٔ زیر آن) و `language` (خطوط یا گلیف‌ها) را با الگوهای regex فارسی و انگلیسی اضافه کنید. هر طرح در هر دو تم با کلاس‌های CSS موجود کار کند. اولویت با تصویر جلد CMS است، اگر تنظیم شده باشد. تصویر سرصفحه با هیچ کارتی یکسان نباشد.
**پذیرش:** مالک نسخهٔ محلی را در هر دو تم و هر دو زبان می‌بیند و تأیید می‌کند (قاعدهٔ پذیرش بصری در `AGENTS.md`).

### ADMIN-UIR-17 — جزئیات
- کپشن جدول «Courses rows» و «Lessons rows» تکراری است. `caption` را `sr-only` کنید (عنوان صفحه کافی است).
- کارت‌های آمار کاربران: هفت کارت هم‌عرض و یک کارت «Courses finished» تمام‌عرض. همه در یک شبکهٔ `auto-fit, minmax(10rem,1fr)` بیایند. وقتی مقدار صفر است رنگ ملایم‌تر بگیرد.
- Body مقاله در textarea ساده با HTML خام (`<p>…</p>`). حداقل پیش‌نمایش رندرشده کنار آن، یا ویرایشگر Markdown مشابه `lesson-text-editor`. این یک تصمیم محصول است و پیش از اجرا از مالک پرسیده شود.
- Related records به‌صورت JSON خام (`[]`). یک picker با جست‌وجوی family و id جایگزین شود (همان الگوی «Add related record» در ویرایشگر گراف).
- دکمه‌های غیرفعال صفحه‌بندی (Next/Previous) با متن کم‌رنگ: کنتراست را با ابزار بسنجید (حداقل ۳:۱ برای حالت غیرفعال کافی نیست اگر متن خواندنی است). `aria-disabled` و `cursor: not-allowed` بگذارید.
- در «Edit course» فهرست فصل‌ها فشرده است و دکمه‌های Up/Down/Delete بدون فاصله‌اند. حداقل ۸px فاصله بگذارید و Delete را از بقیه جدا کنید.

---

## ترتیب اجرا

1. **ADMIN-UIR-01** و **ADMIN-UIR-03** — کوچک، مستقل، با بیشترین اثر.
2. **ADMIN-UIR-05a** و **ADMIN-UIR-06** — یک تغییر CSS و primitives؛ ظاهر همهٔ صفحه‌ها را درست می‌کند.
3. **ADMIN-UIR-02** — بزرگ‌تر؛ پیش از ۱۲ و ۱۷ انجام شود چون دامنهٔ آنها را کم می‌کند.
4. **PLATFORM-UIR-04** — اول بررسی محیط؛ اگر خاموشی عمدی است، تصمیم با مالک است.
5. ۰۷ و ۰۸ (مشترک)، سپس ۰۹ تا ۱۵ به هر ترتیب.
6. ۵b (ترجمه) به‌صورت تدریجی، با تأیید متن فارسی توسط مالک.
7. P2.

بسته‌های ۰۱، ۰۳، ۰۶، ۱۳، ۱۴ و ۱۶ فایل مشترک ندارند و می‌توانند موازی اجرا شوند. بستهٔ ۰۲ با ۱۲ و ۱۷ در `ContentEditPage.tsx` هم‌پوشانی دارد، پس پشت سر هم اجرا شوند.

## بررسی پیش از اعلام اتمام (برای هر بسته)
- `npm run lint`، `npm test`، `npm run build` در مخزن مربوط.
- اسکرین‌شات قبل و بعد در هر دو زبان fa/en و هر دو تم تیره و روشن.
- کار با کیبورد: Tab به همهٔ کنترل‌های جدید می‌رسد و focus ring دیده می‌شود.
- یک خط در `PROJECT-STATUS.md` §7.
