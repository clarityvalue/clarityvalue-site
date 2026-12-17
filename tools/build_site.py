#!/usr/bin/env python3
"""Builds the static pages of the December 2026 site from the vendored product
screens (screens/*.html). Output is plain HTML committed to the repo; Netlify
runs no build.   usage: python3 tools/build_site.py"""
import json, pathlib, html
ROOT = pathlib.Path(__file__).resolve().parent.parent
META = json.loads((ROOT / 'screens' / 'meta.json').read_text())
V = '14'
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))
from shell_markup import shell as _shell
NAV, FOOT = _shell()   # cache key for site.css / site.js / product-screens.css

STATUS = {'live': ('live', 'In use with customers'),
          'built': ('built', 'Built and available'),
          'flight': ('dev', 'In development')}
def status(k):
    c, t = STATUS[k]
    return f'<span class="stat {c}"><i></i>{t}</span>'

ARROW = '<svg viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SUN = '<svg class="sun-mark" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.4" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="#fff" stroke="none"/><line x1="12" y1="6" x2="12" y2="2.5"/><line x1="15" y1="6.8" x2="16.75" y2="3.77"/><line x1="17.2" y1="9" x2="20.23" y2="7.25"/><line x1="18" y1="12" x2="21.5" y2="12"/><line x1="17.2" y1="15" x2="20.23" y2="16.75"/><line x1="15" y1="17.2" x2="16.75" y2="20.23"/><line x1="12" y1="18" x2="12" y2="21.5"/><line x1="9" y1="17.2" x2="7.25" y2="20.23"/><line x1="6.8" y1="15" x2="3.77" y2="16.75"/><line x1="6" y1="12" x2="2.5" y2="12"/><line x1="6.8" y1="9" x2="3.77" y2="7.25"/><line x1="9" y1="6.8" x2="7.25" y2="3.77"/></svg>'

IC = {
 'flow': '<path d="M6 5v6a4 4 0 004 4h4M6 5a2 2 0 100-4 2 2 0 000 4zm12 12a2 2 0 100-4 2 2 0 000 4zM18 9a2 2 0 100-4 2 2 0 000 4zm-4-2h-2"/>',
 'doc': '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6"/>',
 'eye': '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'badge': '<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
 'portal': '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 9h18M8 21h8"/>',
 'folder': '<path d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2z"/>',
 'card': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/>',
 'cycle': '<path d="M20 12a8 8 0 11-3-6.2M20 4v4h-4"/><path d="M12 8v4l3 2"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'drop': '<path d="M12 3s6 6.5 6 11a6 6 0 01-12 0c0-4.500 6-11 6-11z"/>',
 'tag': '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.500" cy="8.500" r="1.200"/>',
 'grid': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16M15 4v16"/>',
 'bank': '<path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 21h18"/>',
 'chart': '<path d="M3 21h18M7 21V11M12 21V5M17 21v-7"/>',
 'brief': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4h6v3M3 13h18"/>',
 'people': '<circle cx="9" cy="8" r="3.200"/><path d="M3 20a6 6 0 0112 0M16 5.500a3 3 0 010 5.500M21 20a5 5 0 00-4-4.900"/>',
 'user': '<circle cx="12" cy="8" r="3.500"/><path d="M4.500 20a7.500 7.500 0 0115 0"/>',
 'map': '<path d="M12 21s-6-5.500-6-10a6 6 0 0112 0c0 4.500-6 10-6 10z"/><circle cx="12" cy="11" r="2"/>',
}
def ic(n):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[n]}</svg>'

def screen(pid, swipe=True):
    s = (ROOT / 'screens' / f'{pid}.html').read_text()
    sw = '<div class="swipe" aria-hidden="true">Swipe the screen to see more →</div>' if swipe else ''
    return f'<div class="cvs" role="img" aria-label="Clarity screen: {html.escape(META[pid]["title"])}. Sample data.">{s}</div>{sw}'

def tease(pid, wash, cls=""):
    """A cropped product screen floating on a painted wash: sidebar and browser chrome dropped, bleeding off the tile."""
    s = (ROOT / 'screens' / f'{pid}.html').read_text()
    return (f'<div class="tease {cls}" style="--wash:url(art/{wash}.webp)" role="img" aria-label="Clarity screen: {html.escape(META[pid]["title"])}. Sample data.">'
            f'<div class="cvs crop">{s}</div></div>')

def notes(pid, override=None):
    items = override or META[pid]['notes']
    return '<div class="notes">' + ''.join(
        f'<div class="note"><b>{i+1}</b><div><h4>{h}</h4><p>{p}</p></div></div>' for i, (h, p) in enumerate(items)) + '</div>'

def tile(icon, name, sub, href=None, live=False):
    tag, attr = ('a', f' href="{href}"') if href else ('div', '')
    return f'<{tag} class="tile{" live" if live else ""}"{attr}><span class="ti">{ic(icon)}</span><span><b>{name}</b><small>{sub}</small></span></{tag}>'

def page(path, title, desc, body, canonical):
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<link rel="icon" href="/favicon.ico" sizes="any" />
<link rel="icon" type="image/png" sizes="32x32" href="/icon-32.png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" />
<meta name="theme-color" content="#001A3A" />
<link rel="canonical" href="https://clarityvalue.co{canonical}" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Clarity Value" />
<meta property="og:url" content="https://clarityvalue.co{canonical}" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:image" content="https://clarityvalue.co/art/og-image.png?v=3" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="stylesheet" href="tokens/typography.css?v=2" />
<link rel="stylesheet" href="product-screens.css?v={V}" />
<link rel="stylesheet" href="site.css?v={V}" />
<script async src="https://www.googletagmanager.com/gtag/js?id=G-91MDWR08NJ"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-91MDWR08NJ');</script>
</head>
<body>
<div data-slot="nav">{NAV}</div>
<main>
{body}
</main>
<div data-slot="footer">{FOOT}</div>
<script src="site.js?v={V}"></script>
</body>
</html>
'''
    (ROOT / path).write_text(out)
    print(path, len(out))

def cta(h="Bring one workflow. We’ll be live in three weeks.",
        p="Start with one team and one workflow. We bring the platform. You bring the statute, the rulebook and the people who do the work.", topic=''):
    return f'''<section class="cta-band"><div class="wrap">
  <div><h2>{h}</h2><p>{p}</p></div>
  <div class="act"><a class="cbtn primary" href="/contacts{("?topic=" + topic) if topic else ""}">Request a walkthrough {ARROW}</a>
  <a class="mail" href="mailto:crobiou@clarityvalue.co">or write to crobiou@clarityvalue.co</a></div>
</div></section>'''

# ============================================================== HOMEPAGE
LOGOS = [("nyc", "New York City"), ("georgia-dhs", "Georgia Department of Human Services"), ("florida-health", "Florida Department of Health"),
         ("miami-dade", "Miami-Dade County"), ("city-of-atlanta", "City of Atlanta"), ("hialeah", "City of Hialeah"),
         ("aurora-il", "City of Aurora, IL"), ("orange-county-ny", "Orange County, NY"), ("north-miami", "City of North Miami"),
         ("riviera-beach", "City of Riviera Beach"), ("granite-falls", "Granite Falls"), ("ga-opb", "Georgia Office of Planning and Budget")]

STORY = [  # (tab kicker, tab label, screen id, link, link label, wash, voice line)
    ("Building", "Review the plans", "plive2", "/plan-review", "Plan review", "wash-mod-land", "The plans never leave the permit."),
    ("Utilities", "Bill the water account", "putil", "/utility-billing", "Utility billing", "wash-mod-reports", "The meter read becomes the bill."),
    ("Customer service", "Apply the payment", "par", "/billing", "Billing and receivables", "wash-mod-licensing", "One check pays two bills."),
    ("Purchasing", "Score the bids", "pproc", "/procurement", "Procurement", "wash-mod-hr", "The lowest price doesn’t win on points."),
    ("Finance", "Close the month", "pgl", "/finance", "Finance", "wash-mod-budget", "Posted entries can’t be edited. That’s the point."),
    ("IT", "See who opened the record", "pplat", "/platform", "Platform and security", "wash-mod-foia", "Every sensitive open. Every refusal. Logged."),
]

def home():
    tabs = ''.join(
        f'<button role="tab" id="t-{s}" aria-controls="p-{s}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}"><small>{k}</small>{l}<i class="prog" aria-hidden="true"></i></button>'
        for i, (k, l, s, *_) in enumerate(STORY))
    panels = ''.join(f'''<div class="panel" role="tabpanel" id="p-{s}" aria-labelledby="t-{s}">
  {tease(s, wash)}
  <div class="ccard float">{status(META[s]["status"])}
    <h3>{voice}</h3>
    <p>{META[s]["title"]}.</p>
    <ul>{"".join(f"<li>{h}</li>" for h, _ in META[s]["notes"])}</ul>
    <a class="tlink" href="{href}">See {ll[0].lower() + ll[1:]} {ARROW}</a></div>
