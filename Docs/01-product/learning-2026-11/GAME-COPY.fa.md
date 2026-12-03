# متن بازی: سطح‌ها، نشان‌ها، جشن‌ها (Learning v2 C4-01)

وضعیت: پیش‌فرض، ۲۰۲۶-۱۲-۰۳. مالک گفت منتظر تأیید نمانیم؛ همهٔ این‌ها در ادمین (آموزش › بازی) قابل ویرایش است و این فایل فقط seed اولیه را ثبت می‌کند. منبع کد: `Back-End/apps/content/game_defaults.py`.

## امتیاز (XP)

| رویداد | کلید | XP |
|---|---|---|
| دیدن یک گام | `step` | 2 |
| آزمونک، درست در تلاش اول | `quiz_first` | 10 |
| آزمونک، درست بعد از چند تلاش | `quiz_later` | 4 |
| آزمونک درون تمرین (افزوده بر بالا) | `exercise` | 5 |
| پیش‌بینی (هر پاسخ) | `predict` | 3 |
| رسیدن به هدف یک صحنه | `goal` | 15 |
| تمام کردن درس | `lesson` | 30 |
| مرور یک کارت | `card` | 1 |

هر پاداش یک بار: کلید پاداش (مثلاً `quiz:<course/lesson>:<id>`) در `ledger` ذخیره می‌شود. کارت‌ها روزی یک بار برای هر کارت. سطح هر ۱۰۰ XP یکی بالا می‌رود.

## سطح‌ها

| سطح | fa | en |
|---|---|---|
| 1 | اسکالر | Scalar |
| 2 | بردار | Vector |
| 3 | ترکیب خطی | Linear combination |
| 4 | پایه | Basis |
| 5 | ماتریس | Matrix |
| 6 | دترمینان | Determinant |
| 7 | فضای برداری | Vector space |
| 8 | بردار ویژه | Eigenvector |
| 9 | متعامد | Orthogonal |
| 10 | طیف | Spectrum |

سطح‌های بالاتر از ۱۰ همان نام آخر را دارند.

## نشان‌ها

| slug | icon | شرط (`rule`) | fa | en |
|---|---|---|---|---|
| `first-lesson` | book | `lessons_done {n: 1}` | اولین درس — یک درس را تا آخر خواندی. | First lesson — you finished a lesson. |
| `five-lessons` | stack | `lessons_done {n: 5}` | پنج درس — پنج درس را تمام کردی. | Five lessons — you finished five lessons. |
| `twenty-lessons` | crown | `lessons_done {n: 20}` | بیست درس — بیست درس را تمام کردی. | Twenty lessons — you finished twenty lessons. |
| `sharp-eye` | target | `quiz_streak {n: 5}` | چشم تیز — پنج آزمونک پشت سر هم درست. | Sharp eye — five quizzes right in a row. |
| `unstoppable` | spark | `quiz_streak {n: 15}` | بی‌وقفه — پانزده آزمونک پشت سر هم درست. | Unstoppable — fifteen quizzes right in a row. |
| `streak-3` | flame | `streak_days {n: 3}` | سه روز پیاپی — سه روز پشت سر هم درس خواندی. | Three-day streak — three days in a row. |
| `streak-7` | flame | `streak_days {n: 7}` | یک هفتهٔ کامل — هفت روز پیاپی. | Full week — seven days in a row. |
| `scene-solver` | compass | `goals_reached {n: 3}` | حل‌کنندهٔ صحنه — به هدف سه صحنهٔ تعاملی رسیدی. | Scene solver — you reached the goal of three scenes. |
| `error-hunter` | eye | `spot_correct {n: 3}` | شکارچی خطا — سه بار خطای یک حل را پیدا کردی. | Error hunter — you found the mistake in three solutions. |
| `card-keeper` | cards | `cards_reviewed {n: 50}` | نگهبان کارت‌ها — پنجاه کارت مرور کردی. | Card keeper — you reviewed fifty cards. |
| `det-master` | matrix | `chapter_mastered {chapter: ch3}` | استاد دترمینان — همهٔ آزمونک‌های فصل ۳ را در تلاش اول درست زدی. | Determinant master — every chapter 3 quiz right on the first try. |
| `exam-ace` | trophy | `exam_score {min: 80}` | آزمون عالی — در یک آزمون فصل دست‌کم ۸۰٪ گرفتی. | Exam ace — at least 80% in a chapter exam. |

`exam_score` و `chapter_mastered` می‌توانند `chapter` داشته باشند؛ `exam_score` بدون `chapter` یعنی هر فصل.
آیکون‌ها: `book`، `stack`، `crown`، `target`، `spark`، `flame`، `compass`، `eye`، `cards`، `matrix`، `trophy`، `star`.

## جشن‌ها

| کلید | fa | en |
|---|---|---|
| `lesson` | درس تمام شد! +{xp} XP | Lesson complete! +{xp} XP |
| `badge` | نشان تازه: {title} | New badge: {title} |
| `level` | سطح {n}: {name} | Level {n}: {name} |
| `goal` | هدف امروز کامل شد! | Today's goal is done! |

## روز فعال و رشته

- روز فعال: دست‌کم یک درس تمام‌شده، یا ۵ کارت مرورشده، یا ۱۰ دقیقه خواندن (زمان = جمع فاصلهٔ رویدادها، هر فاصله حداکثر ۲ دقیقه). روز به وقت محلی خواننده.
- یک روز جاافتاده در هفته رشته را نمی‌شکند (یخ هفتگی).
- هدف روزانه: ۱۰، ۲۰ یا ۳۰ دقیقه (پیش‌فرض ۱۰)، در کارنامه.
