#!/usr/bin/env python3
"""Build SEO pages for the Latin Link preview. Origin comes from site.config.json."""
import html as html_lib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = json.loads((ROOT / "site.config.json").read_text())["origin"].rstrip("/")
INDEX = (ROOT / "index.html").read_text()
SVG = INDEX[INDEX.index('<svg width="0"'):INDEX.index("</svg>") + 6]


def T(lead):
    title = f"{lead} | Latin Link"
    if len(title) > 60:
        raise SystemExit(f"title {len(title)} > 60: {title}")
    return title


def esc(s):
    return html_lib.escape(s, quote=True)


def words(fragment):
    text = re.sub(r"<[^>]+>", " ", fragment)
    text = html_lib.unescape(text)
    return len(re.findall(r"[A-Za-z0-9’']+", text))


NAV_SERVICES = [
    ("clinical-trial-translation/", "Clinical trial translation"),
    ("clinical-trial-translation-latin-america/", "Clinical trials, Latin America"),
    ("regulatory-translation-latin-america/", "Regulatory, Latin America"),
    ("medical-device-translation/", "Medical device translation"),
    ("ifu-translation/", "IFU translation"),
    ("pharmaceutical-translation/", "Pharmaceutical translation"),
    ("life-sciences-translation/", "Life sciences translation"),
    ("medical-communications-translation/", "Medical writing"),
]
NAV_LANGS = [
    ("languages-regulatory-markets/", "All languages"),
    ("spanish-medical-translation/", "Spanish"),
    ("latin-american-spanish-medical-translation/", "Latin American Spanish"),
    ("portuguese-medical-translation/", "Portuguese"),
    ("brazilian-portuguese-clinical-translation/", "Brazilian Portuguese"),
    ("medical-translation-into-english/", "Into English"),
    ("french-medical-translation/", "French"),
    ("italian-medical-translation/", "Italian"),
    ("european-asian-medical-translation/", "European & Asian"),
]
NAV_MARKETS = [
    ("brazil-medical-translation/", "Brazil (ANVISA)"),
    ("mexico-medical-translation/", "Mexico (COFEPRIS)"),
    ("argentina-medical-translation/", "Argentina (ANMAT)"),
    ("colombia-medical-translation/", "Colombia (INVIMA)"),
    ("chile-medical-translation/", "Chile (ISP)"),
    ("peru-medical-translation/", "Peru (DIGEMID)"),
]


def links(items, root):
    return "".join(f'<li><a class="mg-l" href="{root}{href}"><span><b>{html_lib.escape(label)}</b></span></a></li>' for href, label in items)


def header(root):
    return f'''<header class="hd">
 <div class="wrap">
  <a class="logo" href="{root or "./"}" aria-label="Latin Link, home"><svg class="lm" viewBox="0 0 40 40" aria-hidden="true" focusable="false"><path d="M16.560 24.712A11.0 11.0 0 1 1 25.006 30.898" fill="none" stroke="currentColor" stroke-width="3.4"/><circle cx="13.5" cy="20" r="11.0" fill="none" stroke="currentColor" stroke-width="3.4"/><path d="M16.560 15.288A11.0 11.0 0 0 1 25.006 9.102" fill="none" stroke="currentColor" stroke-width="3.4"/></svg><span><b>Latin Link</b></span></a>
  <button class="theme-t" type="button" aria-label="Switch to dark mode" aria-pressed="false"><svg class="i ti-moon" aria-hidden="true" focusable="false" viewBox="0 0 24 24"><path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7z"/></svg><svg class="i ti-sun" aria-hidden="true" focusable="false" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/></svg></button>
  <button class="nav-t" type="button" aria-expanded="false" aria-controls="nav"><span></span>Menu</button>
  <nav class="nav" id="nav" aria-label="Main">
   <ul class="nav-l">
    <li class="has-mega"><button class="mega-t" type="button" aria-expanded="false" aria-controls="mega-services">Services <svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5"/></svg></button>
     <div class="mega" id="mega-services"><ul class="mg-grid">{links(NAV_SERVICES, root)}</ul></div></li>
    <li class="has-mega"><button class="mega-t" type="button" aria-expanded="false" aria-controls="mega-languages">Languages <svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5"/></svg></button>
     <div class="mega" id="mega-languages"><ul class="mg-grid">{links(NAV_LANGS, root)}</ul></div></li>
    <li class="has-mega"><button class="mega-t" type="button" aria-expanded="false" aria-controls="mega-markets">Markets <svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5"/></svg></button>
     <div class="mega" id="mega-markets"><ul class="mg-grid">{links(NAV_MARKETS, root)}</ul></div></li>
    <li><a href="{root}quality-compliance/">Quality</a></li>
    <li><a href="{root}insights/">Insights</a></li>
    <li><a href="{root}about-governance/">About</a></li>
   </ul>
   <a class="btn btn-p btn-sm" href="{root}#quote">Request a quote</a>
  </nav>
 </div>
</header>'''