</div>''' for i, (k, l, s, href, ll, wash, voice) in enumerate(STORY))

    live = ''.join(f'<a class="irow" href="{h}"><b>{n}</b><span>{d}</span>{ARROW}</a>' for n, d, h in [
        ('Permitting and inspections', 'Applications, reviews, fees and inspections on one record.', '/land-management'),
        ('Plan review', 'Markup, parallel department sign-off and the comment letter.', '/plan-review'),
        ('Licensing', 'Applications, issuance and renewals with their history.', '/licensing'),
        ('Applicant portal', 'Residents file, pay and track without calling the counter.', '/land-management')])
    erp = ''.join(f'<a href="{h}"><b>{n}</b><span>{d}</span></a>' for n, d, h in [
        ('Customer accounts', 'One account per resident or business', '/billing'),
        ('Billing', 'Cycles, invoices, renewals', '/billing'),
        ('Accounts receivable', 'Payments, aging, shutoff eligibility', '/billing'),
        ('Business licensing', 'Licenses, liens, notices', '/licensing'),
        ('Utility billing', 'Meters, reads, tiered rates', '/utility-billing'),
        ('Procurement', 'Bid requests, scoring, purchase orders', '/procurement'),
        ('General ledger', 'Funds, journals, trial balance', '/finance'),
        ('Payables and cash', 'Vendor payments, bank matching, 1099', '/finance'),
        ('Budget', 'Amendments, reserved funds, assets', '/finance'),
        ('Vendor contracts', 'Contracts, clauses, phases', '/procurement'),
        ('HR', 'Employees, jobs, certifications', '/human-resources'),
        ('Records management', 'Retention, holds, destruction', '/records-management')])
    WORD = {'nyc', 'aurora-il', 'north-miami', 'miami-dade', 'granite-falls'}
    logos = ''.join(f'<div><img class="{"lw" if f in WORD else "ls"} l-{f}" src="art/customers/{f}{"-sm" if f == "granite-falls" else "-dk" if f in ("ga-opb", "florida-health") else ""}.png" alt="{n}" width="140" height="64"></div>' for f, n in LOGOS)
    coats = ''.join(f'<span style="--r:{r}deg;--d:{i}"><i></i>{n}<em>Sign in</em></span>' for i, (n, r) in enumerate(
        [("Permits", -3), ("Licensing", 2), ("Utility billing", -1.5), ("Purchasing", 3), ("Finance", -2.5), ("HR", 1.5), ("Records", -1)]))

    body = f'''
<section class="hero">
  <div class="hero-bg"><div class="hero-wash"></div>{SUN}</div>
  <div class="wrap">
    <div class="eyebrow">Software for city, county and state government · Built in Miami</div>
    <h1>One system, from the permit counter to the general ledger</h1>
    <p class="punch">Not seven companies in a trench coat.</p>
    <p class="lede">Residents apply, pay and renew in one place. Staff review plans, send bills and close the books in the same system. One product, one sign-in, one team that answers the email.</p>
    <div class="cta"><a class="cbtn primary" href="/contacts">Request a walkthrough {ARROW}</a><a class="cbtn ghost" href="#argument">Why one system</a></div>
  </div>
</section>
<section class="stage" id="story"><div class="wrap" data-tabs data-autoplay="7000">
  <p class="stage-k">Follow one deck permit across the city</p>
  <div class="dtabs thread" role="tablist" aria-label="Departments">{tabs}</div>
  <div class="panels">{panels}</div>
  <p class="sample">Sample records from a fictional city.</p>
</div></section>

<section class="sec tight" id="customers"><div class="wrap">
  <div class="logos-h"><div class="eyebrow">Agencies working with Clarity</div></div>
  <div class="logos rv">{logos}</div>
</div></section>

<section class="breath" id="argument"><div class="wrap rv">
  <div class="eyebrow">The argument</div>
  <p class="big">Most gov-tech platforms are seven companies in a trench coat.</p>
  <p class="small">Bought one at a time and stitched together. Different codebases, different databases, different login screens, one logo on top.</p>
</div></section>
<section class="sec" style="padding-top:72px"><div class="wrap">
  <div class="versus rv">
    <div class="ccard vs-a">
      <div class="vs-k">The roll-up</div>
      <div class="coat" aria-hidden="true">{coats}</div>
      <ul>
        <li>Acquired products with separate codebases behind one marketing site.</li>
        <li>A different login for permits, for billing and for finance.</li>
        <li>Nightly exports between databases. The live dashboard shows yesterday.</li>
        <li>Every change to a form is a professional-services ticket.</li>
      </ul>
    </div>
    <div class="vs-b navy-band">
      <div class="vs-k">Clarity Value</div>
      <h3>One product. One codebase. One data model.</h3>
      <div class="one" aria-hidden="true"><span><i></i>City of Example<em>Sign in once</em></span>
        <div><b>Permits</b><b>Licensing</b><b>Utility billing</b><b>Purchasing</b><b>Finance</b><b>HR</b><b>Records</b></div></div>
      <ul>
        <li>Every module ships from the same codebase, by the same team.</li>
        <li>One sign-in for staff. One account for residents.</li>
        <li>Reports read the same database staff are working in.</li>
        <li>A clerk can re-route a workflow on a Tuesday afternoon.</li>
      </ul>
    </div>
  </div>
</div></section>

<section class="sec wide" id="platform"><div class="wrap">
  <div class="s-head rv"><div class="eyebrow">The platform</div>
    <h2>Start at the permit counter. Add departments when they are ready.</h2>
    <p>Cities run permitting, plan review and licensing on Clarity today. The rest of the back office is built into the same system. Nobody makes a second platform decision.</p></div>
  <div class="pindex">
    <div class="rv">
      <div class="pi-h"><h3>Permitting and licensing</h3>{status("live")}</div>
      <div class="irows">{live}</div>
      <div class="pi-h" style="margin-top:44px"><h3>More modules, already built</h3>{status("built")}</div>
      <div class="ilist">{erp}</div>
    </div>
    <div class="rv pi-art">
      {tease("pgl", "wash-mod-budget", "tall")}
      <p class="cap">The general ledger, in the same system as the permit counter.</p>
    </div>
  </div>
  <div class="spine navy-band on-navy rv">
    <div><h3>Shared platform services</h3><p>Staff keep the sign-in and the roles they already have.</p></div>
    <ul>
      <li>Sign-in and roles<small>Single sign-on, two-step codes</small></li>
      <li>Audit trail<small>Who did what, and when</small></li>
      <li>Card payments<small>Through the city’s provider</small></li>
      <li>Reporting<small>Charts, exports, schedules</small></li>
      <li>Parcel maps<small>Connected to ArcGIS</small></li>
      <li>External API<small>Other systems create and check records</small></li>
    </ul>
  </div>
</div></section>

<section class="sec" id="growth" style="background:#fff;border-top:1px solid var(--hair);border-bottom:1px solid var(--hair)"><div class="wrap">
  <div class="s-head rv"><div class="eyebrow">How cities start</div>
    <h2>One workflow is the beginning. We earn the next department.</h2>
    <p>Building goes first. When Planning joins, it gets its own workspace. When Utilities buys billing, we turn that module on for the same city account. Nothing is reinstalled, and the records already in Clarity stay where they are.</p></div>
  <div class="steps rv">
    <div class="ccard step"><div class="n">Step 1</div><h3>Start</h3><p>Building Division</p>
      <ul><li class="new">Workflow engine</li><li class="new">Forms and rules</li><li class="new">Applicant portal</li><li class="new">Plan review</li></ul></div>
    <div class="ccard step"><div class="n">Step 2</div><h3>Add a department</h3><p>Planning joins</p>
      <ul><li class="new">Planning workspace</li><li class="new">Parcel maps</li><li class="new">Reporting</li></ul></div>
    <div class="ccard step"><div class="n">Step 3</div><h3>Add utility billing</h3><p>Utilities joins</p>
      <ul><li class="new">Customer accounts</li><li class="new">Billing cycles</li><li class="new">Receivables</li><li class="new">Utility billing</li></ul></div>
    <div class="ccard step"><div class="n">Step 4</div><h3>Add city operations</h3><p>Finance, Purchasing, HR, Clerk</p>
      <ul><li class="new">General ledger</li><li class="new">Payables and cash</li><li class="new">Budget</li><li class="new">Procurement and contracts</li><li class="new">HR</li><li class="new">Records management</li></ul></div>
  </div>
  <p class="sample">An example path. Same sign-in, same records, same audit trail at every step.</p>
  <p style="margin-top:22px"><a class="tlink" href="/how-cities-start">See how cities start {ARROW}</a></p>
</div></section>

<section class="cadence navy-band" id="cadence"><div class="cad-wash"></div><div class="wrap">
  <div class="rv"><div class="eyebrow" style="color:#8FB8E6">The first workflow</div>
    <h2>From kickoff to a working first workflow. Three weeks.</h2>
    <p class="cad-p">Procurement follows your rules. Implementation doesn’t have to take a year.</p></div>
  <ol class="weeks rv">
    <li><em aria-hidden="true">1</em><span>Week 1</span><h3>Kickoff and discovery</h3><p>We listen to your statute, your team and the tools you already have.</p></li>
    <li><em aria-hidden="true">2</em><span>Week 2</span><h3>Configure on your workflow</h3><p>Working sessions turn your rules into a usable first configuration.</p></li>
    <li><em aria-hidden="true">3</em><span>Week 3</span><h3>Working first workflow</h3><p>Review the configured workflow with the people who will use it.</p></li>
  </ol>
</div></section>

<section class="sec wide"><div class="wrap split">
  <div class="rv"><div class="eyebrow">For residents {status("built")}</div>
    <h2>Built for the resident who files once, and the clerk who opens it eighty times a day</h2>
    <p>Maria signs in once, sees what she owes the city and pays by card. Customer service sees the same account she does, so nobody asks her to explain it twice.</p>
    <ul class="cfacts">
      <li><b>One balance</b><span>Utility charges and permit fees, listed by source.</span></li>
      <li><b>Her account</b><span>The statement staff see, ready to download.</span></li>
      <li><b>Her permit</b><span>A re-inspection fee appears the day the inspector adds it.</span></li>
    </ul></div>
  <div class="rv">{tease("ppay2", "wash-mod-licensing")}</div>
</div></section>

