# سجل التغييرات (Changelog)

يتبع هذا الملف أسلوب [Keep a Changelog](https://keepachangelog.com) وترقيم الإصدارات [Semantic Versioning](https://semver.org). التواريخ بالميلادي.

## [غير مُصدَر] — Unreleased

### أُضيف (Added)
- مركز توثيق كامل في `docs/`: فهرس رئيسي (`INDEX.md`)، دليل مستخدم عادي، دليل مطوّر، مرجع بيانات، أسئلة شائعة، استكشاف أخطاء، وصول ذكاء اصطناعي، SEO، نشر، دعم.
- `llms.txt` بمعيار llms.txt لالتقاط النماذج والمحركات الإجابية للمحتوى بدقة.
- `robots.txt` و`sitemap.xml` مولّدة آلياً (الصفحة الرئيسية + 200 صفحة إضافة).
- بيانات منظمة JSON-LD (`WebSite` + `ItemList`) في الصفحة الرئيسية وقالب المولّد.
- أداة فحص `scripts/validate_docs.py` (بيانات + روابط + سايت ماب) وسير عمل CI ‏`.github/workflows/validate.yml`.
- قوالب GitHub: بلاغ خطأ، طلب ميزة/إضافة حزمة، قالب طلب سحب، و`CODE_OF_CONDUCT.md`.
- نشر مجلد `docs/` وملفات SEO/llms ضمن موقع GitHub Pages عبر تحديث سير عمل النشر.

### تغيّر (Changed)
- توسيع `README.md` و`CONTRIBUTING.md` وفهرسة كل ملفات التوثيق من الواجهة.

## [1.0.0] — 2026-12-18

### أُضيف (Added)
- موقع «أقوى 200 إضافة لـ Oh My Pi» العربي الثابت (200 بطاقة + 200 صفحة تفاصيل) ببيانات npm/pi.dev الحقيقية بتاريخ 18 ديسمبر 2026.
- بحث فوري، تصفية بـ14 فئة و5 أنواع، فرز، مفضلة محفوظة محلياً، نسخ أوامر التثبيت.
- نشر تلقائي إلى GitHub Pages عبر `.github/workflows/pages.yml`.
- `LICENSE` (MIT)، `.gitignore`، `.nojekyll`، `CONTRIBUTING.md`، `SECURITY.md`، أيقونة وصورة مشاركة اجتماعية، صفحة 404 مخصصة.
