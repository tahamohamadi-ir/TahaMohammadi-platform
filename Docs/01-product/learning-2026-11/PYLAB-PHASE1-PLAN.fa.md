# پلن مرحلهٔ ۱: آزمایشگاه پایتون در درس‌ها (`pylab`)

وضعیت: پیشنهادی، هیچ بخشی پیاده نشده است. تاریخ: 2026-12-07.
مخاطب: مدل اجراکننده. هر تسک را جدا، به ترتیب و در یک PR مستقل انجام بده.

## ۰. هدف و محدوده

یک fence جدید به نام `pylab` که در صفحهٔ درس کد پایتون را نشان می‌دهد و دانشجو می‌تواند آن را ویرایش، اجرا، متوقف و بازنشانی کند. اجرا در مرورگر با Pyodide است. Pilot: درس `least-squares-with-qr` در جبر خطی.

**داخل محدوده:** فقط کتابخانهٔ استاندارد پایتون، خروجی متنی، `<textarea>` به‌عنوان ویرایشگر، دو زبان.

**خارج از محدوده (انجام نده):** NumPy و سایر بسته‌ها، نمودار، CodeMirror، فرم ویرایش در پنل ادمین، مدل یا migration جدید، ذخیرهٔ کد دانشجو، `sourceRef`، notebook.

**قانون توقف:** اگر واقعیت کد با این سند نخواند، یا تستی به دلیلی خارج از تسک شکست خورد، تغییر را گسترش نده و گزارش بده.

## ۱. تصمیم‌ها (دوباره بحث نشود)

| # | تصمیم | دلیل |
|---|---|---|
| D1 | نام fence `pylab` است، نه `python-lab` | regex به نام `FENCE` در `scripts/lmdkit.py` ریپوی درس‌ها فقط `[a-z]+` می‌گیرد و خط تیره را می‌شکند |
| D2 | کد داخل YAML همان fence است | هر فصل یک فایل متنی است و ارجاع به فایل بیرونی همگام نمی‌شود |
| D3 | رابط کاربری در صفحهٔ درس؛ اجرا در iframe مخفی روی `https://lab.tahamohamadi.ir` | کد دانشجو به origin اصلی و کوکی‌ها دسترسی نداشته باشد |
| D4 | Pyodide نسخهٔ ثابت `314.0.8` از بستهٔ npm و روی سرور خودمان | بدون CDN در زمان اجرا؛ یکپارچگی با `package-lock.json` |
| D5 | اگر `PUBLIC_LAB_ORIGIN` خالی باشد، فقط کد و خروجی مرجع دیده می‌شود | همین متغیر کلید روشن/خاموش و rollback است |
| D6 | تا کلیک «اجرا» هیچ درخواستی به lab نرود | صفحهٔ درس سنگین نشود |

نکتهٔ امنیتی: `lab.` نسبت به دامنهٔ اصلی **same-site** است، پس `SameSite=Lax` محافظ نیست. محافظ‌ها این‌ها هستند: کوکی host-only (الان `SESSION_COOKIE_DOMAIN` تنظیم نشده)، CSP با `connect-src 'self'` روی lab، و اینکه `lab.tahamohamadi.ir` **هرگز** وارد `ALLOWED_HOSTS` نشود (چون `CSRF_TRUSTED_ORIGINS` از آن ساخته می‌شود).

## ۲. قرارداد

### ۲.۱ نحو fence

````text
```pylab
id: ls-qr-lab
title: "برازش خطی"
caption: "یکی از مقدارهای y را تغییر بده و SSE را مقایسه کن."
timeout: 5
code: |
  x = [0, 1, 2]
  print(sum(x))
output: |
  3
```
````

| فیلد | الزام | قاعده | ترجمه‌پذیر |
|---|---|---|---|
| `id` | بله | یکتا در درس | خیر |
| `title` | بله | متن | بله |
| `caption` | خیر | متن | بله |
| `code` | بله | ۱ تا ۴۰۰۰ نویسه؛ کامنت‌ها انگلیسی | خیر |
| `output` | بله | خروجی مرجع؛ ۱ تا ۴۰۰۰ نویسه | خیر |
| `timeout` | خیر | عدد صحیح ۱ تا ۳۰ ثانیه؛ پیش‌فرض ۱۰ | خیر |

