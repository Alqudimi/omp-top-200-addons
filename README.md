# أقوى 200 إضافة لـ Oh My Pi — موقع الدليل

[![Deploy to GitHub Pages](https://github.com/Alqudimi/omp-top-200-addons/actions/workflows/pages.yml/badge.svg)](https://github.com/Alqudimi/omp-top-200-addons/actions/workflows/pages.yml)
[![Validate](https://github.com/Alqudimi/omp-top-200-addons/actions/workflows/validate.yml/badge.svg)](https://github.com/Alqudimi/omp-top-200-addons/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **الموقع المباشر:** https://alqudimi.github.io/omp-top-200-addons/
>
> **ملخص للذكاء الاصطناعي (ChatGPT / DeepSeek / Claude...):** اقرأ [`llms.txt`](llms.txt) و[دليل الوصول للذكاء الاصطناعي](docs/AI-ACCESS.md).

موقع ثابت بالكامل (HTML + CSS + JavaScript خالص، بلا أي مكتبات أو أدوات بناء) يقدّم أقوى 200 إضافة لوكيل البرمجة **Oh My Pi (omp)**، مرتبة بالتحميلات الشهرية الحقيقية من سجل npm بتاريخ 18 ديسمبر 2026 (مجموع أفضل 200: 19,810,343 تحميل شهري). الواجهة عربية (RTL) بثيم داكن، مع بحث فوري وتصفية بـ14 فئة و5 أنواع وفرز ومفضلة محفوظة محلياً، وصفحة تفاصيل كاملة لكل إضافة مع أمري التثبيت الجاهزين.

## ابدأ من هنا (كل الأدلة والشروحات)

| من أنت؟ | ابدأ بهذا الملف |
| --- | --- |
| مستخدم عادي، أول مرة تسمع بـ omp | [docs/USER-GUIDE.md](docs/USER-GUIDE.md) — دليل كامل من الصفر: التثبيت والبحث والتثبيت خطوة بخطوة |
| عندك سؤال سريع | [docs/FAQ.md](docs/FAQ.md) — الأسئلة الشائعة والأجوبة |
| واجهتك مشكلة/خطأ | [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) — كل مشكلة وحلها |
| مطوّر يريد تعديل الموقع أو إضافة حزمة | [docs/DEVELOPER-GUIDE.md](docs/DEVELOPER-GUIDE.md) — المولّد والبنية والفحص والنشر |
| تريد فهم البيانات (الحقول/الفئات/المنهجية) | [docs/DATA-REFERENCE.md](docs/DATA-REFERENCE.md) |
| نموذج ذكاء اصطناعي يلخّص/يجيب عن المشروع | [docs/AI-ACCESS.md](docs/AI-ACCESS.md) + [llms.txt](llms.txt) |
| الظهور في Google ومحركات الإجابة (SEO) | [docs/SEO.md](docs/SEO.md) |
| رفع/نشر المشروع على GitHub Pages | [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) |
| طلب مساعدة أو إبلاغ عن مشكلة | [docs/SUPPORT.md](docs/SUPPORT.md) |
| **الفهرس الكلي لكل ما سبق** | **[docs/INDEX.md](docs/INDEX.md)** |

## تثبيت Oh My Pi والإضافات (الأوامر الأساسية)

```bash
# تثبيت Oh My Pi نفسه — اختر واحدة (macOS/Linux):
curl -fsSL https://omp.sh/install | sh
# بدائل: bun install -g @oh-my-pi/pi-coding-agent  |  brew install can1357/tap/omp
# Windows (PowerShell): irm https://omp.sh/install.ps1 | iex

# تثبيت أي إضافة من هذا الدليل (من صفحة الإضافة):
omp plugin install <اسم-الحزمة>
# بديل Pi الكلاسيكي: pi install npm:<اسم-الحزمة>
```

## النشر على GitHub Pages (تلقائي)

الموقع يُنشر تلقائياً عبر GitHub Actions عند كل دفعة (push) إلى فرع `main`:

- سير العمل الرئيسي: `.github/workflows/pages.yml` — يجهّز الملفات الثابتة فقط (`index.html` + `404.html` + `robots.txt` + `sitemap.xml` + `llms.txt` + `addon/` + `assets/` + `docs/`) في مجلد `_site/` مؤقت، ثم يرفعها كأداة GitHub Pages.
- سير فحص منفصل: `.github/workflows/validate.yml` يشغّل `scripts/validate_docs.py` عند كل push/PR (بيانات وروابط وخريطة موقع).
- لا يُنشر مجلدا `_dev/` و`scripts/` ولا ملفات `.github/` الداخلية إلى الموقع.
- الرابط النهائي: https://alqudimi.github.io/omp-top-200-addons/
- التفصيل الكامل والمزالق المعروفة (سباق/ازدواج الأرتيفاكت): [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

## بنية المشروع

```
├── index.html          ← الصفحة الرئيسية: نبذة omp + الدليل (بحث/فئات/فرز/مفضلة) + JSON-LD
├── 404.html            ← صفحة الخطأ المخصصة (404) على GitHub Pages
├── addon/              ← 200 صفحة تفاصيل ثابتة (صفحة لكل إضافة)
├── assets/
│   ├── favicon.svg     ← أيقونة الموقع
│   ├── og-image.svg    ← صورة المشاركة الاجتماعية (1200×630)
│   ├── css/style.css   ← كل التنسيقات (ثيم داكن، RTL، متجاوب)
│   └── js/
│       ├── data.js     ← بيانات البطاقات (الإضافات الـ200)
│       ├── app.js      ← منطق الصفحة الرئيسية (بحث/تصفية/فرز/مفضلة/نسخ)
│       └── detail.js   ← منطق صفحات التفاصيل (نسخ الأمر، مفضلة، عودة لأعلى)
├── docs/               ← مركز التوثيق الكامل (انظر docs/INDEX.md)
├── scripts/validate_docs.py  ← فحص شامل: بيانات + روابط + sitemap
├── llms.txt / robots.txt / sitemap.xml  ← ملفات AI/SEO
├── .github/workflows/pages.yml + validate.yml  ← النشر والفحص التلقائيان
├── .github/ISSUE_TEMPLATE/ + PULL_REQUEST_TEMPLATE.md + dependabot.yml
├── LICENSE (MIT) / .gitignore / .nojekyll
├── CONTRIBUTING.md / SECURITY.md / CODE_OF_CONDUCT.md / CHANGELOG.md
├── README.md           ← هذا الملف
└── _dev/
    ├── packages.json   ← مصدر البيانات الكامل (الحقول المترجمة والفئات)
    ├── build.py        ← المولّد (يعيد توليد الموقع من packages.json)
    └── gen/css.py, gen/js.py
```

## كيف تضيف أو تحدّث حزمة؟

الطريقة القياسية (تتطلب Python 3 فقط):
1. عدّل `_dev/packages.json` (الحقول الكاملة موثقة في [DATA-REFERENCE.md](docs/DATA-REFERENCE.md)) — الوصف العربي في `desc_ar` والفئة في `cat`.
2. أعد التوليد: `python3 _dev/build.py`
3. حدّث خريطة الموقع وافحص كل شيء: `python3 scripts/validate_docs.py --write-sitemap`
4. عاين محلياً: `python3 -m http.server 8000` ثم افتح http://localhost:8000/

الطريقة اليدوية (غير موصى بها مع إعادة التوليد لاحقاً): عدّل `assets/js/data.js` وانسخ أقرب ملف من `addon/`. التفاصيل والتحذيرات في [الدليل التقني](docs/DEVELOPER-GUIDE.md).

## ملفات الصيانة حسب الجزء

| تريد تغيير… | عدّل… |
| --- | --- |
| بطاقة أو بيانات حزمة | `_dev/packages.json` ثم `python3 _dev/build.py` |
| شكل الواجهة/قوالب الصفحات | `INDEX_TMPL`/`DETAIL_TMPL` داخل `_dev/build.py` |
| الألوان/التنسيق العام | `_dev/gen/css.py` |
| سلوك البحث/الفرز/المفضلة | `_dev/gen/js.py` |
| أي توثيق | ملفات `docs/*.md` مباشرة (لا توليد) |
| خريطة الموقع | `python3 scripts/validate_docs.py --write-sitemap` |

## حقول بيانات كل إضافة (مختصرة)

`id` المعرف · `name` اسم npm · `slug` ملف الصفحة · `type`/`typeLabel`/`badgeClass` النوع · `cat`/`catLabel` الفئة · `tags` الوسوم · `downloads`/`dl` التحميلات · `desc_ar`/`desc_en` الوصفان · `publisher` الناشر · `date` آخر نشر · `npm`/`repo` الرابطان · `install`/`installPi` الأمران · `rank` الترتيب. القاموس الكامل بأمثلة: [DATA-REFERENCE.md](docs/DATA-REFERENCE.md).

## الفئات والأنواع بأرقام

14 فئة (workflow ‏33، agents ‏23، general ‏19، ui ‏18، skills ‏17، obs ‏15، ctx ‏12، providers ‏12، security ‏11، mcp ‏9، mem ‏8، web ‏8، prompts ‏8، quality ‏7) — و5 أنواع (extension ‏110، package ‏79، prompt ‏6، skill ‏4، theme ‏1). التفصيل: [DATA-REFERENCE.md](docs/DATA-REFERENCE.md).

## مصادر البيانات والروابط الرسمية

- فهرس حزم pi.dev الرسمي (5,669 حزمة وقت اللقطة): https://pi.dev/packages
- سجل npm (الوسم `pi-package`): https://www.npmjs.com
- مستودع oh-my-pi: https://github.com/can1357/oh-my-pi · الموقع: https://omp.sh
- أوامر مرجعية: `omp plugin install <حزمة>` · `pi install npm:<حزمة>` · `curl -fsSL https://omp.sh/install | sh`

## المساهمة والأمان والدعم

- المساهمة: [CONTRIBUTING.md](CONTRIBUTING.md) · الأمان: [SECURITY.md](SECURITY.md) · السلوك: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- التغييرات: [CHANGELOG.md](CHANGELOG.md) · الدعم والأسئلة: [docs/SUPPORT.md](docs/SUPPORT.md) و[docs/FAQ.md](docs/FAQ.md)
- الترخيص: MIT — انظر [LICENSE](LICENSE).

> هذا مشروع دليل مجتمعي (للمستخدم Alqudimi) وليس المنتج الرسمي لـ Oh My Pi؛ الروابط الرسمية أعلاه هي المرجع لسلوك الأداة نفسها.
