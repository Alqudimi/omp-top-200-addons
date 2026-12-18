# الدليل التقني الكامل للمطورين — بنية المشروع والتعديل والنشر

> **English summary:** Complete developer guide: repo structure, the dual-mode Python generator (_dev/build.py), regenerating the static site from _dev/packages.json, adding/updating a package (full JSON schema), local preview, link/validation checks (scripts/validate_docs.py), CI validator workflow, and GitHub Pages deployment mechanics and pitfalls.

## 1. نظرة معمارية في 30 ثانية

الموقع **ثابت بالكامل** (Static): HTML + CSS + JavaScript خالص، صفر مكتبات خارجية، صفر أدوات بناء (لا npm build، لا bundler). تُولَّد الصفحات مرة واحدة من ملف بيانات JSON عبر سكربت Python، ثم تُرفع الملفات الجاهزة كما هي إلى GitHub Pages.

```
المصدر الحقيقي للبيانات:  _dev/packages.json (200 عنصر)
المولّد:                  _dev/build.py + _dev/gen/{css,js}.py
الناتج المنشور:           index.html + addon/*.html (200) + assets/{css,js}
النشر:                    GitHub Actions (.github/workflows/pages.yml)
```

## 2. شجرة المشروع الكاملة

```
├── index.html                 الصفحة الرئيسية (مُولَّدة — لا تعدّل يدوياً إلا بوعي)
├── 404.html                   صفحة خطأ مخصصة (يدوية، تعتمد نفس الثيم)
├── addon/                     200 صفحة تفاصيل (مُولَّدة من DETAIL_TMPL)
├── assets/
│   ├── favicon.svg, og-image.svg
│   ├── css/style.css          (مُولَّد من _dev/gen/css.py)
│   └── js/
│       ├── data.js            window.PACKAGES (مُولَّد من packages.json)
│       ├── app.js             منطق الرئيسية (مُولَّد من _dev/gen/js.py)
│       └── detail.js          منطق التفاصيل (مُولَّد من _dev/gen/js.py)
├── _dev/
│   ├── packages.json          ← مصدر الحقيقة للبيانات (عدّل هنا)
│   ├── build.py               المولّد (ثنائي الوضع — انظر القسم 3)
│   └── gen/css.py, gen/js.py  نصوص CSS/JS الخام للمولّد
├── docs/                      مركز التوثيق (هذا المجلد — انظر docs/INDEX.md)
├── scripts/validate_docs.py   فحص شامل: بيانات + روابط + خرائط موقع
├── llms.txt / robots.txt / sitemap.xml
├── .github/workflows/pages.yml     نشر GitHub Pages
├── .github/workflows/validate.yml  فحص CI (بيانات وروابط) عند كل push/PR
├── .github/ISSUE_TEMPLATE/         قوالب بلاغ الأخطاء والميزات
├── .github/PULL_REQUEST_TEMPLATE.md
├── README.md / CONTRIBUTING.md / SECURITY.md / CODE_OF_CONDUCT.md / CHANGELOG.md / LICENSE
└── .nojekyll                  يعطّل Jekyll على Pages (الملفات تُخدم كما هي)
```

## 3. المولّد `_dev/build.py` — ثنائي الوضع (انتبه!)

السكربت يعمل في **وضعين** بحسب موقعه:

| الوضع | الشرط | يقرأ | يكتب |
| --- | --- | --- | --- |
| إعادة التوليد داخل الموقع | السكربت داخل مجلد `_dev/` وبجواره `packages.json` | `_dev/packages.json` | جذر الموقع (`index.html`, `addon/`, `assets/`) |
| البناء المستقل | أي موقع آخر | `npmdata/top200.json` + `packages_ar_*.py` | مجلد خرج يُمرَّر بـ `--out` أو `site_out/` |

**للمطوّر العادي في هذا المستودع:** الوضع الأول هو ما يعنيهك:

