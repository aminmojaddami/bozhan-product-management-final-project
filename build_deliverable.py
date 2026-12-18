"""Build the single navigable HTML deliverable from the project markdown notes.

Brand: one --brand hex drives an 11-step scale (Kashi createTheme formula).
Icons: Kashi two-tone (duotone) SVG, inlined as a sprite.
Rerunnable: edit DOCS / BRAND / AUTHOR and run again.
"""
import base64
import os
import re
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
PROJECT = ROOT
FONTS = r"D:\hermes\skills\writing\persian-writing\assets\fonts"
OUT = os.path.join(ROOT, "index.html")
D3_PATH = os.path.join(ROOT, "d3.min.js")

# ---------------------------------------------------------------- brand
# PLACEHOLDER — replace with the real brand hex. One value drives everything.
BRAND = "#172333"
BRAND_NAME = "سرمهای"

AUTHOR = {
    "name_fa": "محمدامین مجدمی",
    "name_en": "Mohammad Amin Mojaddami",
    "role_fa": "طراح محصول، تهران",
    "role_en": "Product Designer, Tehran",
    "linkedin": "https://www.linkedin.com/in/",   # PLACEHOLDER
    "email": "m.amojaddami@protonmail.com",
    "intro_fa": (
        "طراح محصول در تهران، به‌صورت قراردادی در تیم‌های کوچک سه تا پنج نفره. از "
        "۱۳۹۷ در وردپرس و سئو کار کرده‌ام و بیش از ۵۰ سایت تحویل داده‌ام. این پروژه "
        "تمرین گذار از طراحی رابط به تصمیم درباره این‌که چه چیزی ساخته شود و چرا است."
    ),
    "intro_en": (
        "Product designer in Tehran, working on contract in small teams of three to five. "
        "I have worked in WordPress and SEO since 2018 and delivered over 50 sites. "
        "This project is practice for the shift from designing interfaces to deciding "
        "what gets built and why."
    ),
}

DOCS = [
    ("01a — Phase 0 Source Intake and Phase 1 Questions.md", "ورودی منبع و پرسش‌های فاز ۱", "Source Intake & Phase 1 Questions", "پیوست", "Appendix"),
    ("02 — Q1a Problem Statement.md", "صورت مسئله", "Problem Statement", "بخش اول · شناخت مسئله", "Part One · Understanding the Problem"),
    ("03 — Q1b Stakeholder Map.md", "نقشه ذی‌نفعان", "Stakeholder Map", "بخش اول · شناخت مسئله", "Part One · Understanding the Problem"),
    ("04 — Q1c JTBD Canvas.md", "بوم JTBD", "JTBD Canvas", "بخش اول · شناخت مسئله", "Part One · Understanding the Problem"),
    ("05 — Q2 User Research Plan.md", "طرح پژوهش کاربر", "User Research Plan", "بخش اول · شناخت مسئله", "Part One · Understanding the Problem"),
    ("01b — F1 Tariff Verification.md", "آزمون F1: یکسانی تعرفه", "F1: Tariff Verification", "بخش دوم · شواهد و بازار", "Part Two · Evidence & Market"),
    ("06 — Q3 Competitive Analysis.md", "تحلیل رقبا و بنچمارک", "Competitive Analysis & Benchmark", "بخش دوم · شواهد و بازار", "Part Two · Evidence & Market"),
    ("07 — Q4 Solutions & Prioritization.md", "راهکارها و اولویت‌بندی", "Solutions & Prioritization", "بخش دوم · شواهد و بازار", "Part Two · Evidence & Market"),
    ("07b — Smart Pick Scoring Spec.md", "مشخصات موتور Smart Pick", "Smart Pick Scoring Spec", "بخش سوم · طراحی محصول", "Part Three · Product Design"),
    ("08 — Q5 PRD.md", "سند نیازمندی‌های محصول (PRD)", "Product Requirements Document", "بخش سوم · طراحی محصول", "Part Three · Product Design"),
    ("10 — Q7 Test Plan.md", "طرح تست و ابزارگذاری", "Test Plan & Instrumentation", "بخش چهارم · اعتبارسنجی", "Part Four · Validation"),
    ("01 — Assumptions & Data Register.md", "ثبت مفروضات و داده‌ها", "Assumptions & Data Register", "پیوست", "Appendix"),
]