نیمهٔ انگلیسی فقط `id`، `title` و `caption` می‌نویسد؛ بقیه از فارسی پر می‌شود.

### ۲.۲ پروتکل postMessage

همهٔ پیام‌ها `v: 1` دارند.

```text
صفحه → lab : {v:1,type:'ping'}  |  {v:1,type:'run',id,code,timeoutMs}  |  {v:1,type:'stop'}
lab  → صفحه: {v:1,type:'ready'}
             {v:1,type:'status',id,stage:'loading'|'running'}
             {v:1,type:'out',id,stream:'stdout'|'stderr',text}
             {v:1,type:'done',id,ok,ms,truncated}
             {v:1,type:'stopped',id,reason:'user'|'timeout'|'crash'}
```

قواعد: `targetOrigin` همیشه صریح (هرگز `'*'`)؛ دو طرف `event.origin` و `event.source` را بررسی می‌کنند؛ خروجی فقط با `textContent` نمایش داده می‌شود؛ سقف خروجی 65536 نویسه؛ کد بلندتر از 20000 نویسه رد می‌شود.

## ۳. ترتیب اجرا

```text
P1 (site: runner) → P2 (site: fence و ویجت، خاموش) → P3 (backend) → P4 (سرور و DNS، با مالک)
→ P5 (روشن‌کردن) → P6 (courses: checker) → P7 (courses: pilot) → P8 (سنجش و تصمیم)
```

P3 باید **deploy** شده باشد قبل از P7. اگر backend قرارداد جدید را نداشته باشد، `pylab` را بلوک کد ساده می‌بیند و فیلدهای انگلیسی را از فارسی پر نمی‌کند.

قبل از شروع، در هر سه ریپو `git fetch` کن و branch را از `origin/main` بساز. نسخه‌های محلی عقب هستند یا روی branch دیگری‌اند.

---

## P1 — Runner ایزوله (ریپوی public-site)

**فایل‌های جدید:** `lab/index.html`، `lab/host.js`، `lab/worker.mjs`، `scripts/build-lab.mjs`، `scripts/serve-lab.mjs`، `tests/e2e/pylab-runner.e2e.ts`، `playwright.lab.config.ts`
**تغییر:** `package.json`

۱. `npm install --save-exact --save-dev pyodide@314.0.8`

۲. `scripts/build-lab.mjs`:

```js
import { cpSync, mkdirSync, readFileSync } from 'node:fs'
const VERSION = JSON.parse(readFileSync('node_modules/pyodide/package.json', 'utf8')).version
const FILES = ['pyodide.mjs', 'pyodide.asm.mjs', 'pyodide.asm.wasm', 'python_stdlib.zip', 'pyodide-lock.json']
const out = 'dist/_lab'
const vendor = `${out}/vendor/pyodide/${VERSION}`
mkdirSync(vendor, { recursive: true })
for (const f of ['index.html', 'host.js', 'worker.mjs']) cpSync(`lab/${f}`, `${out}/${f}`)
for (const f of FILES) cpSync(`node_modules/pyodide/${f}`, `${vendor}/${f}`) // throws if missing
```

اگر نسخه در `worker.mjs` ثابت نوشته شده، اسکریپت باید برابری آن با `VERSION` را بررسی کند و در صورت اختلاف fail شود.

۳. `package.json`: `"build": "astro build && npm run build:widgets && node scripts/build-lab.mjs"` و `"test:lab": "playwright test -c playwright.lab.config.ts"`.

۴. `lab/index.html`: صفحهٔ خالی با `<meta name="robots" content="noindex">` و `<script type="module" src="./host.js">`. هیچ اسکریپت inline.

۵. `lab/worker.mjs`:

```js
import { loadPyodide } from './vendor/pyodide/314.0.8/pyodide.mjs'
const ready = loadPyodide() // indexURL defaults to the folder of pyodide.mjs
self.onmessage = async ({ data: { id, code } }) => {
  let py
  try { py = await ready } catch (e) { return self.postMessage({ type: 'fatal', id, text: String(e) }) }
  const write = (stream) => ({ batched: (text) => self.postMessage({ type: 'out', id, stream, text: text + '\n' }) })
  py.setStdout(write('stdout'))
  py.setStderr(write('stderr'))
  self.postMessage({ type: 'running', id })
  const globals = py.globals.get('dict')()
  let ok = true
  try {
    await py.runPythonAsync(code, { globals })
  } catch (e) {
    ok = false
    self.postMessage({ type: 'out', id, stream: 'stderr', text: String(e.message ?? e) })
  } finally {
    globals.destroy()
  }
  self.postMessage({ type: 'done', id, ok })
}
```

