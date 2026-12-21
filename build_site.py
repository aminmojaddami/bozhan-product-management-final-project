#!/usr/bin/env python3
"""Build the Bozhan final-project site: six pages, one shared glass header.

Pages
  index.html      brief homepage (dashboard feel)
  document.html   the complete document, all chapters
  research.html   research method, corpus, datasets, metrics
  prototype.html  clickable prototype (hand-written, not generated)
  profile.html    about the author
  resources.html  external sources and links
"""
import os, re, glob, shutil
import markdown

PROJECT = os.path.dirname(os.path.abspath(__file__))
FONTS   = os.path.join(PROJECT, "assets", "fonts")
D3_PATH = os.path.join(PROJECT, "d3.min.js")

BRAND = "#172333"

NAME_FA = "محمدامین مجدمی"
NAME_EN = "Mohammad Amin Mojaddami"
LINKEDIN = "https://www.linkedin.com/in/mohammad-amin-mojaddami/"

DOCS = [
    ("01a — Phase 0 Source Intake and Phase 1 Questions.md", "ورودی منبع و پرسش‌های فاز ۱", "Source Intake & Phase 1 Questions", "بخش اول · شناخت مسئله", "Part One · Understanding the Problem"),
    ("02 — Q1a Problem Statement.md", "صورت مسئله", "Problem Statement", "بخش اول · شناخت مسئله", "Part One · Understanding the Problem"),
    ("03 — Q1b Stakeholder Map.md", "نقشه ذی‌نفعان", "Stakeholder Map", "بخش اول · شناخت مسئله", "Part One · Understanding the Problem"),
    ("04 — Q1c JTBD Canvas.md", "بوم JTBD", "JTBD Canvas", "بخش اول · شناخت مسئله", "Part One · Understanding the Problem"),
    ("05 — Q2 User Research Plan.md", "طرح پژوهش کاربر", "User Research Plan", "بخش اول · شناخت مسئله", "Part One · Understanding the Problem"),
    ("01b — F1 Tariff Verification.md", "آزمون F1: یکسانی تعرفه", "F1: Tariff Verification", "بخش دوم · شواهد و بازار", "Part Two · Evidence & Market"),
    ("06 — Q3 Competitive Analysis.md", "تحلیل رقبا و بنچمارک", "Competitive Analysis & Benchmark", "بخش دوم · شواهد و بازار", "Part Two · Evidence & Market"),
    ("07 — Q4 Solutions & Prioritization.md", "راهکارها و اولویت‌بندی", "Solutions & Prioritization", "بخش دوم · شواهد و بازار", "Part Two · Evidence & Market"),
    ("07b — Smart Pick Scoring Spec.md", "مشخصات موتور Smart Pick", "Smart Pick Scoring Spec", "بخش سوم · طراحی محصول", "Part Three · Product Design"),
    ("08 — Q5 PRD.md", "سند نیازمندی‌های محصول (PRD)", "Product Requirements Document", "بخش سوم · طراحی محصول", "Part Three · Product Design"),
    ("09 — Q6 Wireframe & Team Q&A.md", "وایرفریم و پرسش‌های تیم", "Wireframe & Team Questions", "بخش سوم · طراحی محصول", "Part Three · Product Design"),
    ("10 — Q7 Test Plan.md", "برنامه آزمون و ثبت رویدادها", "Test Plan & Instrumentation", "بخش چهارم · اعتبارسنجی", "Part Four · Validation"),
    ("01 — Assumptions & Data Register.md", "ثبت مفروضات و داده‌ها", "Assumptions & Data Register", "بخش چهارم · اعتبارسنجی", "Part Four · Validation"),
]

# ---------------------------------------------------------------- helpers
def font_face(path, weight):
    import base64
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    return ("@font-face{font-family:'Vazirmatn';font-weight:%d;font-display:swap;"
            "src:url(data:font/ttf;base64,%s) format('truetype')}" % (weight, b64))

def strip_frontmatter(text):
    if text.startswith("---"):
        m = re.match(r"^---\n.*?\n---\n", text, re.S)
        if m:
            return text[m.end():]
    return text

def _norm_key(s):
    s = s.strip()
    for a, b in zip("۰۱۲۳۴۵۶۷۸۹", "0123456789"):
        s = s.replace(a, b)
    s = s.lower()
    if "—" in s:
        s = s.split("—", 1)[1]
    if s.endswith(".md"):
        s = s[:-3]
    return re.sub(r"\s+", " ", s).strip()

WIKI_TARGETS = {_norm_key(fname): "ch%d" % i for i, (fname, *_rest) in enumerate(DOCS, start=1)}

WIREFRAME = {
"fa": '''<figure class="wf-fig">
<div class="wf-row">
  <div class="wf-phone">
    <div class="wf-top">نتایج شخص ثالث</div>
    <div class="wf-card wf-guide">
      <div class="wf-title">راهنمای انتخاب</div>
      <div class="wf-line">۴ سؤال کوتاه؛ پاسخ‌ها فقط برای مرتب‌کردن پیشنهادها استفاده می‌شود.</div>
      <div class="wf-btn">شروع راهنما</div>
    </div>
    <div class="wf-card wf-pick">
      <div class="wf-tag">پیشنهاد پیش‌فرض</div>
      <div class="wf-title">بیمه البرز</div>
      <div class="wf-line">چرا این؟ تناسب پوشش با انتخاب شما</div>
      <div class="wf-line wf-muted">داده ناقص: قیمت نمونه</div>
    </div>
    <div class="wf-list"><span></span><span></span><span></span></div>
    <div class="wf-note">فهرست کامل همیشه در دسترس است</div>
  </div>
  <div class="wf-phone">
    <div class="wf-top">گام ۱ از ۴</div>
    <div class="wf-progress"><span></span></div>
    <div class="wf-title">کدام برای شما مهم‌تر است؟</div>
    <div class="wf-opt">قیمت مناسب</div>
    <div class="wf-opt wf-selected">اطمینان از رسیدگی به خسارت</div>
    <div class="wf-opt">سرعت و دسترسی</div>
    <div class="wf-opt wf-ghost">نمی‌دانم</div>
    <div class="wf-note">چرا می‌پرسیم؟ این پاسخ وزن معیارها را تغییر می‌دهد.</div>
    <div class="wf-nav">بعدی</div>
  </div>
</div>
<figcaption class="wf-cap">وایرفریم شماتیک (نه طراحی نهایی). نسخه قابل کلیک: <code>prototype.html</code>. جای ورود راهنما (کنار فهرست یا پیش از قیمت) تصمیم باز است.</figcaption>
</figure>''',
"en": '''<figure class="wf-fig">
<div class="wf-row">
  <div class="wf-phone">
    <div class="wf-top">Third-party results</div>
    <div class="wf-card wf-guide">
      <div class="wf-title">Choice guide</div>
      <div class="wf-line">4 short questions; answers are used only to order the offers.</div>
      <div class="wf-btn">Start guide</div>
    </div>
    <div class="wf-card wf-pick">
      <div class="wf-tag">Default pick</div>
      <div class="wf-title">Alborz Insurance</div>
      <div class="wf-line">Why this? Coverage fit with your answer</div>
      <div class="wf-line wf-muted">Incomplete data: illustrative price</div>
    </div>
    <div class="wf-list"><span></span><span></span><span></span></div>
    <div class="wf-note">The full list is always available</div>
  </div>
  <div class="wf-phone">
    <div class="wf-top">Step 1 of 4</div>
    <div class="wf-progress"><span></span></div>
    <div class="wf-title">What matters most to you?</div>
    <div class="wf-opt">Affordable price</div>
    <div class="wf-opt wf-selected">Confidence in claim handling</div>
    <div class="wf-opt">Speed and access</div>
    <div class="wf-opt wf-ghost">I don't know</div>
    <div class="wf-note">Why do we ask? This answer changes the weight of the criteria.</div>
    <div class="wf-nav">Next</div>
  </div>
</div>
<figcaption class="wf-cap">Schematic wireframe (not final design). Clickable version: <code>prototype.html</code>. The guide's entry point (beside the list or before prices) is an open decision.</figcaption>
</figure>''',
}

CHAPTER_SUMMARIES = {
"01a — Phase 0 Source Intake and Phase 1 Questions.md": (
 "این فصل نشان می‌دهد شواهد از کجا آمده‌اند و کدام پرسش‌ها پاسخ گرفته‌اند. خروجی: مرز روشن میان آنچه می‌دانیم و آنچه فرض است.",
 "Where the evidence came from and which questions it answers. Output: a clear line between what is known and what is assumed."),
"02 — Q1a Problem Statement.md": (
 "فرض پروژه این است که تشخیص اهمیت تفاوت سقف تعهد، شرایط پرداخت و شاخص‌های خدمات برای نیاز شخصی می‌تواند دشوار باشد. این فرض با داده رفتاری بیمه‌بازار سنجیده نشده است.",
 "The project hypothesises that relating liability limits, payment terms and service indicators to personal needs can be difficult. This has not been measured with BimehBazaar behavioural data."),
"03 — Q1b Stakeholder Map.md": (
 "خریدار مخاطب اصلی طراحی است؛ پشتیبانی، فنی و داده، مالی، شبکه فروش و حقوقی هرکدام نقشی دارند. این تقسیم نقش پیشنهادی است و ساختار داخلی بیمه‌بازار را توصیف نمی‌کند.",
 "The buyer is the primary audience for the design; support, engineering/data, finance, the sales network and legal each have a role. This division of roles is a proposal and does not describe BimehBazaar's internal structure."),
"04 — Q1c JTBD Canvas.md": (
 "کار کاربر «انتخاب مطمئن» است، نه «ارزان‌ترین». این بوم یک فرضیه ساختاریافته برای پژوهش است، نه یافته میدانی.",
 "The user's job is a confident choice, not the cheapest one. This canvas is a structured hypothesis for research, not field evidence."),
"05 — Q2 User Research Plan.md": (
 "به‌جای مصاحبه، ۷۱۴ نظر عمومی بررسی شد. قیمت پرتکرارترین موضوع است و بعضی خریداران با وجود نداشتن تجربه خسارت، بیمه را پیشنهاد کرده‌اند؛ این داده نرخ نمی‌دهد و نمایندهٔ کل خریداران نیست.",
 "Instead of interviews, 714 public reviews were analysed. Price is the most frequent theme, and some buyers recommend an insurer despite having no claim experience; the data cannot estimate rates and is not representative of all buyers."),
"01b — F1 Tariff Verification.md": (
 "تعرفه پایه ثالث یکسان است؛ تفاوت قیمت از تخفیف پلتفرم و پوشش می‌آید. نتیجه: رقابت روی قیمت بی‌معنا و رقابت روی انتخاب معنادار است.",
 "The base third-party tariff is identical; price differences come from platform discounts and coverage. Competing on price is meaningless; competing on choice is not."),
"06 — Q3 Competitive Analysis.md": (
 "بیمه‌بازار مقایسه، مرتب‌سازی پیشنهادی و پیشنهاد ویژه دارد؛ تفاوت پیشنهادی پروژه این است که نشان دهد پاسخ کاربر چطور بر پیشنهاد اثر گذاشته است.",
 "BimehBazaar already has comparison, a suggested sort and a special offer; the project's proposed difference is showing how the user's answer affected the recommendation."),
"07 — Q4 Solutions & Prioritization.md": (
 "ده راهکار سنجیده شد، اما RICE محصول اصلی را پایین می‌آورد. تصمیم: MVP شش‌راهکاری حول کارت Smart Pick؛ نشان خسارت و نمایش اقساط اگر مستقل شدنی باشند، زودتر قابل آزمون‌اند.",
 "Ten solutions were scored, but RICE ranks the core product low. Decision: a six-solution MVP around the Smart Pick card; the loss-quality badge and instalment display can be tested earlier if they can ship independently."),
"07b — Smart Pick Scoring Spec.md": (
 "امتیاز = ۴۰٪ کیفیت خسارت + ۳۵٪ تناسب + ۱۵٪ قیمت + ۱۰٪ دسترسی. وزن‌ها فرض طراحی‌اند و دو موضوع دوباره‌شماری و داده ناموجود باز مانده است.",
 "Score = 40% claim quality + 35% fit + 15% price + 10% access. Weights are design judgements; double counting and missing data remain open."),
"08 — Q5 PRD.md": (
 "PRD نسخه ۱: راهنمای اختیاری چهارسؤالی که فهرست کامل را حذف نمی‌کند. شاخص ستاره: نرخ تبدیل مقایسه به خرید.",
 "PRD v1: an optional four-question guide that keeps the full list. North-star metric: comparison-to-purchase conversion."),
"09 — Q6 Wireframe & Team Q&A.md": (
 "وایرفریم شماتیک، پرسش‌های تیم و برنامه سه‌فازی لانچ. جای ورود راهنما (کنار فهرست یا پیش از قیمت) تصمیم باز است.",
 "Schematic wireframe, team questions and a three-phase launch plan. The guide's entry point (beside the list or before prices) is an open decision."),
"10 — Q7 Test Plan.md": (
 "ابتدا مسیر فعلی اندازه‌گیری می‌شود، سپس آزمون کاربردپذیری و A/B روی نرخ تبدیل مقایسه به خرید. پایه واقعی نامشخص است و نتیجه فقط برای ثالث موبایل معتبر است.",
 "First the current flow is measured, then usability testing and an A/B test on comparison-to-purchase conversion. The real baseline is unknown and the result is valid only for mobile third-party cover."),
"01 — Assumptions & Data Register.md": (
 "ثبت همه شواهد، فرض‌ها و اعداد با شناسه، منبع و وضعیت. این فصل مرجع راستی‌آزمایی ادعاهای سند است.",
 "Every finding, assumption and number with an ID, source and status. This chapter is the reference for checking the document's claims."),
}

def prep_md(text):
    def wiki(m):
        label = m.group(1).strip()
        shown = (m.group(2) or label).strip()
        target = WIKI_TARGETS.get(_norm_key(label))
        if target:
            return '<a href="document.html#%s">%s</a>' % (target, shown)
        return shown
    return re.sub(r"\[\[([^\]|]+?)(?:\|([^\]]+))?\]\]", wiki, text)

def clean_refs(html):
    html = re.sub(r"assets/sources/[A-Za-z0-9._\-]+/", "", html)
    html = html.replace("assets/sources/", "")
    html = re.sub(r"<code>[A-Za-z]:\\[^<]*</code>", "<code>this project</code>", html)
    return html

def shift_headings(html):
    html = re.sub(r'<h4>(.*?)</h4>', r'<h5>\1</h5>', html, flags=re.S)
    html = re.sub(r'<h3>(.*?)</h3>', r'<h4>\1</h4>', html, flags=re.S)
    return re.sub(r'<h2>(.*?)</h2>', r'<h3>\1</h3>', html, flags=re.S)

