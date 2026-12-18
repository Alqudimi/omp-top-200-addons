# أقوى 200 إضافة لـ Oh My Pi — موقع الدليل

[![Deploy to GitHub Pages](https://github.com/Alqudimi/omp-top-200-addons/actions/workflows/pages.yml/badge.svg)](https://github.com/Alqudimi/omp-top-200-addons/actions/workflows/pages.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **الموقع المباشر:** https://alqudimi.github.io/omp-top-200-addons/

موقع ثابت بالكامل (HTML + CSS + JavaScript خالص، بلا أي مكتبات أو أدوات بناء) يقدّم أقوى 200 إضافة لوكيل البرمجة **Oh My Pi (omp)**، مرتبة بالتحميلات الشهرية الحقيقية من سجل npm بتاريخ 18 ديسمبر 2026. الواجهة عربية (RTL) بثيم داكن.

## النشر على GitHub Pages (تلقائي)

الموقع يُنشر تلقائياً عبر GitHub Actions عند كل دفعة (push) إلى فرع `main`:

- سير العمل: `.github/workflows/pages.yml` — يجهّز الملفات الثابتة فقط (`index.html` + `404.html` + `addon/` + `assets/`) في مجلد `_site/` مؤقت، ثم يرفعها كأداة GitHub Pages.
- لا يُنشر مجلد `_dev/` (مصادر التوليد) ولا ملفات المستودع الداخلية إلى الموقع.
- الرابط النهائي: https://alqudimi.github.io/omp-top-200-addons/
- يمكن أيضاً تشغيل النشر يدوياً من تبويب Actions ← *Deploy static site to GitHub Pages* ← *Run workflow*.

للنشر اليدوي من جهازك (بدون Actions): فعّل Pages من إعدادات المستودع ← Pages ← Source: *GitHub Actions*، ثم ادفع إلى `main` وانتظر اكتمال سير العمل.

## بنية الموقع

```
├── index.html          ← الصفحة الرئيسية: نبذة OmO + الدليل (بحث/فئات/فرز/مفضلة)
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
├── .github/workflows/pages.yml  ← نشر تلقائي إلى GitHub Pages عند كل push إلى main
├── LICENSE             ← رخصة MIT
├── .gitignore / .nojekyll
├── CONTRIBUTING.md / SECURITY.md
├── README.md           ← هذا الملف
└── _dev/
    ├── packages.json   ← مصدر البيانات الكامل (الحقول المترجمة والفئات)
    └── build.py        ← المولد (يعيد توليد الموقع من packages.json)
```

## كيف تضيف إضافة جديدة (طريقتان)

**الطريقة اليدوية (دون أدوات):**
1. افتح `assets/js/data.js` وأضف كائناً جديداً في نهاية `window.PACKAGES` بنفس الحقول (انسخ آخر عنصر وعدّله).
2. انسخ أقرب ملف من `addon/` باسم جديد يطابق `slug`، وعدّل حقوله (الاسم والوصف والأوامر والفئة).

**الطريقة الأسرع (إعادة توليد — تتطلب Python 3 فقط):**
1. افتح `_dev/packages.json` وأضف عنصراً جديداً بنفس البنية (الترجمة العربية في `desc_ar` والفئة في `cat`).
2. من جذر الموقع شغّل: `python3 _dev/build.py` — يعيد توليد الفهرس وصفحات التفاصيل والأصول كلها تلقائياً.

## ملفات الصيانة حسب الجزء

| تريد تغيير… | افتح… |
| --- | --- |
| بطاقة أو بيانات | `assets/js/data.js` |
| المظهر/الألوان | `assets/css/style.css` (متغيرات الألوان أعلى الملف) |
| سلوك البحث/الفرز | `assets/js/app.js` |
| نصوص صفحة التفاصيل | قالب `DETAIL_TMPL` داخل `_dev/build.py` |
| نبذة oh-my-pi | قالب `INDEX_TMPL` داخل `_dev/build.py` |

## حقول بيانات كل إضافة (data.js / packages.json)

`id` المعرف · `name` اسم الحزمة · `slug` ملف الصفحة · `type` النوع (extension/skill/theme/prompt/package) · `cat` رمز الفئة · `tags` الوسوم · `downloads` رقم التحميلات · `dl` صيغة مختصرة · `desc_ar` الوصف العربي · `desc_en` الوصف الأصلي · `publisher` الناشر · `install` أمر التثبيت · `rank` الترتيب.

## مصادر البيانات

- فهرس حزم pi.dev الرسمي (5,669 حزمة): https://pi.dev/packages
- سجل npm (الوسم `pi-package` — منظومة حزم Pi): https://www.npmjs.com
- مستودع oh-my-pi: https://github.com/can1357/oh-my-pi · الموقع: https://omp.sh

أوامر مرجعية: `omp plugin install <حزمة>` (توثيق oh-my-pi) · `pi install npm:<حزمة>` (توثيق pi.dev) · التثبيت السريع: `curl -fsSL https://omp.sh/install | sh`.