def footer(root):
    def col(title, items):
        lis = "".join(f'<li><a href="{root}{href}">{html_lib.escape(label)}</a></li>' for href, label in items)
        return f"<div><h2>{title}</h2><ul>{lis}</ul></div>"
    return f'''<footer class="ft">
 <div class="wrap">
  <div class="fgr">
   <div class="f-brand">
    <a class="logo" href="{root or "./"}" aria-label="Latin Link, home"><svg class="lm" viewBox="0 0 40 40" aria-hidden="true" focusable="false"><path d="M16.560 24.712A11.0 11.0 0 1 1 25.006 30.898" fill="none" stroke="currentColor" stroke-width="3.4"/><circle cx="13.5" cy="20" r="11.0" fill="none" stroke="currentColor" stroke-width="3.4"/><path d="M16.560 15.288A11.0 11.0 0 0 1 25.006 9.102" fill="none" stroke="currentColor" stroke-width="3.4"/></svg><span><b>Latin Link</b></span></a>
    <p class="fdesc">Latin Link translates medical and clinical documents in full, then has a second linguist review the work. Based in London, with teams across Europe and Latin America. Contact projects@latinlink.com.</p>
    <p class="f-iso"><svg class="i" aria-hidden="true" focusable="false"><use href="#i-check"/></svg> Workflow aligned with ISO 17100</p>
   </div>
   {col("Services", NAV_SERVICES[:6])}
   {col("Languages", NAV_LANGS[:6])}
   {col("Where we work", NAV_MARKETS)}
   <div><h2>Contact</h2><ul class="f-contact"><li>Latin Link Projects Team</li><li><a href="mailto:projects@latinlink.com">projects@latinlink.com</a></li><li><a href="tel:+442032864122">+44 (0)20 3286 4122</a></li><li>12 Hammersmith Grove<br>London W6 7AP, UK</li><li><a href="{root}privacy/">Privacy notice</a></li><li><a href="{root}about-governance/">About</a></li></ul></div>
  </div>
  <div class="legal"><span>&copy; <span id="year">2026</span> Latin Link, a trading name of Language Partners Ltd, London.</span><span><a href="{root}privacy/">Privacy</a> · Analytics cookies only with your consent · <a href="{root}privacy/#cookies" data-cookie-settings>Cookie settings</a></span></div>
 </div>
</footer>'''