۶. `lab/host.js` — مالک worker. الزامات:

- والد مجاز: `https://tahamohamadi.ir`؛ و فقط وقتی `location.hostname` برابر `127.0.0.1` یا `localhost` است، هر origin با همین دو hostname (برای تست محلی).
- پیام فقط وقتی پذیرفته شود که `event.source === window.parent` و `isAllowed(event.origin)` و `data.v === 1`.
- worker تنبل ساخته شود: `new Worker('./worker.mjs', { type: 'module' })`.
- تایمر `timeoutMs` از پیام `running` شروع شود، نه هنگام دانلود.
- `stop`، timeout و `onerror`: `worker.terminate()`، `worker = null`، ارسال `stopped` با reason درست. اجرای بعدی worker تازه می‌سازد.
- هم‌زمان فقط یک اجرا. `run` دوم هنگام اجرا نادیده گرفته شود.
- جمع طول خروجی تا 65536؛ بعد از آن دور ریخته شود و `truncated: true`.
- `timeoutMs` به بازهٔ 1000 تا 30000 محدود شود.
- در پاسخ به `ping` پیام `ready` به `event.origin` فرستاده شود. پاسخ‌ها همیشه به همان origin اعتبارسنجی‌شده می‌روند.
- ترجمهٔ پیام‌های worker: قبل از ارسال کار `status/loading`؛ `running` → `status/running`؛ `fatal` → `stopped/crash`؛ به `done` فیلدهای `ms` و `truncated` اضافه شود.

۷. `scripts/serve-lab.mjs`: سرور استاتیک Node بدون وابستگی روی `127.0.0.1:4322` از `dist/_lab`، با MIME درست (`.mjs` و `.js` → `text/javascript`، `.wasm` → `application/wasm`) و **همان هدر CSP پروداکشن** (بخش P4)، با این تفاوت که `frame-ancestors` شامل origin صفحهٔ تست است.

۸. تست (اول بنویس و شکست آن را ببین). صفحهٔ والد تست را خود تست روی پورت دیگری سرو کند. سناریوها:

1. `print(1+1)` → خروجی `2`، `done.ok === true`
2. خطای نحوی → متن `SyntaxError` در stderr، `ok === false`
3. `while True: pass` با timeout دو ثانیه → `stopped/timeout`، و اجرای بعدی موفق
4. `stop` هنگام حلقه → `stopped/user`
5. چاپ بیش از سقف → `truncated === true`
6. `import js; js.fetch('https://example.com')` با await → خطا (CSP)
7. پیام از origin غیرمجاز → هیچ پاسخی

**راستی‌آزمایی:** `npm run build`، `npm run test:lab`، `npm run lint`، `npm run format:check`، `npm run validate:seo` (اگر `_lab/index.html` را خطا گرفت، فقط همان مسیر را مستثنا کن).

**نکتهٔ CSP:** هدف `script-src 'self' 'wasm-unsafe-eval'` است. مستندات Pyodide دربارهٔ CSP چیزی نمی‌گوید. اگر تست ۱ به‌خاطر eval شکست خورد، متن خطای کنسول را گزارش کن؛ افزودن `'unsafe-eval'` فقط روی origin ایزوله و با ذکر در PR مجاز است.

## P2 — fence و ویجت (public-site، با flag خاموش)