<section class="mission" id="about"><div class="mis-wash"></div><div class="wrap">
  <div class="rv"><div class="eyebrow">Why we do this</div>
    <blockquote>Governments should have the best possible tools to improve people’s lives.</blockquote>
    <p class="by">Public resources should be spent on public services, not overpriced technology. We have been building toward that from Miami since 2021.</p>
    <p class="by sig">Cristian F. Robiou, Founder</p></div>
  <div class="values rv">
    <div><h3>We answer email</h3><p>We fix the bug. We stay through deployment. The team that builds the product is the team that configures it for your statute and your people.</p></div>
    <div><h3>Engineered, not assembled</h3><p>One codebase. One data model. New modules ship as features of the platform, not as products bolted on behind a logo.</p></div>
    <div><h3>In it for decades, not quarters</h3><p>Civic software outlasts contracts and administrations. We build for the clerk five years from now and the auditor ten years after that.</p></div>
  </div>
  <p class="bench rv">{status("flight")}<span>Next on the bench: parks and recreation, grants and payroll preparation.</span></p>
</div></section>
{cta()}'''
    page('index.html', 'One system for city, county and state government | Clarity Value',
         'Permitting, plan review, licensing, billing, procurement, finance, HR and records in one system. One product, built in-house. Not seven companies in a trench coat.',
         body, '/')

# ============================================================== FINANCE
WASH = {'plive': 'wash-mod-land', 'plive2': 'wash-mod-land', 'pacct': 'wash-mod-licensing', 'pbill': 'wash-mod-reports',
        'par': 'wash-mod-licensing', 'plic': 'wash-mod-licensing', 'putil': 'wash-mod-reports', 'pproc': 'wash-mod-hr',
        'pproc2': 'wash-mod-311', 'pgl': 'wash-mod-budget', 'pap': 'wash-mod-budget', 'pbud': 'wash-mod-hr', 'phr': 'wash-mod-hr',
        'prec': 'wash-mod-foia', 'ppay': 'wash-mod-311', 'ppay2': 'wash-mod-licensing', 'pplat': 'wash-mod-foia', 'pplat2': 'wash-mod-reports', 'prr': 'wash-mod-foia', 'p311': 'wash-mod-311', 'pai': 'wash-mod-land'}

# --- drawn flow illustrations: one per page, in the plan-sheet line style ---------------
G_ = {
 'sheet':  '<path d="M14 8h15l7 7v25H14z"/><path d="M29 8v7h7"/><path d="M19 22h12M19 27h12M19 32h8" class="g"/>',
 'seal':   '<circle cx="24" cy="24" r="14"/><circle cx="24" cy="24" r="9.5" class="g"/><path d="M24 18.5l1.7 3.6 3.9.5-2.9 2.7.7 3.9-3.4-1.9-3.4 1.9.7-3.9-2.9-2.7 3.9-.5z"/>',
 'check':  '<rect x="11" y="11" width="26" height="26"/><path d="M17 24.5l5 5 9.5-11" class="g"/>',
 'dial':   '<circle cx="24" cy="24" r="15"/><path d="M24 11v3M37 24h-3M24 37v-3M11 24h3M14.8 14.8l2.1 2.1M33.2 14.8l-2.1 2.1"/><path d="M24 24l6.5-7" class="g"/><circle cx="24" cy="24" r="1.6"/>',
 'card':   '<rect x="8" y="14" width="32" height="21" rx="2"/><path d="M8 20h32"/><path d="M13 29h8" class="g"/>',
 'ledger': '<path d="M9 13h30M24 13v25"/><path d="M13 20h7M13 25h7M13 30h5" /><path d="M28 20h7M28 25h5" class="g"/>',
 'bank':   '<path d="M8 19l16-9 16 9z"/><path d="M12 22v13M20 22v13M28 22v13M36 22v13"/><path d="M8 38h32" class="g"/>',
 'cal':    '<rect x="10" y="12" width="28" height="26"/><path d="M10 19h28M17 9v6M31 9v6"/><path d="M18 28l4 4 8-9" class="g"/>',
 'bars':   '<path d="M10 38h28"/><path d="M14 38V26M22 38V14M30 38V21" class="g"/><path d="M36 38V30"/>',
 'idcard': '<rect x="8" y="12" width="32" height="24" rx="2"/><rect x="13" y="18" width="9" height="11"/><path d="M26 20h9M26 25h9" class="g"/><path d="M26 30h6"/>',
 'clock':  '<circle cx="24" cy="24" r="15"/><path d="M24 14v10l7 4" class="g"/>',
 'box':    '<path d="M9 16h30v22H9z"/><path d="M7 10h34v6H7z"/><path d="M19 23h10" class="g"/>',
 'key':    '<circle cx="16" cy="24" r="7"/><path d="M23 24h17M34 24v6M39 24v4" class="g"/>',
 'log':    '<path d="M16 13h22M16 21h22M16 29h22M16 37h14"/><path d="M9 13h2M9 21h2M9 29h2M9 37h2" class="g"/>',
 'talk':   '<path d="M9 11h30v19H22l-7 7v-7H9z"/><path d="M15 18h18M15 23h12" class="g"/>',
 'draft':  '<path d="M14 8h15l7 7v25H14z" stroke-dasharray="3 2.4"/><path d="M19 22h12M19 27h12M19 32h8" class="g"/>',
 'mail':   '<rect x="8" y="13" width="32" height="22"/><path d="M8 14l16 12 16-12" class="g"/>',
 'look':   '<circle cx="21" cy="21" r="10"/><path d="M28.5 28.5L39 39" class="g"/><path d="M17 21h8"/>',
 'pin':    '<path d="M24 41s11-11.5 11-20a11 11 0 1 0-22 0c0 8.500 11 20 11 20z"/><circle cx="24" cy="21" r="4" class="g"/>',
 'layers': '<path d="M24 9l15 8-15 8-15-8z"/><path d="M9 24l15 8 15-8" class="g"/><path d="M9 31l15 8 15-8"/>',
}
def glyph(k):
    return f'<svg viewBox="0 0 48 48" aria-hidden="true">{G_[k]}</svg>'

FLOWS = {
 'finance': ('F', 'One entry, followed from the bill to the closed month.', [('sheet','Invoice sent','Billing sends the invoice.'),('ledger','Receivable recorded','The ledger records what the city is owed.'),('card','Payment applied','Staff apply the payment to the invoice.'),('bank','Bank matched','The statement is matched to the books.'),('cal','Period closed','Finance closes the month.')]),
 'land-management': ('P', 'One permit, from the application to the certificate.', [('sheet','Filed','The resident applies in the portal.'),('look','Reviewed','Departments review the same record.'),('check','Inspected','The inspector records the result.'),('seal','Issued','The permit issues when the city’s checks pass.')]),
 'plan-review': ('R', 'One plan set, from upload to approval.', [('layers','Sheets uploaded','The plan set arrives on the permit.'),('look','Departments review','Each department records its decision.'),('mail','Comment letter','One letter goes to the applicant.'),('sheet','Resubmittal','The revised sheet returns to the same record.')]),
 'licensing': ('L', 'One license, year after year.', [('sheet','Applied','The business files and pays.'),('seal','Issued','Staff issue the license from the record.'),('mail','Reminder sent','The renewal schedule sends the notice.'),('cal','Renewed','The new term joins the license’s history.')]),
 'utility-billing': ('U', 'One meter read, all the way to the books.', [('dial','Meter read','Staff check unusual readings first.'),('bars','Rate applied','Tiered rates apply from their start date.'),('sheet','Bill sent','The billing run sends the invoice.'),('ledger','Receivable recorded','The ledger records what is owed.')]),
 'billing': ('B', 'One account, from the charge to the payment.', [('sheet','Charge','A charge lands on the customer’s account.'),('mail','Invoice','The billing cycle sends the invoice.'),('card','Payment','Staff apply the payment.'),('log','Account history','Every invoice and payment stays on the account.')]),
 'payments': ('C', 'One fee, from the schedule to the receipt.', [('bars','Fee assessed','The current fee schedule sets the amount.'),('look','Resident reviews','Maria sees each line before she pays.'),('card','Card checkout','The city’s own provider handles the card.'),('check','Status recorded','Clarity records how the checkout ended.')]),
 'procurement': ('S', 'One purchase, from the scoring sheet to the order.', [('bars','Weights set','Criteria are weighted before bids open.'),('look','Bids scored','Evaluators score against the same criteria.'),('seal','Award','Confirming the award creates the contract.'),('sheet','Purchase order','The order moves through its approvals.')]),
 'human-resources': ('H', 'One employee record, with its deadlines in view.', [('idcard','Employee record','HR keeps the job and pay record.'),('log','Job history','HR can see how a job changed.'),('seal','Certification','Each certification is on the record.'),('clock','Deadline','HR sees the date before it passes.')]),
 'records-management': ('K', 'One record, from the day it was filed to the day it can go.', [('sheet','Filed','The record arrives with its type.'),('clock','Retention counts','The rule for that type sets the period.'),('key','Hold or queue','A legal hold stops everything.'),('log','Destruction log','What was destroyed, when and by whom.')]),
 'record-requests': ('Q', 'One request, from the portal to the response.', [('sheet','Request filed','The requester files in the portal.'),('clock','Clock starts','The request shows its due date.'),('look','Clerk reviews','The clerk approves each redaction.'),('mail','Response sent','The response leaves from the request.')]),
 '311': ('E', 'One complaint, followed until it is closed.', [('pin','Report','A resident reports it with a photo.'),('look','Investigation','Staff visit the site.'),('mail','Notice','The notice and its delivery are recorded.'),('check','Reinspection','The follow-up visit has a due date.'),('seal','Closed','The case closes on the record.')]),
 'reports': ('D', 'One number, traced back to its records.', [('layers','Records','Staff work in the records every day.'),('bars','Chart','A chart counts those same records.'),('look','Drill down','A number opens the records behind it.'),('mail','Scheduled delivery','The report arrives on its schedule.')]),
 'platform': ('X', 'One sign-in, and a record of what it opened.', [('key','Sign-in','Staff use the city’s own sign-in.'),('idcard','Role','The role decides what a person can open.'),('sheet','Record','Sensitive records note who opened them.'),('log','Logged','Refused attempts are logged too.')]),
 'ai': ('A', 'One draft, and the person who decides.', [('talk','Described','Staff describe the permit in plain words.'),('draft','Drafted','Clarity drafts and says what it could not tell.'),('look','Staff review','A person decides what to keep.')]),
}

LAYOUT = {'finance': 'ledger', 'procurement': 'ledger',
          'land-management': 'route', 'plan-review': 'route', 'licensing': 'route', 'record-requests': 'route', '311': 'route',
          'platform': 'rings', 'records-management': 'rings', 'human-resources': 'rings', 'reports': 'rings',
          'ai': 'trip'}
TICK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10.5l4 4 8-9"/></svg>'

def _route_svg(n):
    ys = [28 if i % 2 == 0 else 72 for i in range(n)]
    d = f'M-20 {ys[0]} L50 {ys[0]}'
    for i in range(1, n):
        x0, x1 = 50 + 100 * (i - 1), 50 + 100 * i
        d += f' C{x0 + 50} {ys[i-1]} {x1 - 50} {ys[i]} {x1} {ys[i]}'
    d += f' L{100 * n + 20} {ys[-1]}'
    return f'<svg class="route-l" viewBox="0 0 {100*n} 100" preserveAspectRatio="none" aria-hidden="true"><path d="{d}" vector-effect="non-scaling-stroke"/></svg>'

def _rings_svg(nodes):
    n = len(nodes); out = []
    for i in range(n):
        r = 168 - i * (132 / max(n - 1, 1)) if n > 1 else 168
        out.append(f'<circle cx="200" cy="200" r="{r:.0f}" class="{"rg" if i == n - 1 else ""}"/>')
        out.append(f'<rect x="184" y="{200 - r - 9:.0f}" width="32" height="18" class="rb"/><text x="200" y="{200 - r + 4:.0f}">{i+1:02d}</text>')
    ticks = ''.join(f'<line x1="200" y1="14" x2="200" y2="{22 if k % 6 else 28}" transform="rotate({k*5} 200 200)"/>' for k in range(72))
    return (f'<svg class="rings-d" viewBox="0 0 400 400" aria-hidden="true"><g class="rt">{ticks}</g>{"".join(out)}'
            f'<path d="M200 200L332 332" class="rd"/><circle cx="200" cy="200" r="5" class="rc"/></svg>')

def flow(slug, crumb):
    if slug not in FLOWS:
        return ''
    code, h, nodes = FLOWS[slug]
    kind = LAYOUT.get(slug, 'rail')
    n = len(nodes)
    head = f'<div><div class="eyebrow">How it flows</div><h2>{h}</h2></div>'
    tb = f'<div class="tblock" aria-hidden="true"><span>Clarity Value</span><span>{crumb}</span><span>Sheet {code}-01</span><span>Not to scale</span></div>'
    if kind == 'ledger':
        rows = ''.join(f'<li><span class="fl-n">{i+1:02d}</span><span class="lg-g">{glyph(g)}</span><span class="lg-t"><b>{t}</b><span class="fl-c">{c}</span></span><span class="lg-k">{TICK}</span></li>' for i, (g, t, c) in enumerate(nodes))
        body = f'''<div class="ledg-w"><div class="ledg-a rv">{head}{tb}</div>
  <div class="ledg rv"><div class="ledg-hd"><span>No.</span><span>Entry</span><span>On the books</span></div><ol>{rows}</ol><div class="ledg-ft"><span>End of sheet {code}-01</span></div></div></div>'''
    elif kind == 'route':
        lis = ''.join(f'<li><span class="fl-g sq">{glyph(g)}</span><span class="fl-n">Station {i+1:02d}</span><b>{t}</b><span class="fl-c">{c}</span></li>' for i, (g, t, c) in enumerate(nodes))
        body = f'<div class="flow-h rv">{head}{tb}</div><div class="route rv" style="--n:{n}">{_route_svg(n)}<ol>{lis}</ol></div>'
    elif kind == 'rings':
        lis = ''.join(f'<li><span class="fl-n">{i+1:02d}</span><span class="lg-g">{glyph(g)}</span><span class="lg-t"><b>{t}</b><span class="fl-c">{c}</span></span></li>' for i, (g, t, c) in enumerate(nodes))
        body = f'<div class="rings-w"><div class="rings-a rv">{_rings_svg(nodes)}</div><div class="rings-b rv">{head}<ol class="rings-l">{lis}</ol>{tb}</div></div>'
    elif kind == 'trip':
        lis = ''.join(f'<li><span class="tp-g">{glyph(g)}</span><span class="fl-n">{i+1:02d}</span><b>{t}</b><span class="fl-c">{c}</span></li>' for i, (g, t, c) in enumerate(nodes))
        body = f'<div class="flow-h rv">{head}{tb}</div><ol class="trip rv">{lis}</ol>'
    else:
        lis = ''.join(f'<li><span class="fl-n">{i+1:02d}</span><span class="fl-g">{glyph(g)}</span><b>{t}</b><span class="fl-c">{c}</span></li>' for i, (g, t, c) in enumerate(nodes))
        body = f'<div class="flow-h rv">{head}{tb}</div><ol class="flow rv" style="--n:{n}">{lis}</ol>'
    return f'<section class="flow-s k-{kind}"><div class="wrap">{body}</div></section>'

# --- exhibits: one drawn, product-specific composition per page -------------------------
DOSSIER = {
 'land-management': ('The record', 'One permit. One folder. Nothing lives in somebody’s inbox.', 'Open the deck permit and everything the city did about it is there, in order.', 'BLD-2027-0381 · 412 Oak St',
   [('Application', 'Filed Mon 9:02 AM'), ('Plans', '4 sheets, revision 1'), ('Reviews', 'Zoning, building, fire'), ('Fees', 'Assessed and paid'), ('Inspections', 'Footing, framing, final'), ('Permit', 'Issued from this record')]),
 'plan-review': ('The plan set', 'The plans, the markups and the letter. Same folder.', 'Reviewers work on the sheets inside the permit, so the comment letter is written from what they marked.', 'BLD-2027-0381 · Plan review',
   [('Sheets', 'S-1, S-2, A-1'), ('Markups', 'On the sheet, by reviewer'), ('Comments', 'One list, every department'), ('Letter', 'Sent from the permit'), ('Resubmittal', 'Revision 1 beside revision 0')]),
 'licensing': ('The license', 'A license is a record with a history, not a certificate in a drawer.', 'Every term, fee and notice stays on the same license, in order.', 'Business license · Sample record',
   [('Application', 'Filed by the business'), ('License', 'Issued from the record'), ('Fees', 'Assessed and paid'), ('Notices', 'Renewal reminders sent'), ('Renewals', 'Each term, in order')]),
 'record-requests': ('The request', 'The request, the documents and the response. One file.', 'The clerk works the request where it was filed, and the response leaves from the same place.', 'Records request · Sample record',
   [('Request', 'Filed in the portal'), ('Due date', 'Counted from receipt'), ('Documents', 'Gathered on the request'), ('Redactions', 'Each approved by the clerk'), ('Response', 'Sent from the request')]),
 '311': ('The case', 'From the first photo to the closing visit. One case.', 'Whoever picks up the case next sees what was reported, what staff found and what the owner was told.', 'Code case · Sample record',
   [('Complaint', 'Photo and location'), ('Site visit', 'Findings and photos'), ('Notice', 'Sent and delivered'), ('Reinspection', 'Due date set'), ('Closure', 'Result on the case')]),
}
TRAIL = {
 'platform': ('The access log', 'Each entry is chained to the one before it. A broken link shows.', 'IT reads who opened what and who was refused, then reruns the integrity check.',
   [('09:30', 'D. Ruiz', 'Opened a locked record', 'JE-2027-004417', 'ok'), ('10:12', 'J. Okafor', 'Refused. Finance journal entry.', 'Utilities role', 'no'),
    ('10:41', 'S. Kim', 'Opened a locked record', 'BLD-2027-0381', 'ok'), ('10:43', 'Integrity check', 'Every entry still links to the one before it', '1,284 entries', 'chk')]),
 'records-management': ('The life of a record', 'Kept as long as the law says. Not a day less.', 'The retention rule starts the clock, a legal hold stops it, and the destruction log says what happened in the end.',
   [('2017', 'Deck permit', 'Closed. Ten-year retention starts.', 'BLD-2017-0114', 'ok'), ('2024', 'Legal hold', 'Placed by staff. Destruction blocked.', 'On hold', 'no'),
    ('2026', 'Legal hold', 'Lifted by staff.', 'Hold ended', 'ok'), ('2027', 'Destruction log', 'What was destroyed, when and by whom.', 'Logged', 'chk')]),
}

def exhibit(slug):
    tick = TICK
    if slug == 'finance':
        rows = [('Dec 02', 'Deposit', '$4,210.00', 'Receipts · Dec 02', 'ok'), ('Dec 03', 'Check 10482', '$1,860.00', 'Payment run · Dec 03', 'ok'),
                ('Dec 04', 'Deposit', '$391.42', 'Receipts · Dec 04', 'ok'), ('Dec 05', 'Service fee', '$42.00', 'Recorded as a bank fee', 'fee')]
        r = ''.join(f'<li class="x-{k}"><span class="rc-b"><em>{d}</em><b>{t}</b><i>{a}</i></span><span class="rc-l">{tick if k == "ok" else ""}</span><span class="rc-k"><b>{bk}</b><i>{a}</i></span></li>' for d, t, a, bk, k in rows)
        inner = f'<div class="recon"><div class="rc-h"><span>Bank statement</span><span></span><span>City books</span></div><ol>{r}</ol><p class="x-cap">Three lines matched. One recorded before close. Sample records.</p></div>'
        eb, h, pp = 'Bank matching', 'The statement on one side. The books on the other.', 'Each statement line is matched to an entry in the ledger. What does not match gets recorded before the period closes.'
    elif slug in DOSSIER:
        eb, h, pp, label, tabs = DOSSIER[slug]
        t = ''.join(f'<span class="{"on" if i == 0 else ""}">{a}</span>' for i, (a, b) in enumerate(tabs))
        r = ''.join(f'<li><span class="fl-n">{i+1:02d}</span><b>{a}</b><i>{b}</i></li>' for i, (a, b) in enumerate(tabs))
        inner = f'<div class="doss"><div class="ds-tabs" aria-hidden="true">{t}</div><div class="ds-body"><div class="ds-lab">{label}</div><ol>{r}</ol></div><p class="x-cap">Sample record.</p></div>'
    elif slug in TRAIL:
        eb, h, pp, ev = TRAIL[slug]
        r = ''.join(f'<li class="x-{k}"><em>{w}</em><span><b>{who}</b><i>{what}</i></span><u>{ref}</u></li>' for w, who, what, ref, k in ev)
        inner = f'<div class="trail"><ol>{r}</ol><p class="x-cap">Sample records.</p></div>'
    elif slug == 'ai':
        L = [('Fence permit, residential', ''), ('Step 1 · Application', ''), ('Step 2 · Zoning review', ''), ('Step 3 · Fee', 'q'), ('Step 4 · Issue permit', '')]
        R = [('Fence permit, residential', ''), ('Step 1 · Application', ''), ('Step 2 · Zoning review', ''), ('Step 3 · Fee · $45', 'e'), ('Step 4 · Issue permit', '')]
        note = {'q': '<i>Clarity could not tell</i>', 'e': '<i>Set by staff</i>', '': ''}
        l = ''.join(f'<li class="x-{k}"><b>{a}</b>{note[k]}</li>' for a, k in L); r = ''.join(f'<li class="x-{k}"><b>{a}</b>{note[k]}</li>' for a, k in R)
        inner = f'<div class="vs2"><div class="v-d"><div class="ds-lab">Draft from Clarity</div><ol>{l}</ol></div><div class="v-a" aria-hidden="true">{ARROW}</div><div class="v-k"><div class="ds-lab">What staff kept</div><ol>{r}</ol></div></div><p class="x-cap">Sample workflow.</p>'
        eb, h, pp = 'Draft and decision', 'Clarity writes the first draft. Staff write the last one.', 'The draft says what it could not tell. A person fills that in, changes what is wrong and decides what to keep.'
    elif slug == 'billing':
        rows = [('Dec 01', 'Water and sewer invoice', '$98.57', '$98.57', ''), ('Dec 01', 'Stormwater invoice', '$85.63', '$184.20', '')]
        r = ''.join(f'<li class="x-{k}"><em>{d}</em><b>{t}</b><i>{a}</i><u>{bal}</u></li>' for d, t, a, bal, k in rows)
        inner = f'<div class="stmt"><div class="ds-lab">Account 20-4471 · Maria Garcia</div><div class="st-h"><span>Date</span><span>Activity</span><span>Amount</span><span>Balance</span></div><ol>{r}</ol><div class="st-f"><span>Balance due</span><b>$184.20</b></div></div><p class="x-cap">Sample account.</p>'
        eb, h, pp = 'The account', 'Every invoice on the account. One running balance.', 'Staff open the customer’s account and see what was billed, what was paid and what is still owed, in order.'
    elif slug == 'utility-billing':
        inner = '''<div class="tiers"><div class="ds-lab">Meter 88-2041 · Read 7,200 gallons</div>
  <div class="t-bar"><span style="flex:4000"><b>Tier 1</b><i>4,000 gal × $3.10</i></span><span class="t2" style="flex:3200"><b>Tier 2</b><i>3,200 gal × $4.65</i></span><span class="t0" style="flex:1800"></span></div>
  <div class="t-ax"><span>0</span><span style="left:44.4%">4,000</span><span style="left:80%">7,200</span><span style="left:100%">9,000</span></div>
  <ol><li><b>Tier 1</b><i>$12.40</i></li><li><b>Tier 2</b><i>$14.88</i></li><li class="x-ok"><b>Water charge on the bill</b><i>$27.28</i></li></ol></div><p class="x-cap">Sample rates and reading.</p>'''
        eb, h, pp = 'Tiered rates', 'The read goes in. The tiers do the arithmetic.', 'The city sets each tier and the date it starts. The billing run applies them to every reading and shows how the charge was built.'
    elif slug == 'payments':
        inner = '''<div class="rcpt"><div class="ds-lab">Receipt · BLD-2027-0381</div>
  <ol><li><b>Deck permit fee</b><i>$300.00</i></li><li><b>Plan review fee</b><i>$50.00</i></li></ol>
  <div class="rc-t"><span>Total paid by card</span><b>$350.00</b></div>
  <div class="rc-s"><span>Checkout</span><i>The city’s card provider</i></div><div class="rc-s"><span>Status in Clarity</span><i class="g">Paid · recorded on the permit</i></div></div><p class="x-cap">Sample fees.</p>'''
        eb, h, pp = 'The receipt', 'Every line before she pays. Every payment on the permit.', 'The fee schedule sets the amounts, the city’s own provider takes the card, and Clarity records how the checkout ended on the permit.'
    elif slug == 'procurement':
        crit = [('Technical', 'Tech', 35), ('Price', 'Price', 30), ('Past work', 'Past', 20), ('Schedule', 'Sched', 10), ('MWBE', 'MWBE', 5)]
        bids = [('Greenfield', (31, 24, 18, 9, 5)), ('Summit', (28, 30, 15, 7, 3)), ('Parkline', (24, 27, 16, 8, 2))]
        best = max(sum(sc) for _, sc in bids)
        hd = ''.join(f'<span><b class="l">{c}</b><b class="s">{c2}</b><em>{w}</em></span>' for c, c2, w in crit)
        r = ''.join(f'<li class="{"x-ok" if sum(sc) == best else ""}"><b>{n}</b>' + ''.join(f'<i>{x}</i>' for x in sc) + f'<u>{sum(sc)}</u></li>' for n, sc in bids)
        inner = f'<div class="score"><div class="ds-lab">Scoring sheet · RFP-2027-014 · points</div><div class="sc-h"><span></span>{hd}<span>Total<em>100</em></span></div><ol>{r}</ol></div><p class="x-cap">Weights set before bids opened. Sample scores.</p>'
        eb, h, pp = 'The scoring sheet', 'The weights were set before the bids were opened.', 'Evaluators score every bid against the same criteria, the sheet does the weighting, and confirming the award creates the contract.'
    elif slug == 'human-resources':
        ev = [(8, 'Feb', 'CDL medical card', 'T. Alvarez'), (37, 'May', 'Water operator license', 'R. Chen'), (62, 'Aug', 'Backflow tester', 'M. Diaz'), (88, 'Nov', 'Pesticide applicator', 'J. Brooks')]
        pins = ''.join(f'<li style="left:{x}%" class="{"up" if i % 2 else ""}"><b>{t}</b><i>{w}</i><em>{m}</em></li>' for i, (x, m, t, w) in enumerate(ev))
        mo = ''.join(f'<span>{m}</span>' for m in 'JFMAMJJASOND')
        inner = f'<div class="horizon"><div class="ds-lab">Certifications due · next twelve months</div><ol>{pins}</ol><div class="hz-r">{mo}</div></div><p class="x-cap">Sample employees.</p>'
        eb, h, pp = 'The year ahead', 'HR sees the expiry date months before the employee does.', 'Each certification sits on the employee’s record with its date, so the whole year of deadlines is visible at once.'
    elif slug == 'reports':
        bars = ''.join(f'<span style="height:{v}%"></span>' for v in (48, 55, 61, 58, 70, 76, 82, 74, 66, 88, 71, 60))
        inner = f'''<div class="drill"><div class="dr-1"><div class="ds-lab">Permits issued</div><b>2,914</b></div>
  <div class="dr-2"><div class="ds-lab">By month</div><div class="dr-b">{bars}</div></div>
  <div class="dr-3"><div class="ds-lab">December · the records</div><ol><li><b>BLD-2027-0381</b><i>Deck · 412 Oak St</i></li><li><b>BLD-2027-0379</b><i>Reroof · 88 Pine Ave</i></li><li><b>BLD-2027-0377</b><i>Fence · 15 Elm Ct</i></li></ol></div></div><p class="x-cap">Sample records.</p>'''
        eb, h, pp = 'The drill-down', 'A number, the chart behind it, the records behind that.', 'Staff select a figure and land on the permits it counts. Nothing on a chart is a dead end.'
    else:
        return ''
    return f'''<section class="exhibit x-{slug}"><div class="wrap"><div class="ex-g">
  <div class="rv ex-t"><div class="eyebrow">{eb}</div><h2>{h}</h2><p>{pp}</p></div>
  <div class="rv ex-d">{inner}</div>