def anchor_h2(html, prefix):
    n = [0]
    def rep(m):
        n[0] += 1
        return '<h3 id="%s-h%d">%s</h3>' % (prefix, n[0], m.group(1))
    # Shift heading levels down one step so each chapter has a single h2 title.
    html = re.sub(r'<h4>(.*?)</h4>', r'<h5>\1</h5>', html, flags=re.S)
    html = re.sub(r'<h3>(.*?)</h3>', r'<h4>\1</h4>', html, flags=re.S)
    return re.sub(r'<h2(?: id="[^"]*")?>(.*?)</h2>', rep, html, flags=re.S)

# ---------------------------------------------------------------- convert
md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "attr_list"])
sections, translated = [], []

for idx, (fname, title_fa, title_en, part_fa, part_en) in enumerate(DOCS, start=1):
    path = os.path.join(PROJECT, fname)
    if not os.path.isfile(path):
        continue
    raw = prep_md(strip_frontmatter(open(path, encoding="utf-8").read()))
    md.reset()
    html = md.convert(raw)
    html = re.sub(r"^\s*<h1[^>]*>.*?</h1>", "", html, count=1, flags=re.S)
    sec_id = "ch%d" % idx
    html = anchor_h2(html, sec_id)
    html = clean_refs(html)
    html = re.sub(r'<table>(.*?)</table>', r'<div class="table-wrap"><table>\1</table></div>', html, flags=re.S)
    html = html.replace("<!--WIREFRAME-->", WIREFRAME["fa"])

    en_body = ""
    en_path = os.path.join(PROJECT, "en", fname)
    if os.path.isfile(en_path):
        en_raw = prep_md(strip_frontmatter(open(en_path, encoding="utf-8").read()))
        md.reset()
        en_html = md.convert(en_raw)
        en_html = re.sub(r"^\s*<h1[^>]*>.*?</h1>", "", en_html, count=1, flags=re.S)
        en_body = '<div class="chapter-body en">%s</div>' % re.sub(r'<table>(.*?)</table>', r'<div class="table-wrap"><table>\1</table></div>', shift_headings(clean_refs(en_html)), flags=re.S).replace("<!--WIREFRAME-->", WIREFRAME["en"])
        translated.append(fname)

    sections.append(dict(id=sec_id, num=idx, title_fa=title_fa, title_en=title_en,
                         part_fa=part_fa, part_en=part_en, html=html, en_body=en_body, _fname=fname))

fonts_css = "\n".join([
    font_face(os.path.join(FONTS, "Vazirmatn-Regular.ttf"), 400),
    font_face(os.path.join(FONTS, "Vazirmatn-Medium.ttf"), 500),
    font_face(os.path.join(FONTS, "Vazirmatn-Bold.ttf"), 700),
])

d3_src = open(D3_PATH, encoding="utf-8").read() if os.path.isfile(D3_PATH) else ""