| فایل | تغییر |
|---|---|
| `src/learning/registry.ts` | یک entry در `FENCES`: `name: 'pylab'`، `element: 'lx-pylab'`، `translatable: ['title','caption']`، snippet معتبر با `id`، `title`، `code`، `output` |
| `contracts/lx-widgets.schema.json` | با `npm run contracts:widgets` ساخته شود، دستی ویرایش نشود |
| `src/lib/learning/lmd.ts` | `'pylab'` در آرایهٔ `fence()`، متد `pylab()`، شاخهٔ مربوط **قبل از** `return` پایانی conceptmap |
| `src/lib/learning/strings.ts` | رشته‌های fa و en (پایین) |
| `src/learning/reader.ts` | `'lx-pylab': () => import('./widgets/pylab')` در `loaders` |
| `src/learning/widgets/pylab.ts` | جدید |
| `src/learning/widgets/pylab-model.ts` و `.test.ts` | منطق خالص: اعتبارسنجی پیام و ماشین حالت |
| `src/styles/learning.css` | کلاس‌های `.lx-pylab*` با tokenهای موجود |

خروجی compiler (بدون JavaScript هم کامل خوانده شود). الگوی `derive()` در همان فایل را دنبال کن:

```ts
private pylab(node: MdNode, raw: Record<string, unknown>): string {
  const text = (k: string) => (typeof raw?.[k] === 'string' ? (raw[k] as string) : '')
  const [id, title, code, output] = [text('id'), text('title'), text('code'), text('output')]
  if (!id || !title || !code || !output) {
    this.issue(node, 'pylab-missing-field', 'pylab needs id, title, code and output')
    return ''
  }
  this.widgets.add('pylab')
  const t = this.t
  const timeout = Number.isInteger(raw.timeout) ? (raw.timeout as number) : 10
  return (
    `<lx-pylab class="lx-pylab" id="lx-${esc(id)}" data-timeout="${timeout}">` +
    `<p class="lx-pylab__title">${this.inline(title)}</p>` +
    `<pre class="lx-pylab__code" dir="ltr"><code>${esc(code)}</code></pre>` +
    `<p class="lx-pylab__label">${esc(t.pylabExpected)}</p>` +
    `<pre class="lx-pylab__expected" dir="ltr">${esc(output)}</pre>` +
    (raw.caption ? `<p class="lx-pylab__caption">${this.inline(text('caption'))}</p>` : '') +
    `</lx-pylab>`
  )
}
```

رشته‌ها (کلید: فارسی / انگلیسی): `pylabRun` اجرا / Run · `pylabStop` توقف / Stop · `pylabReset` کد اولیه / Reset code · `pylabExpected` خروجی مرجع / Reference output · `pylabOutput` خروجی / Output · `pylabLoading` در حال دریافت پایتون (بار اول طول می‌کشد) / Downloading Python (slow the first time) · `pylabRunning` در حال اجرا / Running · `pylabTimeout` زمان اجرا تمام شد / Time limit reached · `pylabStopped` متوقف شد / Stopped · `pylabFailed` اجرا ممکن نشد؛ کد و خروجی مرجع در دسترس است / Could not run; the code and reference output are still here.

بررسی کن رشته‌های سمت مرورگر (`#lx-strings`) چطور انتخاب می‌شوند (`LessonDetailContent.astro` و `lmd-entry.ts`) و کلیدهای جدید را اضافه کن؛ سپس `npm run contracts:copy`.

رفتار `widgets/pylab.ts`:

- `const ORIGIN = import.meta.env.PUBLIC_LAB_ORIGIN ?? ''`. اگر خالی است، هیچ کاری نکن.
- اگر `WebAssembly` یا `Worker` وجود ندارد، هیچ کاری نکن.
- `<pre>` کد را با `<textarea dir="ltr" spellcheck="false">` جایگزین کن، با `aria-label` برابر عنوان. کلید Tab را نگیر (دسترس‌پذیری). Ctrl/⌘+Enter = اجرا.
- دکمه‌ها: اجرا، توقف (فقط هنگام اجرا)، کد اولیه. وضعیت در عنصر `aria-live="polite"`. ناحیهٔ خروجی `<pre>` جدا.
- iframe در اولین «اجرا» ساخته شود، یکی برای کل صفحه: `hidden`، `sandbox="allow-scripts allow-same-origin"`، `src = ORIGIN + '/index.html'`. در رویداد `load` آن `ping` بفرست و تا `ready` صبر کن؛ بعد از ۳۰ ثانیه بدون `ready` → `pylabFailed` و حذف iframe.
- هنگام اجرای یک آزمایشگاه، دکمهٔ اجرای بقیه غیرفعال شود.
- در `astro:before-swap` یا خروج از صفحه کار خاصی لازم نیست؛ حذف iframe worker را هم از بین می‌برد.