```bash
python3 _dev/build.py
```
يعيد توليد `index.html` + 200 صفحة + `assets/js/data.js` (+ CSS/JS من `gen/`). ملاحظات مهمة:
- أي تعديل يدوي على `index.html` أو `assets/` **سيضيع** عند إعادة التوليد ما لم تعكسه في قوالب `build.py` (`INDEX_TMPL`/`DETAIL_TMPL`) أو ملفات `_dev/gen/` — عدّل المصدر دائماً.
- تاريخ البناء داخل القوالب يُشتق تلقائياً.
- بعد أي إعادة توليد شغّل الفحص (القسم 6) ثم راجع الفرق بـ `git diff`.

## 4. تشغيل محلي للمعاينة

```bash
# أي خادم ثابت يكفي:
python3 -m http.server 8000
# ثم افتح: http://localhost:8000/
```

## 5. إضافة أو تحديث حزمة (المسار الكامل)

### أ) تحديث بيانات موجودة
1. عدّل عنصر الحزمة في `_dev/packages.json` (أضف/غيّر الحقول — القاموس الكامل في [DATA-REFERENCE.md](DATA-REFERENCE.md)).
2. `python3 _dev/build.py`
3. `python3 scripts/validate_docs.py`
4. معاينة محلية + `git diff` للمراجعة.

### ب) إضافة حزمة جديدة إلى القائمة
1. أضف عنصر JSON جديد بنفس الحقول الإلزامية (القسم التالي) مع `rank` مناسب وإعادة ترقيم عند الحاجة.
2. أعد التوليد — سيظهر تلقائياً: بطاقة في الفهرس (`data.js`) + صفحة `addon/<slug>.html`.
3. أعد توليد خريطة الموقع: `python3 scripts/validate_docs.py --write-sitemap` ثم تحقق.
4. حدّث عدّادات الفئات/الإحصائيات إن تغيّرت (شريط الفئات في `index.html` يُولَّد من البيانات؛ النصوص الثابتة في القوالب قد تحتاج لمسة يدوية عند تجاوز 200 — انظر ملاحظة «أكثر من 200» في الأسفل).