</div></div></section>'''

def mrow(i, sec):
    """One module section: a cropped screen on a wash beside a line in our voice, then the feature list."""
    pid = sec['pid']
    steps = ''.join(f'<li><b>{h}</b><span>{b}</span></li>' for h, b in META[pid]['notes'])
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in sec['feats'])
    st = '' if sec.get('_same') else ' ' + status(sec.get('status') or META[pid]['status'])
    return f'''<section class="mod mrow-s" id="{sec["anchor"]}"><div class="wrap">
  <div class="mrow{" flip" if i % 2 else ""}">
    <div class="rv">{tease(pid, WASH.get(pid, "wash-mod-land"))}<p class="cap">{META[pid]["title"]}.</p></div>
    <div class="rv mrow-t"><div class="eyebrow">{sec["eyebrow"]}{st}</div>
      <h2>{sec["voice"]}</h2><p class="mlede">{sec["lede"]}</p>
      <ol class="msteps">{steps}</ol></div>
  </div>
  <div class="ccard feat rv"><dl>{dl}</dl></div>
</div></section>'''

CONNECT = {'billing': 'The bill starts in Utilities and ends in the ledger.', 'payments': 'The fee, the payment and the permit stay together.',
           'procurement': 'The award becomes a contract, an order and a budget line.', 'human-resources': 'The employee record feeds payroll, access and retention.',
           'platform': 'Every department reports from the work it already did.'}

def modpage(slug, d):
    jump = ''.join(f'<a href="#{x["anchor"]}">{x["eyebrow"]}</a>' for x in d['sections'])
    for x in d['sections']:
        x['_same'] = (x.get('status') or META[x['pid']]['status']) == d.get('status', 'built')
    rr = [mrow(i, x) for i, x in enumerate(d['sections'])]
    rr.insert(1, exhibit(slug))
    rows = ''.join(rr)
    links = ''.join(f'<a class="irow" href="{h}"><b>{n}</b><span>{t}</span>{ARROW}</a>' for n, t, h in d['connects'])
    body = f'''