# ---------------------------------------------------------------- css
CSS = """
:root{
  --bg:#FBFAF9; --panel:#FFFFFF; --ink:#111C2B; --ink-2:#43536B; --ink-3:#59697D;
  --line:#E4E9EF; --line-2:#EEF2F6; --quote:#F3F6F9; --code:#F1F4F7;
  --warm:#F5F2EE; --rule:#D9E0E8;
  --accent:#C4775D; --accent-ink:#8E4A32;
  --accent-soft:color-mix(in oklch,#C4775D,white 84%);
  --accent-line:color-mix(in oklch,#C4775D,white 60%);
  --navy:#172333;
  --maxw:1180px; --prose:860px;
  --shadow-sm:0 1px 2px rgba(17,28,43,.05);
  --shadow-md:0 4px 16px rgba(17,28,43,.07);
  --shadow-lg:0 12px 40px rgba(17,28,43,.10);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth; scroll-padding-top:96px}
body{
  margin:0; background:var(--bg); color:var(--ink);
  font-family:'Vazirmatn',system-ui,sans-serif; font-size:16px; line-height:1.9;
  -webkit-font-smoothing:antialiased;
}
html[data-lang="fa"] .en{display:none!important}
html[data-lang="en"] .fa{display:none!important}
html[data-lang="en"]{direction:ltr}
html[data-lang="en"] body{direction:ltr}

/* ---------- glass header ---------- */
.hdr{
  position:sticky; top:0; z-index:100;
  background:rgba(255,255,255,.58);
  -webkit-backdrop-filter:saturate(200%) blur(22px);
  backdrop-filter:saturate(200%) blur(22px);
  border-bottom:1px solid rgba(17,28,43,.10);
  box-shadow:0 1px 0 rgba(255,255,255,.7) inset, 0 1px 12px rgba(17,28,43,.04);
}
.hdr-in{
  max-width:var(--maxw); margin:0 auto; padding:11px 26px;
  display:flex; align-items:center; gap:20px;
}
.brand{display:flex; align-items:center; gap:11px; text-decoration:none; color:var(--ink); flex:none}
.blogo{height:26px; width:auto; display:block; flex:none}
.btxt{display:flex; flex-direction:column; line-height:1.35}
.btxt b{font-size:13px; font-weight:700; letter-spacing:-.1px}
.btxt span{font-size:10.5px; color:var(--ink-3); font-weight:400}
.hnav{display:flex; align-items:center; gap:2px; margin-inline-start:auto; flex-wrap:wrap}
.hnav a{
  font-size:12.5px; color:var(--ink-2); text-decoration:none; padding:7px 11px;
  border-radius:8px; transition:.18s; white-space:nowrap; font-weight:500;
}
.hnav a:hover{background:rgba(17,28,43,.055); color:var(--ink)}
.hnav a.on{background:var(--navy); color:#fff}
.langswitch{
  display:inline-flex; background:rgba(17,28,43,.06); border-radius:9px; padding:2px;
  gap:2px; flex:none; margin-inline-start:10px;
}
.langswitch button{
  border:0; background:none; font-family:inherit; font-size:11px; font-weight:600;
  color:var(--ink-3); padding:5px 11px; border-radius:7px; cursor:pointer; transition:.15s;
}
.langswitch button[aria-pressed="true"]{background:var(--panel); color:var(--ink); box-shadow:var(--shadow-sm)}

/* ---------- layout ---------- */
.wrap{max-width:var(--maxw); margin:0 auto; padding:0 26px}
.prose{max-width:var(--prose); margin:0 auto}
main{padding:0 0 110px}

/* ---------- hero ---------- */
.hero{padding:64px 0 44px; position:relative; text-align:start}
.hero::after{
  content:""; position:absolute; inset-inline:26px; bottom:0; height:1px;
  background:linear-gradient(90deg,transparent,var(--rule) 18%,var(--rule) 82%,transparent);
}
.kicker{
  font-size:11.5px; color:var(--accent-ink); font-weight:600; letter-spacing:.4px;
  margin-bottom:16px; display:inline-flex; align-items:center; gap:9px;
}
.kicker::before{content:""; width:22px; height:1.5px; background:var(--accent); border-radius:1px}
h1.hero-t{
  font-size:40px; line-height:1.32; margin:0 0 20px; font-weight:700; letter-spacing:-.9px;
  max-width:900px;
}
.hero-heading{display:flex; align-items:center; gap:clamp(20px,4vw,55px); justify-content:space-between}
.hero-heading .hero-t{flex:1}
.case-logo{display:block; width:clamp(210px,39.9vw,483px); max-width:60%; height:auto; flex:none}
.case-hero{margin-top:30px; padding:clamp(26px,4vw,54px); border-radius:28px; background:#f1e9e2; display:grid; grid-template-columns:minmax(0,1fr) minmax(260px,.8fr); gap:40px; align-items:center}
.case-hero .case-logo{width:140px; max-width:100%; margin-bottom:28px}
.case-hero h1{font-size:clamp(30px,3.6vw,48px); line-height:1.45; margin:0 0 18px; letter-spacing:-1px}
.case-hero .lede{margin-bottom:22px}
.case-visual{background:#fff; border:1px solid #e7ddd5; border-radius:20px; padding:18px; box-shadow:0 20px 45px rgba(23,35,51,.09)}
.case-visual-head{display:flex; justify-content:space-between; align-items:center; gap:10px; font-size:12px; color:var(--ink-2); margin-bottom:15px}
.case-option{padding:14px; margin-top:8px; border:1px solid var(--line); border-radius:12px; font-size:13px; background:#fff}
.case-option strong{display:block; color:var(--ink); margin-bottom:3px}
.case-option.selected{background:#f9f1eb; border-color:#d9b4a5}
.case-visual small{display:block; color:var(--ink-3); margin-top:14px; line-height:1.7}
.story-grid{display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:start}
.story-panel{background:var(--panel); border:1px solid var(--line); border-radius:18px; padding:26px; height:100%}
.story-panel h3{font-size:19px; margin:0 0 10px}
.story-panel p{color:var(--ink-2); margin:0; line-height:2}
.evidence-image{display:block; width:100%; max-height:430px; object-fit:contain; object-position:top; background:#fff; border:1px solid var(--line); border-radius:14px}
.story-caption{font-size:12px; color:var(--ink-3); line-height:1.8; margin-top:8px}
.case-flow{display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:10px; margin:18px 0 28px}
.case-flow div{padding:14px; border:1px solid var(--line); border-top:3px solid var(--accent); border-radius:10px; background:var(--panel); font-size:13px; color:var(--ink-2)}
.case-flow strong{display:block; color:var(--ink); margin-bottom:4px}
.journey{display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin-top:22px}
.journey div{border-top:2px solid var(--accent); padding:13px 4px; color:var(--ink-2); font-size:13px}
.journey b{display:block; color:var(--ink); font-size:15px; margin-bottom:5px}
.lede{font-size:16.5px; color:var(--ink-2); line-height:1.95; margin:0 0 30px; max-width:760px}
.meta{display:flex; flex-wrap:wrap; gap:10px; margin-bottom:30px}
.metaitem{
  display:flex; align-items:center; gap:10px; background:var(--panel);
  border:1px solid var(--line); border-radius:11px; padding:11px 15px; box-shadow:var(--shadow-sm);
}
.metaitem .ico{width:18px;height:18px;color:var(--navy);flex:none}
.metaitem div{display:flex; flex-direction:column; line-height:1.45}
.metaitem span{font-size:10.5px; color:var(--ink-3)}
.metaitem b{font-size:12.5px; font-weight:600; color:var(--ink)}

/* ---------- buttons ---------- */
.cta{
  display:inline-flex; align-items:center; gap:9px; background:var(--navy); color:#fff;
  text-decoration:none; font-size:13.5px; font-weight:500; padding:12px 20px;
  border-radius:10px; transition:.18s; box-shadow:var(--shadow-sm);
}
.cta:hover{background:#0B1420; transform:translateY(-1px); box-shadow:var(--shadow-md)}
.cta.ghost{background:var(--panel); color:var(--ink); border:1px solid var(--line)}
.cta.ghost:hover{background:var(--warm); border-color:var(--rule)}
.cta svg{opacity:.75; flex:none}
html[data-lang="en"] .cta svg.fwd{transform:scaleX(-1)}

/* ---------- section headings ---------- */
.sec{padding:52px 0 0}
.sec-h{display:flex; align-items:baseline; gap:12px; margin-bottom:8px}
.sec-h h2{font-size:23px; margin:0; font-weight:700; letter-spacing:-.4px}
.sec-h .n{
  font-size:11px; font-weight:700; color:var(--accent-ink); background:var(--accent-soft);
  border:1px solid var(--accent-line); border-radius:6px; padding:2px 7px; flex:none;
}
.sec-sub{font-size:13.5px; color:var(--ink-3); margin:0 0 26px}
.divider{
  height:1px; margin:52px 0 0;
  background:linear-gradient(90deg,transparent,var(--rule) 15%,var(--rule) 85%,transparent);
}

/* ---------- finding cards ---------- */
.cards{display:grid; grid-template-columns:repeat(auto-fit,minmax(268px,1fr)); gap:14px}
.card{
  background:var(--panel); border:1px solid var(--line); border-radius:14px;
  padding:20px 22px; box-shadow:var(--shadow-sm); transition:.2s;
  display:flex; flex-direction:column; gap:9px;
}
.card:hover{border-color:var(--rule); box-shadow:var(--shadow-md); transform:translateY(-2px)}
.card .tag{
  font-size:10px; font-weight:600; color:var(--ink-3); letter-spacing:.5px;
  text-transform:uppercase;
}
.card .big{font-size:31px; font-weight:700; line-height:1.15; letter-spacing:-1.2px; color:var(--navy)}
.card .big em{font-style:normal; font-size:16px; font-weight:500; color:var(--ink-3); letter-spacing:0}
.card p{margin:0; font-size:13.5px; color:var(--ink-2); line-height:1.85}
.card a{font-size:12px; color:var(--accent-ink); text-decoration:none; font-weight:500; margin-top:2px}
.card a:hover{text-decoration:underline}

/* ---------- chapters ---------- */
.chapter{padding:46px 0 0; scroll-margin-top:92px}
.chapter-head{display:flex; gap:14px; align-items:flex-start; margin-bottom:8px}
.chapter-num{
  flex:none; width:34px; height:34px; border-radius:10px; display:flex;
  align-items:center; justify-content:center; font-size:13px; font-weight:700;
  background:var(--accent-soft); color:var(--accent-ink); border:1px solid var(--accent-line);
}
.chapter-part{font-size:11px; color:var(--ink-3); margin-bottom:3px; font-weight:500}
.chapter-head h2{font-size:25px; margin:0; font-weight:700; letter-spacing:-.5px; line-height:1.4}
.chapter-body{max-width:var(--prose)}
.chapter-body h3{
  font-size:18.5px; margin:38px 0 12px; font-weight:700; letter-spacing:-.3px;
  padding-bottom:9px; border-bottom:1px solid var(--line-2); scroll-margin-top:92px;
}
.chapter-body h4{font-size:15.5px; margin:26px 0 9px; font-weight:600}
.chapter-body h5{font-size:14px; margin:20px 0 7px; font-weight:600; color:var(--ink-2)}
.chapter-body p{margin:0 0 15px; line-height:1.95}
.chapter-body ul,.chapter-body ol{margin:0 0 16px; padding-inline-start:22px}
.chapter-body li{margin-bottom:7px; line-height:1.9}
.chapter-body strong{font-weight:600; color:var(--ink)}
.chapter-body a{color:var(--accent-ink); text-decoration:none; border-bottom:1px solid var(--accent-line)}
.chapter-body a:hover{border-bottom-color:var(--accent)}
.chapter-body hr{border:0; height:1px; background:var(--line); margin:30px 0}

/* ---------- tables ---------- */
.table-wrap{overflow-x:auto; max-width:100%; margin:0 0 22px; border:1px solid var(--line); border-radius:10px; background:var(--panel); -webkit-overflow-scrolling:touch}
.table-wrap table{margin:0; border:0; border-radius:0; min-width:100%}
.chapter-body table,.datatable{
  width:100%; border-collapse:collapse; margin:0 0 22px; font-size:13px;
  background:var(--panel); border:1px solid var(--line); border-radius:10px; overflow:hidden;
}
.chapter-body th,.datatable th{
  background:var(--quote); font-weight:600; text-align:start; padding:10px 13px;
  border-bottom:1px solid var(--line); font-size:12px; color:var(--ink-2);
}
.chapter-body td,.datatable td{
  padding:10px 13px; border-bottom:1px solid var(--line-2); vertical-align:top; line-height:1.75;
}
.chapter-body tr:last-child td,.datatable tr:last-child td{border-bottom:0}
.chapter-body tbody tr:hover,.datatable tbody tr:hover{background:rgba(23,35,51,.018)}

/* ---------- code & quotes ---------- */
code{
  background:var(--code); padding:2px 6px; border-radius:5px; font-size:12.5px;
  font-family:ui-monospace,Consolas,monospace; direction:ltr; display:inline-block;
}
pre{
  background:var(--code); padding:16px 18px; border-radius:10px; overflow-x:auto;
  direction:ltr; text-align:left; font-size:12.5px; line-height:1.7; margin:0 0 22px;
  border:1px solid var(--line);
}
pre code{background:none; padding:0; display:block}
blockquote{
  margin:0 0 22px; padding:15px 19px; background:var(--quote); border-radius:0 10px 10px 0;
  border-inline-start:3px solid var(--accent-line); color:var(--ink-2); font-size:14px;
}
html[data-lang="en"] blockquote{border-radius:10px 0 0 10px}

/* ---------- charts ---------- */
.chart-card{
  background:var(--panel); border:1px solid var(--line); border-radius:14px;
  padding:22px 24px; margin:26px 0; box-shadow:var(--shadow-sm);
}
.chart-title{font-size:14px; font-weight:600; margin-bottom:5px}
.chart-note{font-size:12px; color:var(--ink-3); margin:0 0 16px; line-height:1.7}
.chart svg{display:block; width:100%; height:auto; overflow:visible}
.chart .axis text{font-size:11px; fill:var(--ink-3); font-family:'Vazirmatn',sans-serif}
.chart .lbl{font-size:12px; fill:var(--ink); font-family:'Vazirmatn',sans-serif}
.chart .val{font-size:11.5px; fill:var(--ink-2); font-family:'Vazirmatn',sans-serif}
.chart .grid line{stroke:var(--line-2); stroke-width:1}
.chart .lbl{direction:rtl; unicode-bidi:plaintext}
html[data-lang="en"] .chart .lbl{direction:ltr}
.chart .val{direction:ltr; unicode-bidi:plaintext}
.chart-table{width:100%; border-collapse:collapse; margin-top:18px; font-size:12px; text-align:start}
.chart-table th,.chart-table td{border-bottom:1px solid var(--line); padding:9px 7px; text-align:start; vertical-align:top}
.chart-table th{color:var(--ink-2)}
.chart-table td:not(:first-child){white-space:nowrap; font-variant-numeric:tabular-nums}
.chart-detail summary{cursor:pointer; color:var(--accent-ink); font-size:13px; margin-top:14px}
[data-reveal].animate__animated{--animate-duration:1.25s}
@keyframes caseFadeUp{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
[data-reveal].animate__fadeInUp{animation-name:caseFadeUp}

/* ---------- author card (navy) ---------- */
.author{
  background:var(--navy); border-radius:16px; padding:26px 28px; color:#fff;
  display:flex; gap:18px; align-items:flex-start; margin:34px 0 0;
  box-shadow:var(--shadow-lg);
}
.avatar{
  flex:none; width:52px; height:52px; border-radius:13px; display:flex;
  align-items:center; justify-content:center; font-size:20px; font-weight:700;
  background:rgba(255,255,255,.13); border:1px solid rgba(255,255,255,.18); color:#fff;
}
.author .who{font-size:16px; font-weight:700; margin-bottom:2px; letter-spacing:-.2px}
.author .role{font-size:12px; color:rgba(255,255,255,.62); margin-bottom:11px}
.author p{font-size:13px; color:rgba(255,255,255,.82); line-height:1.85; margin:0 0 15px; max-width:640px}
.author .links{display:flex; gap:9px; flex-wrap:wrap}
.author .links a{
  display:inline-flex; align-items:center; gap:7px; font-size:12px; color:#fff;
  text-decoration:none; background:rgba(255,255,255,.12); border:1px solid rgba(255,255,255,.16);
  padding:7px 13px; border-radius:8px; transition:.18s;
}
.author .links a:hover{background:rgba(255,255,255,.2)}

/* ---------- footer ---------- */
.foot{
  border-top:1px solid var(--line); margin-top:70px; padding:30px 0 40px;
  display:flex; align-items:center; gap:14px; flex-wrap:wrap;
  font-size:12px; color:var(--ink-3);
}
.foot .blogo{height:20px; opacity:.55}
.foot a{color:var(--ink-2); text-decoration:none}
.foot a:hover{color:var(--ink); text-decoration:underline}
.foot .sp{flex:1}

/* ---------- TOC ---------- */
.toc{
  background:var(--panel); border:1px solid var(--line); border-radius:14px;
  padding:20px 24px; margin:0 0 12px; box-shadow:var(--shadow-sm);
}
.toc-title{font-size:11px; font-weight:600; color:var(--ink-3); letter-spacing:.5px;
  text-transform:uppercase; margin-bottom:12px}
.toc ol{margin:0; padding:0; list-style:none; counter-reset:toc}
.toc li{counter-increment:toc; margin-bottom:2px}
.toc li.case-intro{counter-increment:none}
.toc li.case-intro a::before{content:'—'}
.toc li a{
  display:flex; gap:10px; align-items:baseline; font-size:13px; color:var(--ink-2);
  text-decoration:none; padding:5px 0; border-radius:6px; transition:.15s;
}
.toc li a:hover{color:var(--ink)}
.toc li a::before{
  content:counter(toc); font-size:10.5px; color:var(--ink-3); min-width:16px;
  font-variant-numeric:tabular-nums;
}
.toc .part{
  font-size:10.5px; font-weight:600; color:var(--accent-ink); margin:14px 0 5px;
  letter-spacing:.4px;
}
.document-intro{max-width:none; padding-inline:4%;}
.document-layout{display:grid; grid-template-columns:minmax(210px,250px) minmax(0,1fr); gap:clamp(24px,4vw,64px); padding:24px 4% 0; align-items:start}
.document-layout .toc{position:sticky; top:90px; max-height:calc(100vh - 110px); overflow:auto}
.document-content{min-width:0; max-width:1100px; width:100%; margin-inline:auto}
.document-content .chapter:first-child{padding-top:0}
.profile-photo{width:132px; height:132px; object-fit:cover; border-radius:24px; float:inline-end; margin:0 0 20px 28px; border:1px solid var(--line)}
.author{position:relative}.author-school{position:absolute;inset-inline-end:28px;bottom:25px;width:88px;height:auto;filter:brightness(0) invert(1);opacity:.72}
.author .links{padding-inline-end:100px}.finding-icon{display:block;width:36px;height:36px;margin-bottom:14px;color:var(--accent-ink)}

/* ---------- misc ---------- */
.pill{
  display:inline-flex; align-items:center; gap:6px; font-size:11px; font-weight:500;
  background:var(--quote); border:1px solid var(--line); border-radius:20px; padding:4px 11px;
  color:var(--ink-2);
}
.note-box{
  background:var(--quote); border:1px solid var(--line); border-radius:11px;
  padding:15px 18px; font-size:13px; color:var(--ink-2); line-height:1.85; margin:0 0 22px;
}
.progressbar{position:fixed; top:0; inset-inline-start:0; height:2px; background:var(--accent); width:0; z-index:200}

@media(max-width:900px){
  .case-hero,.story-grid{grid-template-columns:1fr}
  .case-hero{gap:24px; margin-top:18px; padding:24px}
  .case-hero .case-logo{width:120px; margin-bottom:18px}
  .journey{grid-template-columns:1fr 1fr}
  .case-flow{grid-template-columns:1fr 1fr}
  .hdr-in{padding:10px 16px; gap:12px; flex-wrap:wrap}
  .hnav{order:3; width:100%; margin-inline-start:0; overflow-x:auto; padding-bottom:2px}
  .hnav a{font-size:12px; padding:6px 9px}
  .wrap{padding:0 16px}
  h1.hero-t{font-size:28px; letter-spacing:-.5px}
  .hero-heading{flex-wrap:wrap; gap:14px}
  .hero-heading .hero-t{flex-basis:100%}
  .case-logo{width:min(315px,100%); max-width:100%}
  .hero{padding:40px 0 30px}
  .author{flex-direction:column; padding:22px}
  .chart-card{padding:16px}
  .chapter-head h2{font-size:21px}
  .document-intro{padding-inline:4%}
  .document-layout{display:block; padding-inline:4%}
  .document-layout .toc{position:static; max-height:none; margin-bottom:30px}
  .profile-photo{width:96px; height:96px}
}
/* ---------- summary boxes + wireframe ---------- */
.exec-box{background:var(--panel); border:1px solid var(--line); border-radius:14px; padding:20px 24px; box-shadow:var(--shadow-sm); max-width:860px; margin:0 0 8px}
.exec-kicker{font-size:11px; font-weight:600; color:var(--accent-ink); letter-spacing:.02em; margin-bottom:6px}
.exec-box h2{font-size:17px; margin:0 0 10px}
.exec-box ul{margin:0; padding-inline-start:20px}
.exec-box li{margin-bottom:7px; line-height:1.85; color:var(--ink-2)}
.exec-box li strong{color:var(--ink)}
.exec-box .meta{font-size:12px; color:var(--ink-3); margin:10px 0 0}
.exec-q{font-size:14.5px; color:var(--ink); margin:0 0 10px; line-height:1.85}
.chapter-glance{max-width:var(--prose); background:var(--warm); border:1px solid var(--line); border-inline-start:3px solid var(--accent); border-radius:10px; padding:12px 16px; margin:10px 0 20px; font-size:14px; line-height:1.85; color:var(--ink-2)}
.chapter-glance strong{color:var(--ink)}
.wf-fig{margin:22px 0 26px; max-width:var(--prose)}
.wf-row{display:flex; gap:18px; flex-wrap:wrap; align-items:flex-start}
.wf-phone{flex:1 1 220px; max-width:260px; border:1.5px solid var(--line); border-radius:20px; padding:12px; background:var(--panel); box-shadow:var(--shadow-sm); font-size:12px; line-height:1.6}
.wf-top{font-size:11px; color:var(--ink-3); text-align:center; padding-bottom:8px; border-bottom:1px solid var(--line-2); margin-bottom:10px; font-weight:600}
.wf-card{border:1px solid var(--line); border-radius:10px; padding:8px 10px; margin-bottom:8px; background:var(--bg)}
.wf-guide{border-style:dashed}
.wf-pick{border-color:var(--accent-line); background:var(--accent-soft)}
.wf-tag{font-size:10px; color:var(--accent-ink); font-weight:600; margin-bottom:2px}
.wf-title{font-weight:700; font-size:12.5px; margin-bottom:3px}
.wf-line{color:var(--ink-2); font-size:11px; margin-bottom:3px}
.wf-muted{color:var(--ink-3)}
.wf-btn{margin-top:6px; display:inline-block; background:var(--navy); color:#fff; border-radius:7px; padding:4px 10px; font-size:11px; font-weight:600}
.wf-list span{display:block; height:26px; border:1px solid var(--line-2); border-radius:7px; margin-bottom:6px; background:var(--panel)}
.wf-note{color:var(--ink-3); font-size:10.5px; margin-top:6px}
.wf-progress{height:4px; background:var(--line-2); border-radius:3px; margin-bottom:12px; overflow:hidden}
.wf-progress span{display:block; width:25%; height:100%; background:var(--accent)}
.wf-opt{border:1px solid var(--line); border-radius:9px; padding:7px 10px; margin-bottom:7px; background:var(--panel); font-size:11.5px}
.wf-selected{border-color:var(--accent); background:var(--accent-soft); font-weight:600}
.wf-ghost{border-style:dashed; color:var(--ink-3)}
.wf-nav{margin-top:8px; text-align:center; background:var(--navy); color:#fff; border-radius:8px; padding:6px; font-size:11px; font-weight:600}
.wf-cap{font-size:12px; color:var(--ink-3); margin-top:10px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@media (prefers-reduced-motion: reduce){
  *,*::before,*::after{animation-duration:.001ms!important;animation-iteration-count:1!important;transition-duration:.001ms!important;scroll-behavior:auto!important}
}
@media print{
  .hdr,.progressbar,.rfab{display:none!important}
  body{background:#fff}
  .chapter{page-break-before:auto}
  .document-layout{display:block!important}
  .document-layout .toc{position:static!important;max-height:none!important;overflow:visible!important;break-inside:avoid}
  .table-wrap{overflow:visible!important}
  .table-wrap table{min-width:0}
  a{color:inherit!important}
  .chapter-body a{border-bottom:0}
}
"""

# ---------------------------------------------------------------- header
NAV = [
    ("index.html",     "خلاصه",      "Overview"),
    ("document.html",  "سند کامل",   "Document"),
    ("research.html",  "پژوهش",      "Research"),
    ("prototype.html", "پروتوتایپ",   "Prototype"),
    ("profile.html",   "درباره من",  "Profile"),
    ("resources.html", "منابع",      "Resources"),
]

def header(active):
    links = "".join(
        '<a href="%s"%s><span class="fa">%s</span><span class="en">%s</span></a>'
        % (h, ' class="on"' if h == active else "", fa, en)
        for h, fa, en in NAV)
    return """
<div class="progressbar" id="bar"></div>
<header class="hdr">
  <div class="hdr-in">
    <a class="brand" href="index.html">
      <img class="blogo" src="assets/bozhan-logo.svg" alt="Bozhan School">
      <span class="btxt">
        <b><span class="fa">پروژه پایانی مدیریت محصول</span><span class="en">Product Management Final Project</span></b>
        <span><span class="fa">مدرسه بوژان · بهار ۱۴۰۵</span><span class="en">Bozhan School · Spring 2026</span></span>
      </span>
    </a>
    <nav class="hnav">%s</nav>
    <div class="langswitch" role="group" aria-label="Language">
      <button type="button" data-setlang="fa" aria-pressed="true">FA</button>
      <button type="button" data-setlang="en" aria-pressed="false">EN</button>
    </div>
  </div>
</header>
""" % links