### الحقول الإلزامية لكل عنصر
`id`, `name`, `slug`, `type`, `typeLabel`, `badgeClass`, `cat`, `catLabel`, `tags`, `downloads`, `dl`, `desc_ar`, `desc_en`, `publisher`, `date`, `npm`, `repo`, `install`, `installPi`, `rank` — المعنى والمثال لكل حقل في [مرجع البيانات](DATA-REFERENCE.md#حقول-كل-عنصر-في-packagesjson).

### قواعد ذهبية عند الإضافة
- `slug` فريد ويطابق اسم ملف الصفحة الناتج (`addon/<slug>.html`) — أحرف صغيرة وشرطات فقط.
- `install` بصيغة `omp plugin install <name>` و`installPi` بصيغة `pi install npm:<name>`.
- الوصف العربي (`desc_ar`) أمين ومترجم عن الوصف الرسمي (`desc_en`) — لا تضخّم ولا تخترع قدرات.
- الأرقام (`downloads`) من npm الفعلية مع `dl` مختصرة صحيحة (مثال: 3400000 ← `3.4M`).
- لا روابط مطلقة (`/assets/...`) — الروابط نسبية دائماً حتى يعمل الموقع تحت مسار المشروع الفرعي على Pages.

> ملاحظة «أكثر من 200»: العنوان والأعداد الثابتة في الواجهة مكتوبة بفرضية 200؛ عند التجاوز حدّث نصوص `INDEX_TMPL` والأعداد الظاهرة في الواجهة بنفس الدفعة.

## 6. الفحص والتحقق (قبل أي رفع)

```bash
python3 scripts/validate_docs.py                 # فحص كامل (بيانات + روابط داخلية + تطابق slug/صفحات + sitemap)
python3 scripts/validate_docs.py --write-sitemap # إعادة توليد sitemap.xml ثم الفحص
```

يفحص السكربت: سلامة JSON واكتمال الحقول، تفرد `slug`/`rank`، وجود صفحة لكل slug ووجود بطاقة لكل صفحة، روابط `href/src` المحلية في `index.html` و`404.html` وكل صفحات `addon/`، روابط Markdown الداخلية في `README.md` و`docs/` وملفات الجذر، وتطابق `sitemap.xml` مع الملفات الفعلية. يخرج برمز نجاح/فشل مناسب لـ CI.

نفس الفحص يعمل تلقائياً في GitHub Actions عبر `.github/workflows/validate.yml` عند كل push وطلب سحب.

## 7. آلية النشر على GitHub Pages (مهمة لفهم ما يحدث بعد الرفع)

سير العمل `.github/workflows/pages.yml` عند كل push إلى `main` (أو تشغيل يدوي):
1. `checkout` للمستودع.
2. `configure-pages` مع `enablement: true` (يُفعّل Pages بنمط workflow إن لم يكن مفعّلاً).
3. **التجهيز:** ينسخ إلى `_site/` فقط: `index.html`, `404.html`, `robots.txt`, `sitemap.xml`, `llms.txt` + مجلدات `addon/`, `assets/`, `docs/` + `README.md`, `LICENSE`, `.nojekyll`. (مجلدا `_dev/` و`scripts/` و`.github/` لا يُنشرا أبداً.)
4. `upload-pages-artifact` يرفع `_site/` كأرتيفاكت باسم `github-pages`.
5. `deploy-pages` ينشره؛ رابط النتيجة ظاهر في صفحة الـRun (متغير `page_url`).

### فخّان معروفان (وقعا فعلاً وتم حلّهما)
1. **سباق فهرسة الأرتيفاكت:** قد يفشل نشر Run جديد جداً برسالة «Found 0 artifact(s)... No artifacts named github-pages» رغم نجاح الرفع (تأخر فهرسة لحظي). الحل: تشغيل Workflow جديد كلياً.
2. **ازدواج الأرتيفاكت عند re-run:** إعادة تشغيل Run فاشل (`rerun --failed`) تنشئ أرتيفاكت `github-pages` ثانياً فيفشل النشر برسالة «Multiple artifacts». **لا تستخدم `rerun` هنا — أعد تشغيل الـWorkflow من الصفر** (`gh workflow run pages.yml` أو من تبويب Actions).

## 8. اتفاقيات الكود

- عربي RTL في كل الواجهات؛ أسماء الحزم والوسوم تُلزم بالإنجليزية كما هي في npm.
- لا مكتبات خارجية في الواجهة إطلاقاً. أي إضافة JS/CSS يجب أن تُبنى داخل `_dev/gen/` أولاً.
- حافظ على الروابط النسبية و`../assets/...` في صفحات `addon/`.
- المفضلة تُحفظ محلياً بمفتاح `omp-addons-favs` في `localStorage` (مشترك بين `app.js` و`detail.js` — لا تغيّره في أحدهما فقط).
- التزِم بترجمة أمينة للوصف؛ الوصف الإنجليزي الأصلي يُحفظ كما هو في `desc_en`.

## 9. سير عمل Git الموصى به

```bash
git checkout -b feat/اسم-التغيير
# عدّل _dev/packages.json أو القوالب...
python3 _dev/build.py
python3 scripts/validate_docs.py --write-sitemap
git add -A && git commit -m "..."
git push origin feat/اسم-التغيير   # افتح PR — سيعمل فحص validate تلقائياً
# بعد الدمج في main: يُنشر الموقع تلقائياً ويظهر في تبويب Actions
```

تابع النشر: `gh run list --repo Alqudimi/omp-top-200-addons` و`gh run watch <id>`.

## 10. أين أغيّر ماذا؟ (خريطة سريعة)

| تريد تغيير… | عدّل… |
| --- | --- |
| بيانات/بطاقة حزمة | `_dev/packages.json` ثم أعد التوليد |
| شكل بطاقة أو صفحة تفاصيل | قوالب `INDEX_TMPL`/`DETAIL_TMPL` في `_dev/build.py` |
| ألوان/تنسيق عام | `_dev/gen/css.py` |
| سلوك بحث/تصفية/فرز/مفضلة | `_dev/gen/js.py` (دالّتا `APP_JS`/`DETAIL_JS`) |
| هذا التوثيق نفسه | ملفات `docs/*.md` مباشرة (لا توليد) |
| خريطة الموقع | `python3 scripts/validate_docs.py --write-sitemap` |