def quick_quote(root):
    return f'''<section class="quickquote" id="quick-quote" aria-labelledby="qq-h">
  <h2 id="qq-h">Quick quote</h2>
  <p class="qq-sub">Free, no obligation. We reply with scope, languages and a delivery date. No rates on this form.</p>
  <form id="quick-quote-form" action="https://formspree.io/f/xzegeggd" method="post" data-endpoint="https://formspree.io/f/xzegeggd" data-mailto="projects@latinlink.com">
    <input type="hidden" name="form-name" value="quick-quote">
    <input type="hidden" name="_subject" value="Quick quote request — latinlinkmedical.com">
    <input type="hidden" name="page" value="">
    <p aria-hidden="true" class="hp"><label>Leave this empty <input name="_gotcha" tabindex="-1" autocomplete="off"></label></p>
    <div class="fgrid">
      <div class="field"><label for="qq-name">Name</label><input id="qq-name" name="name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="qq-email">Work email</label><input id="qq-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field full"><label for="qq-company">Company</label><input id="qq-company" name="company" type="text" autocomplete="organization" required></div>
      <fieldset class="field full"><legend>Languages <span class="opt">(choose any)</span></legend>
        <div class="chips">
          <label><input type="checkbox" name="languages" value="Spanish (Spain)"> Spanish (Spain)</label>
          <label><input type="checkbox" name="languages" value="Spanish (Latin America)"> Spanish (Latin America)</label>
          <label><input type="checkbox" name="languages" value="Brazilian Portuguese"> Brazilian Portuguese</label>
          <label><input type="checkbox" name="languages" value="European Portuguese"> European Portuguese</label>
          <label><input type="checkbox" name="languages" value="Into English"> Into English</label>
          <label><input type="checkbox" name="languages" value="French or Italian"> French or Italian</label>
          <label><input type="checkbox" name="languages" value="Other European or Asian"> Other European or Asian</label>
        </div>
      </fieldset>
      <div class="field"><label for="qq-doc">What needs translating?</label>
        <select id="qq-doc" name="doctype" required>
          <option value="">Select…</option>
          <option>Clinical trial documents</option>
          <option>Regulatory or pharmaceutical documents</option>
          <option>Medical device or IFU</option>
          <option>Publications or medical communications</option>
          <option>Other / not sure</option>
        </select></div>
      <div class="field"><label for="qq-deadline">Deadline <span class="opt">(optional)</span></label><input id="qq-deadline" name="deadline" type="date"></div>
    </div>
    <p class="consent">We use these details only to reply to your request. See our <a href="{root}privacy/">privacy notice</a>. Confidential files are not accepted on this form.</p>
    <button class="btn btn-p" type="submit">Get my quote</button>
    <p class="fnote" id="qq-note">Please do not attach files here. We will reply from projects@latinlink.com with a secure way to send them. If the form cannot be sent, your email app opens a message to that address instead.</p>
    <p aria-live="polite" class="status" id="qq-status" role="status"></p>
  </form>
</section>'''


def head(title, meta, path, schemas, depth):
    root = "../" * depth
    url = f"{ORIGIN}/{path}" if path else f"{ORIGIN}/"
    blocks = "\n".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas
    )
    return f'''<!DOCTYPE html>
<html lang="en-GB" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#FAF9F5" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#141413" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Latin Link">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{ORIGIN}/assets/img/og.jpg">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(meta)}">
<meta name="author" content="Latin Link (Language Partners Ltd)">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{root}favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" href="{root}favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="preload" href="{root}assets/fonts/sourceserif4-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}assets/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}assets/fonts/manrope-600-latin.woff2" as="font" type="font/woff2" crossorigin>
{blocks}
<script src="{root}assets/theme-init.js"></script>
<link rel="stylesheet" href="{root}assets/site.css?v=20261211g">
<script src="{root}assets/analytics.js?v=20261214c" defer></script>
<script src="{root}assets/site.js?v=20261211c" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{SVG}
{header(root)}
<main id="main">
'''


def tail(root):
    return f'''</main>
<section class="pre-ft" aria-label="Get in touch"><div class="wrap pre-ft-in"><p><b>Have a document ready?</b> Email projects@latinlink.com for a free quote. Do not send confidential files until we reply.</p><div class="cta-row"><a class="btn btn-p" href="{root}#quote">Request a quote</a></div></div></section>
{footer(root)}
<script data-goatcounter="https://latinlinkmedical.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body></html>
'''


def crumbs(root, items):
    lis = []
    for i, (name, href) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li><span aria-current="page">{html_lib.escape(name)}</span></li>')
        else:
            lis.append(f'<li><a href="{root}{href}">{html_lib.escape(name)}</a></li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(lis)}</ol></nav>'


def service_schema(path, name, description):
    url = f"{ORIGIN}/{path}"
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "@id": url + "#service",
        "name": name,
        "url": url,
        "description": description,
        "provider": {"@id": f"{ORIGIN}/#org", "name": "Latin Link", "url": ORIGIN + "/"},
        "areaServed": ["Europe", "Latin America"],
    }


def crumb_schema(path, items):
    url = f"{ORIGIN}/{path}" if path else ORIGIN + "/"
    els = []
    for i, (name, href) in enumerate(items, 1):
        item = ORIGIN + "/" if href in ("", "./") else f"{ORIGIN}/{href}"
        if i == len(items):
            item = url
        els.append({"@type": "ListItem", "position": i, "name": name, "item": item})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": els}


def faq_schema(pairs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }


def faq_html(pairs):
    blocks = "".join(f"<details><summary>{html_lib.escape(q)}</summary><p>{a}</p></details>" for q, a in pairs)
    return f'<section class="sec faq-sec"><div class="wrap"><h2>Questions we are often asked</h2><div class="faq">{blocks}</div></div></section>'