# ---------------------------------------------------------------- icons
# Kashi two-tone SVGs (stroke=currentColor, secondary parts at 0.4 opacity)
ICONS = {
"shield": '<path d="M10 17.3c3-1.1 5.75-3.4 5.75-7.25V6.3c0-.65-.4-1.2-1-1.45l-4-1.55a2.1 2.1 0 0 0-1.5 0l-4 1.55c-.6.25-1 .8-1 1.45v3.75c0 3.85 2.75 6.15 5.75 7.25Z"/><g opacity="0.4"><path d="m12.6 15.1 1.6 1.6 3.2-3.3"/></g>',
"car": '<path d="M4.55 9.75H15.45C16.89 9.75 17.25 10.11 17.25 11.55V12.2C17.25 13.64 16.89 14 15.45 14H4.55C3.11 14 2.75 13.64 2.75 12.2V11.55C2.75 10.11 3.11 9.75 4.55 9.75Z"/><path d="M3.6 9.85l1.25-3.6c.3-.9 1.1-1.5 2.05-1.5h6.2c.95 0 1.75.6 2.05 1.5l1.25 3.6"/><path d="M5.5 14V15.25"/><path d="M14.5 14V15.25"/><g opacity="0.4"><path d="M5.75 11.85h.01"/><path d="M14.25 11.85h.01"/></g>',
"scale": '<g opacity="0.4"><path d="M2.75 12.25h3.7a1.85 1.85 0 0 1-3.7 0Z"/><path d="M13.55 12.25h3.7a1.85 1.85 0 0 1-3.7 0Z"/></g><path d="M10 3.5V17"/><path d="M6.5 17h7"/><path d="M4.6 6h10.8"/><path d="M4.6 6l-1.85 6.25"/><path d="M4.6 6l1.85 6.25"/><path d="M15.4 6l-1.85 6.25"/><path d="M15.4 6l1.85 6.25"/>',
"calendar": '<path d="M7 3.75H13C16.2 3.75 17 4.55 17 7.75V13.25C17 16.45 16.2 17.25 13 17.25H7C3.8 17.25 3 16.45 3 13.25V7.75C3 4.55 3.8 3.75 7 3.75Z"/><path d="M7 2.5v2.6"/><path d="M13 2.5v2.6"/><g opacity="0.4"><path d="M3.2 8.2h13.6"/><path d="M6.9 11.3v.01"/><path d="M10 11.3v.01"/><path d="M13.1 11.3v.01"/><path d="M6.9 14.1v.01"/><path d="M10 14.1v.01"/></g>',
"wallet": '<path d="M6.75 4.25H13.25C16.45 4.25 17.25 5.05 17.25 8.25V12.75C17.25 15.95 16.45 16.75 13.25 16.75H6.75C3.55 16.75 2.75 15.95 2.75 12.75V8.25C2.75 5.05 3.55 4.25 6.75 4.25Z"/><g opacity="0.4"><path d="M17.25 8.1h-3.1a2.05 2.05 0 0 0 0 4.1h3.1"/><path d="M14.3 10.15h.01"/><path d="M6.2 7.6h3.8"/></g>',
"file": '<path d="M11.5 2.75H7.1C5.25 2.75 4 4.05 4 5.95v8.1c0 1.9 1.25 3.2 3.1 3.2h5.8c1.85 0 3.1-1.3 3.1-3.2v-6.8Z"/><g opacity="0.4"><path d="M11.5 2.9v2.3c0 1.15.9 2.05 2.05 2.05h2.3"/><path d="M7.4 10.25h5.2"/><path d="M7.4 13.25h3.2"/></g>',
"lang": '<g opacity="0.4"><path d="M2.75 4.029H6.588"/><path d="M6.588 4.029H11.279"/><path d="M6.588 4.029V2.75"/><path d="M4.03 11.279C6.162 9.573 8.721 6.162 9.147 4.029"/><path d="M5.309 6.162C5.735 7.441 7.441 9.573 8.294 10"/><path d="M11.279 13.838H15.544"/></g><path d="M9.574 17.25L11.844 11.953C12.514 10.389 12.849 9.607 13.412 9.607 13.974 9.607 14.309 10.389 14.98 11.953L17.25 17.25"/>',
}


def icon(name, cls="ico"):
    return (f'<svg class="{cls}" viewBox="0 0 20 20" fill="none" stroke="currentColor" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{ICONS[name]}</svg>')


def font_face(path, weight):
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    return (f"@font-face{{font-family:'Vazirmatn';font-style:normal;font-weight:{weight};"
            f"src:url(data:font/ttf;base64,{b64}) format('truetype');font-display:swap}}")


def strip_frontmatter(text):
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            return parts[2].lstrip("\n")
    return text


def prep_md(text):
    return re.sub(r"\[\[([^\]|]+)\|?([^\]]*)\]\]", lambda m: m.group(2) or m.group(1), text)



# ---------------------------------------------------------------- output cleanups
def clean_refs(html):
    """Drop machine-local path prefixes — 'assets/sources/x/y.jsonl' -> 'y.jsonl'.
    A reader outside this machine cannot resolve them, and citing them as a
    source is not a verifiable reference."""
    html = re.sub(r"assets/sources/[A-Za-z0-9._\-]+/", "", html)
    html = html.replace("assets/sources/", "")
    # absolute Windows paths mean nothing to a reader who is not the author
    html = re.sub(r"<code>[A-Za-z]:\\[^<]*</code>", "<code>this project</code>", html)
    return html

md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "attr_list"])
sections, nav_items, translated = [], [], []