<section class="phero"><div class="wrap">
  <div class="crumb"><a href="/">Clarity Value</a> / {d["crumb"]}</div>
  <div class="eyebrow" style="margin-top:22px">{d["eyebrow"]} {status(d.get("status", "built"))}</div>
  <h1>{d["h1"]}</h1>
  <p class="punch">{d["punch"]}</p>
  <p class="lede">{d["lede"]}</p>
  <div class="cta"><a class="cbtn primary" href="/contacts?topic={slug}">Request a walkthrough {ARROW}</a><a class="cbtn ghost" href="#{d["sections"][0]["anchor"]}">See the screens</a></div>
</div></section>
<nav class="jump" aria-label="On this page"><div class="wrap">{jump}<a href="#connects">What it connects to</a></div></nav>
{flow(slug, d["crumb"])}
{rows}
<section class="breath slim" id="connects"><div class="wrap">
  <div class="rv"><div class="eyebrow">What it connects to</div><p class="big">{d.get("connect_h", CONNECT.get(slug, "What the rest of the city sees."))}</p></div>
  <div class="irows rv" style="margin-top:36px;max-width:860px">{links}</div>
</div></section>
{cta(d["cta_h"], d["cta_p"], slug)}'''
    page(f'{slug}.html', d['title'], d['desc'], body, f'/{slug}')

MINE = {
 'finance': dict(title='Finance: general ledger, payables and budget | Clarity Value',
   desc='A fund-based general ledger, vendor payments, bank matching, budget and fixed assets in the same system as the city’s billing and purchasing.',
   crumb='Finance', eyebrow='General ledger · Payables and cash · Budget', h1='Close the month in the system that sent the bills',
   punch='The bills went out from here. The payments came back here. The month should close here too.',
   lede='Clarity records what the city is owed when it sends an invoice and records the cash when staff apply a payment. Finance checks each fund, matches the bank statement and closes the period.',
   connect_h='Finance sees the work other departments already did.',
   sections=[
    dict(anchor='ledger', eyebrow='General ledger', pid='pgl', voice='Posted entries can’t be edited. That’s the point.',
     lede='Each city fund has its own accounts. Posting rules set by the city decide how invoices and applied payments reach the ledger, and finance reviews the result before closing the period.',
     feats=[("Funds and accounts", "A chart of accounts organized by fund, with fiscal years and accounting periods."),
      ("Journals", "Manual and system journals. A posted journal can be reversed, never edited."),
      ("Posting rules", "The city sets which accounts each kind of bill and payment posts to."),
      ("Trial balance", "Finance checks that every fund balances before the period closes."),
      ("Billing to ledger", "Sending an invoice records the receivable. Applying a payment records the cash."),
      ("Periods", "Finance opens and closes each accounting period by fiscal year.")]),
    dict(anchor='payables', eyebrow='Payables and cash', pid='pap', voice='The bank moves the money. Clarity proves it matched.',
     lede='Vendor invoices move from entry to approval to a payment run. The city’s bank moves the money, and Clarity matches the statement when it arrives.',
     feats=[("Vendor invoices", "Entered for a vendor, approved, then included in a payment run."),
      ("Payment runs", "Approved invoices are grouped into a run for checks or bank transfer."),
      ("Bank files", "Clarity exports an ACH file and a positive-pay file. The city’s bank moves the money."),
      ("Bank matching", "Statement lines are matched to the books. Fees and differences are recorded before close."),
      ("Adjustments", "Credit memos, refunds and write-offs each need approval before they post."),
      ("1099 export", "Year-end 1099 forms come from the same vendor payments.")]),
    dict(anchor='budget', eyebrow='Budget and assets', pid='pbud', voice='Know what’s left before you commit to the next purchase.',
     lede='A contract or purchase order reserves its budget when it is approved, so a department sees what is left before it commits to the next purchase.',
     feats=[("Budget versions", "Adopted budgets and amendments, each kept as its own version."),
      ("Reserved funds", "Contracts and purchase orders reserve budget. An order over the available amount stops at approval."),
      ("Fixed assets", "An asset register with monthly depreciation recorded in the ledger."),
      ("Payroll import", "Staff import the file from the city’s payroll provider, and Clarity records the results in the books."),
      ("Budget to actual", "Each account shows budget, reserved, spent and available."),
      ("Financial statements", "Government financial statements prepared from the ledger and the budget.")])],
   connects=[('Billing and receivables', 'Invoices and payments post to the ledger', '/billing'), ('Utility billing', 'Sent invoices record to the ledger', '/utility-billing'),
             ('Procurement', 'Purchase orders reserve budget', '/procurement')],
   cta_h='Bring last month’s close. We’ll show it in Clarity.',
   cta_p='Bring a fund, a billing cycle or a vendor payment run. We will show how it posts, how the bank statement matches and what your finance team sets up first.'),

 'land-management': dict(status='live', title='Permitting and inspections | Clarity Value',
   desc='Applications, department reviews, fees, inspections and issuance on one record, with a portal residents use to file, pay and track.',
   crumb='Permitting and inspections', eyebrow='Permitting · Inspections · Applicant portal', h1='Permits, reviews and inspections on one record',
   punch='Without the printer. Without the email archaeology.',
   lede='A resident files once. Every department works the same record, the fees and inspections live on it, and the permit issues when the city’s own checks pass.',
   connect_h='The permit is where the rest of the city’s work begins.',
   sections=[
    dict(anchor='workflow', eyebrow='Workflow', pid='plive', voice='A clerk can re-route a workflow on a Tuesday afternoon.',
     lede='Record types, steps, forms and rules are set up by city staff. When the code changes, the city changes the workflow, tests it and publishes it.',
     feats=[("Record types", "Each permit type has its own steps, forms, fees and reviews."),
      ("Rules", "Answers on the application decide which reviews and documents a filing needs."),
      ("Test first", "Staff try a rule change with sample answers before anyone files against it."),
      ("Versions", "Every publish is recorded. Open permits keep the version they were filed under."),
      ("Issuance checks", "The city chooses what must be true at issue: fees paid, reviews approved, sub-permits approved."),
      ("Inspections", "Residents request an inspection. Inspectors record the result and photos in the field.")]),
    dict(anchor='review', eyebrow='Plan review', pid='plive2', voice='The plans never leave the permit.',
     lede='Departments review in parallel on the same sheets. The decision and the comment letter go to the applicant from the record.',
     feats=[("Parallel reviews", "Zoning, Building and Structural each record their own decision."),
      ("Markup", "Reviewers mark up sheets and cite the code section beside the note."),
      ("Comment letter", "One letter, issued once every required department has decided."),
      ("Resubmittals", "The applicant uploads a revised sheet to the same record."),
      ("Signatures", "Applicants and staff sign on the record."),
      ("Activity", "The record shows who did what, and when.")])],
   connects=[('Plan review', 'Markup and sign-off inside the permit', '/plan-review'), ('Licensing', 'Same applicant, same account', '/licensing'),
             ('Card payments', 'Permit fees paid in the portal', '/payments'), ('Records management', 'Retention rules follow the permit', '/records-management')],
   cta_h='Bring one permit type. We’ll build it with you.', cta_p='Bring the application form, the fee schedule and the departments that review it. We will show the permit running from filing to issuance.'),

 'plan-review': dict(status='live', title='Plan review | Clarity Value',
   desc='Electronic plan review inside the permit: sheet markup, parallel department decisions, the comment letter and resubmittals on one record.',
   crumb='Plan review', eyebrow='Plan review · Markup · Comment letters', h1='Review the plans inside the permit',
   punch='The plans never leave the permit. Neither does the comment letter.',
   lede='Reviewers open the sheets from the permit record, mark them up and record a decision. The applicant sees the result in the same portal they filed in.',
   connect_h='One review. Every department on the same sheets.',
   sections=[
    dict(anchor='markup', eyebrow='Markup and decisions', pid='plive2', voice='Three departments. One set of sheets.',
     lede='Each department records its own decision. The coordinator issues one letter when every required review is in.',
     feats=[("Sheets", "Plan sets are split into sheets that reviewers open in the browser."),
      ("Markup", "Notes, stamps and standard comments, saved on the sheet."),
      ("Department decisions", "Every active department records approve or changes requested."),
      ("Comment letter", "Exported as PDF and Word, and issued to the applicant from the record."),
      ("Resubmittals", "Approved sheets can carry their approval forward when a department allows it."),
      ("Outside agencies", "An outside reviewer is invited by email to their part of one review, with an end date.")]),
    dict(anchor='routing', eyebrow='Who reviews', pid='plive', voice='The city sets who reviews. Staff change it themselves.',
     lede='Each permit type carries the review steps the city sets for it. Staff change a step, test the change and publish it.',
     feats=[("Review steps", "The city sets which review steps each permit type requires."),
      ("No developer", "Staff change the rule themselves and publish it."),
      ("Test first", "Try the change with sample answers before it goes live."),
      ("Versions", "Open reviews keep the workflow version they started under."),
      ("Due dates", "Each review carries its due date on the record."),
      ("Issuance check", "The permit can require every plan review approved before it issues.")])],
   connects=[('Permitting and inspections', 'The permit the plans belong to', '/land-management'), ('Card payments', 'Review fees paid in the portal', '/payments'),
             ('Platform and security', 'Who opened which sheet, and when', '/platform')],
   cta_h='Bring a plan set. We’ll review it together.', cta_p='Bring a real submittal and the departments that sign off on it. We will mark it up and issue the letter in front of you.'),

 'licensing': dict(status='live', title='Licensing | Clarity Value',
   desc='Applications, issuance, renewals and notices for business and professional licenses, each with its full history on one record.',
   crumb='Licensing', eyebrow='Applications · Issuance · Renewals', h1='Apply, issue and renew licenses in one place',
   punch='Every license keeps its history. Renewal reminders run on the city’s schedule.',
   lede='Applicants file and pay in the portal. Staff issue the license from the record, and the renewal schedule sends the reminders.',
   connect_h='The license, the account and the bill belong to the same business.',
   sections=[
    dict(anchor='licenses', eyebrow='Business licenses', pid='plic', voice='The license remembers every year it was held.',
     lede='A license is a record with a number, a holder and a history. Staff see every renewal, notice and lien in one place.',
     feats=[("Applications", "Forms and rules set by the city for each license type."),
      ("License numbers", "Issued in sequence by year, and never reused."),
      ("Renewals", "Schedules send renewal reminders on the dates the city sets."),
      ("Notices", "Notices go out on schedule and stay on the license record."),
      ("Liens", "A lien is recorded against the license and shown to staff."),
      ("Expired licenses", "Licenses past their date are marked expired automatically.")])],
   connects=[('Billing and receivables', 'License fees on the customer’s account', '/billing'), ('Card payments', 'Paid in the portal by card', '/payments'),
             ('Permitting and inspections', 'Same applicant, same sign-in', '/land-management')],
   cta_h='Bring one license type. We’ll issue it together.', cta_p='Bring the application, the fee and the renewal calendar. We will show the license from filing to next year’s reminder.'),

 'utility-billing': dict(title='Utility billing | Clarity Value',
   desc='Meters, reads, tiered rates, billing runs and notices in the same system as the city’s customer accounts and receivables.',
   crumb='Utility billing', eyebrow='Meters · Rates · Billing runs', h1='From the meter read to the mailed bill',
   punch='The meter read becomes the bill. The bill becomes the receivable.',
   lede='Utilities staff check the reads, the rates apply on their effective date and the billing run sends the invoices. Customer service sees the same account the resident does.',
   connect_h='The water bill and the permit fee land on one account.',
   sections=[
    dict(anchor='meters', eyebrow='Meters and rates', pid='putil', voice='Above 4,000 gallons, the rate changes. Clarity does the math.',
     lede='Each service has its rate structure and tiers. A new rate starts on the date the council set, not the day someone remembers to update it.',
     feats=[("Meters", "Each account’s meters and their reading history."),
      ("Reads", "Staff review unusual readings before they reach a bill."),
      ("Tiered rates", "Rate structures with tiers and a start date."),
      ("Services", "Water, sewer and sanitation billed to one account."),
      ("Notices", "Utility notices sent from the account and kept with it."),
      ("Shutoff eligibility", "Clarity flags accounts that meet the city’s shutoff rule.")]),
    dict(anchor='runs', eyebrow='Billing runs', pid='pbill', voice='4,218 accounts billed. The exceptions stay out of the mail.',
     lede='Billing runs on the schedule the city sets. Accounts that need a second look are held back for staff before anything is sent.',
     feats=[("Billing cycles", "Recurring cycles that run on their scheduled date."),
      ("Exceptions", "Accounts with a problem are held for review, not mailed."),
      ("Standard charges", "Charges that repeat every cycle are set once."),
      ("Invoices", "Every invoice is listed on the customer’s account."),
      ("Ledger", "Sending an invoice records the receivable in the general ledger."),
      ("Payments", "Checks, cash and bank payments are recorded and applied by staff. Cards are paid in the portal.")])],
   connects=[('Billing and receivables', 'One account, every invoice', '/billing'), ('Card payments', 'Residents pay the bill by card', '/payments'), ('Finance', 'Invoices post to the ledger', '/finance')],
   cta_h='Bring one billing cycle. We’ll run it in Clarity.', cta_p='Bring a rate schedule and a month of reads. We will show the run, the exceptions and the invoices that come out.'),

 'records-management': dict(title='Records management | Clarity Value',
   desc='Retention schedules, legal holds, a destruction queue and a custody trail for the records the city already keeps in Clarity.',
   crumb='Records management', eyebrow='Retention · Legal holds · Destruction', h1='Keep what the law requires. Destroy what it allows.',
   punch='A legal hold always wins.',
   lede='Every record type carries its retention rule. The clerk sees what is due, what is on hold and what was destroyed, with the reason on file.',
   connect_h='The retention rule follows the record from the day it was filed.',
   sections=[
    dict(anchor='retention', eyebrow='Retention and holds', pid='prec', voice='The clerk sees what needs attention today.',
     lede='Clarity counts the retention period for each record. Nothing is destroyed without the clerk, and a record on legal hold cannot be destroyed at all.',
     feats=[("Retention schedules", "Each record type has a retention rule set by the clerk."),
      ("Legal holds", "A hold stops destruction, even one already under way."),
      ("Destruction queue", "Records past retention wait in a queue for the clerk’s decision."),
      ("Destruction log", "What was destroyed, when and by whom."),
      ("File versions", "A file keeps its earlier versions and a fingerprint of each."),
      ("Custody trail", "Every action on a file is recorded with the person who took it.")])],
   connects=[('Permitting and inspections', 'Permit records carry their retention rule', '/land-management'), ('Platform and security', 'The audit trail behind every record', '/platform'),
             ('Licensing', 'License history kept for its full term', '/licensing')],
   cta_h='Bring your retention schedule. We’ll load it.', cta_p='Bring the schedule your clerk works from today. We will show the queue, a legal hold and the destruction log.'),
}

MINE.update({
 'reports': dict(title='Reporting | Clarity Value',
   desc='Charts, dashboards, exports and scheduled reports that read the same records staff work in, and lead back to them.',
   crumb='Reporting', eyebrow='Charts · Dashboards · Scheduled delivery', h1='Every number leads back to a record',
   punch='The council report and the permit counter read the same data. Click the number and see the permits.',
   lede='Staff build charts and dashboards on the records they already work in. Reports go out on a schedule, and each one respects who is allowed to see what.',
   connect_h='Other departments report from their own work.',
   sections=[
    dict(anchor='charts', eyebrow='Charts and dashboards', pid='pplat2', voice='Click the bar. See the 314 permits behind it.',
     lede='A chart is a view of live records. When a council member asks where a number came from, staff open it.',
     feats=[("Custom charts", "Staff build charts from any record type and its fields."),
      ("Dashboards", "Each team sets the dashboard it lands on."),
      ("Drill to records", "A number on a chart opens the records it counts."),
      ("Scheduled delivery", "Weekly, quarterly and yearly reports arrive by email."),
      ("Exports", "Table and compliance exports, with a log of who exported what."),
      ("Access", "A report shows each person only the records they are allowed to open.")])],
   connects=[('Permitting and inspections', 'Permit volume and time to issue', '/land-management'), ('Finance', 'Statements from the ledger', '/finance'),
             ('Platform and security', 'Access rules apply to every report', '/platform')],
   cta_h='Bring the report your council asks for.', cta_p='Bring the monthly report you build by hand today. We will rebuild it on sample records and schedule it.'),

 'record-requests': dict(title='Records requests | Clarity Value',
   desc='Intake, document review, clerk-approved redaction and response for public records requests, with the statutory clock on every request.',
   crumb='Records requests', eyebrow='Intake · Review · Redaction · Response', h1='Answer the records request before the deadline does',
   punch='Open records without the spreadsheet. Built for the statute, not against it.',
   lede='A request comes in through the portal and starts its clock. The clerk gathers the documents, approves the redactions and sends the response from one record.',
   connect_h='The documents are already here. So is the retention rule.',
   sections=[
    dict(anchor='review', eyebrow='Review and redaction', pid='prr', voice='Clarity suggests the redaction. The clerk decides.',
     lede='Every request shows its day count and due date. The documents and the redaction queue sit on the same record.',
     feats=[("Intake", "Requesters file in the portal and track the request there."),
      ("Statutory clock", "Business-day deadlines that pause, resume and extend with a reason."),
      ("File versions", "Each document keeps its earlier versions and a fingerprint of each."),
      ("Redaction", "Clarity suggests personal information to redact. The clerk approves each one."),
      ("Response", "Documents and the response letter go out from the request."),
      ("Custody trail", "Every action on a file is recorded with the person who took it.")])],
   connects=[('Records management', 'Retention rules and legal holds', '/records-management'), ('Permitting and inspections', 'Permit files are already on the record', '/land-management'),
             ('Platform and security', 'Who opened which document', '/platform')],
   cta_h='Bring one request. We’ll answer it together.', cta_p='Bring a recent request and your statutory deadline. We will show the clock, the review queue and the response.'),

 '311': dict(title='Service requests and code enforcement | Clarity Value',
   desc='A resident’s report becomes a case with steps, notices, inspections and a due date, from complaint to closure.',
   crumb='Service requests', eyebrow='Resident reports · Code cases · Notices', h1='From “there’s a problem” to a closed case',
   punch='The resident who reported it shouldn’t have to call twice to find out what happened.',
   lede='A report from the portal becomes a case. Staff investigate, send the notice, reinspect and close it, and every step stays on the record.',
   connect_h='The case sits beside the permits and the parcel it concerns.',
   sections=[
    dict(anchor='cases', eyebrow='Complaint to closure', pid='p311', voice='The complaint is step one of the case.',
     lede='The city sets the steps for each kind of report. A code case moves from complaint to investigation, determination, notice, reinspection and closure.',
     feats=[("Resident reports", "Residents file a report in the portal with an address and a photo."),
      ("Case steps", "Each kind of report has the steps the city sets for it."),
      ("Assignment", "Rules send a step to the right team by area or skill."),
      ("Notices", "Clarity records when each notice was sent and delivered."),
      ("Reinspection", "Follow-up visits are scheduled on the case with a due date."),
      ("Linked records", "The case links to the permits and the parcel it concerns.")])],
   connects=[('Permitting and inspections', 'Same inspectors, same record', '/land-management'), ('Records management', 'Case files keep their retention rule', '/records-management'),
             ('Reporting', 'Open cases by area and age', '/reports')],
   cta_h='Bring one complaint type. We’ll close a case.', cta_p='Bring the ordinance, the notice you send today and the people who inspect. We will run one case from report to closure.'),

 'ai': dict(title='AI in Clarity | Clarity Value',
   desc='AI in Clarity drafts workflows, forms and redactions for staff to review. Nothing is published or released until a person approves it.',
   crumb='AI', eyebrow='Workflow drafts · Form drafts · Suggestions', h1='AI drafts. Staff decide.',
   punch='Describe the permit. Get the workflow drafted.',
   lede='Clarity uses AI where it saves a clerk an afternoon: drafting a workflow, turning a PDF into a form, suggesting a redaction. Staff check the result and decide.',
   connect_h='Every suggestion lands in work staff already review.',
   sections=[
    dict(anchor='builder', eyebrow='Workflow builder', pid='pai', voice='Describe the permit the way you’d explain it at the counter.',
     lede='Staff describe a permit in plain words and get a draft workflow with its steps, rules and fees. Where the description left something out, the draft asks.',
     feats=[("Workflow drafts", "A description becomes draft steps, rules and fees."),
      ("Website scan", "Clarity reads the city’s current permit pages and drafts workflows from them."),
      ("Form drafts", "A PDF form becomes a draft online form."),
      ("Plan review", "Suggestions name the jurisdiction, code edition and source so the reviewer can check them."),
      ("Redaction", "Suggested redactions wait for the clerk’s approval."),
      ("Ask", "Staff ask a question about their records in plain words.")])],
   connects=[('Permitting and inspections', 'Drafts for the record types staff build', '/land-management'), ('Plan review', 'Suggestions sit beside the reviewer’s own notes', '/plan-review'),
             ('Records requests', 'The clerk approves every redaction', '/record-requests')],
   cta_h='Bring one PDF form. We’ll draft it live.', cta_p='Bring a paper application and the rules that go with it. We will draft the workflow in front of you and show what staff review.'),
})

def start():
    def step(n, who, h, p, on, pid, flip):
        items = ''.join(f'<li>{x}</li>' for x in on)
        return f'''<li class="path-step rv{" flip" if flip else ""}"><div class="path-n"><em aria-hidden="true">{n}</em></div>
  <div class="path-t"><div class="eyebrow">Step {n} · {who}</div><h2>{h}</h2><p class="mlede">{p}</p>
    <div class="path-on"><span>Turned on</span><ul>{items}</ul></div></div>
  <div class="path-a">{tease(pid, WASH[pid])}</div></li>'''
    steps = ''.join([
      step(1, 'Building Division', 'Start with one workflow.', 'Pick the permit that causes the most phone calls. We build it with your staff, on your forms and your fee schedule, and residents start filing.',
           ['Workflow engine', 'Forms and rules', 'Applicant portal', 'Plan review'], 'plive2', False),
      step(2, 'Planning joins', 'Add a department. Keep the sign-in.', 'Planning gets its own workspace in the same city account. Staff use the sign-in and the roles they already have.',
           ['Planning workspace', 'Parcel maps', 'Reporting'], 'pplat2', True),
      step(3, 'Utilities joins', 'Turn on billing. Nothing is reinstalled.', 'When Utilities buys billing, we turn that module on for the same city account. Maria’s water bill appears beside her permit fee.',
           ['Customer accounts', 'Billing cycles', 'Receivables', 'Utility billing'], 'putil', False),
      step(4, 'Finance, Purchasing, HR, Clerk', 'Close the books where the work happened.', 'The bills, the payments and the purchase orders are already here. Finance closes the month on top of them.',
           ['General ledger', 'Payables and cash', 'Budget', 'Procurement and contracts', 'HR', 'Records management'], 'pgl', True)])
    body = f'''