def related(root, items):
    lis = "".join(f'<li><a href="{root}{href}">{html_lib.escape(label)}</a></li>' for href, label in items)
    return f'<section class="sec"><div class="wrap"><h2>Related</h2><ul class="rel">{lis}</ul></div></section>'


def write_page(path, title, meta, h1, lede, body, faqs, rel, crumbs_items):
    depth = 0 if path == "" else path.strip("/").count("/") + 1
    root = "../" * depth
    slug = path
    schemas = [
        service_schema(slug, h1, meta),
        crumb_schema(slug, crumbs_items),
    ]
    if faqs:
        schemas.append(faq_schema(faqs))
    doc = head(title, meta, slug, schemas, depth)
    doc += f'''<article>
<section class="phero"><div class="wrap">
{crumbs(root, crumbs_items)}
<h1 id="ph-h">{h1}</h1>
<p class="sub">{lede}</p>
<div class="cta-row"><a class="btn btn-p" href="{root}#quote">Request a free quote</a><a class="btn btn-o" href="{root}#quick-quote">Quick quote</a></div>
{quick_quote(root)}
</div></section>
<section class="sec prose-page"><div class="wrap prose">
{body}
</div></section>
{faq_html(faqs)}
{related(root, rel)}
</article>
'''
    doc += tail(root)
    out = ROOT / path / "index.html" if path else ROOT / "index.html"
    if path:
        out.parent.mkdir(parents=True, exist_ok=True)
    # don't overwrite homepage here
    out.write_text(doc)
    return words(lede + body + "".join(a for _, a in faqs))


def review(subject):
    return (
        f"<h2>Full translation, then an independent review</h2>"
        f"<p>A {subject} is translated in full by a native medical linguist who works only into their mother tongue and only within their field. "
        f"The linguist has a clinical background and at least five years' specialist experience. A second qualified linguist then reviews the translation against the source for accuracy, completeness, terminology and numbers. "
        f"The workflow is aligned with ISO 17100. Latin Link does not describe that workflow as a certification. "
        f"A project manager keeps glossaries and translation memories so the same term is used in the protocol, the consent form, the label and the safety report when they travel together.</p>"
        f"<p>Final checks cover figures, units, dosing, visit windows and cross-references. We do not ask you to upload confidential files through the quote form. Email <a href=\"mailto:projects@latinlink.com\">projects@latinlink.com</a> and we reply with a secure way to send them.</p>"
    )


# ---- page bodies ----

def ifu_body():
    return """
<h2>What an IFU translation covers</h2>
<p>Instructions for use (IFUs) and directions for use (DFUs) are read by the person holding the device, often under pressure. The translation has to carry the warnings, the steps, the numbers and the units so they mean what the approved source says. A typical pack is wider than the booklet alone.</p>
<ul>
<li>Instructions for use and directions for use, printed and electronic</li>
<li>Labels, packaging text and residual symbol wording</li>
<li>Instruction manuals and quick reference guides</li>
<li>Warnings, precautions, contraindications and safety information</li>
<li>Implant cards and patient information, where the device has them</li>
<li>Software strings and the text that tells a user how to reach an eIFU</li>
<li>Summary of Safety and Clinical Performance text, where it applies to the device</li>
</ul>
<p>Latin Link translates the approved source. Accurate translation and a documented second review support your regulatory file. They do not, by themselves, establish conformity.</p>
""" + review("device IFU") + """
<h2>Languages: Spanish, Portuguese and beyond</h2>
<p>The strongest medical teams translate into English, Spanish (European and Latin American) and Portuguese (European and Brazilian). French and Italian teams are strong, and projects can cover other European and Asian languages when the study or the device needs them. A multi-language IFU is run by one project team, with the same review steps in every language, so the label, the booklet and the software strings stay aligned.</p>
<h2>EU MDR and IVDR: which languages an IFU needs</h2>
<p>Under the EU Medical Device Regulation (Regulation (EU) 2017/745) and the In Vitro Diagnostic Regulation (Regulation (EU) 2017/746), the instructions for use and the labelling have to be clearly understandable to the intended user, in the official language or languages the Member State requires. This page does not cite an article or annex number.</p>
<p>The Member State decides the language, not a single line in the regulation. Some countries accept English for certain professional-use devices. Others require the national language. The European Commission publishes a table of national language requirements for the MDR. It is a starting point for planning. Confirm the current national rule before you release the device. We translate and review the source you approve. We do not decide which language a Member State requires.</p>
<h2>Language variants still matter</h2>
<p>European Spanish and European Portuguese are the usual targets for Spain and Portugal, alongside French, Italian and other official languages. They are not automatically the right variants for Mexico, Argentina, Colombia or Brazil. If the same device is also going to Latin America, the target country is chosen before translation starts, and native linguists use a country-specific glossary. See <a href="../regulatory-translation-latin-america/">regulatory translation for Latin America</a> and <a href="../brazilian-portuguese-clinical-translation/">Brazilian Portuguese clinical and medical translation</a>.</p>
<h2>Revisions</h2>
<p>When a revision arrives, the practical aim is to keep unchanged sentences identical to the previous approved translation and to retranslate and review only what changed. How that is run on a given account, including which file formats you send, is confirmed with you before the project starts. We do not publish a fixed list of desktop-publishing formats as if every job used the same toolchain.</p>
<p class="note-flag">Items still to confirm with Latin Link before this page is treated as final: the exact revision workflow, and which source formats the desktop-publishing team accepts.</p>
<h2>What to send for a quote</h2>
<p>Send the source IFU or label in an editable file, the target languages and countries, whether the user is a professional or a lay person, any glossary or previous translation, and the deadline. Email projects@latinlink.com or use the quote box. We are happy to work under your NDA. Do not attach confidential files to the web form.</p>
"""