`src/env.d.ts` و `env.schema` در `astro.config.mjs` را برای `PUBLIC_LAB_ORIGIN` (client، public، optional، پیش‌فرض `''`) به‌روزرسانی کن.

**راستی‌آزمایی:** `npm test` (شامل `registry.test.ts`)، `npm run contracts:widgets -- --check`، `npm run lint`، `npm run build`. سپس با `PUBLIC_LAB_ORIGIN=http://127.0.0.1:4322` و `node scripts/serve-lab.mjs` یک درس نمونه را در مرورگر امتحان کن: fa و en، روشن و تاریک، عرض 375px. اسکرین‌شات ضمیمه کن. کد و خروجی باید در صفحهٔ فارسی چپ‌به‌راست باشند.

## P3 — بک‌اند (ریپوی Back-End)

اول تست‌ها را در `tests/test_learning_pylab.py` بنویس.

۱. `apps/composition/contracts/lx-widgets.schema.json` را بدون تغییر از public-site کپی کن.

۲. `apps/composition/lmd.py`: تابع زیر را اضافه کن و `elif info == "pylab":` را **قبل از** `else` پایانی بگذار (وگرنه به `_check_conceptmap` می‌رود).

```python
def _check_pylab(data, line: int, ids: dict[str, int], issues: list[LmdIssue]) -> None:
    if not isinstance(data, dict):
        issues.append(LmdIssue(line, "yaml-error", "pylab must be a mapping"))
        return
    for key in ("id", "title", "code", "output"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            issues.append(LmdIssue(line, "pylab-missing-field", f"pylab needs '{key}'"))
    for key in ("code", "output"):
        if isinstance(data.get(key), str) and len(data[key]) > 4000:
            issues.append(LmdIssue(line, "pylab-too-long", f"'{key}' is at most 4000 characters"))
    timeout = data.get("timeout", 10)
    if type(timeout) is not int or not 1 <= timeout <= 30:
        issues.append(LmdIssue(line, "pylab-bad-timeout", "'timeout' is 1-30 seconds"))
    _register_id(data.get("id"), line, ids, issues)
```

۳. `apps/composition/lmd_bundle.py`:

- `"pylab"` را به `DATA_FENCES` اضافه کن.
- در `_fence_key` و `fence_ids`، `pylab` را کنار `quiz`/`derive` بگذار.
- `PYLAB_TRANSLATABLE = frozenset({"title", "caption"})` و در نگاشت `merge_neutral` اضافه کن.
- **ریسک اصلی:** `_dump` رشتهٔ چندخطی را تک‌خطی و quoted می‌نویسد و compiler سایت از کتابخانهٔ YAML دیگری (JS) استفاده می‌کند. فقط برای `pylab` با block style (`|`) بنویس:

```python
class _BlockDumper(yaml.SafeDumper):
    pass


_BlockDumper.add_representer(
    str,
    lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s, style="|" if "\n" in s else None),
)


def _dump_pylab(data) -> str:
    return yaml.dump(data, Dumper=_BlockDumper, allow_unicode=True, sort_keys=False,
                     default_flow_style=False, width=4096).rstrip("\n")
```

رفتار `_dump` برای fenceهای دیگر **تغییر نکند**، وگرنه متن درس‌های منتشرشده در همگام‌سازی بعدی عوض می‌شود.

تست‌ها: fence معتبر؛ هر فیلد گمشده؛ timeout برابر 0، 31 و `true`؛ id تکراری؛ ادغام انگلیسی `code` و `output` را از فارسی می‌گیرد و تورفتگی و خط خالی کد دقیقاً حفظ می‌شود؛ `title` انگلیسی می‌ماند؛ نبودن fence در انگلیسی → `FENCE_SEQ`.

علاوه بر این، خروجی ادغام‌شدهٔ یک نمونه با خط تو‌رفته و خط خالی را با پارسر JS (`yaml` در public-site) هم بخوان و برابری `code` را بررسی کن.

**راستی‌آزمایی:** `uv run pytest`، `uv run ruff check .`. سپس PR، merge و **Deploy backend and admin** (با اجازهٔ مالک).