FOOTER = """
<footer class="wrap"><div class="foot">
  <img class="blogo" src="assets/bozhan-logo.svg" alt="Bozhan School">
  <span><span class="fa">پروژه پایانی مدیریت محصول · مدرسه بوژان · بهار ۱۴۰۵</span>
        <span class="en">Product Management Final Project · Bozhan School · Spring 2026</span></span>
  <span class="sp"></span>
  <a href="%s" target="_blank" rel="noopener">LinkedIn</a>
</div></footer>
""" % LINKEDIN

JS = """
const bar=document.getElementById('bar');
if(bar){
  addEventListener('scroll',()=>{
    const h=document.documentElement;
    const p=h.scrollTop/(h.scrollHeight-h.clientHeight||1)*100;
    bar.style.width=p+'%';
  },{passive:true});
}
const root=document.documentElement;
function setLang(lang){
  root.dataset.lang=lang; root.lang=lang;
  root.dir = lang==='en' ? 'ltr' : 'rtl';
  document.querySelectorAll('[data-setlang]').forEach(x=>
    x.setAttribute('aria-pressed', String(x.dataset.setlang===lang)));
  try{ localStorage.setItem('bozhan-lang', lang); }catch(e){}
  document.dispatchEvent(new Event('site-language-change'));
}
document.querySelectorAll('[data-setlang]').forEach(b=>{
  b.addEventListener('click',()=>setLang(b.dataset.setlang));
});
try{
  const saved=localStorage.getItem('bozhan-lang');
  if(saved==='en') setLang('en');
}catch(e){}

/* reveal on scroll */
if('IntersectionObserver' in window){
  const io=new IntersectionObserver((es)=>{
    es.forEach(e=>{
      if(e.isIntersecting){ e.target.classList.add('animate__animated','animate__fadeInUp'); io.unobserve(e.target); }
    });
  },{threshold:.12, rootMargin:'0px 0px -40px 0px'});
  document.querySelectorAll('[data-reveal]').forEach(el=>io.observe(el));
}
"""

def page(title, active, content, extra_head="", scripts=""):
    return """<!DOCTYPE html>
<html lang="fa" dir="rtl" data-lang="fa">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="پروژه پایانی مدیریت محصول — طراحی سرویس پیشنهاد شخصی‌سازی‌شده بیمه در بیمه‌بازار">
<link rel="icon" href="assets/bozhan-logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/animate.min.css">
<style>%s
%s
</style>
%s
</head>
<body>
%s
<main>%s</main>
%s
<script>%s</script>
<script>%s</script>
<script>%s</script>
</body>
</html>""" % (title, fonts_css, CSS, extra_head, header(active), content, FOOTER, d3_src if scripts else '', JS, scripts)

# ---------------------------------------------------------------- charts
CHARTS_JS = """
function renderCharts(){
if(typeof d3!=='undefined'){
  const fa=document.documentElement.dataset.lang!=='en';
  const FA=n=>fa?String(n).replace(/[0-9]/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d]).replace(/[.]/g,'٫').replace(/,/g,'٬'):String(n);
  document.querySelectorAll('.chart').forEach(el=>el.replaceChildren());
  const ACC='#C4775D', NAVY='#172333', INK2='#43536B', LINE='#E4E9EF';

  /* --- themes --- */
  const themes=document.getElementById('chart-themes');
  if(themes){
    const data=[['قیمت',174],['خسارت',108],['پشتیبانی',56],['اعتماد',51],['مدرک',49],
                ['سرعت',48],['اقساط',30],['نماینده',18],['تمدید',8],['سختی',6]];
    const labels=['Price','Claims','Support','Trust','Documents','Speed','Installments','Agent','Renewal','Difficulty'];
    const W=Math.max(themes.clientWidth||680,450), BH=38, M={t:4,r:60,b:4,l:125};
    const H=data.length*BH+M.t+M.b;
    const x=d3.scaleLinear().domain([0,180]).range([0,W-M.l-M.r]);
    const svg=d3.select(themes).append('svg').attr('viewBox','0 0 '+W+' '+H).attr('height',H);
    const g=svg.append('g').attr('transform','translate('+M.l+','+M.t+')');
    data.forEach((d,i)=>{
      const y=i*BH;
      g.append('text').attr('class','lbl').attr('x',-16).attr('y',y+23).attr('text-anchor',fa?'start':'end').text(fa?d[0]:labels[i]);
      g.append('rect').attr('x',0).attr('y',y+10).attr('width',x(d[1])).attr('height',16)
        .attr('rx',4).attr('fill', i===0?ACC:'#CBD5E1')
        .append('title').text((fa?d[0]:labels[i])+': '+FA(d[1])+(fa?' مورد':' mentions'));
      g.append('text').attr('class','val').attr('x',x(d[1])+12).attr('y',y+23)
        .attr('text-anchor','start').text(FA(d[1]));
    });
  }

  /* --- price dumbbell --- */
  const price=document.getElementById('chart-price');
  if(price){
    const data=[
          {n:'سامان',list:12209383,plat:10660000,discount:'−12.69%'},
          {n:'رازی/سینا/معلم/دی/هوشمند فردا/میهن',list:12209383,plat:10670989,discount:'−12.60%'},
          {n:'پردیس',list:12209383,plat:11353493,discount:'−7.01%'},
          {n:'دانا/البرز/ما',list:12209383,plat:11965184,discount:'−2.00%'},
          {n:'آسیا/پارسیان/نوین/کوثر',list:12209383,plat:12209383,discount:'0.00%'},
          {n:'ایران',list:12522444,plat:11895069,discount:'−5.01%'}
        ];
    const labels=['Saman','Razi / Sina / Moallem / Dey / Houshmand Farda / Mihan','Pardis','Dana / Alborz / Ma','Asia / Parsian / Novin / Kosar','Iran'];
    const W=Math.max(price.clientWidth||680,560), BH=70, M={t:8,r:50,b:26,l:24};
    const H=data.length*BH+M.t+M.b;
    const x=d3.scaleLinear().domain([10400000,12600000]).range([0,W-M.l-M.r]);
    const svg=d3.select(price).append('svg').attr('viewBox','0 0 '+W+' '+H).attr('height',H);
    const g=svg.append('g').attr('transform','translate('+M.l+','+M.t+')');
    data.forEach((d,i)=>{
      const y=i*BH+46;
      g.append('text').attr('class','lbl').attr('x',fa?W-M.l-M.r:0).attr('y',y-24).attr('text-anchor',fa?'start':'start').text(fa?d.n:labels[i]);
      g.append('line').attr('x1',x(d.list)).attr('x2',x(d.plat)).attr('y1',y).attr('y2',y)
        .attr('stroke',LINE).attr('stroke-width',2);
      g.append('circle').attr('cx',x(d.list)).attr('cy',y).attr('r',4).attr('fill',INK2)
        .append('title').text((fa?d.n:labels[i])+' | '+(fa?'قیمت فهرست: ':'Published list price: ')+FA(d.list.toLocaleString('en-US')));
      g.append('circle').attr('cx',x(d.plat)).attr('cy',y).attr('r',5.5).attr('fill',ACC)
        .append('title').text((fa?d.n:labels[i])+' | '+(fa?'قیمت بیمه‌بازار: ':'BimehBazaar price: ')+FA(d.plat.toLocaleString('en-US')));
      const pct=(1-d.plat/d.list)*100;
      if(pct>0.4){
        g.append('text').attr('class','val').attr('x',(x(d.list)+x(d.plat))/2).attr('y',y-9)
           .attr('text-anchor','middle').text(fa?FA(d.discount).replace('%','٪'):d.discount);
      } else {
        g.append('text').attr('class','val').attr('x',x(d.list)+10).attr('y',y+4)
          .attr('text-anchor','start').text(fa?'بدون تخفیف':'No discount');
      }
    });
    const number=n=>FA(n.toLocaleString('en-US'));
    price.insertAdjacentHTML('beforeend', '<details class="chart-detail"><summary>'+(fa?'مشاهدهٔ جدول قیمت‌ها':'View the price table')+'</summary><div class="table-wrap"><table class="chart-table"><thead><tr><th>'+(fa?'بیمه‌گر':'Insurer')+'</th><th>'+(fa?'قیمت فهرست':'List price')+'</th><th>'+(fa?'قیمت بیمه‌بازار':'BimehBazaar price')+'</th></tr></thead><tbody>'+data.map((d,i)=>'<tr><td>'+(fa?d.n:labels[i])+'</td><td>'+number(d.list)+'</td><td>'+number(d.plat)+'</td></tr>').join('')+'</tbody></table></div></details>');
  }

  /* --- CR ranking --- */
  const cr=document.getElementById('chart-cr');
  if(cr){
    const data=[['البرز',0.813],['ایران',0.790],['سینا',0.695],['رازی',0.680],
                ['تعاون',0.677],['پارسیان',0.655],['تجارت نو',0.435]];
    const labels=['Alborz','Iran','Sina','Razi','Taavon','Parsian','Tejarat No'];
    const W=Math.max(cr.clientWidth||680,450), BH=40, M={t:6,r:65,b:6,l:125};
    const H=data.length*BH+M.t+M.b;
    const x=d3.scaleLinear().domain([0,1]).range([0,W-M.l-M.r]);
    const svg=d3.select(cr).append('svg').attr('viewBox','0 0 '+W+' '+H).attr('height',H);
    const g=svg.append('g').attr('transform','translate('+M.l+','+M.t+')');
    data.forEach((d,i)=>{
      const y=i*BH;
      g.append('text').attr('class','lbl').attr('x',-16).attr('y',y+24).attr('text-anchor',fa?'start':'end').text(fa?d[0]:labels[i]);
      g.append('rect').attr('x',0).attr('y',y+11).attr('width',x(d[1])).attr('height',17)
        .attr('rx',4).attr('fill', i===0?ACC:'#CBD5E1')
        .append('title').text((fa?d[0]:labels[i])+': CR '+FA(d[1].toFixed(3)));
      g.append('text').attr('class','val').attr('x',x(d[1])+12).attr('y',y+24)
        .attr('text-anchor','start').text(FA(d[1].toFixed(2)));
    });
  }
}
}
renderCharts();
document.addEventListener('site-language-change',renderCharts);
"""