<section class="phero tall"><div class="wrap">
  <div class="crumb"><a href="/">Clarity Value</a> / How cities start</div>
  <div class="eyebrow" style="margin-top:22px">How cities start</div>
  <h1>One workflow is the beginning. We earn the next department.</h1>
  <p class="punch">Nobody wants a five-year replacement project. Nobody makes a second platform decision.</p>
  <p class="lede">Cities start with one team and one workflow. The next department joins the same system when it is ready, and the records already in Clarity stay where they are.</p>
  <div class="cta"><a class="cbtn primary" href="/contacts?topic=start">Request a walkthrough {ARROW}</a><a class="cbtn ghost" href="#path">See the path</a></div>
</div></section>
<section class="sec path-s" id="path"><div class="wrap">
  <ol class="path">{steps}</ol>
  <p class="sample">An example path. Same sign-in, same records, same audit trail at every step.</p>
</div></section>
<section class="cadence navy-band" id="cadence"><div class="cad-wash"></div><div class="wrap">
  <div class="rv"><div class="eyebrow" style="color:#8FB8E6">The first workflow</div>
    <h2>From kickoff to a working first workflow. Three weeks.</h2>
    <p class="cad-p">Procurement follows your rules. Implementation doesn’t have to take a year.</p></div>
  <ol class="weeks rv">
    <li><em aria-hidden="true">1</em><span>Week 1</span><h3>Kickoff and discovery</h3><p>We listen to your statute, your team and the tools you already have.</p></li>
    <li><em aria-hidden="true">2</em><span>Week 2</span><h3>Configure on your workflow</h3><p>Working sessions turn your rules into a usable first configuration.</p></li>
    <li><em aria-hidden="true">3</em><span>Week 3</span><h3>Working first workflow</h3><p>Review the configured workflow with the people who will use it.</p></li>
  </ol>