## P4 — زیردامنه (نیازمند مالک؛ مدل اجراکننده بدون اجازهٔ صریح دست نزند)

۱. مالک: رکورد `A` برای `lab` → `45.195.250.145`، **DNS only** (نه proxied). این رکورد الان وجود ندارد. چون سایت HSTS با `includeSubDomains` دارد، TLS از اول لازم است.

۲. PR در public-site، فایل `deploy/nginx-public.conf`:

- در server block فعلی: `location /_lab/ { return 404; }` — **بدون این، runner روی origin اصلی هم باز می‌شود.**
- server block دوم:

```nginx
server {
  listen 8080;
  server_name lab.tahamohamadi.ir;
  root /usr/share/nginx/html/_lab;
  index index.html;
  absolute_redirect off;

  gzip on;
  gzip_types text/javascript application/javascript application/wasm application/json;

  location /vendor/ {
    include /etc/nginx/conf.d/lab-headers.inc;
    add_header Cache-Control "public, max-age=31536000, immutable" always;
    try_files $uri =404;
  }
  location / {
    include /etc/nginx/conf.d/lab-headers.inc;
    add_header Cache-Control "no-cache" always;
    try_files $uri $uri/ =404;
  }
}
```

`lab-headers.inc` شامل:

```nginx
add_header Content-Security-Policy "default-src 'none'; script-src 'self' 'wasm-unsafe-eval'; worker-src 'self'; connect-src 'self'; frame-ancestors https://tahamohamadi.ir; base-uri 'none'; form-action 'none'" always;
add_header X-Content-Type-Options "nosniff" always;
add_header Referrer-Policy "no-referrer" always;
```

**هشدار:** workflow پروداکشن فقط `default.conf` را به volume `prod_edge_deny` کپی می‌کند، و آن volume روی `/etc/nginx/conf.d` mount است. پس باید `lab-headers.inc` را هم در `Dockerfile.prod` کپی کنی و مرحلهٔ `3b` در `.github/workflows/deploy-production.yml` را (هم `nginx -t` و هم کپی) برای این فایل گسترش دهی.

`.mjs` باید با MIME جاوااسکریپت برگردد؛ اگر nginx این‌طور نبود، یک `location ~ \.mjs$` با `types {}` و `default_type text/javascript` اضافه کن (همراه همان include).

۳. Caddy روی سرور (در ریپوها نیست): اول فقط بخوان و محل Caddyfile فعال و نام upstream سرویس web (`taha-prod-web:8080`) را تأیید کن. سپس با اجازهٔ مالک و بعد از backup:

```caddy
lab.tahamohamadi.ir {
    reverse_proxy taha-prod-web:8080
}
```

هدرهای امنیتی دامنهٔ اصلی (مثل `X-Frame-Options: DENY`) را **import نکن**. `caddy validate` و بعد reload. همچنین هدر `Content-Security-Policy-Report-Only` دامنهٔ اصلی `frame-src 'self'` دارد؛ `https://lab.tahamohamadi.ir` را به `frame-src` اضافه کن.

**راستی‌آزمایی:**

```powershell
curl.exe -sI https://lab.tahamohamadi.ir/index.html
```

```powershell
curl.exe -sI https://lab.tahamohamadi.ir/vendor/pyodide/314.0.8/pyodide.asm.wasm
```

```powershell
curl.exe -sI https://tahamohamadi.ir/_lab/index.html
```

انتظار: اولی 200 با CSP بالا و بدون `X-Frame-Options`؛ دومی `Content-Type: application/wasm`؛ سومی 404. همچنین `Set-Cookie` در هیچ پاسخ lab نباشد و `lab.tahamohamadi.ir` در `ALLOWED_HOSTS` سرور نباشد.

## P5 — روشن‌کردن (public-site)

- `deploy/Dockerfile.prod`: `ARG PUBLIC_LAB_ORIGIN=` و افزودن آن به `ENV`.
- `deploy-production.yml`: `--build-arg PUBLIC_LAB_ORIGIN=https://lab.tahamohamadi.ir`.
- در build مربوط به `lx-widgets` (پیش‌نمایش ادمین) متغیر تعریف نمی‌شود؛ ادمین نمایش ثابت می‌بیند. این رفتار مطلوب است.
- **Rollback:** حذف همین build-arg و deploy دوباره.

