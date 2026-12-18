# دليل النشر الكامل على GitHub وGitHub Pages

> **English summary:** End-to-end GitHub setup & deployment: creating the public repo with proper name/description/homepage/topics, enabling Pages with the Actions build type via API/UI, the pages.yml workflow anatomy, triggering and monitoring runs with gh CLI, verifying deployment through the API, and the two known artifact pitfalls with fixes.

## 1. إعدادات المستودع الاحترافية (مرة واحدة)

| الإعداد | القيمة في هذا المشروع |
| --- | --- |
| اسم المستودع | `omp-top-200-addons` (قصير، وصفي، سهل النطق والبحث) |
| الرؤية | Public (شرط GitHub Pages للمجاني) |
| الوصف | «أقوى 200 إضافة لـ Oh My Pi (omp) — الدليل العربي الشامل \| Top 200 Oh My Pi Addons & Extensions Guide» |
| Homepage | `https://alqudimi.github.io/omp-top-200-addons/` |
| الوسوم Topics | oh-my-pi, omp, pi-coding-agent, addons, extensions, arabic, static-site, github-pages |
| الفرع الافتراضي | `main` |
| الترخيص | MIT (`LICENSE`) |

## 2. إنشاء المستودع ورفع الكود من الصفر

```bash
git init -b main
git add -A
git commit -m "Add Oh My Pi Top 200 Addons Arabic guide site (GitHub Pages)"
gh repo create Alqudimi/omp-top-200-addons --public \
  --description="أقوى 200 إضافة لـ Oh My Pi (omp) — الدليل العربي الشامل | Top 200 Oh My Pi Addons & Extensions Guide" \
  --source=. --remote=origin --push
gh repo edit Alqudimi/omp-top-200-addons \
  --homepage "https://alqudimi.github.io/omp-top-200-addons/"
```

(على Android/Termux صاحب المجلدات قد يلزم: `git config --global --add safe.directory <مسار-المشروع>` لتجاوز تنبيه dubious ownership.)

## 3. تفعيل GitHub Pages بنمط Actions

عبر الواجهة: Settings ← Pages ← Build and deployment ← Source: **GitHub Actions**.
عبر API (نفس ما استُخدم في هذا المشروع):
```bash
gh api -X POST repos/Alqudimi/omp-top-200-addons/pages -f build_type=workflow
```
الناتج المتوقع: ‏`html_url` = رابط الموقع، ‏`build_type":"workflow"`، ‏`https_enforced":true`.

## 4. تشريح سير العمل `.github/workflows/pages.yml`

- **المشغّلات:** كل push إلى `main` + تشغيل يدوي (`workflow_dispatch`).
- **الصلاحيات (الأدنى اللازم):** `contents: read`, `pages: write`, `id-token: write`.
- **خطوات:** checkout ← configure-pages (`enablement: true` يفعّل Pages إن لم يكن) ← تجهيز `_site/` بالملفات المنشورة فقط (لا `_dev/` ولا `scripts/` ولا `.github/`) ← `upload-pages-artifact` ← `deploy-pages`.
- **التزامن:** مجموعة `pages` بلا إلغاء للجاري، حتى لا تتداخل عمليات نشر متزامنة.

### فخّا الأرتيفاكت (مهم — قعا فعلاً أثناء إعداد هذا المشروع)
1. «No artifacts named github-pages»: فهرسة لحظية متأخرة بعد رفع ناجح مباشرة. الحل: Run جديد (`gh workflow run pages.yml --ref main`).
2. «Multiple artifacts named github-pages»: نتيجة `rerun --failed` (تضاعف الأرتيفاكت). **ممنوع عملياً هنا**: الحل دائماً Run جديد كلياً، لا إعادة تشغيل للفاشل.

## 5. سير عمل الفحص التلقائي `.github/workflows/validate.yml`

عند كل push / Pull Request: يشغّل `python3 scripts/validate_docs.py` على Ubuntu + Python — يفشل الـRun إن كُسر أي رابط داخلي أو نقص حقل بيانات أو اختلفت خريطة الموقع، قبل أن يصل أي كسر للموقع الحي.

## 6. التحقق من سلامة الرفع والنشر (بعد كل تحديث جذري)

```bash
git log --oneline -1 && git ls-remote origin HEAD       # تطابق المحلي والبعيد
gh run list --repo Alqudimi/omp-top-200-addons           # آخر عمليات النشر/الفحص
gh api repos/Alqudimi/omp-top-200-addons/pages           # html_url + build_type + https
gh api "repos/Alqudimi/omp-top-200-addons/deployments?environment=github-pages&per_page=1"  # أحدث نشر
python3 scripts/validate_docs.py                          # سلامة المحتوى والروابط محلياً
```
معيار النجاح: Run النشر `success` + أحدث deployment بحالة `success` + رابط الصفحة يعمل في المتصفح. (في بيئات مقيدة الشبكة قد يتعذر الجلب المباشر من نطاق `*.github.io` — عندئذ تُعتمد أدلة API أعلاه الموثوقة.)

## 7. كل ما يحتاجه GitHub (قائمة الملفات الاحترافية)

| ملف | الوظيفة |
| --- | --- |
| `LICENSE` | ترخيص MIT — يظهر تلقائياً في واجهة المستودع |
| `README.md` | واجهة المشروع وروابط الموقع والتوثيق |
| `.github/workflows/pages.yml` + `validate.yml` | النشر والفحص التلقائيان |
| `.github/dependabot.yml` | تحديث إصدارات Actions أسبوعياً عبر PRs |
| `.github/ISSUE_TEMPLATE/*` | قوالب بلاغ خطأ وطلب ميزة |
| `.github/PULL_REQUEST_TEMPLATE.md` | قائمة تحقق قبل طلب السحب |
| `CONTRIBUTING.md` / `SECURITY.md` / `CODE_OF_CONDUCT.md` | إرشادات المساهمة والأمان وقواعد المجتمع (تظهر في تبويبات GitHub) |
| `CHANGELOG.md` | سجل التغييرات |
| `.gitignore` / `.nojekyll` | نظافة المستودع وتعطيل Jekyll لخدمة الملفات كما هي |

## 8. تحديثات لاحقة (يوم-بيوم)

```bash
# عدّل المصادر (بيانات/قوالب/وثائق)
python3 _dev/build.py
python3 scripts/validate_docs.py --write-sitemap
git add -A && git commit -m "..." && git push origin main
gh run watch <run-id> --repo Alqudimi/omp-top-200-addons
```
كل push إلى main يكفي — بلا أي خطوة يدوية أخرى.
