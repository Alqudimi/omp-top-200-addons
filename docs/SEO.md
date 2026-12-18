# الظهور في نتائج البحث (SEO) — ما تمّ، وكيف يُستكمل، وبصدق كامل

> **English summary:** SEO implementation log: canonical/OG/Twitter meta, JSON-LD structured data, robots.txt, a generated sitemap.xml (201 URLs), llms.txt for AI search, descriptive Arabic titles, and consistent internal linking. Honest note: no one can guarantee a #1 Google ranking — indexing and ranking are gradual and decided by search engines; the remaining manual steps (Search Console submission) are listed below.

## تنبيه صدقٍ أولاً (اقرأ قبل أي توقع)
لا يوجد شخص أو أداة تستطيع **ضمان** «الأول في نتائج بحث Google». ما يمكن فعله باحتراف هو: جعل الموقع قابلاً للزحف والفهرسة والفهم بأعلى معايير ممكنة، ونشر إشارة الموقع لمحركات البحث، ثم إعطاء الزمن لخوارزمياتها. هذا الملف يوثّق بالضبط ما نُفّذ داخل المستودع، وما تبقّى خطوات يدوية لمالك الحساب (Google Search Console) لأنها تتطلب حساب Google الخاص بصاحب المشروع.

## 1. ما تم تنفيذه داخل الموقع والمستودع

| العنصر | التنفيذ |
| --- | --- |
| العناوين والأوصاف | عنوان عربي وصفي لكل صفحة (200 صفحة تفاصيل بعناوين مستقلة مدمجة باسم الحزمة) + `meta description` مستقل |
| الرابط القانوني Canonical | في الصفحة الرئيسية: `https://alqudimi.github.io/omp-top-200-addons/` |
| OpenGraph + Twitter | `og:title/description/url/image/locale` وبطاقة `summary_large_image` بصورة `assets/og-image.svg` (1200×630) |
| بيانات منظمة JSON-LD | كيانا `WebSite` و`ItemList` (عدد العناصر 200) داخل `index.html` وقالب التوليد |
| `robots.txt` | سماح كامل للزحف + سطر `Sitemap:` برابط خريطة الموقع |
| `sitemap.xml` | مولّدة آلياً: الصفحة الرئيسية + 200 صفحة إضافة (201 رابطاً)، تُعاد توليدها بـ `python3 scripts/validate_docs.py --write-sitemap` |
| `llms.txt` | ملخص بمعيار llms.txt لظهور منظم داخل إجابات نماذج الذكاء الاصطناعي ومحركات الإجابة (AI Overviews/Perplexity...) |
| روابط داخلية | كل صفحة تفاصيل تربط للفهرس ولإضافات ذات صلة؛ التذييل يربط التوثيق؛ روابط نسبية سليمة تحت مسار المشروع |
| الأداء التقني | موقع ثابت خالص بلا مكتبات خارجية (تحميل أسرع = عامل ترتيب أفضل) |
| أسماء ملفات وصفية | `addon/<slug>.html` بأسماء الحزم الحقيقية القابلة للبحث |

## 2. كلمات البحث المستهدفة (عربي/إنجليزي)

Primary (عربي): «إضافات Oh My Pi»، «أقوى إضافات omp»، «افضل اضافات pi coding agent»، «دليل اضافات Oh My Pi بالعربية».
Primary (English): `oh my pi addons`, `omp extensions`, `pi coding agent packages`, `top pi packages npm`.
Long-tail per-package: اسم الحزمة + `oh my pi` (مثال: `billion-context omp plugin install`) — تغطيها صفحات التفاصيل الـ200 المولّدة.

## 3. الخطوات اليدوية المتبقية لمالك الحساب (15 دقيقة) — وهي ما يحوّل الإعداد النظري إلى فهرسة فعلية

1. **Google Search Console:** افتح https://search.google.com/search-console ← أضف خاصية (Property) من نوع URL prefix بالقيمة `https://alqudimi.github.io/omp-top-200-addons/` ← أثبت الملكية بالطريقة التي يقترحها (ملف HTML في جذر المستودع أو سجل DNS لنطاقك إن كان لديك نطاق مخصص مستقبلاً).
2. **إرسال خريطة الموقع:** في Search Console ← Sitemaps ← أضف `sitemap.xml` ← Submit.
3. **طلب فهرسة الصفحة الرئيسية:** أداة فحص الرابط URL Inspection ← Inspect ← Request Indexing.
4. **Bing Webmaster Tools** (يغذي ChatGPT/Copilot جزئياً): أضف الموقع وأرسل نفس `sitemap.xml`.
5. **نشر الرابط:** ضعه في توقيعك وحساباتك وملفك الشخصي على GitHub — الروابط الخارجية الطبيعية أهم إشارة بعد الفهرسة.

## 4. الصيانة الدورية للظهور

- عند تحديث البيانات/إضافة صفحات: أعد توليد `sitemap.xml` وأعد إرساله من Search Console.
- راقب تقرير الأداء في Search Console (الاستعلامات: أي كلمات تجلب زيارات؟) ووسّع صفحات التوثيق حولها.
- حدّث لقطة التحميلات دورياً؛ التواريخ والأرقام الطازجة إشارة حداثة يقدّرها البحث والنماذج معاً.
- لا تشترِ روابط ولا تستخدم عناوين مضللة — سياسات Google تضر أكثر مما تنفع.

## 5. ما لا يدّعيه هذا المشروع
لا يملك أي ضمان ترتيب، ولا يدّعي شراكة مع Google أو OpenAI أو غيرهما. كل ما سبق ممارسات قياسية موثّقة في كود المستودع نفسه ويمكن التحقق منها سطراً بسطر.