for idx, (fname, title_fa, title_en, part_fa, part_en) in enumerate(DOCS, start=1):
    path = os.path.join(PROJECT, fname)
    if not os.path.isfile(path):
        print("MISSING:", fname)
        continue
    raw = prep_md(strip_frontmatter(open(path, encoding="utf-8").read()))
    md.reset()
    html = md.convert(raw)
    html = re.sub(r"^\s*<h1[^>]*>.*?</h1>", "", html, count=1, flags=re.S)

    sec_id = f"ch{idx}"
    # anchor FIRST, then read back the real ids so nav links land on the heading
    counter = {"n": 0}
    def anchor_h2(m):
        counter["n"] += 1
        return f'<h2 id="{sec_id}-h{counter["n"]}">{m.group(1)}</h2>'
    html = re.sub(r"<h2[^>]*>(.*?)</h2>", anchor_h2, html, flags=re.S)

    for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', html, re.S):
        hid, inner = m.group(1), m.group(2)
        clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", inner)).strip()
        if clean and len(clean) < 80:
            nav_items.append({"ch": sec_id, "id": hid, "label": clean})

    # optional English translation from en/<same filename>
    en_path = os.path.join(PROJECT, "en", fname)
    en_body = ""
    if os.path.isfile(en_path):
        en_raw = prep_md(strip_frontmatter(open(en_path, encoding="utf-8").read()))
        md.reset()
        en_html = md.convert(en_raw)
        en_html = re.sub(r"^\s*<h1[^>]*>.*?</h1>", "", en_html, count=1, flags=re.S)
        en_html = clean_refs(en_html)
        en_body = f'<div class="chapter-body en">{en_html}</div>'
        translated.append(fname)

    sections.append({"id": sec_id, "num": idx, "title_fa": title_fa, "title_en": title_en,
                     "part_fa": part_fa, "part_en": part_en, "html": clean_refs(html),
                     "en_body": en_body})
    print(f"  ok  {title_fa}  ({len(html):,} chars)")

# ---------------------------------------------------------------- nav
nav_html, last_part = [], None
for s in sections:
    if s["part_fa"] != last_part:
        nav_html.append(
            f'<div class="nav-part"><span class="fa">{s["part_fa"]}</span>'
            f'<span class="en">{s["part_en"]}</span></div>')
        last_part = s["part_fa"]
    nav_html.append(
        f'<a class="nav-ch" href="#{s["id"]}"><span class="fa">{s["title_fa"]}</span>'
        f'<span class="en">{s["title_en"]}</span></a>')
    for n in [x for x in nav_items if x["ch"] == s["id"]]:
        nav_html.append(f'<a class="nav-sub" href="#{n["id"]}">{n["label"]}</a>')

# ---------------------------------------------------------------- charts
CHART_MARKUP = {
  "ch5": ('<div class="chart-card"><div class="chart-title">'
          '<span class="fa">محورهای تصمیم در ۷۱۴ نظر کاربران</span>'
          '<span class="en">Decision axes across 714 user reviews</span></div>'
          '<p class="chart-note"><span class="fa">تعداد نظراتی که هر محور را ذکر کرده‌اند (کدگذاری کلیدواژه‌ای).</span>'
          '<span class="en">Reviews mentioning each axis (keyword coding).</span></p>'
          '<div id="chart-themes" class="chart"></div></div>'),
  "ch6": ('<div class="chart-card"><div class="chart-title">'
          '<span class="fa">قیمت فهرست در برابر قیمت بیمه‌بازار</span>'
          '<span class="en">List price vs BimehBazaar price</span></div>'
          '<p class="chart-note"><span class="fa">قیمت فهرست در ۵ گروه از ۶ گروه یکسان است؛ اختلاف از تخفیف پلتفرم می‌آید.</span>'
          '<span class="en">List price is identical in 5 of 6 groups; the gap is platform discount.</span></p>'
          '<div id="chart-price" class="chart"></div></div>'),
  "ch7": ('<div class="chart-card"><div class="chart-title">'
          '<span class="fa">امتیاز کیفیت خسارت (CR) هفت شرکت</span>'
          '<span class="en">Claim-reliability score (CR) across seven insurers</span></div>'
          '<p class="chart-note"><span class="fa">محاسبه‌شده از توانگری، رتبه رضایت، زمان پاسخ و نرخ رسیدگی به شکایات.</span>'
          '<span class="en">Computed from solvency, satisfaction rating, response time and complaint resolution.</span></p>'
          '<div id="chart-cr" class="chart"></div></div>'),
}

body_html = []
for s in sections:
    body_html.append(
        f'<section class="chapter" id="{s["id"]}">'
        f'<div class="chapter-head"><span class="chapter-num">{s["num"]}</span>'
        f'<div><div class="chapter-part"><span class="fa">{s["part_fa"]}</span>'
        f'<span class="en">{s["part_en"]}</span></div>'
        f'<h1><span class="fa">{s["title_fa"]}</span><span class="en">{s["title_en"]}</span></h1></div></div>'
        f'<div class="chapter-body fa">{s["html"]}</div>'
        f'{s["en_body"]}'
        f'{CHART_MARKUP.get(s["id"], "")}</section>')

fonts_css = "\n".join([
    font_face(os.path.join(FONTS, "Vazirmatn-Regular.ttf"), 400),
    font_face(os.path.join(FONTS, "Vazirmatn-Medium.ttf"), 500),
    font_face(os.path.join(FONTS, "Vazirmatn-Bold.ttf"), 700),
])

# brand scale — same formula Kashi createTheme uses
scale = [(50, "white 92%"), (100, "white 82%"), (200, "white 64%"), (300, "white 44%"),
         (400, "white 22%"), (600, "black 18%"), (700, "black 34%"), (800, "black 48%"),
         (900, "black 60%"), (950, "black 76%")]
brand_css = "\n".join(f"  --brand-{n}: color-mix(in oklch, {BRAND}, {mix});" for n, mix in scale)
brand_css = f"  --brand-500: {BRAND};\n" + brand_css