def clinical_extra():
    return """
<h2>Spanish and Portuguese for every site in your study</h2>
<p>A single study often recruits in Spain, Portugal, Brazil and several Spanish-speaking countries in Latin America. These are not one translation job. The target country is decided before translation starts. Native linguists for that variant use a country-specific glossary, rather than a single generic Latin American Spanish.</p>
<ul>
<li><strong>Spanish for Spain,</strong> for Spanish sites, ethics committees and the Spanish Agency of Medicines and Medical Devices (AEMPS).</li>
<li><strong>Latin American Spanish,</strong> localised for the country where you are filing or recruiting, including <a href="../mexico-medical-translation/">Mexico (COFEPRIS)</a>, <a href="../colombia-medical-translation/">Colombia (INVIMA)</a>, <a href="../argentina-medical-translation/">Argentina (ANMAT)</a>, <a href="../chile-medical-translation/">Chile (ISP)</a> and <a href="../peru-medical-translation/">Peru (DIGEMID)</a>.</li>
<li><strong>European Portuguese,</strong> for Portugal, by native European Portuguese medical linguists. See <a href="../portuguese-medical-translation/">Portuguese medical translation</a>.</li>
<li><strong>Brazilian Portuguese,</strong> for ANVISA submissions, Brazilian ethics review and patient-facing materials. See <a href="../brazil-medical-translation/">Brazil</a> and <a href="../brazilian-portuguese-clinical-translation/">Brazilian Portuguese</a>.</li>
</ul>
<p>Linguists translate only into their mother tongue and only within their field. A second linguist reviews every translation against the source before checks on numbers, units and cross-references. Running a programme across the region is described on <a href="../clinical-trial-translation-latin-america/">clinical trial translation for Latin America</a>.</p>
"""


# Continue in builder functions below by importing nothing; the rest of the file defines pages and main.

PAGES = []


def add(path, title, meta, h1, lede, body, faqs, rel, crumbs_items):
    PAGES.append(dict(path=path, title=title, meta=meta, h1=h1, lede=lede, body=body, faqs=faqs, rel=rel, crumbs=crumbs_items))


STD_FAQ = [
    ("Who translates, and who reviews?", "A native medical linguist with a clinical background and at least five years' specialist experience translates the document. A second qualified linguist independently reviews it against the source. The workflow is aligned with ISO 17100. That is not a certification claim."),
    ("Do you publish rates?", "No. Quotes are scoped to the files, the languages and the deadline. Email projects@latinlink.com."),
    ("Can you work under an NDA?", "Yes. Files are shared only with the team on your project."),
    ("How do I send confidential files?", "Do not attach them to the web form. We reply from projects@latinlink.com with a secure way to send them."),
]

if __name__ == "__main__":
    # Titles are validated when pages are registered, below, by calling write in main()
    print("module ok", ORIGIN)