## P6 — بررسی در ریپوی درس‌ها

- `scripts/lmdkit.py`: `"pylab"` به `ID_FENCES`؛ و بررسی وجود `title`، `code`، `output` و بازهٔ `timeout` در نیمهٔ فارسی.
- `scripts/check_pylab.py` (جدید): همهٔ fenceهای `pylab` نیمهٔ فارسی در `courses/` را با `subprocess.run([sys.executable, "-I", "-c", code], timeout=...)` اجرا کند و `stdout.strip()` را با `output.strip()` مقایسه کند. عددهای اعشاری در کد با `round` یا قالب ثابت چاپ شوند.
- `.github/workflows/check.yml`: یک step برای آن. (این workflow secret ندارد؛ آن را به workflow دارای secret اضافه نکن.)
- `AUTHORING.md`: بخش `pylab` با جدول بخش ۲.۱. `PROMPT.md` فعلاً تغییر نکند تا آزمایش تأیید شود.
- تست: `python -m unittest discover -s scripts -p "test_*.py"`.

## P7 — Pilot

فایل `courses/elementary-linear-algebra/chapters/10-supp-fitting.lmd`، درس `least-squares-with-qr`. بعد از بخش «مثال حل‌شده» در **هر دو** زبان یک fence با `id` یکسان اضافه کن. `##` جدید نساز. منبع کد: `laboratories/examples/least-squares/main.py`.

```yaml
id: ls-qr-lab
title: "…"
timeout: 5
code: |
  x = [0, 1, 2]
  y = [1, 3, 5]

  mx, my = sum(x) / len(x), sum(y) / len(y)
  slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
  intercept = my - slope * mx
  residuals = [b - (intercept + slope * a) for a, b in zip(x, y)]

  print("slope", round(slope, 4))
  print("intercept", round(intercept, 4))
  print("SSE", round(sum(r * r for r in residuals), 4))
output: |
  slope 2.0
  intercept 1.0
  SSE 0.0
caption: "…"
```

داده و نمادگذاری را با مثال همان درس هماهنگ کن؛ اگر مثال داده‌های دیگری دارد، همان‌ها را بگذار و `output` را از اجرای واقعی بگیر. کپشن باید یک پرسش پیش‌بینی بدهد (مثلاً: «قبل از اجرا حدس بزن با تغییر آخرین y به ۷، SSE صفر می‌ماند یا نه»). متن فارسی طبق `AUTHORING.md`.

**ترتیب:** PR → dry run در `sync to site` سبز → merge. درس منتشرشده است، پس متن جدید **بلافاصله** زنده می‌شود؛ merge فقط با اجازهٔ مالک.

## P8 — سنجش و تصمیم (دروازهٔ ادامه)

مالک از اینترنت داخل ایران، بدون VPN، روی دسکتاپ و یک گوشی:

| سنجه | دسکتاپ | گوشی |
|---|---|---|
| حجم منتقل‌شده در اولین اجرا (DevTools، زیرمبنای lab) | | |
| زمان از کلیک تا اولین خروجی (cold) | | |
| زمان بارگذاری دوم صفحه (warm) | | |
| درخواست شکست‌خورده یا متوقف‌شده | | |
| صفحه هنگام `while True` پاسخ‌گو ماند؟ | | |

معیار پیشنهادی (مالک تأیید یا عوض کند): cold زیر ۳۰ ثانیه، warm زیر ۵ ثانیه، بدون درخواست متوقف‌شده. اگر برقرار نشد، مرحلهٔ ۲ (NumPy که حجم را بیشتر می‌کند) شروع نشود.

نتایج در `PROJECT-STATUS.md` §7 ثبت شود.

## ۴. چیزهایی که هنوز تأیید نشده

- محل و محتوای Caddyfile روی سرور و فضای آزاد دیسک.
- کافی بودن `'wasm-unsafe-eval'` برای Pyodide (در P1 معلوم می‌شود).
- حجم و زمان بارگذاری واقعی (P8). بستهٔ npm نسخهٔ `314.0.8` حدود 13.9MB باز‌شده است؛ حجم انتقال فشرده اندازه‌گیری نشده.
- رفتار ادغام YAML چندخطی بین Python و JS (تست P3).