</div></section>
<section class="mission" id="bring"><div class="mis-wash"></div><div class="wrap">
  <div class="rv"><div class="eyebrow">Who brings what</div>
    <blockquote>We bring the platform. You bring the statute, the rulebook and the people who do the work.</blockquote></div>
  <div class="values two rv">
    <div><h3>We bring</h3><p>The product, the configuration and the team that built it. We answer email. We fix the bug. We stay through deployment.</p></div>
    <div><h3>You bring</h3><p>The ordinance, the forms, the fee schedule and one person who knows how the work really gets done.</p></div>
  </div>
</div></section>
{cta(topic='start')}'''
    page('how-cities-start.html', 'How cities start | Clarity Value',
         'Cities start on Clarity with one team and one workflow, then add departments to the same system. A working first workflow in three weeks.',
         body, '/how-cities-start')

def pages():
    extra = ROOT / 'tools' / 'copy_codex.json'
    allp = dict(MINE)
    if extra.exists():
        allp.update(json.loads(extra.read_text()))
    for slug, d in allp.items():
        modpage(slug, d)

def notfound():
    body = f'''
<section class="nf"><div class="wrap"><div class="ccard nf-card">
  <svg class="nf-seal" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="57" fill="none" stroke="currentColor"/><circle cx="60" cy="60" r="52" fill="none" stroke="currentColor" stroke-width=".5"/><text x="60" y="56" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="11" letter-spacing="2" fill="currentColor">NOT ON</text><text x="60" y="72" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="11" letter-spacing="2" fill="currentColor">FILE</text></svg>
  <div class="eyebrow">Record 404 · Not on file</div>
  <h1>We looked. This page isn’t in the record.</h1>
  <p>It may have moved when we rebuilt the site. The front counter is still open.</p>
  <div class="cta"><a class="cbtn primary" href="/">Back to the homepage {ARROW}</a><a class="cbtn ghost dark" href="/contacts">Request a walkthrough</a></div>
</div></div></section>'''
    page('404.html', 'Not on file | Clarity Value', 'This page is not on file.', body, '/404')

if __name__ == '__main__':
    home(); pages(); start(); notfound()
