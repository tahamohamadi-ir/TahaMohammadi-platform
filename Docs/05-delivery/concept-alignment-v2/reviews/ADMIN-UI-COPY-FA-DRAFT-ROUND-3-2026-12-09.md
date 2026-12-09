# پیش‌نویس متن فارسی پنل، دور سوم: پیشخوان (ADMIN-UIR-05b) — تأییدشدهٔ مالک

مالک این متن‌ها را تأیید کرد و در `src/lib/i18n/fa.ts` اعمال شدند (Admin PR #33). برچسب «Loading dashboard…» هم از مسیر ترجمه رد می‌شود.
نام کارت‌های «محتوا بر اساس نوع» از قبل فارسی است (همان برچسب‌های منوی کناری).
`{count}` جای عدد است. دو دور قبلی تکرار نشده‌اند.

## واژه‌هایی که باید تصمیم بگیرید

| انگلیسی | پیشنهاد | گزینهٔ دیگر |
|---|---|---|
| Alt text | متن جایگزین | توضیح تصویر |
| Media item | فایل رسانه | آیتم رسانه |
| MFA | ورود دومرحله‌ای (هم‌خوان با تنظیمات امنیتی) | MFA |
| Health (سلامت) | شاخص‌های سلامت | وضعیت سلامت |

## عنوان و وضعیت

| انگلیسی | فارسی |
|---|---|
| Dashboard | پیشخوان |
| Signed in as | واردشده با نام |
| MFA enrolled | ورود دومرحله‌ای فعال است |
| Dashboard unavailable | پیشخوان در دسترس نیست |
| The backend did not answer. Check the API origin and try again. | سرور پاسخ نداد. نشانی API را بررسی کنید و دوباره تلاش کنید. |
| Loading dashboard… | در حال بارگذاری پیشخوان… |

## هشدارها

| انگلیسی | فارسی |
|---|---|
| Needs attention | نیازمند توجه |
| 1 media item is missing alt text | یک فایل رسانه متن جایگزین ندارد |
| {count} media items are missing alt text | {count} فایل رسانه متن جایگزین ندارند |
| 1 media item is not used anywhere | یک فایل رسانه در هیچ‌جا استفاده نشده است |
| {count} media items are not used anywhere | {count} فایل رسانه در هیچ‌جا استفاده نشده‌اند |
| 1 translation is incomplete | یک ترجمه ناقص است |
| {count} translations are incomplete | {count} ترجمه ناقص است |
| Open the media library | باز کردن کتابخانهٔ رسانه |
| All health indicators are clear. | همهٔ شاخص‌های سلامت سالم‌اند. |

## بخش‌ها

| انگلیسی | فارسی |
|---|---|
| Content by status | محتوا بر اساس وضعیت |
| Drafts | پیش‌نویس‌ها |
| In review | در بازبینی |
| Scheduled | زمان‌بندی‌شده |
| Published | منتشرشده |
| Archived | بایگانی‌شده |
| Content by type | محتوا بر اساس نوع |
| All records, in both languages and every status. | همهٔ رکوردها، در هر دو زبان و با هر وضعیت. |
| Publishing | انتشار |
| Saving updates the record here right away. The public site is rebuilt afterwards, in the background. | ذخیره، رکورد را همین‌جا بلافاصله به‌روز می‌کند. سایت عمومی پس از آن در پس‌زمینه دوباره ساخته می‌شود. |
| View publication jobs | دیدن کارهای انتشار |

## پس از تأیید

- کلید `Loading dashboard…` هنوز از مسیر `tr()` رد نمی‌شود؛ همراه با اعمال این متن‌ها اصلاح می‌شود.
- «Retry» از قبل ترجمه دارد («تلاش دوباره»).
