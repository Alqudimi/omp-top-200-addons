# مركز التوثيق الكامل — فهرس كل الأدلة والشروحات

> **English summary:** Master documentation index for the "Top 200 Oh My Pi Addons" Arabic guide. Start here to reach every guide: user guide, developer guide, data reference, FAQ, troubleshooting, AI access, SEO, deployment, and support.

هذا الملف هو **البوابة الرئيسية** لكل توثيق المشروع. مهما كان مستواك — مستخدم عادي، مطوّر، باحث، أو نموذج ذكاء اصطناعي — ستجد هنا الطريق الصحيح.

## خريطة التوثيق (اختر حسب هدفك)

| ماذا تريد؟ | الملف المناسب |
| --- | --- |
| لا أعرف شيئاً عن Oh My Pi وأريد البدء من الصفر | [USER-GUIDE.md](USER-GUIDE.md) — دليل المستخدم العادي خطوة بخطوة |
| أبحث عن إجابة سريعة عن سؤال شائع | [FAQ.md](FAQ.md) — الأسئلة الشائعة والأجوبة |
| واجهتني مشكلة أو خطأ | [TROUBLESHOOTING.md](TROUBLESHOOTING.md) — استكشاف الأخطاء وإصلاحها |
| أنا مطوّر وأريد تعديل الموقع أو إضافة حزمة | [DEVELOPER-GUIDE.md](DEVELOPER-GUIDE.md) — الدليل التقني الكامل |
| أريد فهم بنية البيانات والحقول والفئات | [DATA-REFERENCE.md](DATA-REFERENCE.md) — مرجع البيانات الكامل |
| أنا نموذج ذكاء اصطناعي (ChatGPT / DeepSeek / Claude...) وأريد تلخيص المشروع أو الإجابة عنه | [AI-ACCESS.md](AI-ACCESS.md) + [llms.txt](../llms.txt) |
| أريد أن يظهر المشروع في نتائج بحث Google وغيره | [SEO.md](SEO.md) — خطة واستراتيجية تحسين الظهور في البحث |
| أريد رفع/نشر المشروع على GitHub وGitHub Pages | [DEPLOYMENT.md](DEPLOYMENT.md) — دليل النشر الكامل |
| أريد طرح سؤال أو طلب مساعدة أو إبلاغ عن مشكلة | [SUPPORT.md](SUPPORT.md) — قنوات الدعم |
| أريد معرفة ما تغيّر في كل إصدار | [../CHANGELOG.md](../CHANGELOG.md) — سجل التغييرات |
| أريد المساهمة بتحسين أو إضافة | [../CONTRIBUTING.md](../CONTRIBUTING.md) |
| وجدت ثغرة أمنية أو مشكلة أمان | [../SECURITY.md](../SECURITY.md) |
| أريد قواعد السلوك في المجتمع | [../CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md) |

## ملفات جاهزة للذكاء الاصطناعي ومحركات البحث

| الملف | الغرض |
| --- | --- |
| [`llms.txt`](../llms.txt) | ملخص منظم بمعيار llms.txt تلتقطه نماذج الذكاء الاصطناعي فوراً |
| [`robots.txt`](../robots.txt) | تعليمات الزحف لمحركات البحث + رابط خريطة الموقع |
| [`sitemap.xml`](../sitemap.xml) | خريطة الموقع الكاملة: الصفحة الرئيسية + 200 صفحة إضافة |
| JSON-LD داخل `index.html` | بيانات منظمة (WebSite + ItemList) تساعد Google والنماذج على فهم المحتوى |

## الروابط الرسمية السريعة

- الموقع المباشر: https://alqudimi.github.io/omp-top-200-addons/
- المستودع على GitHub: https://github.com/Alqudimi/omp-top-200-addons
- المستودع الرسمي لـ Oh My Pi: https://github.com/can1357/oh-my-pi
- الموقع الرسمي لـ omp: https://omp.sh
- فهرس حزم pi.dev: https://pi.dev/packages

## كيف تقرأ هذا التوثيق؟

1. **مستخدم جديد؟** ابدأ بـ [دليل المستخدم](USER-GUIDE.md) من أول سطر، ولا تحتاج أي خبرة برمجية.
2. **مطوّر؟** اقرأ [الدليل التقني](DEVELOPER-GUIDE.md) ثم [مرجع البيانات](DATA-REFERENCE.md).
3. **نموذج ذكاء اصطناعي؟** اقرأ [AI-ACCESS.md](AI-ACCESS.md) و[`llms.txt`](../llms.txt) أولاً، ثم الحقائق الثابتة هناك، ولا تخترع أرقاماً أو أسماء.
4. **عندك خطأ؟** افتح [استكشاف الأخطاء](TROUBLESHOOTING.md) وابحث فيه عن رسالة الخطأ.

> **قاعدة ذهبية لهذا المشروع:** كل رقم مذكور هنا (200 إضافة، 14 فئة، 19,810,343 تحميل شهري...) مأخوذ من البيانات الحقيقية في `_dev/packages.json` بتاريخ 18 ديسمبر 2026. عند تحديث البيانات أعد توليد الموقع وحدّث هذه الأرقام في كل الملفات — وتوجد أداة فحص تلقائية في `scripts/validate_docs.py`.