# ---------------------------------------------------------------- index
FINDINGS = [
    ("۲۴.۴٪", "قیمت", "۱۷۴ نظر از ۷۱۴ نظر به قیمت اشاره می‌کنند. این پرتکرارترین محور در مجموعه نظرهاست.",
     "Price", "174 of 714 reviews mention price. It is the most frequent theme in this review corpus.", "document.html#ch5"),
    ("۱۲ از ۱۲", "خسارت", "در نمونه ۷۱۴ نظری، هر ۱۲ نظر منفی درباره پرداخت خسارت است. این نمونه نماینده همه خریداران نیست.",
     "Claims", "In the 714-review sample, all 12 negative reviews concern claim payment. This sample is not representative of all buyers.", "document.html#ch5"),
    ("۱۴.۵٪", "اختلاف قیمت", "بیشترین اختلاف قیمت نهایی در جدول منتشرشده برای مدل ۱۴۰۴؛ این عدد را نباید به همه خودروها تعمیم داد.",
     "Price spread", "Maximum final-price difference in the published 1404 model table; do not generalise it to all vehicles.", "document.html#ch6"),
    ("۶.۹٪", "مدرک", "۴۹ نظر از ۷۱۴ نظر به مدارک یا اصالت بیمه‌نامه اشاره می‌کنند. کدگذاری نظرهاست، نه نرخ رهاسازی.",
     "Documents", "49 of 714 reviews mention documents or policy authenticity. This is review coding, not an abandonment rate.", "document.html#ch5"),
]
FINDINGS = [
    ('۰۱', 'مسیر فعلی', 'کاربر پس از ورود اطلاعات و تأیید شماره، فهرست گزینه‌های بیمه را می‌بیند.', 'Current journey', 'After entering details and confirming a phone number, the buyer sees the insurance options.', 'research.html'),
    ('۰۲', 'فرصت طراحی', 'پوشش، پرداخت و قیمت را در ارتباط با اولویت خریدار توضیح دهیم.', 'Design opportunity', 'Explain coverage, payment and price in relation to the buyer’s priorities.', 'document.html#problem'),
    ('۰۳', 'راهکار', 'راهنمای اختیاری همراه با دلیل پیشنهاد و دسترسی به سایر گزینه‌ها.', 'Proposal', 'An optional guide with reasons and access to all alternatives.', 'prototype.html'),
]
def build_index():
    cards = "".join("""
    <article class="card" data-reveal>
      <svg class="finding-icon" viewBox="0 0 32 32" aria-hidden="true"><rect x="2" y="2" width="28" height="28" rx="9" fill="#F3E1D7"/><path d="M9 17l5 4 9-10" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
      <div class="tag"><span class="fa">%s</span><span class="en">%s</span></div>
      <div class="big"><span class="fa">%s</span><span class="en">%s</span></div>
      <p><span class="fa">%s</span><span class="en">%s</span></p>
      <a href="%s"><span class="fa">مشاهدهٔ شواهد</span><span class="en">See the evidence</span> ←</a>
    </article>""" % (tag_fa, tag_en, big, big.translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹٪','0123456789%')).replace(' از ', ' of '), p_fa, p_en, href)
        for big, tag_fa, p_fa, tag_en, p_en, href in FINDINGS)

    content = """
<section class="wrap">
  <div class="case-hero">
    <div>
      <div class="kicker"><span class="fa">پروژه پایانی مدیریت محصول · بهار ۱۴۰۵</span><span class="en">Product management final project · Spring 2026</span></div>
      <img class="case-logo" src="assets/لوگو-فارسی-جدید-بیمه-بازار-2048.png" alt="BimehBazaar">
      <h1><span class="fa">انتخاب بیمه باید با نیاز آدم‌ها شروع شود</span><span class="en">Insurance choices should start with people’s needs</span></h1>
      <p class="lede"><span class="fa">پیشنهادی برای بیمه‌بازار: راهنمایی اختیاری که به خریدار بیمه شخص ثالث کمک می‌کند تفاوت گزینه‌ها را با توجه به اولویت خودش بفهمد.</span><span class="en">A proposal for BimehBazaar: an optional guide that helps third-party insurance buyers understand their options in light of their own priorities.</span></p>
      <div style="display:flex;gap:10px;flex-wrap:wrap"><a class="cta" href="prototype.html"><span class="fa">امتحان نمونه تعاملی</span><span class="en">Try the interactive prototype</span></a><a class="cta ghost" href="document.html"><span class="fa">مطالعه پروژه</span><span class="en">Read the project</span></a></div>
    </div>
    <div class="case-visual" aria-label="Illustrative guide preview">
      <div class="case-visual-head"><strong><span class="fa">راهنمای انتخاب بیمه</span><span class="en">Insurance choice guide</span></strong><span><span class="fa">نمونه مفهومی</span><span class="en">Concept preview</span></span></div>
      <div class="case-option"><strong><span class="fa">۱. اولویت شما چیست؟</span><span class="en">1. What matters to you?</span></strong><span class="fa">قیمت، پوشش یا کیفیت خدمات</span><span class="en">Price, coverage or service quality</span></div>
      <div class="case-option selected"><strong><span class="fa">۲. یک پیشنهاد با دلیل</span><span class="en">2. A suggestion with a reason</span></strong><span class="fa">بر اساس پاسخ‌ها و با نمایش محدودیت‌ها</span><span class="en">Based on your answers, with its limitations</span></div>
      <div class="case-option"><strong><span class="fa">۳. انتخاب با شماست</span><span class="en">3. The choice remains yours</span></strong><span class="fa">امکان بازگشت به گزینه‌های دیگر</span><span class="en">Review the other options</span></div>
      <small><span class="fa">طرح پیشنهادی است و به بیمه‌بازار متصل نیست.</span><span class="en">A proposed concept, not connected to BimehBazaar.</span></small>
    </div>
  </div>
</section>

<section class="wrap sec" id="story">
  <div class="sec-h"><span class="n"><span class="fa">۰۱</span><span class="en">01</span></span><h2><span class="fa">وقتی چند قیمت پیش روی شماست</span><span class="en">When several prices are in front of you</span></h2></div>
  <p class="sec-sub"><span class="fa">یک موقعیت فرضی برای توضیح مسئله؛ نه نقل‌قول مصاحبه.</span><span class="en">An illustrative situation, not an interview quotation.</span></p>
  <div class="story-grid">
    <div class="story-panel"><h3><span class="fa">کدام تفاوت برای من مهم است؟</span><span class="en">Which difference matters to me?</span></h3><p><span class="fa">خریداری را تصور کنید که برای خودروی خود چند پیشنهاد شخص ثالث دریافت کرده است. قیمت‌ها قابل مقایسه‌اند، اما او باید سقف تعهد، شرایط پرداخت و اطلاعات خدمات را هم در تصمیمش بسنجد. فرض پروژه این است که پیوند دادن این اطلاعات به اولویت شخصی می‌تواند به انتخاب آگاهانه کمک کند؛ اندازه و شدت این نیاز هنوز سنجیده نشده است.</span><span class="en">Imagine a driver comparing several third-party offers. Prices can be compared, but the buyer must also weigh liability limits, payment terms and service information. This project hypothesises that connecting those details to personal priorities can support an informed choice; the scale of that need has not yet been measured.</span></p></div>
    <div><img class="evidence-image" src="assets/screenshots/third-party-comparison.png" alt=""><p class="story-caption"><span class="fa">نمونه‌ای از صفحه نتایج شخص ثالث بیمه‌بازار، ثبت‌شده در آذر. این تصویر یک مشاهده از مسیر است، نه آزمون رفتار کاربران.</span><span class="en">A captured third-party results page from December. This is an observation of the flow, not a user-behaviour study.</span></p></div>
  </div>
  <div class="journey"><div><b><span class="fa">وضعیت موجود</span><span class="en">Today</span></b><span class="fa">دیدن فهرست و اطلاعات پیشنهادها</span><span class="en">See offers and their details</span></div><div><b><span class="fa">پرسش</span><span class="en">Question</span></b><span class="fa">کدام معیار با نیاز من مرتبط است؟</span><span class="en">Which criteria matter to me?</span></div><div><b><span class="fa">راهکار</span><span class="en">Proposal</span></b><span class="fa">راهنمای اختیاری و پیشنهاد توضیح‌پذیر</span><span class="en">An optional, explainable guide</span></div><div><b><span class="fa">اعتبارسنجی</span><span class="en">Validation</span></b><span class="fa">آزمون فهم و مقایسه با مسیر فعلی</span><span class="en">Test comprehension against the current flow</span></div></div>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n"><span class="fa">۰۲</span><span class="en">02</span></span><h2><span class="fa">شواهد چه می‌گویند؟</span><span class="en">What does the evidence say?</span></h2></div>
  <p class="sec-sub"><span class="fa">این داده‌ها نشانه‌هایی برای بررسی‌اند، نه اثبات رفتار همه خریداران. هر کارت به جزئیات و محدودیت‌هایش وصل است.</span>
  <span class="en">These observations guide investigation; they do not establish the behaviour of all buyers. Each card links to its evidence and limitations.</span></p>
  <div class="cards">%s</div>
</section>

<div class="wrap"><div class="divider"></div></div>

<section class="wrap sec">
  <div class="sec-h"><span class="n"><span class="fa">۰۳</span><span class="en">03</span></span><h2><span class="fa">داده‌ها در یک نگاه</span><span class="en">The data at a glance</span></h2></div>
  <p class="sec-sub"><span class="fa">داده‌های گردآوری‌شده و یک امتیاز نمونه؛ هر نمودار محدودیت خود را دارد.</span>
  <span class="en">Collected data and one illustrative score; each chart has its own limitations.</span></p>
  <div class="chart-card" data-reveal>
    <div class="chart-title"><span class="fa">محورهای تصمیم در ۷۱۴ نظر کاربران</span><span class="en">Decision axes across 714 reviews</span></div>
    <p class="chart-note"><span class="fa">کدگذاری مبتنی بر کلیدواژه در ۷۱۴ نظر ثبت‌شده در صفحات بیمه‌گران. یک نظر ممکن است چند محور داشته باشد؛ شمارش‌ها نیازمند بازبینی و نمونه غیرنماینده است.</span><span class="en">Keyword coding of 714 reviews on insurer pages. A review may contain multiple themes; counts require review and the sample is not representative.</span></p>
    <div id="chart-themes" class="chart"></div>
  </div>
  <div class="chart-card" data-reveal>
    <div class="chart-title"><span class="fa">قیمت فهرست در برابر قیمت بیمه‌بازار</span><span class="en">List price vs BimehBazaar price</span></div>
    <p class="chart-note"><span class="fa">جدول منتشرشده برای مدل ۱۴۰۴؛ نقطهٔ تیره قیمت فهرست و نقطهٔ آجری قیمت بیمه‌بازار است. محور از صفر شروع نمی‌شود؛ مقدار دقیق در جدول زیر نمودار آمده است. قیمت‌ها را به همه خودروها تعمیم ندهید.</span>
    <span class="en">Published table for model year 1404; dark dots show list price and terracotta dots show BimehBazaar price. The axis does not start at zero; exact values appear in the table below. Do not generalise to other vehicles.</span></p>
    <div id="chart-price" class="chart"></div>
  </div>
  <div class="chart-card" data-reveal>
    <div class="chart-title"><span class="fa">امتیاز نمونه CR، نیازمند راستی‌آزمایی</span><span class="en">Preliminary CR scores, inputs require verification</span></div>
    <p class="chart-note"><span class="fa">امتیاز مرکب نمونه، نه نرخ موفقیت خسارت. ورودی‌ها از شاخص‌های بیمه مرکزیِ نقل‌شده در صفحات شرکت‌ها می‌آیند؛ خطای انتساب V32 همچنان حل نشده است.</span>
    <span class="en">Illustrative composite score, not a claim success rate. Inputs are Central Insurance metrics quoted on insurer pages; the attribution issue in V32 remains unresolved.</span></p>
    <div id="chart-cr" class="chart"></div>
  </div>
</section>

<div class="wrap"><div class="divider"></div></div>

<section class="wrap sec">
  <div class="sec-h"><span class="n"><span class="fa">۰۴</span><span class="en">04</span></span><h2><span class="fa">از کجا شروع کنیم</span><span class="en">Where to start</span></h2></div>
  <p class="sec-sub"><span class="fa">سه مسیر، بسته به اینکه چقدر وقت دارید.</span><span class="en">Three paths, depending on how much time you have.</span></p>
  <div class="cards">
    <article class="card" data-reveal>
      <div class="tag"><span class="fa">۲ دقیقه</span><span class="en">2 minutes</span></div>
      <div class="big" style="font-size:18px"><span class="fa">پروتوتایپ را امتحان کنید</span><span class="en">Try the prototype</span></div>
      <p><span class="fa">چهار سؤال، یک پیشنهاد توضیح‌پذیر و گزینه‌های دیگر. منطق نمونه از سند ۰۷ب.</span>
      <span class="en">Four questions, an explained suggestion and other offers. Illustrative logic from spec 07b.</span></p>
      <a href="prototype.html"><span class="fa">باز کردن</span><span class="en">Open</span> ←</a>
    </article>
    <article class="card" data-reveal>
      <div class="tag"><span class="fa">۱۵ دقیقه</span><span class="en">15 minutes</span></div>
      <div class="big" style="font-size:18px"><span class="fa">سند کامل را بخوانید</span><span class="en">Read the document</span></div>
      <p><span class="fa">سیزده فصل، از صورت مسئله تا طرح تست، با جدول‌ها و شواهد.</span>
      <span class="en">Thirteen chapters, from problem statement to test plan, with tables and evidence.</span></p>
      <a href="document.html"><span class="fa">خواندن</span><span class="en">Read</span> ←</a>
    </article>
    <article class="card" data-reveal>
      <div class="tag"><span class="fa">۳۰ دقیقه</span><span class="en">30 minutes</span></div>
      <div class="big" style="font-size:18px"><span class="fa">روش را بررسی کنید</span><span class="en">Audit the method</span></div>
      <p><span class="fa">پیکره ۷۱۴ نظر، دیتاست‌ها، محدودیت‌ها و منبع هر عدد.</span>
      <span class="en">How 714 reviews were coded, two analogue datasets, limitations, and numeric sources.</span></p>
      <a href="research.html"><span class="fa">بررسی</span><span class="en">Audit</span> ←</a>
    </article>
  </div>
</section>

<section class="wrap sec">
  <div class="author" data-reveal>
    <img class="avatar" src="assets/my-linkedin-profile-compressed.png" alt="">
    <div>
      <div class="who"><span class="fa">%s</span><span class="en">%s</span></div>
      <div class="role"><span class="fa">طراح محصول، تهران</span><span class="en">Product Designer, Tehran</span></div>
      <p><span class="fa">طراح محصول در مسیر ورود به مدیریت محصول، با تجربهٔ کار با مشتریان و محصولات دیجیتال از سال ۱۳۹۷. در طراحی داشبوردهای B2B، تجارت الکترونیک، کشف محصول و جریان‌های عملیاتی، از تعریف مسئله و تجربهٔ کاربری تا اجرا و بررسی بده‌بستان‌های محصول فعالیت کرده‌ام.</span>
      <span class="en">Product designer transitioning into product management, with client and product work across digital products since 2018. Experienced in B2B dashboards, e-commerce, product discovery and operational workflows, from problem framing and UX to implementation and product tradeoffs.</span></p>
      <div class="links">
        <a href="%s" target="_blank" rel="noopener">
          <svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3V9zm7 0h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.4c0-1.29-.02-2.95-1.8-2.95-1.8 0-2.08 1.4-2.08 2.85V21h-4V9z"/></svg>
          <span class="fa">لینکدین</span><span class="en">LinkedIn</span></a>
        <a href="profile.html"><span class="fa">پروفایل کامل</span><span class="en">Full profile</span></a>
      </div>
    </div>
  </div>
</section>
""" % (cards, NAME_FA, NAME_EN, LINKEDIN)

    content = re.sub(r'<section class="wrap sec">\s*<div class="sec-h"><span class="n"><span class="fa">۰۳</span>.*?</section>', '', content, count=1, flags=re.S)
    content = content.replace('سیزده فصل، از صورت مسئله تا طرح تست، با جدول‌ها و شواهد.', 'روایت مسئله، شواهد، تصمیم‌های طراحی و برنامهٔ آزمون.').replace('Thirteen chapters, from problem statement to test plan, with tables and evidence.', 'The problem, evidence, design decisions and validation plan.')
    content = content.replace('پیکره ۷۱۴ نظر، دیتاست‌ها، محدودیت‌ها و منبع هر عدد.', 'تصاویر مسیرهای مقایسه و جمع‌بندی ۷۱۹ نظر از صفحات ۹ شرکت؛ این نظرها نمایندهٔ تجربهٔ همهٔ خریداران نیستند.').replace('How 714 reviews were coded, two analogue datasets, limitations, and numeric sources.', 'Comparison screenshots and a summary of 719 comments from nine insurer pages; these comments do not represent all buyers.')
    content = content.replace('منطق نمونه از سند ۰۷ب.', 'با امکان مقایسهٔ گزینه‌های دیگر.').replace('Illustrative logic from spec 07b.', 'Compare the other options as well.')
    content = content.replace('چهار سؤال، یک پیشنهاد توضیح‌پذیر و گزینه‌های دیگر. با امکان مقایسهٔ گزینه‌های دیگر.', 'پروژه بر شخص ثالث متمرکز است؛ پروتوتایپ مسیرهای بدنه و مسافرتی را نیز با داده‌های ثبت‌شده برای سناریوهای مشخص نمایش می‌دهد، نه استعلام روز.').replace('Four questions, an explained suggestion and other offers. Compare the other options as well.', 'The case focuses on third-party insurance. The prototype also explores car-body and travel journeys using recorded data for specific scenarios, not current quotes.')
    content = content.replace('<span class="fa">۰۴</span><span class="en">04</span>', '<span class="fa">۰۳</span><span class="en">03</span>')
    content = content.replace('شواهد چه می‌گویند؟', 'از مشاهده تا راهکار').replace('What does the evidence say?', 'From observation to proposal')
    content = content.replace('این داده‌ها نشانه‌هایی برای بررسی‌اند، نه اثبات رفتار همه خریداران. هر کارت به جزئیات و محدودیت‌هایش وصل است.', 'مسیر مشاهده‌شده، مسئلهٔ طراحی و راهکار پیشنهادی را دنبال کنید.').replace('These observations guide investigation; they do not establish the behaviour of all buyers. Each card links to its evidence and limitations.', 'Follow the observed journey, the design opportunity and the proposed solution.')
    content = content.replace('<div class="author" data-reveal>', '<div class="author" data-reveal><img class="author-school" src="assets/bozhan-logo.svg" alt="Bozhan School">')
    content = content.replace("__ICO_FILE__", ICONS["file"]).replace("__ICO_CAR__", ICONS["car"]) \
                     .replace("__ICO_SCALE__", ICONS["scale"]).replace("__ICO_CAL__", ICONS["cal"])
    return page("سرویس پیشنهاد شخصی‌سازی‌شده بیمه — پروژه پایانی مدیریت محصول",
                "index.html", content)

ICONS = {
  "file": '<svg class="ico" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M11.5 2.5H6a1.5 1.5 0 0 0-1.5 1.5v12A1.5 1.5 0 0 0 6 17.5h8a1.5 1.5 0 0 0 1.5-1.5V6.5z"/><path d="M11.5 2.5v4h4"/></svg>',
  "car":  '<svg class="ico" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 11.5 5 7a2 2 0 0 1 1.9-1.3h6.2A2 2 0 0 1 15 7l1.5 4.5"/><path d="M2.5 11.5h15v3a1 1 0 0 1-1 1h-1a1 1 0 0 1-1-1v-1h-9v1a1 1 0 0 1-1 1h-1a1 1 0 0 1-1-1z"/></svg>',
  "scale":'<svg class="ico" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10 3v13"/><path d="M5 16h10"/><path d="m4 7 2.5 4h-5z"/><path d="m16 7 2.5 4h-5z"/><path d="M4 7h12"/></svg>',
  "cal":  '<svg class="ico" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4.5" width="14" height="13" rx="2"/><path d="M3 8.5h14"/><path d="M7 2.5v3"/><path d="M13 2.5v3"/></svg>',
}

# ---------------------------------------------------------------- document
def build_document():
    body = []
    for s in sections:
        glance = CHAPTER_SUMMARIES.get(s["_fname"], ("", ""))
        glance_html = ""
        if glance[0]:
            glance_html = ('<div class="chapter-glance"><span class="fa"><strong>در یک نگاه:</strong> %s</span>'
                           '<span class="en"><strong>At a glance:</strong> %s</span></div>' % glance)
        body.append(
            '<section class="chapter" id="%s">'
            '<div class="chapter-head"><span class="chapter-num">%s</span>'
            '<div><div class="chapter-part"><span class="fa">%s</span><span class="en">%s</span></div>'
            '<h2><span class="fa">%s</span><span class="en">%s</span></h2></div></div>%s'
            '<div class="chapter-body fa">%s</div>%s</section>'
            % (s["id"], s["num"], s["part_fa"], s["part_en"],
               s["title_fa"], s["title_en"], glance_html, s["html"], s["en_body"]))

    rewrite_path = os.path.join(PROJECT, "bimebazar-rewrite-fa-cited.md")
    if os.path.isfile(rewrite_path):
        rewrite = open(rewrite_path, encoding="utf-8").read()
        rewrite = re.sub(r"^.*?(?=## ۱\. شناخت مسئله)", "", rewrite, count=1, flags=re.S)
        rewrite = rewrite.replace("قیمت در 174 نظر", "قیمت در ۱۷۴ نظر")
        rewrite = rewrite.replace("تا آن زمان جدول CR نمونه‌ای (illustrative) است", "تا آن زمان جدول CR صرفاً نمونه است")
        md.reset()
        rewrite_html = shift_headings(md.convert(rewrite))
        ref_targets = {"۰۱": "ch13", "۰۱ب": "ch6", "۰۲": "ch2", "۰۳": "ch3", "۰۴": "ch4", "۰۵": "ch5", "۰۶": "ch7", "۰۷": "ch8", "۰۷ب": "ch9", "۰۸": "ch10", "۰۹": "ch11", "۱۰": "ch12"}
        rewrite_html = re.sub(r"سند (۰۱ب|۰۷ب|۰[۱-۹]|۱۰)", lambda match: '<a href="#%s">%s</a>' % (ref_targets[match.group(1)], match.group(0)), rewrite_html)
        body.insert(0, '''<section class="chapter" id="case-narrative"><div class="chapter-head"><div><h2><span class="fa">روایت یکپارچهٔ پروژه</span><span class="en">Reading the case</span></h2></div></div>
        <div class="chapter-glance"><span class="fa">این بازنویسی بر پایهٔ اسناد پروژه است؛ ارجاع هر بخش به فصل مرتبط وصل است. ادعاهای مربوط به تعرفه، بنچمارک و عملکرد بیمه‌گران هنوز به بررسی منبع اولیه نیاز دارند.</span><span class="en">The detailed English chapters follow below; the integrated rewrite is currently available in Persian. Tariff, benchmark and insurer-performance claims still need primary-source verification.</span></div>
        <div class="case-flow" aria-label="Case structure"><div><strong><span class="fa">مسئله و فرض‌ها</span><span class="en">Problem and hypotheses</span></strong><span class="fa">نیاز به انتخاب آگاهانه</span><span class="en">Informed choice</span></div><div><strong><span class="fa">شواهد</span><span class="en">Evidence</span></strong><span class="fa">مسیر موجود و نظرهای عمومی</span><span class="en">Current flow and public reviews</span></div><div><strong><span class="fa">تصمیم و طراحی</span><span class="en">Decision and design</span></strong><span class="fa">راهنمای اختیاری و دلیل پیشنهاد</span><span class="en">Optional guide and rationale</span></div><div><strong><span class="fa">اعتبارسنجی</span><span class="en">Validation</span></strong><span class="fa">آزمون کاربردپذیری و مقایسه</span><span class="en">Usability and comparison tests</span></div></div>
        <div class="chapter-body fa">%s</div></section>''' % rewrite_html)

    toc, last = ['<li class="case-intro"><a href="#case-narrative"><span class="fa">روایت یکپارچهٔ پروژه</span><span class="en">Reading the case</span></a></li>'] if os.path.isfile(rewrite_path) else [], None
    for s in sections:
        if s["part_fa"] != last:
            toc.append('<div class="part"><span class="fa">%s</span><span class="en">%s</span></div>'
                       % (s["part_fa"], s["part_en"]))
            last = s["part_fa"]
        toc.append('<li><a href="#%s"><span class="fa">%s</span><span class="en">%s</span></a></li>'
                   % (s["id"], s["title_fa"], s["title_en"]))

    content = """
<section class="document-intro sec" style="padding-top:44px">
  <div class="kicker"><span class="fa">سند کامل</span><span class="en">The complete document</span></div>
  <h1 class="hero-t" style="font-size:32px">
    <span class="fa">از مسئله تا آزمون راهکار</span>
    <span class="en">From the problem to testing the solution</span>
  </h1>
  <p class="lede"><span class="fa">این سند مسیر تصمیم محصول را از مشاهده تجربه فعلی تا طراحی و برنامه آزمون دنبال می‌کند. برای رفتن به هر بخش از فهرست استفاده کنید یا به
  <a href="index.html">خلاصه</a> برگردید.</span>
  <span class="en">Thirteen chapters across four parts. For a faster read, start from the contents
  or go back to the <a href="index.html">overview</a>.</span></p>
  <div class="exec-box">
    <div class="exec-kicker"><span class="fa">خلاصه در یک صفحه</span><span class="en">Summary in one page</span></div>
    <p class="exec-q fa"><strong>سؤال پروژه:</strong> آیا می‌شود به خریدار کمک کرد تفاوت پیشنهادها را با توجه به اولویت خودش بفهمد، بدون اینکه به‌جای او تصمیم بگیریم؟</p>
    <p class="exec-q en"><strong>The project question:</strong> can a buyer be helped to understand the differences between offers according to their own priority, without deciding for them?</p>
    <ul class="fa">
      <li><strong>مسئله:</strong> خریدار با قیمت و شاخص‌های دیگری مانند سقف تعهد و شرایط پرداخت روبه‌روست؛ فرض ما این است که تشخیص اهمیت آن‌ها برای نیاز شخصی می‌تواند دشوار باشد. این رفتار هنوز اندازه‌گیری نشده است (<a href="#ch2">فصل ۲</a>).</li>
      <li><strong>شواهد:</strong> ۷۱۴ نظر کاربران بیمه‌بازار؛ قیمت پرتکرارترین موضوع (۲۴.۴٪) و همه ۱۲ نظر منفی درباره پرداخت خسارت. نرخ پایه هر طبقه خودرو یکسان است (F1) و تفاوت قیمت از تخفیف، پوشش و شرایط فروش می‌آید (<a href="#ch5">فصل ۵</a>، <a href="#ch6">فصل ۶</a>).</li>
      <li><strong>پیشنهاد:</strong> راهنمای اختیاری چهارسؤالی برای ثالث در وب موبایل که یک گزینه را با دلیل و محدودیت‌هایش نشان می‌دهد و فهرست کامل را در دسترس نگه می‌دارد (<a href="#ch10">فصل ۱۰</a>).</li>
      <li><strong>سنجش:</strong> ابتدا اندازه‌گیری مسیر فعلی، سپس آزمون کاربردپذیری و A/B روی نرخ تبدیل مقایسه به خرید، با محافظ‌های قیمت، پوشش، تمرکز بیمه‌گر و شکایت (<a href="#ch12">فصل ۱۲</a>).</li>
      <li><strong>وضعیت:</strong> سند و نمونه قابل کلیک آماده است؛ قیمت‌ها و قواعد نمونه‌اند و وزن‌ها، آستانه‌ها و داده ناقص هنوز تصمیم بازند (<a href="#ch9">فصل ۹</a>، <a href="#ch13">فصل ۱۳</a>).</li>
    </ul>
    <ul class="en">
      <li><strong>Problem:</strong> buyers encounter price and other indicators such as liability limits and payment terms. We hypothesise that relating those details to their own needs can be difficult; this behaviour has not yet been measured (<a href="#ch2">chapter 2</a>).</li>
      <li><strong>Evidence:</strong> 714 BimehBazaar user reviews; price is the most frequent theme (24.4%%) and all 12 negative reviews concern claim payment. The base tariff is identical within each vehicle class (F1); price differences come from discounts, coverage and sales terms (<a href="#ch5">chapter 5</a>, <a href="#ch6">chapter 6</a>).</li>
      <li><strong>Proposal:</strong> an optional four-question guide for third-party cover on mobile web that shows one option with its reason and limits, and keeps the full list available (<a href="#ch10">chapter 10</a>).</li>
      <li><strong>Measurement:</strong> first measure the current flow, then usability testing and an A/B test on comparison-to-purchase conversion, with price, coverage, insurer-concentration and complaint guardrails (<a href="#ch12">chapter 12</a>).</li>
      <li><strong>Status:</strong> document and clickable demo are ready; prices and rules are illustrative, and weights, thresholds and missing-data policy remain open (<a href="#ch9">chapter 9</a>, <a href="#ch13">chapter 13</a>).</li>
    </ul>
    <p class="meta"><span class="fa">این خلاصه از فصل‌های همین سند استخراج شده است؛ جزئیات، شواهد و محدودیت‌ها در فصل‌ها آمده‌اند.</span><span class="en">This summary is drawn from the chapters of this document; details, evidence and limitations are in the chapters.</span></p>
  </div>
</section>
<div class="document-layout">
  <nav class="toc" aria-label="Contents"><div class="toc-title"><span class="fa">فهرست</span><span class="en">Contents</span></div><ol>%s</ol></nav>
  <div class="document-content">%s</div>
</div>
""" % ("".join(toc), "".join(body))
    content = re.sub(r'  <div class="exec-box">.*?</section>', '</section>', content, count=1, flags=re.S)
    return page("سند کامل — پروژه پایانی مدیریت محصول", "document.html", content)

# ---------------------------------------------------------------- research
def build_research():
    themes = [("قیمت","Price",174,"۲۴.۴٪"),("خسارت","Claim",108,"۱۵.۱٪"),
              ("پشتیبانی","Support",56,"۷.۸٪"),("اعتماد","Trust",51,"۷.۱٪"),
              ("مدرک و اصالت","Documents",49,"۶.۹٪"),("سرعت و آنلاین","Speed",48,"۶.۷٪"),
              ("اقساط","Installments",30,"۴.۲٪"),("نماینده","Agent",18,"۲.۵٪"),
              ("تمدید","Renewal",8,"۱.۱٪"),("سختی خرید","Difficulty",6,"۰.۸٪")]
    theme_rows = "".join(
        '<tr><td><span class="fa">%s</span><span class="en">%s</span></td><td>%s</td><td>%s</td></tr>'
        % (fa, en, n, pct) for fa, en, n, pct in themes)

    insurers = [("تجارت نو","Tejarat-No",219),("ایران","Iran",158),("تعاون","Taavon",127),
                ("رازی","Razi",66),("پارسیان","Parsian",51),("البرز","Alborz",30),
                ("سینا","Sina",23),("آسیا","Asia",21),("دانا","Dana",19)]
    ins_rows = "".join(
        '<tr><td><span class="fa">%s</span><span class="en">%s</span></td><td>%s</td></tr>'
        % (fa, en, n) for fa, en, n in insurers)

    content = """
<section class="wrap sec" style="padding-top:44px">
  <div class="kicker"><span class="fa">پژوهش و داده</span><span class="en">Research & data</span></div>
  <h1 class="hero-t" style="font-size:32px">
    <span class="fa">روش، داده، و محدودیت‌ها</span>
    <span class="en">Method, data, and limitations</span>
  </h1>
  <p class="lede"><span class="fa">این صفحه برای کسی است که می‌خواهد اعداد را بررسی کند، نه فقط بخواند.
  هر جدول به منبعش وصل است و هر محدودیت نوشته شده.</span>
  <span class="en">This page is for someone who wants to check the numbers, not just read them.
  Every table links to its source, and every limitation is stated.</span></p>
</section>

<section class="wrap sec">
  <div class="sec-h"><h2><span class="fa">نمونه‌های واقعی صفحه مقایسه</span><span class="en">Observed comparison pages</span></h2></div>
  <p class="sec-sub"><span class="fa">تصاویر ثبت‌شده در آذر، با اطلاعات آزمایشی. تصویر ثالث نمونه‌ای از صفحه نتایج در دامنه پروژه است؛ دو مسیر دیگر برای مقایسه ارائه شده‌اند.</span><span class="en">Screenshots captured in December using test inputs. The third-party page is within this project's scope; the other two provide comparison points.</span></p>
  <div class="cards">
    <article class="card"><h3><span class="fa">بیمه شخص ثالث</span><span class="en">Third-party motor insurance</span></h3><p><span class="fa">سقف تعهد، شرایط پرداخت و پیشنهادهای بیمه‌گران.</span><span class="en">Coverage limits, payment options and insurer offers.</span></p><a href="assets/screenshots/third-party-comparison.png" target="_blank" rel="noopener"><img src="assets/screenshots/third-party-comparison.png" alt="Third-party motor insurance comparison results" loading="lazy" style="display:block;width:100%;height:220px;object-fit:cover;object-position:top;border:1px solid var(--line);border-radius:8px"></a><p><span class="fa">برای مشاهده تصویر کامل انتخاب کنید.</span><span class="en">Select to view the full screenshot.</span></p></article>
    <article class="card"><h3><span class="fa">بیمه بدنه خودرو</span><span class="en">Car body insurance</span></h3><p><span class="fa">پوشش‌های اختیاری، شیوه پرداخت و پیشنهادهای بیمه‌گران.</span><span class="en">Optional coverages, payment options and insurer offers.</span></p><a href="assets/screenshots/car-body-comparison.png" target="_blank" rel="noopener"><img src="assets/screenshots/car-body-comparison.png" alt="Car body insurance comparison results" loading="lazy" style="display:block;width:100%;height:220px;object-fit:cover;object-position:top;border:1px solid var(--line);border-radius:8px"></a><p><span class="fa">برای مشاهده تصویر کامل انتخاب کنید.</span><span class="en">Select to view the full screenshot.</span></p></article>
    <article class="card"><h3><span class="fa">بیمه مسافرتی</span><span class="en">Travel insurance</span></h3><p><span class="fa">طرح‌ها، سقف تعهد، شرکت کمک‌رسان و قیمت.</span><span class="en">Plans, coverage limits, assistance providers and prices.</span></p><a href="assets/screenshots/travel-comparison.png" target="_blank" rel="noopener"><img src="assets/screenshots/travel-comparison.png" alt="Travel insurance comparison results" loading="lazy" style="display:block;width:100%;height:220px;object-fit:cover;object-position:top;border:1px solid var(--line);border-radius:8px"></a><p><span class="fa">برای مشاهده تصویر کامل انتخاب کنید.</span><span class="en">Select to view the full screenshot.</span></p></article>
  </div>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۱</span><h2><span class="fa">پیکره نظرات کاربران</span><span class="en">The review corpus</span></h2></div>
  <p class="sec-sub"><span class="fa">۷۳۷ نظر خام از صفحات شرکت‌ها در بیمه‌بازار استخراج شد؛ ۷۱۴ نظر معتبر ماند.
  بازه: ۱۳۹۸/۰۶ تا ۱۴۰۴/۰۷.</span>
  <span class="en">737 raw reviews scraped from BimehBazaar's insurer pages; 714 valid remained.
  Range: 1398/06 to 1404/07.</span></p>
  <table class="datatable"><thead><tr>
    <th><span class="fa">شرکت</span><span class="en">Insurer</span></th>
    <th><span class="fa">تعداد نظر</span><span class="en">Reviews</span></th></tr></thead>
    <tbody>__INS_ROWS__</tbody></table>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۲</span><h2><span class="fa">محورهای تصمیم</span><span class="en">Decision axes</span></h2></div>
  <p class="sec-sub"><span class="fa">کدگذاری کلیدواژه‌ای روی متن نظرها. یک نظر می‌تواند چند محور را ذکر کند.</span>
  <span class="en">Keyword coding over review text. One review can mention several axes.</span></p>
  <table class="datatable"><thead><tr>
    <th><span class="fa">محور</span><span class="en">Axis</span></th>
    <th><span class="fa">تعداد</span><span class="en">Count</span></th>
    <th><span class="fa">سهم</span><span class="en">Share</span></th></tr></thead>
    <tbody>__THEME_ROWS__</tbody></table>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۳</span><h2><span class="fa">سه سوگیری که باید بدانید</span><span class="en">Three biases you should know</span></h2></div>
  <div class="note-box">
    <p style="margin:0 0 10px"><b><span class="fa">۱. بقا.</span><span class="en">1. Survivorship.</span></b>
    <span class="fa">فقط کسی نظر می‌دهد که خرید را کامل کرده. کسی که رها کرده، در داده نیست.</span>
    <span class="en">Only someone who completed a purchase leaves a review. Abandoners are absent.</span></p>
    <p style="margin:0 0 10px"><b><span class="fa">۲. انگیزه میزبان.</span><span class="en">2. Host incentive.</span></b>
    <span class="fa">پلتفرم از همان خریدها کمیسیون می‌گیرد که نظرات درباره‌شان نوشته شده.</span>
    <span class="en">The platform earns commission on the same purchases the reviews describe.</span></p>
    <p style="margin:0"><b><span class="fa">۳. موضوع قضاوت.</span><span class="en">3. Judged object.</span></b>
    <span class="fa">کاربر بیمه‌گر را قضاوت می‌کند، نه رابط مقایسه را.</span>
    <span class="en">Users judge the insurer, not the comparison interface.</span></p>
  </div>
  <p class="sec-sub" style="margin-top:14px">
    <span class="fa">پیامد: این پیکره محورهای تصمیم و واژگان کاربر را نشان می‌دهد. هرگز نمی‌تواند نرخ رهاسازی
    یا نرخ تبدیل تولید کند. شمارش صفر یک محور، «نبود شاهد» است نه «شاهد نبود».</span>
    <span class="en">Consequence: this corpus reveals decision axes and vocabulary. It can never produce
    abandonment or conversion rates. A zero count is absence of witness, not witness of absence.</span></p>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۴</span><h2><span class="fa">دیتاست‌های آنالوگ</span><span class="en">Analogue datasets</span></h2></div>
  <p class="sec-sub"><span class="fa">هیچ‌کدام نمی‌تواند فرضیه‌های ما را بیازماید؛ فقط برای مقایسه ساختاری به کار رفته‌اند.</span>
  <span class="en">Neither can test our hypotheses; they were used for structural comparison only.</span></p>
  <table class="datatable"><thead><tr>
    <th><span class="fa">دیتاست</span><span class="en">Dataset</span></th>
    <th><span class="fa">حجم</span><span class="en">Size</span></th>
    <th><span class="fa">چه داد</span><span class="en">What it gave</span></th>
    <th><span class="fa">چه نداد</span><span class="en">What it could not</span></th></tr></thead>
  <tbody>
    <tr><td><span class="fa">پرتفوی بیمه خودرو (اسپانیا)</span><span class="en">Motor portfolio (Spain)</span></td>
        <td>۱۰۵,۵۵۵</td>
        <td><span class="fa">سهم بیمه‌نامه-سال‌های با Lapse>0 برابر ۲۰.۴٪؛ ۸۱.۴٪ سال بدون خسارت؛ ۱٪ بالای خسارت‌دارها = ۲۲.۶٪ هزینه</span>
            <span class="en">20.4% of policy-year rows with Lapse>0; 81.4% zero-claim years; top 1% of claimants = 22.6% of cost</span></td>
        <td><span class="fa">ستون قیمت، تبدیل، کلیک ندارد</span><span class="en">No price, conversion or click columns</span></td></tr>
    <tr><td><span class="fa">freMTPL2freq (فرانسه)</span><span class="en">freMTPL2freq (France)</span></td>
        <td>۶۷۸,۰۱۳</td>
        <td><span class="fa">پراکندگی فرکانس خسارت؛ اهمیت متغیر Exposure</span>
            <span class="en">Claim-frequency dispersion; importance of Exposure</span></td>
        <td><span class="fa">ستون حق بیمه ندارد</span><span class="en">Has no premium column</span></td></tr>
  </tbody></table>
</section>

<section class="wrap sec" id="glossary">
  <div class="sec-h"><span class="n">۰۵</span><h2><span class="fa">واژه‌نامه و پارامترها</span><span class="en">Glossary & parameters</span></h2></div>
  <p class="sec-sub"><span class="fa">تعریف‌ها با منبع یا وضعیت شواهد آمده‌اند. هرجا عدد فرضی است، صریحاً مشخص شده.</span>
  <span class="en">Definitions include their source or evidence status. Assumed values are labelled.</span></p>
  <table class="datatable"><thead><tr>
    <th><span class="fa">اصطلاح</span><span class="en">Term</span></th>
    <th><span class="fa">معنا در این پروژه</span><span class="en">Meaning in this project</span></th>
    <th><span class="fa">مبنای داده</span><span class="en">Evidence basis</span></th>
  </tr></thead><tbody>
    <tr><td><code>CR</code> / Claim Reliability</td><td><span class="fa">امتیاز نمونه برای کیفیت رسیدگی به خسارت، بر پایه روش سند ۰۷ب. پیش‌بینی نتیجه پرونده فردی نیست.</span><span class="en">Illustrative score for claim-handling quality, following spec 07b. It does not predict an individual claim outcome.</span></td><td><a href="document.html#ch9"><span class="fa">سند ۰۷ب</span><span class="en">Spec 07b</span></a></td></tr>
    <tr><td><code>Fit</code></td><td><span class="fa">تناسب سقف پوشش با پاسخ کاربر. سقف‌های پروتوتایپ فرضی‌اند و پیش از استفاده واقعی باید راستی‌آزمایی شوند.</span><span class="en">How the coverage ceiling matches the user's answer. Prototype ceilings are assumed and must be verified before real use.</span></td><td><a href="document.html#ch10"><span class="fa">PRD، بخش ۸</span><span class="en">PRD, §8</span></a></td></tr>
    <tr><td><code>Affordability</code></td><td><span class="fa">امتیاز نسبی قیمت میان پیشنهادهای همان نتیجه؛ بودجه کاربر جداگانه برای هشدار به کار می‌رود.</span><span class="en">Relative price score among offers in the same result set; the user's budget is used separately for a warning.</span></td><td><a href="document.html#ch9"><span class="fa">سند ۰۷ب</span><span class="en">Spec 07b</span></a></td></tr>
    <tr><td><code>Access</code></td><td><span class="fa">شاخص دسترسی بر پایه تعداد شعب در داده نمونه. تعداد شعب به‌تنهایی کیفیت رسیدگی را نشان نمی‌دهد.</span><span class="en">An access indicator based on branch counts in the sample data. Branch count alone does not establish service quality.</span></td><td><a href="document.html#ch9"><span class="fa">سند ۰۷ب</span><span class="en">Spec 07b</span></a></td></tr>
    <tr><td><code>RICE</code></td><td><span class="fa">چارچوب اولویت‌بندی بر پایه دسترسی، اثر، اطمینان و تلاش. امتیازها برآوردند و به ورودی‌های جدول وابسته‌اند.</span><span class="en">A prioritisation framework based on Reach, Impact, Confidence and Effort. Scores are estimates based on the table inputs.</span></td><td><a href="document.html#ch8"><span class="fa">Q4، فرض‌ها</span><span class="en">Q4, assumptions</span></a></td></tr>
    <tr><td><code>HHI</code></td><td><span class="fa">شاخص تمرکز بر پایه سهم خرید هر بیمه‌گر. تغییر آن نیازمند بررسی است و به‌تنهایی سوگیری را ثابت نمی‌کند.</span><span class="en">A concentration measure based on each insurer's share of purchases. A change triggers review; it does not by itself prove bias.</span></td><td><a href="document.html#ch12"><span class="fa">Q7، شاخص‌های محافظ</span><span class="en">Q7, guardrails</span></a></td></tr>
    <tr><td><code>MDE</code></td><td><span class="fa">حداقل اثری که آزمایش برای تشخیص آن طراحی می‌شود. مقدار فعلی فرضی است و به خط پایه واقعی وابسته است.</span><span class="en">The minimum effect the experiment is designed to detect. The current value is assumed and depends on the real baseline.</span></td><td><a href="document.html#ch12"><span class="fa">Q7، حجم نمونه</span><span class="en">Q7, sample size</span></a></td></tr>
    <tr><td><code>Exposure</code></td><td><span class="fa">مدتی که بیمه‌نامه در معرض ریسک بوده است؛ برای مقایسه فرکانس خسارت لازم است.</span><span class="en">The time a policy was at risk; needed for a meaningful claim-frequency comparison.</span></td><td><a href="resources.html"><span class="fa">داده freMTPL2freq</span><span class="en">freMTPL2freq</span></a></td></tr>
    <tr><td><code>Lapse</code></td><td><span class="fa">تمدیدنشدن بیمه‌نامه در داده پرتفوی اسپانیا؛ معادل رهاسازی استعلام در بیمه‌بازار نیست.</span><span class="en">Non-renewal in the Spanish portfolio data; it is not equivalent to quote abandonment on BimehBazaar.</span></td><td><a href="research.html"><span class="fa">داده آنالوگ</span><span class="en">Analogue dataset</span></a></td></tr>
    <tr><td><code>Loss ratio</code></td><td><span class="fa">نسبت خسارت پرداختی به حق‌بیمه دریافتی؛ به‌تنهایی کیفیت رسیدگی یا تجربه مشتری را مشخص نمی‌کند.</span><span class="en">Claims paid divided by premiums received; it does not by itself establish service quality or customer experience.</span></td><td><a href="document.html#ch9"><span class="fa">روش امتیازدهی</span><span class="en">Scoring method</span></a></td></tr>
    <tr><td><code>V / F / N / T / E</code></td><td><span class="fa">شناسه‌های ثبت شواهد: یافته تأییدشده، فرضیه، خط پایه، هدف و بنچمارک بیرونی.</span><span class="en">Evidence-register IDs: verified finding, hypothesis, baseline, target and external benchmark.</span></td><td><a href="document.html#ch13"><span class="fa">ثبت مفروضات</span><span class="en">Assumptions register</span></a></td></tr>
  </tbody></table>
  <p class="note-box"><span class="fa">اعداد و سقف‌های داخل پروتوتایپ نمونه‌اند. تعریف اصطلاح، اعتبار داده ورودی آن را تأیید نمی‌کند.</span><span class="en">Numbers and ceilings in the prototype are illustrative. Defining a metric does not validate its inputs.</span></p>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۶</span><h2><span class="fa">آنچه نمی‌توانیم بگوییم</span><span class="en">What we cannot say</span></h2></div>
  <div class="cards">
    <article class="card"><div class="tag"><span class="fa">نرخ تبدیل</span><span class="en">Conversion</span></div>
      <p><span class="fa">هیچ داده‌ای از تبدیل واقعی بیمه‌بازار نداریم. عدد ۱۱٪ فرض است، نه اندازه‌گیری.</span>
      <span class="en">We have no real BimehBazaar conversion data. The 11% figure is an assumption, not a measurement.</span></p></article>
    <article class="card"><div class="tag"><span class="fa">سهم بازار</span><span class="en">Market share</span></div>
      <p><span class="fa">سهم بیمه‌بازار یا ازکی را نمی‌دانیم؛ فقط می‌توانیم بگوییم هیچ‌کدام ابزار انتخاب ندارند.</span>
      <span class="en">We do not know BimehBazaar's or Azki's share; only that neither has a selection tool.</span></p></article>
    <article class="card"><div class="tag"><span class="fa">پشت لاگین</span><span class="en">Behind login</span></div>
      <p><span class="fa">ممکن است در اپلیکیشن ابزاری باشد که از بیرون دیده نمی‌شود. این محدودیت روش است.</span>
      <span class="en">A tool may exist inside the app that is invisible from outside. That is a method limitation.</span></p></article>
  </div>
</section>
""".replace("__INS_ROWS__", ins_rows).replace("__THEME_ROWS__", theme_rows)
    content = content.replace('<table class="datatable">', '<div class="table-wrap"><table class="datatable">').replace('</table>', '</table></div>')
    return page("پژوهش و داده — پروژه پایانی مدیریت محصول", "research.html", content)

# ---------------------------------------------------------------- profile
def build_profile():
    content = """
<section class="wrap sec" style="padding-top:44px">
  <img class="profile-photo" src="assets/my-linkedin-profile-compressed.png" alt="Mohammad Amin Mojaddami">
  <div class="kicker"><span class="fa">درباره نویسنده</span><span class="en">About the author</span></div>
  <h1 class="hero-t" style="font-size:32px">
    <span class="fa">%s</span><span class="en">%s</span>
  </h1>
  <p class="lede"><span class="fa">طراح محصول در مسیر ورود به مدیریت محصول هستم و از سال ۱۳۹۷ در پروژه‌های مشتریان و محصولات دیجیتال فعالیت می‌کنم. تجربه‌ام شامل داشبوردهای B2B، تجارت الکترونیک، کشف محصول و جریان‌های عملیاتی است؛ از تعریف مسئله و تجربهٔ کاربری تا اجرا و بررسی بده‌بستان‌های محصول.</span>
  <span class="en">Product designer transitioning into product management, with client and product work across digital products since 2018. Experienced in B2B dashboards, e-commerce, product discovery and operational workflows, from problem framing and UX to implementation and product tradeoffs.</span></p>
  <div style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:8px">
    <a class="cta" href="%s" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3V9zm7 0h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.4c0-1.29-.02-2.95-1.8-2.95-1.8 0-2.08 1.4-2.08 2.85V21h-4V9z"/></svg>
      LinkedIn</a>
    <a class="cta ghost fa" href="assets/Resume_aminmojaddami_2026-fa.pdf" target="_blank" rel="noopener">رزومه فارسی</a>
    <a class="cta ghost en" href="assets/Resume_Aminmojaddami_2026_en.pdf" target="_blank" rel="noopener">English resume</a>
  </div>
</section>

<section class="wrap sec">
  <div class="sec-h"><h2><span class="fa">نگاه من</span><span class="en">My approach</span></h2></div>
  <p class="lede"><span class="fa">کارم را از طراحی محصول شروع کردم و به‌تدریج به نگاه سیستمی علاقه‌مند شدم: بازارگاه‌ها، جریان‌های عملیاتی، زنجیره تأمین و نشانه‌های رفتاری در محیط‌هایی که اطلاعات در آن‌ها کامل و شفاف نیست. تجربه‌ام در طراحی، رشد مبتنی بر سئو، وردپرس، CRM و تحلیل بازارگاه به من آموخته است که رابط به‌تنهایی مسائل ساختاری را حل نمی‌کند؛ انگیزه‌ها، محدودیت‌های عملیاتی و روان‌شناسی کاربران نیز نتیجه را شکل می‌دهند.</span>
  <span class="en">I started in product design and gradually became interested in ecosystems: marketplaces, operational flows, supply chains and behavioral signals in environments where information is incomplete. Work across design, SEO-led growth, WordPress delivery, CRM and marketplace analysis taught me that interfaces alone rarely solve structural problems. Incentives, operational constraints and user psychology shape the outcome too.</span></p>
  <p class="lede"><span class="fa">به ساخت سیستم‌های اعتماد، عملیات پایدار، کشف نشانه‌ها و محصولاتی علاقه دارم که در شرایط ناقص هم قابل استفاده بمانند. تجربه موفقیت و شکست به من یاد داده است زودتر منتشر کنم، محدودیت‌ها را بپذیرم و از نتایج یاد بگیرم. امروز روی مطالعه شکست‌ها، تفکر عملیاتی و رفتار بازارگاه‌ها کار می‌کنم و به همکاری با تیم‌هایی علاقه دارم که می‌خواهند مسائل دشوار سیستمی را حل کنند.</span>
  <span class="en">I care about trust systems, sustainable operations, signal detection and products that remain usable under imperfect conditions. Both successful and unsuccessful projects taught me to publish before certainty, acknowledge limitations and learn from outcomes. Today I build case studies around failure analysis, operational product thinking and marketplace behavior, and look for teams working on difficult systems problems.</span></p>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۱</span><h2><span class="fa">مسیر</span><span class="en">The path</span></h2></div>
  <div class="cards">
    <article class="card"><div class="tag"><span class="fa">۱۳۹۷ تا ۱۴۰۰</span><span class="en">2018–2021</span></div>
      <div class="big" style="font-size:19px"><span class="fa">وردپرس و سئو</span><span class="en">WordPress & SEO</span></div>
      <p><span class="fa">بیش از ۵۰ سایت تحویل‌شده. اینجا یاد گرفتم که یک رابط خوب با ساختار بد شکست می‌خورد.</span>
      <span class="en">Over 50 sites delivered. Here I learned that a good interface fails on a bad structure.</span></p></article>
    <article class="card"><div class="tag"><span class="fa">۱۴۰۰ تا ۱۴۰۳</span><span class="en">2021–2024</span></div>
      <div class="big" style="font-size:19px"><span class="fa">طراحی رابط و تجربه</span><span class="en">UI/UX design</span></div>
      <p><span class="fa">داشبورد تأمین‌کننده یران‌دریان، فروشگاه‌ها، و بازطراحی جریان‌های عملیاتی.</span>
      <span class="en">YaranDaryan supplier dashboard, storefronts, and operational flow redesigns.</span></p></article>
    <article class="card"><div class="tag"><span class="fa">۱۴۰۳ تا امروز</span><span class="en">2024–present</span></div>
      <div class="big" style="font-size:19px"><span class="fa">مدیریت محصول</span><span class="en">Product management</span></div>
      <p><span class="fa">تمرکز روی تصمیم درباره این‌که چه چیزی ساخته شود، نه فقط چطور ساخته شود.</span>
      <span class="en">Focused on deciding what gets built, not only how it gets built.</span></p></article>
  </div>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۲</span><h2><span class="fa">چطور کار می‌کنم</span><span class="en">How I work</span></h2></div>
  <div class="note-box">
    <p style="margin:0"><span class="fa">کارم را با فهم مسئله و شناخت زمینه شروع می‌کنم. تلاش می‌کنم آنچه را مشاهده کرده‌ام از برداشت‌ها و فرضیه‌ها جدا نگه دارم و محدودیت اطلاعات را در تصمیم‌ها در نظر بگیرم. سپس با ساختن، بازخورد گرفتن و اصلاح تدریجی، ایده‌ها را به راهکارهایی قابل بررسی تبدیل می‌کنم.</span>
    <span class="en">I start by understanding the problem and its context. I try to distinguish what I observe from interpretations and hypotheses, and account for the limits of the available information when making decisions. Then I build, seek feedback and iterate to turn ideas into solutions that can be evaluated.</span></p>
  </div>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۳</span><h2><span class="fa">درباره این پروژه</span><span class="en">About this project</span></h2></div>
  <p class="sec-sub"><span class="fa">پروژه پایانی دوره مدیریت محصول مدرسه بوژان، بهار ۱۴۰۵.
  موردکاوی: بیمه‌بازار. دامنه: بیمه شخص ثالث.</span>
  <span class="en">Final project for Bozhan School's product management course, Spring 2026.
  Case study: BimehBazaar. Scope: third-party motor insurance.</span></p>
  <div style="display:flex;gap:10px;flex-wrap:wrap">
    <a class="cta ghost" href="index.html"><span class="fa">خلاصه پروژه</span><span class="en">Project overview</span></a>
    <a class="cta ghost" href="document.html"><span class="fa">سند کامل</span><span class="en">Full document</span></a>
    <a class="cta ghost" href="resources.html"><span class="fa">منابع</span><span class="en">Resources</span></a>
  </div>
</section>
""" % (NAME_FA, NAME_EN, LINKEDIN)
    return page("درباره نویسنده — پروژه پایانی مدیریت محصول", "profile.html", content)

# ---------------------------------------------------------------- resources
def build_resources():
    content = """
<section class="wrap sec" style="padding-top:44px">
  <div class="kicker"><span class="fa">منابع و لینک‌ها</span><span class="en">Resources & links</span></div>
  <h1 class="hero-t" style="font-size:32px">
    <span class="fa">همه چیزهایی که به آن ارجاع داده‌ام</span>
    <span class="en">Everything I referenced</span>
  </h1>
  <p class="lede"><span class="fa">منبع اصلی، داده‌ای است که خودم دیده‌ام. هر چیزی که راستی‌آزمایی نشده،
  صریح برچسب خورده.</span>
  <span class="en">The primary sources are the ones I observed myself. Anything unverified is
  explicitly labelled.</span></p>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۱</span><h2><span class="fa">منابع اصلی</span><span class="en">Primary sources</span></h2></div>
  <p class="sec-sub"><span class="fa">مستقیم دیده شده‌اند.</span><span class="en">Observed directly.</span></p>
  <table class="datatable"><thead><tr>
    <th><span class="fa">منبع</span><span class="en">Source</span></th>
    <th><span class="fa">برای چه</span><span class="en">Used for</span></th></tr></thead><tbody>
    <tr><td><a href="https://bimebazar.com/third-party-insurance/peugeot-206/" target="_blank" rel="noopener">bimebazar.com · ثالث ۲۰۶</a></td>
        <td><span class="fa">تعرفه پایه، جدول قیمت بین‌شرکتی، سقف پوشش، شرایط اقساط</span>
            <span class="en">Base tariff, cross-insurer price table, coverage caps, installment terms</span></td></tr>
    <tr><td><a href="https://bimebazar.com/companies/" target="_blank" rel="noopener">bimebazar.com · صفحات شرکت‌ها</a></td>
        <td><span class="fa">۷۱۴ نظر کاربران؛ داده عملکردی بیمه مرکزی</span>
            <span class="en">714 user reviews; Central Insurance performance data</span></td></tr>
    <tr><td><a href="https://www.azki.com/" target="_blank" rel="noopener">azki.com</a></td>
        <td><span class="fa">بنچمارک رقیب داخلی</span><span class="en">Domestic competitor benchmark</span></td></tr>
    <tr><td><a href="https://bozhan.school/" target="_blank" rel="noopener">bozhan.school</a></td>
        <td><span class="fa">بریف پروژه و لوگوی مدرسه</span><span class="en">Project brief and school logo</span></td></tr>
  </tbody></table>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۲</span><h2><span class="fa">دیتاست‌ها</span><span class="en">Datasets</span></h2></div>
  <p class="sec-sub"><span class="fa">آنالوگ، نه شاهد مستقیم.</span><span class="en">Analogue, not direct evidence.</span></p>
  <table class="datatable"><thead><tr>
    <th><span class="fa">دیتاست</span><span class="en">Dataset</span></th>
    <th><span class="fa">حجم</span><span class="en">Size</span></th></tr></thead><tbody>
    <tr><td><a href="https://data.mendeley.com/datasets/" target="_blank" rel="noopener">Motor Vehicle Insurance Portfolio (Mendeley)</a></td><td>۱۰۵,۵۵۵</td></tr>
    <tr><td><a href="https://www.kaggle.com/datasets" target="_blank" rel="noopener">freMTPL2freq (Kaggle)</a></td><td>۶۷۸,۰۱۳</td></tr>
  </tbody></table>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۳</span><h2><span class="fa">ابزارها</span><span class="en">Tools</span></h2></div>
  <table class="datatable"><thead><tr>
    <th><span class="fa">ابزار</span><span class="en">Tool</span></th>
    <th><span class="fa">برای چه</span><span class="en">Used for</span></th></tr></thead><tbody>
    <tr><td><a href="https://kashi.sepantapouya.com/" target="_blank" rel="noopener">Kashi Design System</a></td>
        <td><span class="fa">توکن‌ها، آیکون‌های دوتون، مقیاس رنگ برند (MIT)</span>
            <span class="en">Tokens, duotone icons, brand colour scale (MIT)</span></td></tr>
    <tr><td><a href="https://d3js.org/" target="_blank" rel="noopener">D3.js v7</a></td>
        <td><span class="fa">سه نمودار صفحه اصلی</span><span class="en">The three homepage charts</span></td></tr>
    <tr><td><a href="https://animate.style/" target="_blank" rel="noopener">animate.css</a></td>
        <td><span class="fa">انیمیشن‌های ظاهرشدن (MIT)</span><span class="en">Reveal animations (MIT)</span></td></tr>
    <tr><td><a href="https://github.com/rastikerdar/vazirmatn" target="_blank" rel="noopener">Vazirmatn</a></td>
        <td><span class="fa">فونت فارسی (OFL)</span><span class="en">Persian typeface (OFL)</span></td></tr>
  </tbody></table>
</section>

<section class="wrap sec">
  <div class="sec-h"><span class="n">۰۴</span><h2><span class="fa">بنچمارک خارجی — راستی‌آزمایی نشده</span><span class="en">International benchmark — unverified</span></h2></div>
  <div class="note-box">
    <span class="fa">PolicyBazaar، Check24، The Zebra، Lemonade و EverQuote از دانش عمومی آمده‌اند و
    در این پروژه راستی‌آزمایی نشده‌اند. برای تصمیم طراحی به کار رفته‌اند، نه به‌عنوان شاهد.</span>
    <span class="en">PolicyBazaar, Check24, The Zebra, Lemonade and EverQuote come from general knowledge
    and were not verified in this project. They informed design decisions, not evidence.</span>
  </div>
</section>
"""
    return page("منابع و لینک‌ها — پروژه پایانی مدیریت محصول", "resources.html", content)

# ---------------------------------------------------------------- write
from case_content import render_case, render_research, render_resources
build_document = lambda: render_case(page)
build_research = lambda: render_research(page)
build_resources = lambda: render_resources(page)
OUT = {
    "index.html":     build_index(),
    "document.html":  build_document(),
    "research.html":  build_research(),
    "profile.html":   build_profile(),
    "resources.html": build_resources(),
}
for name, html in OUT.items():
    with open(os.path.join(PROJECT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("%-16s %6d KB" % (name, len(html.encode()) // 1024))

print("chapters: %d | translated: %d/%d" % (len(sections), len(translated), len(sections)))
