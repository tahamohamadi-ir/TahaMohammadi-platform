# پیش‌نویس متن فارسی پنل، دور دوم (ADMIN-UIR-05b) — تأییدشدهٔ مالک

مالک این متن‌ها را تأیید کرد و در `src/lib/i18n/fa.ts` اعمال شدند (Admin PR #31). چند جملهٔ مرکب هنوز در رابط انگلیسی است.
متن‌های دور اول (`ADMIN-UI-COPY-FA-DRAFT-2026-12-07.md`) تکرار نشده‌اند.
`{…}` جای مقدار متغیر است. اصطلاح‌های ثابت: node = گره، edge = یال، record = رکورد، badge = نشان، slug = نامک، payload = دادهٔ گراف، build = ساخت سایت.

## واژه‌هایی که باید تصمیم بگیرید

| انگلیسی | پیشنهاد | گزینهٔ دیگر |
|---|---|---|
| Draft / Review (وضعیت) | پیش‌نویس / در بازبینی | — |
| Slug | نامک (تأییدشده) | اسلاگ |
| XP | امتیاز | XP |
| Mentor | منتور | راهنما |

## مشترک و پنجره‌های تأیید

| انگلیسی | فارسی |
|---|---|
| Action failed | عملیات ناموفق بود |
| Content unavailable | محتوا در دسترس نیست |
| There is a problem | مشکلی وجود دارد |
| Title is required. | عنوان الزامی است. |
| Slug is required. | نامک الزامی است. |
| Saving failed. Try again. | ذخیره نشد. دوباره تلاش کنید. |
| Transition failed. Try again. | تغییر وضعیت انجام نشد. دوباره تلاش کنید. |
| (fixed after creation) | (بعد از ساخت تغییر نمی‌کند) |
| published (در سرصفحهٔ رکورد) | منتشرشده در |
| Publishing and history | انتشار و تاریخچه |
| Lifecycle | چرخهٔ انتشار |
| Current status: | وضعیت فعلی: |
| Transitions are validated by the backend; failures are shown here. | سرور هر تغییر وضعیت را بررسی می‌کند و خطا همین‌جا نشان داده می‌شود. |
| Owner approval required | نیازمند تأیید مالک |
| The seed record for this content has not been approved by the owner yet; publish is blocked until then (server-enforced). | مالک هنوز این محتوا را تأیید نکرده است. تا آن زمان سرور اجازهٔ انتشار نمی‌دهد. |
| Schedule publication | زمان‌بندی انتشار |
| Publish at | زمان انتشار |
| Confirm schedule | تأیید زمان‌بندی |
| Publish this content? | این محتوا منتشر شود؟ |
| Publishing makes this record visible on the public site. | با انتشار، این رکورد در سایت عمومی دیده می‌شود. |
| Confirm publish | تأیید انتشار |
| Publishing… | در حال انتشار… |
| Archive this content? | این محتوا بایگانی شود؟ |
| Archiving removes this record from the public site on the next build. | با بایگانی، این رکورد در ساخت بعدی از سایت عمومی حذف می‌شود. |
| Confirm archive | تأیید بایگانی |

## فهرست محتوا

| انگلیسی | فارسی |
|---|---|
| Select | انتخاب |
| Select all rows on this page | انتخاب همهٔ ردیف‌های این صفحه |
| Select row {id} | انتخاب ردیف {id} |
| New {نوع} | {نوع} تازه |
| No {نوع} yet. | هنوز {نوع}ی ساخته نشده است. |
| Page {n} of {m} ({total} rows) | صفحهٔ {n} از {m} ({total} ردیف) |
| Publish all drafts? | همهٔ پیش‌نویس‌ها منتشر شوند؟ |
| Publish selected rows? | ردیف‌های انتخاب‌شده منتشر شوند؟ |
| Every draft and review {نوع} row will be published, across all pages. Rows that need owner approval are skipped and reported. | همهٔ ردیف‌های پیش‌نویس و در بازبینیِ {نوع} در همهٔ صفحه‌ها منتشر می‌شوند. ردیف‌های نیازمند تأیید مالک رد و گزارش می‌شوند. |
| {n} row(s) will be published. Rows that need owner approval or are in a state that cannot publish are skipped and reported. | {n} ردیف منتشر می‌شود. ردیف‌های نیازمند تأیید مالک یا غیرقابل‌انتشار رد و گزارش می‌شوند. |
| Published {n}; skipped {m}. | {n} منتشر شد؛ {m} رد شد. |
| Archive selected rows? | ردیف‌های انتخاب‌شده بایگانی شوند؟ |
| Archived {n}; skipped {m}. | {n} بایگانی شد؛ {m} رد شد. |
| Bulk action failed | عملیات گروهی ناموفق بود |
| Publishing all drafts ignores the course filter. Select rows instead. | «انتشار همه» فیلتر دوره را در نظر نمی‌گیرد. ردیف‌ها را انتخاب کنید. |
| Bulk archive is disabled on the server; archive rows individually. | بایگانی گروهی روی سرور خاموش است؛ ردیف‌ها را تک‌تک بایگانی کنید. |

## کاربران

| انگلیسی | فارسی |
|---|---|
| Members | کاربران |
| People with a learning account. Reading the lessons needs no account, so this list is everyone who chose to keep their progress on the server. | افرادی که حساب یادگیری دارند. خواندن درس‌ها حساب نمی‌خواهد؛ این‌ها کسانی‌اند که خواسته‌اند پیشرفتشان روی سرور بماند. |
| Member | کاربر |
| Email | ایمیل |
| State | وضعیت حساب |
| Joined | عضویت |
| Last seen | آخرین حضور |
| Active | فعال |
| Unconfirmed | تأییدنشده |
| Suspended | معلق |
| New this week | تازه‌واردهای این هفته |
| Active learners | یادگیرندگان فعال |
| Enrollments | ثبت‌نام‌ها |
| Courses finished | دوره‌های تمام‌شده |
| Email address, display name or handle. | ایمیل، نام نمایشی یا نام کاربری. |
| Any state | همهٔ وضعیت‌ها |
| Learning role / Any role | نقش آموزشی / همهٔ نقش‌ها |
| Learner / Mentor / Instructor / Moderator | یادگیرنده / منتور / مدرس / ناظر |
| Members could not be loaded | فهرست کاربران بارگذاری نشد |
| Try again in a moment. | کمی بعد دوباره تلاش کنید. |
| No member matches these filters. | کاربری با این فیلترها پیدا نشد. |
| No one has created a learning account yet. | هنوز کسی حساب یادگیری نساخته است. |
| Accounts appear here once a reader chooses to keep their progress. | وقتی خواننده‌ای بخواهد پیشرفتش ذخیره شود، حسابش اینجا دیده می‌شود. |
| Previous / Next | قبلی / بعدی |

## صف تأیید مالک

| انگلیسی | فارسی |
|---|---|
| Owner approval queue | صف تأیید مالک |
| Read-only checklist from the owner seed package. Approval is an owner decision; this page never changes it. | فهرست فقط‌خواندنی از بستهٔ محتوای مالک. تأیید تصمیم مالک است و این صفحه آن را تغییر نمی‌دهد. |
| Approval state | وضعیت تأیید |
| Needs owner input / Approved / All records | نیازمند نظر مالک / تأییدشده / همهٔ رکوردها |
| {n} of {total} records still need owner input ({m} approved). | {n} رکورد از {total} هنوز نیازمند نظر مالک است ({m} تأییدشده). |
| Content ID / Type / Approval / Publication / Publishable | شناسهٔ محتوا / نوع / تأیید / انتشار / قابل انتشار |
| yes / blocked until approved | بله / تا تأیید مسدود است |
| Nothing in this state. | موردی در این وضعیت نیست. |
| Queue unavailable | صف در دسترس نیست |

## کارهای انتشار

| انگلیسی | فارسی |
|---|---|
| Publication jobs | کارهای انتشار |
| Save vs. Site Deployment | تفاوت ذخیره و انتشار سایت |
| CMS Saves persist content changes immediately to the database with lifecycle controls. | ذخیره در پنل، تغییرها را فوراً در پایگاه داده نگه می‌دارد. |
| Site Deployment is an asynchronous background process that generates, tests, and publishes static site pages. | انتشار سایت فرایندی جداگانه در پس‌زمینه است که صفحه‌ها را می‌سازد، می‌آزماید و منتشر می‌کند. |
| Filter by state / All states | فیلتر وضعیت / همهٔ وضعیت‌ها |
| Queued / Running / Completed / Failed | در صف / در حال اجرا / انجام‌شده / ناموفق |
| Filter by locale | فیلتر زبان |
| Refresh jobs / Refreshing… | تازه‌سازی / در حال تازه‌سازی… |
| Job ID / Revision / Affected / Revoked paths | شناسهٔ کار / بازنگری / مسیرهای تغییرکرده / مسیرهای حذف‌شده |
| Removal state / Timestamps / Actions | وضعیت حذف / زمان‌ها / اقدام‌ها |
| Created: / Finished: | ساخته شد: / پایان: |
| No publication jobs found. | کار انتشاری پیدا نشد. |
| Publishing or unpublishing content queues a job here. | انتشار یا برداشتن محتوا یک کار در این صف می‌گذارد. |
| Failed to load publication jobs | کارهای انتشار بارگذاری نشد |

## بازی آموزش

| انگلیسی | فارسی |
|---|---|
| Learning game | بازی آموزش |
| XP, levels, celebrations and badges shown to readers of the courses. Changes reach the site on the next build. | امتیاز، سطح‌ها، پیام‌های تشویق و نشان‌هایی که خوانندگان دوره‌ها می‌بینند. تغییرها در ساخت بعدی به سایت می‌رسند. |
| Game settings / XP rules / Levels | تنظیمات بازی / قوانین امتیاز / سطح‌ها |
| XP per level | امتیاز هر سطح |
| Level names, one per line (the last one repeats for higher levels) | نام سطح‌ها، هر کدام در یک خط (آخری برای سطح‌های بالاتر تکرار می‌شود) |
| Celebration text | متن تشویق |
| Save settings / Saved. | ذخیرهٔ تنظیمات / ذخیره شد. |
| Badges / Badge / Icon / Rule / On | نشان‌ها / نشان / آیکون / شرط / فعال |
| Edit / Delete / Cancel | ویرایش / حذف / انصراف |
| New badge / Edit badge / Save badge | نشان تازه / ویرایش نشان / ذخیرهٔ نشان |
| Description / Condition | توضیح / شرط |
| Enable {title} | فعال بودن نشان {title} |
| No badges yet | هنوز نشانی ساخته نشده است |
| Delete this badge? | این نشان حذف شود؟ |
| «{title}» will be removed for every reader. This cannot be undone. | نشان «{title}» برای همهٔ خوانندگان حذف می‌شود. این کار برگشت‌پذیر نیست. |
| Confirm delete | تأیید حذف |
| Could not load settings / Request failed. | تنظیمات بارگذاری نشد / درخواست ناموفق بود. |

## ویرایشگر گراف

| انگلیسی | فارسی |
|---|---|
| Read-only version | نسخهٔ فقط‌خواندنی |
| Version unavailable | نسخه در دسترس نیست |
| Node table & keyboard positioning | جدول گره‌ها و جابه‌جایی با صفحه‌کلید |
| Fully accessible tabular editor for node attributes and 2D/3D positioning. Adjust coordinates directly via number inputs or keyboard nudge buttons without mouse dragging. | ویرایش ویژگی و جای گره‌ها در جدول. مختصات را با عدد یا دکمه‌های جابه‌جایی تغییر دهید؛ به کشیدن با ماوس نیازی نیست. |
| ID / Type · Labels · Coordinates (X, Y) · Keyboard nudge · Weight | شناسه / نوع · برچسب‌ها · مختصات (X, Y) · جابه‌جایی · وزن |
| Type / Color role / Label / Accessible label / Summary | نوع / نقش رنگ / برچسب / برچسب دسترس‌پذیر / خلاصه |
| Nudge {id} left / right / up / down | جابه‌جایی {id} به چپ / راست / بالا / پایین |
| Add child / Remove / Add node / Create child | افزودن فرزند / حذف / افزودن گره / ساخت فرزند |
| Add a child under {id} | افزودن فرزند زیر {id} |
| New Node ID / Node Label / Child ID / Child label | شناسهٔ گره تازه / برچسب گره / شناسهٔ فرزند / برچسب فرزند |
| Related records | رکوردهای مرتبط |
| Map graph nodes to published domain records (projects, publications, research topics, etc.). The validator ensures each referenced record exists and is publicly accessible. | هر گره را به رکوردهای منتشرشده (پروژه، انتشارات، موضوع پژوهشی و …) وصل کنید. اعتبارسنج بررسی می‌کند که رکورد وجود دارد و عمومی است. |
| No related records configured. | رکورد مرتبطی تنظیم نشده است. |
| Attach a published record to a node with the form below. | با فرم پایین یک رکورد منتشرشده را به گره وصل کنید. |
| Select node / Record family / Record ID or slug / Add related record | انتخاب گره / نوع رکورد / شناسه یا نامک رکورد / افزودن رکورد مرتبط |
| Edges / Source node ID / Target node ID / Relation type | یال‌ها / گره مبدأ / گره مقصد / نوع رابطه |
| Add edge / Add reverse direction | افزودن یال / افزودن جهت برعکس |
| Groups | گروه‌ها |
| Save payload / Activate / Unsaved changes | ذخیرهٔ گراف / فعال‌سازی / تغییرات ذخیره‌نشده |
| Save the payload before activating. | پیش از فعال‌سازی ذخیره کنید. |
| Validation / Run validation | اعتبارسنجی / اجرای اعتبارسنجی |
| Validator reports no issues. / Validator found problems | اعتبارسنج مشکلی پیدا نکرد. / اعتبارسنج مشکل پیدا کرد |
| Payload saved. / Version activated. | گراف ذخیره شد. / نسخه فعال شد. |
| Save failed. Try again. / Activate failed. Try again. | ذخیره نشد. دوباره تلاش کنید. / فعال‌سازی نشد. دوباره تلاش کنید. |
| This version changed or is immutable. Reload latest. | این نسخه تغییر کرده یا قفل است. آخرین نسخه را بارگذاری کنید. |
| Node ID is required. | شناسهٔ گره الزامی است. |
| Node with ID "{id}" already exists. | گرهی با شناسهٔ «{id}» وجود دارد. |
| Child ID and label are required. | شناسه و برچسب فرزند الزامی است. |
| Source and target node IDs are required. | گره مبدأ و مقصد الزامی است. |
| Self-edges (source == target) are not allowed. | یالِ گره به خودش مجاز نیست. |
| An identical edge already exists. | همین یال از قبل وجود دارد. |
| Family and record ID are required. | نوع و شناسهٔ رکورد الزامی است. |
| This record relation is already attached to this node. | این رکورد از قبل به گره وصل است. |

## بیرون از این دور

- برچسب فیلدهایی که از بک‌اند می‌آیند (نیازمند برچسب دوزبانه در `schema`).
- صفحه‌های رسانه، داشبورد، اطلس، تنظیمات و ویرایشگرهای نوع‌دار؛ در دور سوم.
- کدهای خام سرور مثل `MISSING_POSITION` و پیام‌های خطای بک‌اند.