TEMPLATE = """<!DOCTYPE html>
<html lang="fa" dir="rtl" data-lang="fa">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>سرویس پیشنهاد شخصی‌سازی‌شده بیمه — پروژه پایانی بوژان</title>
<style>
__FONTS__
:root{
__BRAND__
  /* editorial palette: navy / ivory / terracotta / slate / cool-slate */
  --bg:#F5F1ED; --panel:#FFFDFB; --ink:#172333; --ink-2:#64748B; --ink-3:#8A94A3;
  --line:#E8EDF1; --quote:#EFEAE5; --code:#EDE7E1;
  --warm:#EDE6DF; --rule:#DCD3C9;
  --accent:#C4775D;
  --accent-soft:color-mix(in oklch, #C4775D, white 82%);
  --accent-line:color-mix(in oklch, #C4775D, white 62%);
  --maxw:820px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0; background:var(--bg); color:var(--ink);
  font-family:'Vazirmatn',system-ui,sans-serif; font-size:16px; line-height:1.95;
}
html[data-lang="en"] body{font-family:'Vazirmatn',system-ui,-apple-system,'Segoe UI',sans-serif}
/* ---- icons ---- */
.ico{width:20px;height:20px;flex:none;color:var(--brand-500)}
.ico-lg{width:26px;height:26px}
/* ---- language switching ---- */
html[data-lang="fa"] .en{display:none!important}
html[data-lang="en"] .fa{display:none!important}
html[data-lang="en"]{direction:ltr}
html[data-lang="en"] body{direction:ltr}
/* ---- layout ---- */
.shell{display:flex; min-height:100vh}
nav{
  width:296px; flex:none; background:var(--panel); border-left:1px solid var(--line);
  height:100vh; position:sticky; top:0; overflow-y:auto; padding:0 0 60px;
}
html[data-lang="en"] nav{border-left:none;border-right:1px solid var(--line)}
main{flex:1; min-width:0; padding:0 0 120px}
.wrap{max-width:var(--maxw); margin:0 auto; padding:0 34px}
/* ---- nav head ---- */
.nav-head{padding:20px 20px 16px; border-bottom:1px solid var(--line); position:sticky; top:0;
  background:var(--panel); z-index:5}
.brandline{display:flex; align-items:center; gap:9px; font-weight:700; font-size:14.5px; line-height:1.6}
.brandline .ico{color:var(--brand-500)}
.nav-sub-title{font-size:11.5px; color:var(--ink-3); margin-top:6px; line-height:1.7}
.tools{display:flex; align-items:center; gap:8px; margin-top:14px}
.langswitch{display:inline-flex; background:var(--line); border-radius:8px; padding:2px; gap:2px}
.langswitch button{
  border:0; background:none; font-family:inherit; font-size:11.5px; font-weight:500;
  color:var(--ink-3); padding:5px 10px; border-radius:6px; cursor:pointer; transition:.15s;
}
.langswitch button[aria-pressed="true"]{background:var(--brand-500); color:#fff;
  box-shadow:0 1px 2px rgba(0,0,0,.12)}
.iconlink{display:inline-flex; flex:none; align-items:center; justify-content:center;
  width:30px; height:30px; border-radius:8px; color:var(--ink-2);
  background:var(--warm); transition:.15s}
.iconlink svg{width:16px;height:16px;flex:none;display:block}
.protolink{flex:none;font-size:11.5px;font-weight:500;text-decoration:none;
  color:#fff;background:var(--accent);padding:6px 11px;border-radius:8px;
  white-space:nowrap;transition:.15s}
.protolink:hover{filter:brightness(.94)}
.iconlink:hover{background:var(--brand-50); color:var(--brand-600)}
.iconlink .ico{width:17px;height:17px}
/* ---- nav items ---- */
.nav-part{padding:17px 20px 6px; font-size:11px; color:var(--ink-3); font-weight:500}
nav a{display:block; padding:6px 20px; color:var(--ink-2); text-decoration:none;
      font-size:13.5px; border-right:2px solid transparent; transition:.12s}
html[data-lang="en"] nav a{border-right:none;border-left:2px solid transparent}
nav a:hover{background:var(--warm); color:var(--ink)}
.nav-ch{font-weight:500; color:var(--ink)!important}
.nav-sub{font-size:12.5px; padding-right:34px; color:var(--ink-3)}
html[data-lang="en"] .nav-sub{padding-right:20px;padding-left:34px}
html[data-lang="en"] .nav-sub{display:none}
nav a.active{color:var(--brand-600)!important; border-right-color:var(--brand-500); background:var(--brand-50)}
html[data-lang="en"] nav a.active{border-right-color:transparent;border-left-color:var(--brand-500)}
/* ---- cover ---- */
.cover{padding:70px 0 54px; border-bottom:1px solid var(--line); margin-bottom:50px}
.cover .kicker{font-size:12px; color:var(--ink-3); margin-bottom:18px; display:flex; align-items:center; gap:8px}
.cover .kicker::after{content:""; flex:1; height:1px; background:var(--accent-line); opacity:.55}
.cover .kicker .ico{width:16px;height:16px}
.cover h1{font-size:30px; line-height:1.55; margin:0 0 18px; font-weight:700; letter-spacing:-.2px}
.cover .lede{font-size:16px; color:var(--ink-2); line-height:2; margin:0 0 30px; max-width:640px}
.cover .meta{display:grid; grid-template-columns:repeat(auto-fit,minmax(148px,1fr));
  gap:16px; padding-top:24px; border-top:1px solid var(--line)}
.metaitem{display:flex; gap:9px; align-items:flex-start}
.metaitem>.ico{width:19px;height:19px;margin-top:2px;color:var(--brand-500)}
.cover .meta div span{display:block; font-size:11.5px; color:var(--ink-3); margin-bottom:4px}
.cover .meta div b{font-weight:500; font-size:13.5px}
.cover-cta{margin-top:26px}
.cta{display:inline-flex;align-items:center;gap:9px;background:var(--ink);color:#fff;
  text-decoration:none;font-size:13.5px;font-weight:500;padding:11px 18px;border-radius:10px;
  transition:.15s}
.cta:hover{background:#0d1622}
.cta svg{opacity:.7}
html[data-lang="en"] .cta svg{transform:scaleX(-1)}
/* ---- author ---- */
.author{display:flex; gap:18px; align-items:flex-start; margin-top:34px; padding:22px;
  background:var(--panel); border:1px solid var(--line); border-radius:14px}
.avatar{flex:none; width:46px; height:46px; border-radius:12px; background:var(--brand-50);
  color:var(--brand-600); display:flex; align-items:center; justify-content:center;
  font-weight:700; font-size:16px; border:1px solid var(--brand-100)}
.author .who{font-weight:700; font-size:15px; margin-bottom:2px}
.author .role{font-size:12px; color:var(--ink-3); margin-bottom:10px}
.author p{margin:0 0 12px; font-size:14px; color:var(--ink-2); line-height:1.95}
.author .links{display:flex; gap:14px; align-items:center; flex-wrap:wrap}
.author .links a{display:inline-flex; align-items:center; gap:6px; font-size:12.5px;
  color:var(--brand-600); text-decoration:none; font-weight:500}
.author .links a:hover{text-decoration:underline}
.author .links svg{flex:none;display:block}
.author .links .ico{width:15px;height:15px}
/* ---- chapters ---- */
.chapter{padding:52px 0 18px; border-top:1px solid var(--line)}
.chapter:first-of-type{border-top:none}
.chapter-head{display:flex; gap:15px; align-items:flex-start; margin-bottom:30px}
.chapter-num{flex:none; width:34px; height:34px; border-radius:10px;
  background:var(--accent-soft); color:var(--accent); border:1px solid var(--accent-line);
  display:flex; align-items:center; justify-content:center; font-size:14px; font-weight:700; margin-top:5px}
.chapter-part{font-size:11.5px; color:var(--ink-3); margin-bottom:5px}
.chapter-head h1{font-size:23px; margin:0; font-weight:700; line-height:1.6}
/* ---- prose ---- */
h2{font-size:18.5px; margin:42px 0 15px; font-weight:700; line-height:1.7; scroll-margin-top:22px}
h3{font-size:15.5px; margin:30px 0 11px; font-weight:500; line-height:1.75}
h4{font-size:14.5px; margin:22px 0 9px; font-weight:500; color:var(--ink-2)}
p{margin:0 0 15px}
ul,ol{margin:0 0 17px; padding-right:24px}
html[data-lang="en"] ul,html[data-lang="en"] ol{padding-right:0;padding-left:24px}
li{margin-bottom:7px}
strong{font-weight:700}
a{color:var(--brand-600)}
hr{border:0; border-top:1px solid var(--line); margin:36px 0}
/* ---- tables ---- */
table{width:100%; border-collapse:collapse; margin:0 0 22px; font-size:13.5px;
      background:var(--panel); border:1px solid var(--line); border-radius:9px; overflow:hidden}
thead{background:var(--quote)}
th{padding:11px 13px; text-align:right; font-weight:500; font-size:12.5px;
   color:var(--ink-2); border-bottom:1px solid var(--line); line-height:1.6}
html[data-lang="en"] th{text-align:left}
td{padding:10px 13px; border-bottom:1px solid var(--line); vertical-align:top; line-height:1.8}
tbody tr:last-child td{border-bottom:none}
tbody tr:hover{background:var(--warm)}
/* ---- code & quotes ---- */
code{background:var(--code); padding:2px 6px; border-radius:5px; font-size:12.5px;
     font-family:ui-monospace,Consolas,monospace; direction:ltr; display:inline-block}
pre{background:var(--code); padding:15px 18px; border-radius:9px; overflow-x:auto;
    direction:ltr; text-align:left; font-size:12.5px; line-height:1.7; margin:0 0 22px}
pre code{background:none; padding:0; display:block}
blockquote{margin:0 0 22px; padding:14px 18px; background:var(--quote);
  border-right:3px solid var(--accent-line); border-radius:0 9px 9px 0; color:var(--ink-2)}
html[data-lang="en"] blockquote{border-right:none;border-left:3px solid var(--accent-line);
  border-radius:9px 0 0 9px}
blockquote p:last-child{margin-bottom:0}
/* ---- charts ---- */
.chart-card{margin:34px 0 30px; padding:20px 22px 14px; background:var(--panel);
  border:1px solid var(--line); border-radius:14px}
.chart-title{font-size:14px; font-weight:700; color:var(--ink); margin-bottom:4px}
.chart-note{font-size:12px; color:var(--ink-3); margin:0 0 14px; line-height:1.75}
.chart{width:100%}
.chart svg{display:block; width:100%; height:auto; overflow:visible}
.chart .axis text{font-size:11px; fill:var(--ink-3); font-family:inherit}
.chart .lbl{font-size:12px; fill:var(--ink); font-family:inherit}
.chart .val{font-size:11.5px; fill:var(--ink-2); font-family:inherit}
.chart .grid line{stroke:var(--line); stroke-width:1}
/* ---- en notice ---- */
.en-notice{display:none; margin:0 0 26px; padding:14px 18px; border-radius:10px;
  background:var(--brand-50); border:1px solid var(--brand-100); color:var(--brand-800);
  font-size:13px; line-height:1.8}
html[data-lang="en"] .en-notice{display:block}
/* ---- top progress ---- */
.topbar{position:fixed; top:0; right:296px; left:0; height:3px; z-index:20}
html[data-lang="en"] .topbar{right:0;left:296px}
.topbar i{display:block; height:100%; width:0; background:var(--brand-500); transition:width .1s}
/* ---- print ---- */
@media print{
  nav,.topbar,.en-notice{display:none}
  body{background:#fff; font-size:11pt; line-height:1.75}
  main{padding:0} .wrap{max-width:none; padding:0}
  .chapter{page-break-before:always; border-top:none; padding-top:0}
  .cover{page-break-after:always; padding-top:0}
  h2,h3{page-break-after:avoid} table,pre,blockquote{page-break-inside:avoid}
  thead{display:table-header-group}
  a{color:inherit; text-decoration:none}
}
@media (max-width:900px){ nav{display:none} .wrap{padding:0 20px} .topbar{right:0;left:0} }
</style>
</head>
<body>
<div class="topbar"><i id="bar"></i></div>
<div class="shell">
<nav>
  <div class="nav-head">
    <div class="brandline">__ICO_SHIELD__
      <span class="fa">سرویس پیشنهاد بیمه</span><span class="en">Insurance Recommender</span></div>
    <div class="nav-sub-title">
      <span class="fa">پروژه پایانی مدیریت محصول · مدرسه بوژان · بهار ۱۴۰۵</span>
      <span class="en">Product Management Final Project · Bozhan School · Spring 2026</span></div>
    <div class="tools">
      <div class="langswitch" role="group" aria-label="Language">
        <button type="button" data-setlang="fa" aria-pressed="true">FA</button>
        <button type="button" data-setlang="en" aria-pressed="false">EN</button>
      </div>
      <a class="iconlink" href="__LINKEDIN__" target="_blank" rel="noopener" aria-label="LinkedIn">
        <svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true">
          <path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3V9zm7 0h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.4c0-1.29-.02-2.95-1.8-2.95-1.8 0-2.08 1.4-2.08 2.85V21h-4V9z"/>
        </svg>
      </a>
      <a class="protolink" href="prototype.html">
        <span class="fa">پروتوتایپ</span><span class="en">Prototype</span>
      </a>
      <a class="iconlink" href="mailto:__EMAIL__" aria-label="Email">
        <svg viewBox="0 0 20 20" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.5"
             stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <rect x="2.5" y="4.5" width="15" height="11" rx="2"/><path d="m3 6 7 5 7-5"/></svg>
      </a>
    </div>
  </div>
  __NAV__
</nav>
<main>
  <div class="wrap">
    <div class="cover">
      <div class="kicker">__ICO_FILE__
        <span class="fa">پروژه پایانی دوره مدیریت محصول · مدرسه بوژان</span>
        <span class="en">Product Management Final Project · Bozhan School</span></div>
      <h1><span class="fa">طراحی سرویس پیشنهاد<br>شخصی‌سازی‌شده بیمه در بیمه‌بازار</span>
          <span class="en">Designing a Personalised<br>Insurance Recommender for BimehBazaar</span></h1>
      <p class="lede">
        <span class="fa">کمک به کاربری که دانش تخصصی بیمه ندارد تا میان پیشنهادهایی که از نظر
        پوشش، فرانشیز و شرایط خسارت تفاوت دارند، انتخابی آگاهانه بکند — با توضیح دلیل هر پیشنهاد،
        نه فقط مرتب‌سازی بر پایه قیمت.</span>
        <span class="en">Helping a buyer with no insurance expertise choose knowingly among
        offers that differ in coverage, deductible and claims terms — with a stated reason for
        each recommendation, not just a price sort.</span></p>
      <div class="meta">
        <div class="metaitem">__ICO_FILE__
          <div><span class="fa">موردکاوی</span><span class="en">Case study</span>
             <b><span class="fa">بیمه‌بازار</span><span class="en">BimehBazaar</span></b></div></div>
        <div class="metaitem">__ICO_CAR__
          <div><span class="fa">دامنه MVP</span><span class="en">MVP scope</span>
             <b><span class="fa">بیمه شخص ثالث</span><span class="en">Third-party motor</span></b></div></div>
        <div class="metaitem">__ICO_SCALE__
          <div><span class="fa">روش</span><span class="en">Method</span>
             <b><span class="fa">قاعده‌محور و قابل‌توضیح</span><span class="en">Rule-based, explainable</span></b></div></div>
        <div class="metaitem">__ICO_CAL__
          <div><span class="fa">وضعیت</span><span class="en">Status</span>
             <b><span class="fa">پیش‌نویس کاری</span><span class="en">Working draft</span></b></div></div>
      </div>

      <div class="cover-cta">
        <a class="cta" href="prototype.html">
          <span class="fa">دیدن پروتوتایپ قابل کلیک</span>
          <span class="en">Open the clickable prototype</span>
          <svg viewBox="0 0 20 20" width="15" height="15" fill="none" stroke="currentColor"
               stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M8 5l5 5-5 5"/></svg>
        </a>
      </div>

      <div class="author">
        <div class="avatar"><span class="fa">م</span><span class="en">M</span></div>
        <div>
          <div class="who"><span class="fa">__NAME_FA__</span><span class="en">__NAME_EN__</span></div>
          <div class="role"><span class="fa">__ROLE_FA__</span><span class="en">__ROLE_EN__</span></div>
          <p><span class="fa">__INTRO_FA__</span><span class="en">__INTRO_EN__</span></p>
          <div class="links">
            <a href="__LINKEDIN__" target="_blank" rel="noopener">
              <svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true">
                <path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3V9zm7 0h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.4c0-1.29-.02-2.95-1.8-2.95-1.8 0-2.08 1.4-2.08 2.85V21h-4V9z"/>
              </svg>LinkedIn</a>
            <a href="mailto:__EMAIL__">__EMAIL__</a>
          </div>
        </div>
      </div>
    </div>
__EN_NOTICE__
    __BODY__
  </div>
</main>
</div>
<script>__D3__</script>
<script>
const bar=document.getElementById('bar');
addEventListener('scroll',()=>{
  const h=document.documentElement;
  bar.style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+'%';
},{passive:true});

const root=document.documentElement;
document.querySelectorAll('[data-setlang]').forEach(b=>{
  b.addEventListener('click',()=>{
    const lang=b.dataset.setlang;
    root.dataset.lang=lang; root.lang=lang;
    root.dir = lang==='en' ? 'ltr' : 'rtl';
    document.querySelectorAll('[data-setlang]').forEach(x=>
      x.setAttribute('aria-pressed', String(x.dataset.setlang===lang)));
    try{ localStorage.setItem('bozhan-lang', lang); }catch(e){}
  });
});
try{
  const saved=localStorage.getItem('bozhan-lang');
  if(saved==='en'){ document.querySelector('[data-setlang="en"]').click(); }
}catch(e){}

/* ---------- charts (D3 v7) ---------- */
(function(){
  if(typeof d3==='undefined') return;
  const fa = n => n.toLocaleString('fa-IR');
  const shortM = v => fa(Math.round(v/100000)/10) + ' م';

  const THEMES=[
    {k:'قیمت',v:174},{k:'خسارت',v:108},{k:'پشتیبانی',v:56},{k:'اعتماد',v:51},
    {k:'مدرک و اصالت',v:49},{k:'سرعت و آنلاین',v:48},{k:'اقساط',v:30},
    {k:'نمایندگی',v:18},{k:'تمدید',v:8},{k:'دشواری مقایسه',v:6}
  ];
  const PRICE=[
    {k:'سامان',list:12209383,plat:10660000},
    {k:'رازی، سینا، معلم',list:12209383,plat:10670989},
    {k:'پردیس',list:12209383,plat:11353493},
    {k:'دانا، البرز، ما',list:12209383,plat:11965184},
    {k:'آسیا، پارسیان، کوثر',list:12209383,plat:12209383},
    {k:'ایران',list:12522444,plat:11895069}
  ];
  const CR=[
    {k:'البرز',v:0.813},{k:'ایران',v:0.790},{k:'سینا',v:0.695},
    {k:'رازی',v:0.680},{k:'تعاون',v:0.677},{k:'پارسیان',v:0.655},{k:'تجارت نو',v:0.435}
  ];

  function hbar(el, data, opts){
    const W=Math.max(520, el.clientWidth||700), rowH=34, padR=opts.padR||165, padL=46;
    const H=data.length*rowH+10;
    const max=d3.max(data,d=>d.v);
    const x=d3.scaleLinear().domain([0,max]).range([0, W-padR-padL]);
    const svg=d3.select(el).append('svg').attr('viewBox',`0 0 ${W} ${H}`).attr('role','img');
    const g=svg.append('g');
    data.forEach((d,i)=>{
      const y=i*rowH+6, bw=x(d.v), x0=W-padR;
      g.append('text').attr('class','lbl').attr('x',W-8).attr('y',y+18)
        .attr('text-anchor','end').text(d.k);
      g.append('rect').attr('x',x0-bw).attr('y',y+4).attr('width',bw)
        .attr('height',20).attr('rx',5)
        .attr('fill', i===0? 'var(--accent)' : 'var(--brand-200)');
      g.append('text').attr('class','val').attr('x',x0-bw-8).attr('y',y+18)
        .attr('text-anchor','end').text(opts.fmt? opts.fmt(d.v) : fa(d.v));
    });
  }

  function dumbbell(el, data){
    const W=Math.max(520, el.clientWidth||700), rowH=40, padR=175, padL=20;
    const H=data.length*rowH+26;
    const lo=d3.min(data,d=>Math.min(d.list,d.plat))*0.985;
    const hi=d3.max(data,d=>Math.max(d.list,d.plat))*1.005;
    const x=d3.scaleLinear().domain([lo,hi]).range([padL, W-padR]);
    const svg=d3.select(el).append('svg').attr('viewBox',`0 0 ${W} ${H}`).attr('role','img');
    data.forEach((d,i)=>{
      const y=i*rowH+16;
      svg.append('text').attr('class','lbl').attr('x',W-8).attr('y',y+4)
        .attr('text-anchor','end').text(d.k);
      svg.append('line').attr('x1',x(d.list)).attr('x2',x(d.plat))
        .attr('y1',y).attr('y2',y).attr('stroke','var(--line)').attr('stroke-width',3);
      svg.append('circle').attr('cx',x(d.list)).attr('cy',y).attr('r',5)
        .attr('fill','var(--ink-2)');
      svg.append('circle').attr('cx',x(d.plat)).attr('cy',y).attr('r',5.5)
        .attr('fill','var(--accent)');
      const pct=((1-d.plat/d.list)*100);
      if(pct>0.4){
        svg.append('text').attr('class','val').attr('x',(x(d.list)+x(d.plat))/2)
          .attr('y',y-9).attr('text-anchor','middle')
          .text(fa(pct.toFixed(1))+'٪ تخفیف');
      } else {
        svg.append('text').attr('class','val').attr('x',x(d.list)-10)
          .attr('y',y+4).attr('text-anchor','end').text('بدون تخفیف');
      }
    });
    // legend
    const ly=H-8;
    svg.append('circle').attr('cx',W-padR+40).attr('cy',ly).attr('r',4).attr('fill','var(--ink-2)');
    svg.append('text').attr('class','val').attr('x',W-padR+50).attr('y',ly+4).text('قیمت فهرست');
    svg.append('circle').attr('cx',W-padR+150).attr('cy',ly).attr('r',4).attr('fill','var(--accent)');
    svg.append('text').attr('class','val').attr('x',W-padR+160).attr('y',ly+4).text('قیمت بیمه‌بازار');
  }

  function draw(){
    ['chart-themes','chart-price','chart-cr'].forEach(id=>{
      const el=document.getElementById(id); if(el) el.innerHTML='';
    });
    const a=document.getElementById('chart-themes'); if(a) hbar(a, THEMES, {padR:150});
    const b=document.getElementById('chart-price');  if(b) dumbbell(b, PRICE);
    const c=document.getElementById('chart-cr');     if(c) hbar(c, CR, {padR:110, fmt:v=>fa(v.toFixed(3))});
  }
  let t; addEventListener('resize',()=>{clearTimeout(t); t=setTimeout(draw,180);});
  if(document.readyState!=='loading') draw(); else addEventListener('DOMContentLoaded',draw);
})();

const links=[...document.querySelectorAll('nav a')];
const heads=links.map(a=>document.querySelector(a.getAttribute('href'))).filter(Boolean);
const obs=new IntersectionObserver(es=>{
  es.forEach(e=>{ if(e.isIntersecting){
    links.forEach(l=>l.classList.remove('active'));
    const l=links.find(a=>a.getAttribute('href')==='#'+e.target.id);
    if(l){l.classList.add('active');}
  }});
},{rootMargin:'-10% 0px -80% 0px'});
heads.forEach(h=>obs.observe(h));
</script>
</body>
</html>
"""

