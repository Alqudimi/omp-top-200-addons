#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Oh My Pi — أقوى 200 إضافة — مولد الموقع الثابت (ثنائي الوضع)
- وضع البناء (من مجلد السكربتات): يقرأ npmdata/top200.json + packages_ar_*.py ويكتب الموقع إلى site_out/
- وضع إعادة التوليد (عند شغله من داخل الموقع كـ _dev/build.py): يقرأ _dev/packages.json ويعيد توليد الموقع في جذر الموقع
التشغيل: python3 build_site.py [--out DIR]
"""
import json, os, re, sys, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
IN_DEV = os.path.basename(HERE) == '_dev' and os.path.exists(os.path.join(HERE, 'packages.json'))
SITE_ROOT = os.path.abspath(os.path.join(HERE, '..')) if IN_DEV else None

if not IN_DEV:
    sys.path.insert(0, os.path.join(HERE, 'npmdata'))
    from packages_ar_1 import AR1
    from packages_ar_2 import AR2
    AR = dict(AR1); AR.update(AR2)
else:
    sys.path.insert(0, os.path.join(HERE, 'gen'))

from gen.css import CSS
from gen.js import APP_JS, DETAIL_JS

CATS = {
    'ctx': 'السياق والضغط',
    'mcp': 'بروتوكول MCP',
    'mem': 'الذاكرة والمعرفة',
    'agents': 'الوكلاء والتنسيق',
    'web': 'الويب والبحث',
    'quality': 'جودة الكود والمراجعة',
    'security': 'الأمان والصلاحيات',
    'obs': 'المراقبة والتكاملات',
    'ui': 'الواجهات والسمات',
    'providers': 'المزودون والنماذج',
    'skills': 'المهارات والمنهجيات',
    'workflow': 'سير العمل والأتمتة',
    'prompts': 'الأوامر والقوالب',
    'general': 'أدوات عامة',
}

TYPE_META = {
    'extension': ('ملحق', 't-ext'),
    'skill': ('مهارة', 't-skl'),
    'theme': ('سمة', 't-thm'),
    'prompt': ('قالب', 't-prm'),
    'package': ('حزمة', 't-pkg'),
}

NOISE_TAGS = {
    'pi-package', 'pi', 'pi-coding-agent', 'coding-agent', 'ai', 'llm', 'agent', 'agents',
    'ai-agent', 'developer-tools', 'extension', 'typescript', 'npm-package', 'npm',
    'pi-extension', 'pi-extensions', 'agent-skill',
}

TYPE_TEXT = {
    'extension': 'ملحق (extension) على هيئة وحدة TypeScript/JavaScript تُحمَّل عند بدء جلسة Pi، ويستطيع تسجيل أدوات جديدة ليمدها للنموذج، أو أوامر slash، أو معالجات أحداث ودورة حياة — وفق نمط الإضافات الموثّق في دليل Pi للإضافات.',
    'skill': 'مهارة على شكل ملف SKILL.md تُكتشف تلقائياً عند الإقلاع: يظهر اسمها ووصفها للنموذج في الترويسة الأساسية، ثم يقرأ الوكيل محتواها عند الحاجة عبر مخطط <code>skill://</code> — وفق نمط المهارات الموثّق في دليل Pi للمهارات.',
    'theme': 'سمة تغيّر مظهر واجهة الوكيل (الألوان والزخارف وعناصر العرض) وتبقى البيانات والسلوك كما هي — تجربة بصرية بلا مخاطرة.',
    'prompt': 'قالب تذكير/أوامر جاهز يضيف صيغاً وسلوكيات محادثة محددة مسبقاً للوكيل — طريقة سريعة لقولبة تفاعله دون برمجة.',
    'package': 'حزمة npm في منظومة Pi: قد تجمع إضافات ومهارات وأدوات وملفات تهيئة معاً، وتُثبّت بالطريقة القياسية نفسها.',
}

CAT_TEXT = {
    'ctx': 'هذه الإضافة من عائلة «السياق والضغط»: أدوات توسّع ما يستطيع الوكيل الاحتفاظ به في نافذة السياق، وتضغطه، وتحسّن استفادته من الكاش — أي جلسات أطول وتكلفة رموز أقل.',
    'mcp': 'هذه الإضافة من عائلة «بروتوكول MCP»: تربط وكيل Pi بخوادم MCP وأدواتها الخارجية، فيتسع مخزون قدراته دون تضخيم الترويسة الأساسية.',
    'mem': 'هذه الإضافة من عائلة «الذاكرة والمعرفة»: تمنح الوكيل ذاكرة تعيش بين الجلسات فيتذكر قراراتك وقواعدك ومشاريعك ولا يعيد التعلم من الصفر كل مرة.',
    'agents': 'هذه الإضافة من عائلة «الوكلاء والتنسيق»: تضيف وكلاء فرعيين وتنسيق سير عمل متعدد الوكلاء، فيتوزع العمل على عمال متوازيين بدل وكيل واحد مثقل.',
    'web': 'هذه الإضافة من عائلة «الويب والبحث»: تفتح للوكيل نافذة على الويب — بحثاً وجلباً وزحفاً وتحكماً بالمتصفح — فتعمل على بيانات حية لا ملفات جامدة.',
    'quality': 'هذه الإضافة من عائلة «جودة الكود»: مراجعة وتدقيق وتصحيح مستمر لما يكتبه الوكيل، فترتفع جودة المخارج قبل أن تصلك.',
    'security': 'هذه الإضافة من عائلة «الأمان والصلاحيات»: صلاحيات وساندبوكسات وحجب للأوامر الخطرة — تحرس الوكيل من نفسه ومن الحوادث.',
    'obs': 'هذه الإضافة من عائلة «المراقبة والتكاملات»: تتبع وقياس وربط بأدوات فريقك (لوحات وتتبعات وخدمات) فترى ما يفعله الوكيل بالأرقام.',
    'ui': 'هذه الإضافة من عائلة «الواجهات والسمات»: تحسينات بصرية وتفاعلية لواجهة الوكيل الطرفية أو الويب.',
    'providers': 'هذه الإضافة من عائلة «المزودون والنماذج»: تضيف مزود نماذج أو تضبط توجيه النماذج داخل الوكيل، فتستخدم اشتراكات ومفاتيح متعددة من مكان واحد.',
    'skills': 'هذه الإضافة من عائلة «المهارات والمنهجيات»: خبرة ومنهجيات جاهزة تُحقن في الوكيل على شكل مهارات وقواعد، فيعمل بأسلوب مهندس متمرس.',
    'workflow': 'هذه الإضافة من عائلة «سير العمل والأتمتة»: جدولة ومهام وأهداف وسير عمل يبني حلقة عمل كاملة حول الوكيل.',
    'prompts': 'هذه الإضافة من عائلة «الأوامر والقوالب»: أوامر slash وقوالب تذكير جاهزة تشكّل سلوك الجلسة عند الطلب.',
    'general': 'هذه الإضافة من الأدوات المساندة العامة لمنظومة Pi — تساند بقية المكونات وتكمل الفراغات.',
}

BENEFIT = {
    'ctx': 'الجلسات الطويلة هي مقتلة الوكلاء: تنفد نافذة السياق فينسي الوكيل نصف المهمة. إضافات هذه العائلة تضغط السياق وتحسّن الكاش فيعمل وكيلك لساعات بتكلفة أقل بكثير.',
    'mcp': 'قيمة الوكيل بعدد أدواته المتاحة: بهذه الإضافة يصل الوكيل إلى منظومة MCP الهائلة من الخوادم والأدوات دون أن تتضخم ترويسته الأساسية.',
    'mem': 'بدون ذاكرة يبدأ كل وكيل من الصفر: يعيد اكتشاف مشروعك وقراراتك. بهذه الإضافة يبني الوكيل معرفة تتراكم عبر الجلسات بدل أن تتبخر.',
    'agents': 'وكيل واحد مثقل يفشل في المهام الكبيرة؛ التوزيع على وكلاء فرعيين متوازيين ينهي العمل أسرع وبأخطاء أقل وبتقسيم نظيف للعمل.',
    'web': 'وكيل لا يرى الويب يعمل على معلومات قديمة؛ هذه الإضافة تجعل بحثه وجلبه وتحكمه بالمتصفح حقيقياً ومباشراً.',
    'quality': 'المراجعة اليدوية لكل ما يكتبه الوكيل مرهقة؛ هذه الإضافة تضع مراقب جودة يتحقق من المخارج لحظياً قبل أن تصلك.',
    'security': 'وكيل بلا قيود حادث ينتظر وقوعه: أمر واحد مدمّر أو مفتاح ينسى في مستودع. هذه الإضافة تضع سياجاً بين الوكيل والمخاطر.',
    'obs': 'ما لا يُقاس لا يُدار: تتبع الجلسات والتكلفة والأدوات يجعل عمل الوكيل شفافاً وقابلاً للضبط بالبيانات.',
    'ui': 'ساعات طويلة أمام الواجهة — تحسينات العرض والقراءة تصنع فرقاً يومياً حقيقياً في راحتك وسرعتك.',
    'providers': 'كل مزود له سعر وحدوده ومزاياه: هذه الإضافة توسع خياراتك فتستخدم أنسب نموذج لكل دور دون قيود بائع واحد.',
    'skills': 'خبرة سنوات لا تُشترى لكنها تُنقل: مهارات ومنهجيات جاهزة تجعل الوكيل يعمل بأسلوب مهندس محترف لا مبتدئ متحمس.',
    'workflow': 'الأتمتة هي الفرق بين وكيل يلفت الانتباه وحلقة عمل تعمل: جدولة ومهام وأهداف تجعل الوكيل يكمل ويسلم دون إشراف لحظي.',
    'prompts': 'بدل تكرار نفس التعليمات كل جلسة: أمر واحد أو قالب جاهز يشكّل سلوك الوكيل فوراً وبثبات.',
    'general': 'قطعة مساندة تصنع الفرق في اليوم الطويل: أداة تصحح تفاصيل العمل اليومي مع منظومة Pi.',
}

USAGE_TAIL = {
    'extension': 'عملياً: ثبّتها ثم أعد فتح الجلسة، وستجد أدواتها وأوامرها المتاحة للنموذج مباشرة؛ أغلب هذه الإضافات تفعّل نفسها تلقائياً بعد التثبيت، وبعضها يحتاج تهيئة بسيطة في ملف الإعدادات — راجع صفحة npm للحزمة إن احتجت مفتاحاً أو متغير بيئة معيناً.',
    'skill': 'عملياً: بعد التثبيت تظهر المهارة في كتالوج مهارات الجلسة، ويقرر الوكيل نفسه متى يستدعيها بحسب مهمته الحالية، ويمكن أيضاً استدعاؤها يدوياً بأمر <code>/skill:&lt;الاسم&gt;</code> إن أردت فرضها.',
    'theme': 'عملياً: بعد التثبيت ابحث عن السمة في إعدادات الواجهة أو أعد فتح الجلسة لترى المظهر الجديد مطبقاً على عناصر الواجهة.',
    'prompt': 'عملياً: بعد التثبيت استدعِ القالب أو الأمر المضاف من شريط الأوامر في الجلسة، وسيقوم الوكيل بالدور المطلوب مباشرة.',
    'package': 'عملياً: بعد التثبيت تتبع مكونات الحزمة (أدواتها وأوامرها ومهاراتها) قواعد التحميل القياسية في Pi، وغالباً سترى أثرها مباشرة في أول جلسة تالية.',
}

MONTHS = {1: 'يناير', 2: 'فبراير', 3: 'مارس', 4: 'أبريل', 5: 'مايو', 6: 'يونيو',
          7: 'يوليو', 8: 'أغسطس', 9: 'سبتمبر', 10: 'أكتوبر', 11: 'نوفمبر', 12: 'ديسمبر'}

BUILD_DATE = '18 ديسمبر 2026'

SVG_SEARCH = '<svg viewBox="0 0 16 16" width="16" height="16" fill="currentColor" aria-hidden="true"><path d="M10.68 11.74a6 6 0 0 1-7.922-8.982 6 6 0 0 1 8.982 7.922l3.04 3.04a.749.749 0 0 1-1.06 1.06ZM11.5 7a4.5 4.5 0 1 0-9 0 4.5 4.5 0 0 0 9 0Z"/></svg>'


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def slugify(name):
    s = name.lower().replace('@', '').replace('/', '-').replace('\\', '-')
    s = re.sub(r'[^a-z0-9._-]+', '-', s).strip('-')
    return s


def fmt_dl(n):
    if n >= 1_000_000:
        v = n / 1_000_000.0
        return ('%.1fM' % v).rstrip('0').rstrip('.') if v < 10 else '%dM' % round(v)
    if n >= 1000:
        return ('%.1fK' % (n / 1000.0)).rstrip('0').rstrip('.')
    return str(n)


def fmt_full(n):
    return '{:,}'.format(n).replace(',', '،')


def fmt_date(iso):
    try:
        day_part = (iso or '').split('T')[0]
        y, m, d = day_part.split('-')
        return '%s %s %s' % (int(d), MONTHS[int(m)], y)
    except Exception:
        return iso or '—'


def type_of(kws):
    k = set(kws)
    if 'pi-extension' in k or ('extension' in k and 'theme' not in k):
        return 'extension'
    if 'theme' in k:
        return 'theme'
    if 'skills' in k or 'skill' in k:
        return 'skill'
    if 'prompt' in k or 'template' in k:
        return 'prompt'
    return 'package'


def tags_of(kws, cat, override):
    if override:
        return [t for t in override][:5]
    keep = []
    for t in kws:
        if t in NOISE_TAGS or t in keep or len(t) > 28:
            continue
        keep.append(t)
    fallback_map = {
        'ctx': ['context', 'compaction'], 'mcp': ['mcp'], 'mem': ['memory'],
        'agents': ['subagents'], 'web': ['web-search'], 'quality': ['code-review'],
        'security': ['security'], 'obs': ['observability'], 'ui': ['tui'],
        'providers': ['provider'], 'skills': ['skills'], 'workflow': ['workflow'],
        'prompts': ['prompt'], 'general': ['utilities'],
    }
    for t in fallback_map.get(cat, []):
        if t not in keep:
            keep.append(t)
    return keep[:5]


def build_dataset_from_research():
    with open(os.path.join(HERE, 'npmdata', 'top200.json'), encoding='utf-8') as f:
        top = json.load(f)
    out = []
    for rank, m in enumerate(top, 1):
        name = m['name']
        if name not in AR:
            raise SystemExit('MISSING AR ENTRY: ' + name)
        desc_ar, cat, tags_ovr = AR[name]
        kws = m.get('keywords') or []
        typ = type_of(kws)
        if name == 'glimpseui':
            typ = 'prompt'  # as typed by the pi.dev catalog
        if name == '@agimon-ai/po-web-components':
            typ = 'theme'  # as typed by the pi.dev catalog
        type_label, badge_class = TYPE_META[typ]
        repo = clean_repo((m.get('links') or {}).get('repository') or '')
        out.append({
            'rank': rank,
            'id': slugify(name),
            'name': name,
            'slug': slugify(name),
            'desc_en': m.get('desc') or '',
            'desc_ar': desc_ar,
            'type': typ,
            'typeLabel': type_label,
            'badgeClass': badge_class,
            'cat': cat,
            'catLabel': CATS[cat],
            'tags': tags_of(kws, cat, tags_ovr),
            'downloads': m.get('downloads') or 0,
            'dl': fmt_dl(m.get('downloads') or 0),
            'publisher': m.get('publisher') or '',
            'date': m.get('date') or '',
            'install': 'omp plugin install ' + name,
            'installPi': 'pi install npm:' + name,
            'npm': 'https://www.npmjs.com/package/' + name,
            'repo': repo,
        })
    return out


def normalize_dataset(dataset):
    """Recompute derived fields (used in regen mode so hand-edits stay consistent)."""
    for i, p in enumerate(dataset, 1):
        p['rank'] = i
        p['id'] = p.get('id') or slugify(p['name'])
        p['slug'] = slugify(p['name'])
        p['catLabel'] = CATS[p['cat']]
        p['dl'] = fmt_dl(p['downloads'])
        p['typeLabel'], p['badgeClass'] = TYPE_META[p['type']]
        p['install'] = 'omp plugin install ' + p['name']
        p['installPi'] = 'pi install npm:' + p['name']
    return dataset


def load_dataset():
    dev_json = os.path.join(HERE, 'packages.json')  # when shipped as _dev/build.py
    if os.path.exists(dev_json):
        with open(dev_json, encoding='utf-8') as f:
            return normalize_dataset(json.load(f))
    return build_dataset_from_research()


# ---------------------------------------------------------------- templates
INDEX_TMPL = r'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>أقوى 200 إضافة لـ Oh My Pi — الدليل العربي الشامل</title>
<meta name="description" content="دليل منظم لأقوى 200 إضافة لوكيل البرمجة Oh My Pi (omp): ملحقات ومهارات وسمات وقوالب مرتبة بفئات، قابلة للبحث، مع صفحة تفاصيل كاملة لكل إضافة وأوامر التثبيت.">
<link rel="canonical" href="https://alqudimi.github.io/omp-top-200-addons/">
<meta name="theme-color" content="#0d1117">
<meta property="og:type" content="website">
<meta property="og:site_name" content="omp-top-200-addons">
<meta property="og:title" content="أقوى 200 إضافة لـ Oh My Pi — الدليل العربي الشامل">
<meta property="og:description" content="دليل منظم لأقوى 200 إضافة لوكيل البرمجة Oh My Pi (omp): ملحقات ومهارات وسمات وقوالب مرتبة بفئات، قابلة للبحث، مع صفحة تفاصيل كاملة لكل إضافة وأوامر التثبيت.">
<meta property="og:url" content="https://alqudimi.github.io/omp-top-200-addons/">
<meta property="og:locale" content="ar_AR">
<meta property="og:image" content="https://alqudimi.github.io/omp-top-200-addons/assets/og-image.svg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="أقوى 200 إضافة لـ Oh My Pi — الدليل العربي الشامل">
<meta name="twitter:description" content="دليل منظم لأقوى 200 إضافة لوكيل البرمجة Oh My Pi (omp): ملحقات ومهارات وسمات وقوالب مرتبة بفئات، قابلة للبحث، مع صفحة تفاصيل كاملة لكل إضافة وأوامر التثبيت.">
<meta name="twitter:image" content="https://alqudimi.github.io/omp-top-200-addons/assets/og-image.svg">
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[{"@type":"WebSite","name":"أقوى 200 إضافة لـ Oh My Pi — الدليل العربي الشامل","url":"https://alqudimi.github.io/omp-top-200-addons/","inLanguage":"ar","description":"دليل منظم لأقوى 200 إضافة لوكيل البرمجة Oh My Pi (omp): ملحقات ومهارات وسمات وقوالب مرتبة بفئات، قابلة للبحث، مع صفحة تفاصيل كاملة لكل إضافة وأوامر التثبيت."},{"@type":"ItemList","name":"أقوى 200 إضافة لـ Oh My Pi (omp)","url":"https://alqudimi.github.io/omp-top-200-addons/","numberOfItems":200}]}
</script>
</head>
<body>
<header class="site">
  <div class="wrap hrow">
    <div class="logo">
      <span class="mark">π</span>
      <span>أقوى 200 إضافة لـ Oh My Pi<small>دليل منظومة Pi بالعربية — بيانات حقيقية من npm وpi.dev</small></span>
    </div>
    <span class="spacer"></span>
    <div class="searchbox">
      {{SVG_SEARCH}}
      <input id="q" type="search" placeholder="ابحث بالاسم أو الوصف أو الوسم أو الناشر…" autocomplete="off">
    </div>
    <div class="counters">
      <span class="chipstat"><span class="dot"></span> المعروض: <b id="shown">200</b> من <b id="total">200</b></span>
      <span class="chipstat">المفضلة: <b id="favcount">0</b></span>
    </div>
  </div>
</header>

<div class="wrap">
  <section class="hero">
    <h1>ما هو <em>Oh My Pi</em>؟ — نبذة سريعة قبل الإضافات</h1>
    <p class="sub"><b>Oh My Pi (omp)</b> هو وكيل برمجة طرفي «بواجهة IDE مدمجة» من Stencil Labs، مبني كتفرّع من وكيل Pi لماريو زخنر <span class="lat">(badlogic/pi-mono)</span>. يوصف رسمياً بأنه أقوى سطح وكيل متاح: تعديلات مثبتة بمرابط المحتوى <span class="lat">(hashline)</span>، خوادم <span class="lat">LSP</span> حقيقية، مصحح أخطاء <span class="lat">DAP</span>، تنفيذ <span class="lat">Python/JavaScript</span> مستمر، وكلاء فرعيون بنتائج منسوقة، متصفح وتحكم بسطح المكتب، وذاكرة تُدار بين الجلسات — كل ذلك في ثنائي واحد يعمل على macOS وLinux وWindows دون جسر WSL. له {{STARS}} نجمة على GitHub، ويدعم أكثر من 60 مزود نماذج مع أدوار توجيه داخلية، ويقرأ ملفات مشروعك الموجودة أصلاً (<span class="lat">AGENTS.md</span> و<span class="lat">CLAUDE.md</span> وخوادم <span class="lat">MCP</span> وتهيئة Codex وOpenCode) كما هي. هذه الصفحة تقدّم أقوى 200 إضافة من فهرس حزمه العام.</p>
    <div class="stats">
      <div class="stat"><b>60+</b><span>مزود نماذج مدعوم</span></div>
      <div class="stat"><b>31</b><span>أداة مدمجة في النواة</span></div>
      <div class="stat"><b>14</b><span>عملية LSP مدمجة</span></div>
      <div class="stat"><b>28</b><span>عملية DAP للتصحيح</span></div>
      <div class="stat"><b>{{TOTAL_PACKAGES}}</b><span>حزمة في فهرس pi.dev</span></div>
      <div class="stat"><b>{{SUM_DL}}</b><span>تحميل شهري لأفضل 200</span></div>
      <div class="stat"><b>{{NCATS}}</b><span>فئة في هذا الدليل</span></div>
    </div>
    <div class="install">
      <span class="lbl">تثبيت Oh My Pi نفسه (مطلوب قبل أي إضافة):</span>
      <div class="install-row">
        <code class="cmd"><span class="cur">$</span> curl -fsSL <b>https://omp.sh/install</b> | sh</code>
        <code class="cmd"><span class="cur">$</span> bun install -g <b>@oh-my-pi/pi-coding-agent</b></code>
        <code class="cmd"><span class="cur">$</span> brew install <b>can1357/tap/omp</b></code>
        <code class="cmd"><span class="cur">&gt;</span> irm <b>https://omp.sh/install.ps1</b> | iex <span style="color:var(--tx3)">(Windows)</span></code>
      </div>
      <span class="lbl" style="margin-top:6px">تثبيت أي إضافة من هذا الدليل: أمر واحد موحّد (مفصّل في صفحة كل إضافة):</span>
      <div class="install-row">
        <code class="cmd"><span class="cur">$</span> omp plugin install <b>&lt;اسم-الحزمة&gt;</b></code>
        <code class="cmd"><span class="cur">$</span> pi install npm:<b>&lt;اسم-الحزمة&gt;</b> <span style="color:var(--tx3)">(بديل Pi الكلاسيكي)</span></code>
      </div>
    </div>
  </section>

  <div class="filterbar">
    <div class="cats">
      <button class="fchip" data-cat="all">الكل <span class="n">200</span></button>
      {{CAT_CHIPS}}
      <button class="fchip star" id="chipfav" title="اعرض المفضلة فقط">
        <svg viewBox="0 0 16 16" width="12" height="12" fill="currentColor" aria-hidden="true"><path d="M8 12.94l-3.72 2.18.79-4.22-2.86-2.8 4.24-.53L8 .75l1.55 3.82 4.24.53-2.86 2.8.79 4.22L8 12.94z"/></svg>
        المفضلة <span class="n" id="favcount">0</span>
      </button>
    </div>
    <div class="controls">
      <select id="seltype" class="sel" title="نوع الإضافة">
        <option value="all">كل الأنواع</option>
        <option value="extension">ملحقات (extension)</option>
        <option value="skill">مهارات (skill)</option>
        <option value="theme">سمات (theme)</option>
        <option value="prompt">قوالب (prompt)</option>
        <option value="package">حزم (package)</option>
      </select>
      <select id="selsort" class="sel" title="الترتيب">
        <option value="downloads">ترتيب: الأكثر تحميلاً</option>
        <option value="name">ترتيب: أبجدياً (A→Z)</option>
        <option value="cat">ترتيب: حسب الفئة</option>
      </select>
      <span class="tagchip" id="tagchip"><span></span><button type="button" aria-label="إزالة الوسم">×</button></span>
      <button class="reset" id="resett" type="button">إعادة ضبط المرشحات</button>
    </div>
  </div>

  <div class="resultline">
    <span>يعرض الآن <b data-mirror="shown">200</b> إضافة من أصل 200 — مرتبة بتحميلات npm الشهرية الحقيقية</span>
    <span>بيانات: npm + فهرس pi.dev الرسمي · بتاريخ {{BUILD_DATE}}</span>
  </div>

  <main class="grid" id="grid"></main>
</div>

<footer class="site">
  <div class="wrap cols">
    <div style="max-width:520px">
      <h4>عن هذا الدليل</h4>
      <p>دليل عربي ثابت لأقوى 200 إضافة لوكيل البرمجة Oh My Pi، مبنى بـ HTML وCSS وJavaScript خالص دون أي مكتبات خارجية. ترتيب الإضافات بحسب التحميلات الشهرية الحقيقية من سجل npm بتاريخ {{BUILD_DATE}}. الأوصاف مترجمة أميناً عن بيانات npm وصفحات الحزم الرسمية.</p>
    </div>
    <div>
      <h4>مصادر رسمية</h4>
      <ul>
        <li><a href="https://github.com/can1357/oh-my-pi" target="_blank" rel="noopener">مستودع oh-my-pi على GitHub</a></li>
        <li><a href="https://omp.sh" target="_blank" rel="noopener">الموقع الرسمي omp.sh</a></li>
        <li><a href="https://pi.dev/packages" target="_blank" rel="noopener">فهرس حزم pi.dev الكامل</a></li>
        <li><a href="https://www.npmjs.com" target="_blank" rel="noopener">سجل npm</a></li>
      </ul>
    </div>
    <div>
      <h4>كيف تصون هذا الموقع؟</h4>
      <ul>
        <li>الشرح الكامل في ملف <a href="README.md" target="_blank" rel="noopener">README.md</a></li>
        <li>بيانات البطاقات: <code>assets/js/data.js</code></li>
        <li>صفحات التفاصيل: مجلد <code>addon/</code></li>
        <li>المظهر: <code>assets/css/style.css</code></li>
        <li>التوثيق الكامل: <a href="docs/INDEX.md" target="_blank" rel="noopener">مركز التوثيق والأدلة</a></li>
        <li>ملخص للذكاء الاصطناعي: <a href="llms.txt" target="_blank" rel="noopener">llms.txt</a></li>
      </ul>
    </div>
  </div>
</footer>

<script src="assets/js/data.js"></script>
<script src="assets/js/app.js"></script>
</body>
</html>
'''


DETAIL_TMPL = r'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{NAME}} — إضافة Oh My Pi | الدليل العربي</title>
<meta name="description" content="{{META_DESC}}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23a371f7'/%3E%3Ctext x='32' y='42' font-size='34' text-anchor='middle' fill='white' font-family='monospace'%3Eπ%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="../assets/css/style.css">
</head>
<body data-pkg="{{ID}}">
<div class="wrap">
  <nav class="crumbs">
    <a href="../index.html">الدليل</a>
    <span class="sep">/</span>
    <span>{{CAT_LABEL}}</span>
    <span class="sep">/</span>
    <span style="direction:ltr;unicode-bidi:isolate;font-family:var(--mono)">{{NAME}}</span>
  </nav>

  <section class="dhero">
    <h1>{{NAME}}</h1>
    <div class="meta">
      <span>الناشر: <b style="color:var(--tx)">{{PUBLISHER}}</b></span>
      <span>· آخر نشر: {{DATE_AR}}</span>
      <span>· التحميلات الشهرية: <b style="color:var(--acc2);font-family:var(--mono)">{{DL_FULL}}</b></span>
      <span>· الترتيب العام: <b style="color:var(--acc);font-family:var(--mono)">#{{RANK}}</b> من 200</span>
    </div>
    <div class="badges">
      <span class="badge {{BADGE_CLASS}}">{{TYPE_LABEL}}</span>
      <span class="badge cat">{{CAT_LABEL}}</span>
      <span class="badge dl">{{DL}} تحميل/شهر</span>
      {{TAG_BADGES}}
    </div>
    <div class="installbox">
      <div class="lbl">أمر التثبيت (Oh My Pi):</div>
      <div class="row">
        <code><b>omp plugin install</b> {{NAME}}</code>
        <button class="copy" data-copy="{{INSTALL}}">نسخ الأمر</button>
        <button class="fav" data-fav="{{ID}}" aria-label="المفضلة" title="أضفها إلى المفضلة"><svg viewBox="0 0 16 16" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M8 12.94l-3.72 2.18.79-4.22-2.86-2.8 4.24-.53L8 .75l1.55 3.82 4.24.53-2.86 2.8.79 4.22L8 12.94z"/></svg></button>
      </div>
      <div class="lbl" style="margin-top:10px">البديل على Pi الكلاسيكي:</div>
      <div class="row"><code><b>pi install npm:</b>{{NAME}}</code></div>
    </div>
  </section>

  <section class="doc">
    <h2>ما هذه الإضافة؟</h2>
    {{OVERVIEW}}
    <blockquote class="note" style="border-color:var(--bd);background:var(--bg2)">
      <b>الوصف الأصلي من npm:</b><br><span style="direction:ltr;unicode-bidi:isolate;display:block;font-size:12.5px;color:var(--tx2);margin-top:4px">{{DESC_EN}}</span>
    </blockquote>
  </section>

  <section class="doc">
    <h2>الوظيفة والقدرات</h2>
    <ul>
      {{FUNCS}}
    </ul>
  </section>

  <section class="doc">
    <h2>التثبيت خطوة بخطوة</h2>
    <ol>
      <li><b>ثبّت Oh My Pi أولاً</b> إن لم يكن مثبتاً: <code>curl -fsSL https://omp.sh/install | sh</code> (أو <code>bun install -g @oh-my-pi/pi-coding-agent</code>؛ يتطلب bun 1.4.4 أو أحدث). على Windows: <code>irm https://omp.sh/install.ps1 | iex</code>.</li>
      <li><b>ثبّت هذه الحزمة</b> من الطرفية: <code>{{INSTALL}}</code> — تثبيت npm قياسي داخل دليل إضافات omp (~/.omp/plugins) عبر bun.</li>
      <li><b>البديل الرسمي على Pi</b> (الفهرس الموثق في pi.dev): <code>{{INSTALL_PI}}</code>.</li>
      <li><b>أعد فتح الجلسة</b> ثم تحقق من التثبيت بأمر <code>/plugins list</code> الذي يعرض ملحقات npm والماركت بليس المثبتة وحالة تفعيلها.</li>
    </ol>
    <p>ملاحظة: إضافات Pi تُحمّل عند بدء الجلسة؛ إن كانت الحزمة تتطلب مفاتيح أو متغيرات بيئة خاصة، فتفاصيلها في صفحة npm للحزمة (الرابط في جدول المعلومات أدناه).</p>
  </section>

  <section class="doc">
    <h2>الاستخدام</h2>
    {{USAGE}}
  </section>

  <section class="doc">
    <h2>الفائدة — لماذا تثبّتها؟</h2>
    {{BENEFIT1}}
    {{BENEFIT2}}
  </section>

  <section class="doc">
    <h2>معلومات الحزمة</h2>
    <table class="infotable">
      <tr><th>اسم الحزمة</th><td><span class="ltr">{{NAME}}</span></td></tr>
      <tr><th>النوع</th><td>{{TYPE_LABEL}}</td></tr>
      <tr><th>الفئة</th><td>{{CAT_LABEL}}</td></tr>
      <tr><th>الناشر على npm</th><td><span class="ltr">{{PUBLISHER}}</span></td></tr>
      <tr><th>آخر نشر</th><td>{{DATE_AR}}</td></tr>
      <tr><th>التحميلات (آخر شهر)</th><td><span class="ltr">{{DL_FULL}}</span></td></tr>
      <tr><th>الترتيب في هذا الدليل</th><td>#{{RANK}} من 200 (بحسب التحميلات)</td></tr>
      <tr><th>صفحة npm</th><td><a href="{{NPM}}" target="_blank" rel="noopener">{{NPM}}</a></td></tr>
      <tr><th>المستودع</th><td>{{REPO_HTML}}</td></tr>
      <tr><th>أمر التثبيت</th><td><span class="ltr">{{INSTALL}}</span></td></tr>
    </table>
    <div class="note"><b>المصدر:</b> البيانات أعلاه من سجل npm وفهرس pi.dev الرسمي بتاريخ {{BUILD_DATE}}، والوصف مترجم أميناً عن وصف الحزمة الرسمي. راجع صفحة npm للحزمة لآخر التحديثات والإصدارات.</div>
  </section>

  <section class="doc">
    <h2>إضافات ذات صلة ({{CAT_LABEL}})</h2>
    <div class="related">
      {{RELATED}}
    </div>
  </section>
</div>

<button class="backtop" title="عودة لأعلى"><svg viewBox="0 0 16 16" width="16" height="16" fill="currentColor" aria-hidden="true"><path d="M8 3.5l4.5 4.5H10v4.5H6V8H3.5L8 3.5z"/></svg></button>
<script src="../assets/js/detail.js"></script>
</body>
</html>
'''

REL_CARD = r'''<a class="relcard" href="{{SLUG}}.html">
<span class="pname" dir="ltr">{{NAME}}</span>
<span class="rdl">{{DL}} تحميل/شهر</span>
<span class="rdesc">{{DESC_AR}}</span>
</a>'''

README_TMPL = r'''# أقوى 200 إضافة لـ Oh My Pi — موقع الدليل

موقع ثابت بالكامل (HTML + CSS + JavaScript خالص، بلا أي مكتبات أو أدوات بناء) يقدّم أقوى 200 إضافة لوكيل البرمجة **Oh My Pi (omp)**، مرتبة بالتحميلات الشهرية الحقيقية من سجل npm بتاريخ {{BUILD_DATE}}. الواجهة عربية (RTL) بثيم داكن.

## بنية الموقع

```
├── index.html          ← الصفحة الرئيسية: نبذة OmO + الدليل (بحث/فئات/فرز/مفضلة)
├── addon/              ← 200 صفحة تفاصيل ثابتة (صفحة لكل إضافة)
├── assets/
│   ├── css/style.css   ← كل التنسيقات (ثيم داكن، RTL، متجاوب)
│   └── js/
│       ├── data.js     ← بيانات البطاقات (الإضافات الـ200)
│       ├── app.js      ← منطق الصفحة الرئيسية (بحث/تصفية/فرز/مفضلة/نسخ)
│       └── detail.js   ← منطق صفحات التفاصيل (نسخ الأمر، مفضلة، عودة لأعلى)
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
'''


# ---------------------------------------------------------------- content builders
def overview_paragraphs(p):
    p1 = '<p><b>%s</b> %s وهي %s.</p>' % (esc(p['name']), esc(p['desc_ar']), TYPE_TEXT[p['type']])
    p2 = '<p>%s</p>' % CAT_TEXT[p['cat']]
    return p1 + p2


def funcs_bullets(p):
    b1 = '<li><b>الغرض الأساسي:</b> %s</li>' % esc(p['desc_ar'])
    if p['type'] == 'extension':
        b2 = '<li>تُحمّل عند بدء جلسة الوكيل، وتستطيع — بحسب طبيعتها — تسجيل أدوات LLM جديدة، أو أوامر slash، أو معالجات أحداث، أو مزوّدين، أو عارضات مخصصة للرسائل.</li>'
    elif p['type'] == 'skill':
        b2 = '<li>تُكتشف عند الإقلاع، يظهر وصفها للنموذج في الترويسة، ويقرأ الوكيل محتواها عند الحاجة عبر <code>skill://</code> دون إشغال السياق قبل وقته.</li>'
    elif p['type'] == 'theme':
        b2 = '<li>تطبّق مظهرها على عناصر الواجهة فور التحميل دون أي تغيير في سلوك الوكيل أو بياناته.</li>'
    elif p['type'] == 'prompt':
        b2 = '<li>تضيف صيغاً وأوامر محادثة جاهزة يستدعيها المستخدم أو النموذج وقت الحاجة، بثبات وبدون إعادة كتابة التذكيرات كل مرة.</li>'
    else:
        b2 = '<li>تتبع مكوناتها قواعد التحميل القياسية في Pi: إضافات عند الإقلاع، ومهارات عند الحاجة، وأدوات بحسب تهيئتها.</li>'
    b3 = '<li>الوسوم الدالة عليها على npm: <code>%s</code>.</li>' % esc('، '.join(p['tags']))
    b4 = '<li>التثبيت موحّد عبر نظام حزم Pi على npm، وتظهر بعد التثبيت ضمن <code>/plugins list</code>.</li>'
    return b1 + b2 + b3 + b4


def usage_paragraphs(p):
    return '<p>%s</p><p>%s</p>' % (esc(p['desc_ar']), USAGE_TAIL[p['type']])


def benefit_paragraphs(p):
    b1 = '%s وبالنسبة لهذه الحزمة تحديداً: %s' % (BENEFIT[p['cat']], esc(p['desc_ar']))
    b2 = ('تنصيبها قرار منخفض المخاطرة عموماً: إضافات Pi معزولة عن نواة الوكيل، ويمكن تعطيلها أو إزالتها بأمر واحد '
          '(<code>omp plugin uninstall %s</code>) دون أثر جانبي على بقية النظام.' % esc(p['name']))
    return '<p>%s</p>' % b1, '<p>%s</p>' % b2


def related_cards(p, dataset):
    same = [x for x in dataset if x['cat'] == p['cat'] and x['id'] != p['id']]
    same.sort(key=lambda x: -x['downloads'])
    cards = []
    for x in same[:4]:
        c = (REL_CARD.replace('{{SLUG}}', esc(x['slug']))
            .replace('{{NAME}}', esc(x['name']))
            .replace('{{DL}}', esc(x['dl']))
            .replace('{{DESC_AR}}', esc(x['desc_ar'][:150])))
        cards.append(c)
    if not cards:
        cards.append('<span class="rdesc">لا توجد إضافات أخرى في هذه الفئة حالياً.</span>')
    return '\n'.join(cards)


def clean_repo(url):
    u = (url or '').strip()
    if u.startswith('git+'):
        u = u[4:]
    if u.endswith('.git'):
        u = u[:-4]
    if u.startswith('ssh://git@'):
        u = u.replace('ssh://git@', 'https://').replace(':', '/')
    return u


def render_detail(p, dataset):
    ben1, ben2 = benefit_paragraphs(p)
    meta_desc = ('%s — إضافة Oh My Pi: %s' % (p['name'], p['desc_ar']))[:160]
    repo_url = clean_repo(p['repo'])
    repo_html = ('<a href="%s" target="_blank" rel="noopener">%s</a>' % (esc(repo_url), esc(repo_url))) if repo_url else '— (راجع صفحة npm)'
    tag_badges = ''.join('<span class="tag" style="cursor:default">%s</span>' % esc(t) for t in p['tags'][:5])
    html = DETAIL_TMPL
    reps = {
        '{{NAME}}': esc(p['name']),
        '{{ID}}': esc(p['id']),
        '{{META_DESC}}': esc(meta_desc),
        '{{PUBLISHER}}': esc(p['publisher'] or '—'),
        '{{DATE_AR}}': esc(fmt_date(p['date'])),
        '{{DL}}': esc(p['dl']),
        '{{DL_FULL}}': esc(fmt_full(p['downloads'])),
        '{{RANK}}': str(p['rank']),
        '{{BADGE_CLASS}}': p['badgeClass'],
        '{{TYPE_LABEL}}': esc(p['typeLabel']),
        '{{CAT}}': esc(p['cat']),
        '{{CAT_LABEL}}': esc(p['catLabel']),
        '{{TAG_BADGES}}': tag_badges,
        '{{INSTALL}}': esc(p['install']),
        '{{INSTALL_PI}}': esc(p['installPi']),
        '{{OVERVIEW}}': overview_paragraphs(p),
        '{{FUNCS}}': funcs_bullets(p),
        '{{USAGE}}': usage_paragraphs(p),
        '{{BENEFIT1}}': ben1,
        '{{BENEFIT2}}': ben2,
        '{{NPM}}': esc(p['npm']),
        '{{REPO_HTML}}': repo_html,
        '{{DESC_EN}}': esc(p['desc_en'] or '—'),
        '{{RELATED}}': related_cards(p, dataset),
        '{{BUILD_DATE}}': BUILD_DATE,
    }
    for k, v in reps.items():
        html = html.replace(k, v)
    return html


def data_js(dataset, cat_order):
    items = []
    for p in dataset:
        fields = (
            '"id":"%s","name":"%s","slug":"%s","type":"%s","typeLabel":"%s","badgeClass":"%s",'
            '"cat":"%s","catLabel":"%s","tags":%s,"downloads":%d,"dl":"%s","desc_ar":"%s",'
            '"desc_en":"%s","publisher":"%s","install":"%s"'
        ) % (
            esc(p['id']), esc(p['name']), esc(p['slug']), p['type'], esc(p['typeLabel']),
            p['badgeClass'], p['cat'], esc(p['catLabel']),
            json.dumps(p['tags'], ensure_ascii=False),
            p['downloads'], esc(p['dl']), esc(p['desc_ar']), esc(p['desc_en']),
            esc(p['publisher']), esc(p['install']),
        )
        items.append('{' + fields + '}')
    js = '/* بيانات الإضافات الـ200 — مولدة من npm/pi.dev بتاريخ %s */\n' % BUILD_DATE
    js += 'window.PACKAGES = [\n' + ',\n'.join(items) + '\n];\n'
    js += 'window.CAT_ORDER = ' + json.dumps([c['id'] for c in cat_order], ensure_ascii=False) + ';\n'
    return js


def main():
    out_dir = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else (
        SITE_ROOT if IN_DEV else os.path.join(HERE, 'site_out'))
    dataset = load_dataset()

    counts = {}
    for p in dataset:
        counts[p['cat']] = counts.get(p['cat'], 0) + 1
    cat_order = sorted(
        [{'id': c, 'label': CATS[c], 'count': counts.get(c, 0)} for c in CATS],
        key=lambda x: (-x['count'], x['label']))
    cat_chips = ''.join(
        '<button class="fchip" data-cat="%s">%s <span class="n">%d</span></button>' % (c['id'], c['label'], c['count'])
        for c in cat_order if c['count'] > 0)

    sum_dl = sum(p['downloads'] for p in dataset)
    index = INDEX_TMPL
    for k, v in {
        '{{SVG_SEARCH}}': SVG_SEARCH,
        '{{STARS}}': '41.3k',
        '{{TOTAL_PACKAGES}}': '5,669',
        '{{SUM_DL}}': fmt_full(sum_dl),
        '{{NCATS}}': str(len([c for c in cat_order if c['count'] > 0])),
        '{{CAT_CHIPS}}': cat_chips,
        '{{BUILD_DATE}}': BUILD_DATE,
    }.items():
        index = index.replace(k, v)

    addon_dir = os.path.join(out_dir, 'addon')
    os.makedirs(addon_dir, exist_ok=True)
    os.makedirs(os.path.join(out_dir, 'assets', 'css'), exist_ok=True)
    os.makedirs(os.path.join(out_dir, 'assets', 'js'), exist_ok=True)

    with open(os.path.join(out_dir, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(index)
    with open(os.path.join(out_dir, 'assets', 'css', 'style.css'), 'w', encoding='utf-8') as f:
        f.write(CSS)
    with open(os.path.join(out_dir, 'assets', 'js', 'app.js'), 'w', encoding='utf-8') as f:
        f.write(APP_JS)
    with open(os.path.join(out_dir, 'assets', 'js', 'detail.js'), 'w', encoding='utf-8') as f:
        f.write(DETAIL_JS)
    with open(os.path.join(out_dir, 'assets', 'js', 'data.js'), 'w', encoding='utf-8') as f:
        f.write(data_js(dataset, cat_order))
    with open(os.path.join(out_dir, 'README.md'), 'w', encoding='utf-8') as f:
        f.write(README_TMPL.replace('{{BUILD_DATE}}', BUILD_DATE))

    n = 0
    for p in dataset:
        with open(os.path.join(addon_dir, p['slug'] + '.html'), 'w', encoding='utf-8') as f:
            f.write(render_detail(p, dataset))
        n += 1

    # ship generator + source data for regeneration (only in build mode)
    if not IN_DEV:
        dev_dir = os.path.join(out_dir, '_dev')
        os.makedirs(dev_dir, exist_ok=True)
        with open(os.path.join(dev_dir, 'packages.json'), 'w', encoding='utf-8') as f:
            json.dump(dataset, f, ensure_ascii=False, indent=1)
        shutil.copy(__file__, os.path.join(dev_dir, 'build.py'))
        tmpl_dir = os.path.join(dev_dir, 'gen')
        os.makedirs(tmpl_dir, exist_ok=True)
        shutil.copy(os.path.join(HERE, 'gen', 'css.py'), tmpl_dir)
        shutil.copy(os.path.join(HERE, 'gen', 'js.py'), tmpl_dir)

    print('site written to', out_dir)
    print('addons:', n, '| sum downloads:', sum_dl, '| categories:', len(cat_order))
    for c in cat_order:
        if c['count']:
            print('  %-24s %d' % (c['label'], c['count']))


if __name__ == '__main__':
    main()
