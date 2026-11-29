# پیش‌نویس صفحات پروژه / Project page drafts

وضعیت: برای بازبینی محتوا و ترجمه؛ منتشرنشده. نتیجهٔ CI با نتیجهٔ علمی یکسان نیست. شرح نقش بر اساس رزومهٔ ارائه‌شده است. نمودارها و تصاویر مرجع عمومی به‌جای آثار واقعی پروژه استفاده نشده‌اند.

## WearLab-Watch8 (en)

مسیر پیشنهادی / Proposed route: `/en/projects/wearlab-watch8/`

A Galaxy Watch8 acquisition and quality-analysis workflow for physiological, motion and context streams.

**Acquisition and short hardware checks; predictive modelling planned**

### Problem

Collect inspectable wearable measurements while retaining timestamps, sensor status and missingness instead of relying only on vendor-computed scores.

### My contribution

Independent engineering of a Kotlin/Wear OS logger, phone-transfer workflow and Python synchronization and quality-analysis tools, as documented in the supplied CV and repository.

### Architecture

Sensor adapters → session capture with UTC and monotonic timestamps → checksummed stream files → verified watch-to-phone-to-PC transfer → Bronze/Silver/Gold processing and quality reports.

### Dataset / hardware

Galaxy Watch8 low-level PPG, EDA, HR/IBI, skin temperature, motion and context streams. Evidence concerns short recordings from one device and wearer; raw physiological and location data are withheld.

### Methods

Timestamp diagnostics, per-stream checksums, synchronization reports, windowed features, explicit validity flags and modality-specific usability checks. Invalid samples remain flagged rather than silently discarded.

### Evaluation

The repository documents screen-off physiology gaps and a short screen-on recording near the nominal PPG rate. Hardware results are repository-reported and were not independently repeated in this website review.

### Limitations

No clinical validation, stress/attention prediction or population generalization is established. Quality thresholds remain provisional; longer participant studies and outdoor GPS validation remain future work.

### Artifacts

Public source, acquisition architecture, sensor notes and quality reports are linked from the repository. The Samsung SDK is licensed separately.