total = len(sections)
done = len(translated)
if done == total:
    en_notice = ""
elif done == 0:
    en_notice = ('<div class="en-notice">Chapter bodies are currently in Persian. '
                 'The English translation is in progress.</div>')
else:
    en_notice = ('<div class="en-notice">English translations are available for '
                 f'{done} of {total} chapters. The remaining chapters still show Persian text.</div>')

d3_src = ""
if os.path.isfile(D3_PATH):
    d3_src = open(D3_PATH, encoding="utf-8").read()
else:
    print("WARNING: d3.min.js missing — charts will not render")

out = (TEMPLATE
       .replace("__D3__", d3_src)
       .replace("__EN_NOTICE__", en_notice)
       .replace("__FONTS__", fonts_css)
       .replace("__BRAND__", brand_css)
       .replace("__NAV__", "\n  ".join(nav_html))
       .replace("__BODY__", "\n    ".join(body_html))
       .replace("__ICO_SHIELD__", icon("shield", "ico"))
       .replace("__ICO_FILE__", icon("file", "ico"))
       .replace("__ICO_CAR__", icon("car", "ico"))
       .replace("__ICO_SCALE__", icon("scale", "ico"))
       .replace("__ICO_CAL__", icon("calendar", "ico"))
       .replace("__NAME_FA__", AUTHOR["name_fa"]).replace("__NAME_EN__", AUTHOR["name_en"])
       .replace("__ROLE_FA__", AUTHOR["role_fa"]).replace("__ROLE_EN__", AUTHOR["role_en"])
       .replace("__INTRO_FA__", AUTHOR["intro_fa"]).replace("__INTRO_EN__", AUTHOR["intro_en"])
       .replace("__LINKEDIN__", AUTHOR["linkedin"]).replace("__EMAIL__", AUTHOR["email"]))

with open(OUT, "w", encoding="utf-8") as f:
    f.write(out)

print(f"\nwrote {OUT}")
print(f"size: {os.path.getsize(OUT)/1024:.0f} KB | chapters: {len(sections)} | nav: {len(nav_html)}")
print(f"brand: {BRAND} ({BRAND_NAME})")
print(f"translated chapters: {len(translated)}/{len(sections)}")