[Repository](https://github.com/tahamohamadi-ir/wearlab-watch8)

## WearLab-Watch8 (fa)

مسیر پیشنهادی / Proposed route: `/fa/projects/wearlab-watch8/`

جریان ثبت و تحلیل کیفیت داده‌های فیزیولوژیک، حرکت و زمینه روی Galaxy Watch8.

**ثبت داده و آزمون کوتاه سخت‌افزاری؛ مدل‌سازی پیش‌بینی در برنامه**

### مسئله

ثبت اندازه‌گیری‌های قابل‌بررسی پوشیدنی همراه با زمان، وضعیت حسگر و دادهٔ ازدست‌رفته، به‌جای اتکای صرف به امتیازهای محاسبه‌شدهٔ سازنده.

### سهم من

توسعهٔ مستقل ثبت‌کنندهٔ Kotlin/Wear OS، جریان انتقال به تلفن و ابزارهای پایتونی هم‌زمانی و تحلیل کیفیت، مطابق رزومهٔ ارائه‌شده و مخزن.

### معماری

رابط‌های حسگر ← ثبت نشست با زمان UTC و یکنواخت ← فایل‌های جریان با checksum ← انتقال تأییدشده از ساعت به تلفن و رایانه ← پردازش Bronze/Silver/Gold و گزارش کیفیت.

### داده / سخت‌افزار

داده‌های سطح پایین PPG، EDA، ضربان و IBI، دمای پوست، حرکت و زمینهٔ Galaxy Watch8. شواهد به ثبت‌های کوتاه یک دستگاه و یک فرد محدودند؛ دادهٔ خام فیزیولوژیک و مکانی عمومی نیست.

### روش‌ها

بررسی زمان‌مهرها، checksum هر جریان، گزارش هم‌زمانی، ویژگی‌های پنجره‌ای، پرچم صریح اعتبار و بررسی قابلیت استفاده به تفکیک حسگر؛ نمونه‌های نامعتبر با پرچم حفظ می‌شوند.

### ارزیابی

مخزن، افت دادهٔ فیزیولوژیک در حالت صفحهٔ خاموش و یک ثبت کوتاه با صفحهٔ روشن نزدیک به نرخ اسمی PPG را مستند می‌کند. این نتایج گزارش خود پروژه‌اند و در بررسی سایت مستقلاً تکرار نشده‌اند.

### محدودیت‌ها

اعتبارسنجی بالینی، پیش‌بینی استرس/توجه یا تعمیم به جمعیت اثبات نشده است. آستانه‌های کیفیت موقت‌اند؛ مطالعهٔ طولانی‌تر با شرکت‌کنندگان و اعتبارسنجی GPS در فضای باز باقی مانده‌اند.

### شواهد

کد عمومی، معماری ثبت داده، یادداشت‌های حسگر و گزارش‌های کیفیت از مخزن در دسترس‌اند. SDK سامسونگ مجوز جداگانه دارد.

[مخزن](https://github.com/tahamohamadi-ir/wearlab-watch8)

## Hydraulic Multisensor Fusion (en)

مسیر پیشنهادی / Proposed route: `/en/projects/hydraulic-multisensor-fusion/`

A four-channel feature-fusion benchmark for valve-condition classification on UCI hydraulic test-rig cycles; source-dataset results are pending.

**Research software; original-dataset evaluation pending**

### Problem

Compare individual pressure, flow, temperature and vibration channels with early feature fusion while reducing leakage from adjacent cycles.

### My contribution

Independent implementation of a reproducible Python benchmark, single-channel comparisons and sensor ablations, as described in the supplied CV and public source.

### Architecture

UCI cycles → per-channel summaries → condition-block-disjoint split → training-only preprocessing → majority, single-channel and fused baselines → ablations and evaluation artifacts.

### Dataset / hardware

UCI Condition Monitoring of Hydraulic Systems, DOI 10.24432/C5CW21, CC BY 4.0. PS1, FS1, TS1 and VS1 describe real test-rig cycles; the target is labelled valve condition.

### Methods

Six summary features per channel, a fixed Random Forest baseline, training-only imputation, four single-channel models, four-channel concatenation and leave-one-channel-out comparisons.

### Evaluation

Macro-F1, balanced accuracy and confusion matrices are defined in the protocol. GitHub CI passed fixture-based unit tests. No measured result on the original UCI dataset is published.

### Limitations

This is feature-level fusion, not raw-stream synchronization or future failure prediction. One rig and repeated conditions limit generalization; block-disjoint evaluation does not establish independence between machines. No laboratory affiliation is claimed.

### Artifacts

Public code, experiment protocol, research brief and fixture-test CI. Result tables and plots are planned outputs of a source-data run and are not presented as existing evidence.

[Repository](https://github.com/tahamohamadi-ir/hydraulic-multisensor-fusion)

## همجوشی چندحسگری سامانهٔ هیدرولیکی (fa)

مسیر پیشنهادی / Proposed route: `/fa/projects/hydraulic-multisensor-fusion/`

بنچمارک همجوشی ویژگی‌های چهار کانال برای طبقه‌بندی وضعیت شیر در چرخه‌های آزمایشگاهی هیدرولیک UCI؛ نتایج دادهٔ اصلی هنوز موجود نیست.

**نرم‌افزار پژوهشی؛ ارزیابی روی دادهٔ اصلی در انتظار اجرا**

### مسئله

مقایسهٔ فشار، جریان، دما و ارتعاش به‌صورت مستقل و در همجوشی اولیهٔ ویژگی‌ها، همراه با کاهش نشت اطلاعات بین چرخه‌های مجاور.

### سهم من

پیاده‌سازی مستقل بنچمارک بازتولیدپذیر پایتونی، مقایسه‌های تک‌کاناله و حذف هر حسگر، مطابق رزومهٔ ارائه‌شده و کد عمومی.

### معماری

چرخه‌های UCI ← خلاصه‌های هر کانال ← تفکیک بلوک‌های وضعیت بین آموزش و آزمون ← پیش‌پردازش فقط با آموزش ← مبناهای اکثریت، تک‌کاناله و ترکیبی ← حذف حسگر و خروجی ارزیابی.

### داده / سخت‌افزار

دادهٔ Condition Monitoring of Hydraulic Systems از UCI، شناسهٔ DOI برابر 10.24432/C5CW21 و مجوز CC BY 4.0. کانال‌های PS1، FS1، TS1 و VS1 از چرخه‌های واقعی دستگاه آزمایشگاهی‌اند؛ هدف، وضعیت برچسب‌خوردهٔ شیر است.

### روش‌ها

شش ویژگی خلاصه برای هر کانال، مبنای ثابت Random Forest، جای‌گذاری مقدار مفقود فقط بر اساس آموزش، چهار مدل تک‌کاناله، الحاق چهار کانال و مقایسه با حذف هر کانال.

### ارزیابی

پروتکل شامل Macro-F1، دقت متوازن و ماتریس درهم‌ریختگی است. آزمون‌های واحد مبتنی بر دادهٔ ساختگی در CI گیت‌هاب موفق‌اند. نتیجهٔ اندازه‌گیری‌شده‌ای روی دادهٔ اصلی UCI منتشر نشده است.

### محدودیت‌ها

این پروژه همجوشی در سطح ویژگی است؛ هم‌زمان‌سازی جریان خام یا پیش‌بینی خرابی آینده نیست. یک دستگاه و تکرار وضعیت‌ها تعمیم را محدود می‌کند؛ تفکیک بلوکی، استقلال بین ماشین‌ها را ثابت نمی‌کند. وابستگی به آزمایشگاه خاصی ادعا نمی‌شود.

### شواهد

کد عمومی، پروتکل آزمایش، شرح پژوهش و CI آزمون‌های ساختگی موجودند. جدول‌ها و نمودارهای نتیجه، خروجی مورد انتظار اجرای دادهٔ اصلی‌اند و به‌عنوان شاهد موجود معرفی نمی‌شوند.

[مخزن](https://github.com/tahamohamadi-ir/hydraulic-multisensor-fusion)

## Sensor Dropout Robustness (en)

مسیر پیشنهادی / Proposed route: `/en/projects/sensor-dropout-robustness/`

A benchmark comparing ordinary and dropout-augmented training under missing feature groups in synthetic UCI AI4I records; source-dataset results are pending.

**Synthetic-data benchmark software; source-dataset evaluation pending**

### Problem

Assess how a fault classifier changes when thermal or mechanical feature groups are absent, and whether dropout-augmented training preserves average precision.

### My contribution

Independent Python implementation of matched baseline and augmentation experiments, grouped-outage scenarios and validation-selected thresholds, as described in the supplied CV and public repository.

### Architecture

AI4I records → stratified train/validation/test partitions → training-only imputation → matched clean and augmented training → locked validation thresholds → grouped-outage stress tests.

### Dataset / hardware

UCI AI4I 2020 Predictive Maintenance, DOI 10.24432/C5HS5C, CC BY 4.0. These are synthetic process records, not synchronized physical sensor streams. Failure-subtype targets and identifiers are excluded from predictors.

### Methods

Stratified 60/20/20 partitions; clean replicated and dropout-augmented training with matching row counts; thermal, mechanical and mixed outages at five missingness levels. Decision thresholds use clean validation data only.

### Evaluation

Average precision, ROC-AUC, calibration and threshold-based metrics are specified. GitHub CI passed toy-fixture tests; results from a full source-dataset experiment are not included.

### Limitations

No real-world fault-detection performance or improvement from augmentation is established. Random partitions cannot establish temporal or asset independence. This project has no claimed ADaMS or University of Alberta affiliation.

### Artifacts

Public code, methodological protocol, research brief and fixture-test CI. Metrics, run metadata and plots require running and reviewing the source-dataset experiment.

[Repository](https://github.com/tahamohamadi-ir/sensor-dropout-robustness)

## تاب‌آوری در برابر فقدان گروه‌های حسگر (fa)

مسیر پیشنهادی / Proposed route: `/fa/projects/sensor-dropout-robustness/`

بنچمارکی برای مقایسهٔ آموزش عادی و آموزش با حذف گروهی ویژگی‌ها در دادهٔ مصنوعی AI4I از UCI؛ نتایج دادهٔ مرجع هنوز موجود نیست.

**نرم‌افزار بنچمارک دادهٔ مصنوعی؛ ارزیابی دادهٔ مرجع در انتظار اجرا**

### مسئله

بررسی تغییر رفتار طبقه‌بند خرابی هنگام فقدان گروه ویژگی‌های حرارتی یا مکانیکی و اینکه آموزش با حذف گروهی، Average Precision را حفظ می‌کند یا خیر.

### سهم من

پیاده‌سازی مستقل آزمایش‌های پایتونی با مبنای هم‌اندازه، افزایش داده، سناریوهای فقدان گروهی و آستانه‌های انتخاب‌شده روی اعتبارسنجی، مطابق رزومهٔ ارائه‌شده و مخزن عمومی.

### معماری

رکوردهای AI4I ← تفکیک طبقه‌بندی‌شدهٔ آموزش، اعتبارسنجی و آزمون ← جای‌گذاری فقط با آموزش ← آموزش عادی و افزوده با اندازهٔ برابر ← تثبیت آستانه‌های اعتبارسنجی ← آزمون تنش فقدان گروهی.

### داده / سخت‌افزار

دادهٔ AI4I 2020 Predictive Maintenance از UCI، شناسهٔ DOI برابر 10.24432/C5HS5C و مجوز CC BY 4.0. رکوردها مصنوعی‌اند و جریان هم‌زمان حسگرهای فیزیکی نیستند. زیرنوع‌های هدف خرابی و شناسه‌ها از ورودی مدل حذف می‌شوند.

### روش‌ها

تفکیک طبقه‌بندی‌شدهٔ ۶۰/۲۰/۲۰؛ آموزش عادی تکرارشده و آموزش با حذف گروهی با تعداد ردیف یکسان؛ فقدان حرارتی، مکانیکی و ترکیبی در پنج سطح. آستانهٔ تصمیم فقط با دادهٔ اعتبارسنجی سالم انتخاب می‌شود.

### ارزیابی

معیارهای Average Precision، ROC-AUC، کالیبراسیون و معیارهای مبتنی بر آستانه تعریف شده‌اند. CI گیت‌هاب آزمون‌های کوچک ساختگی را گذرانده است؛ نتایج آزمایش کامل دادهٔ مرجع موجود نیست.

### محدودیت‌ها

عملکرد تشخیص خرابی در جهان واقعی یا برتری افزایش داده اثبات نشده است. تفکیک تصادفی، استقلال زمانی یا دارایی را ثابت نمی‌کند. وابستگی به ADaMS یا دانشگاه آلبرتا ادعا نمی‌شود.

### شواهد

کد عمومی، پروتکل روش‌شناختی، شرح پژوهش و CI دادهٔ ساختگی موجودند. معیارها، فرادادهٔ اجرا و نمودارها نیازمند اجرای آزمایش دادهٔ مرجع و بررسی خروجی‌اند.

[مخزن](https://github.com/tahamohamadi-ir/sensor-dropout-robustness)
