#!/usr/bin/env python3
"""Builds the static pages of the December 2026 site from the vendored product
screens (screens/*.html). Output is plain HTML committed to the repo; Netlify
runs no build.   usage: python3 tools/build_site.py"""
import json, pathlib, html
ROOT = pathlib.Path(__file__).resolve().parent.parent
META = json.loads((ROOT / 'screens' / 'meta.json').read_text())
V = '1'   # cache key for site.css / site.js / product-screens.css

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
<meta property="og:image" content="https://clarityvalue.co/art/og-image.png?v=2" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="stylesheet" href="tokens/typography.css?v=2" />
<link rel="stylesheet" href="product-screens.css?v={V}" />
<link rel="stylesheet" href="site.css?v={V}" />
<script async src="https://www.googletagmanager.com/gtag/js?id=G-91MDWR08NJ"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-91MDWR08NJ');</script>
</head>
<body>
<div data-slot="nav"></div>
<main>
{body}
</main>
<div data-slot="footer"></div>
<script src="site.js?v={V}"></script>
</body>
</html>
'''
    (ROOT / path).write_text(out)
    print(path, len(out))

def cta(h="Bring one process. See it run in Clarity.",
        p="Bring a permit type, a billing cycle or a purchase order. We will show how it moves through Clarity and what it takes to set up your first department."):
    return f'''<section class="cta-band"><div class="wrap">
  <div><h2>{h}</h2><p>{p}</p></div>
  <div class="act"><a class="cbtn primary" href="/contacts">Request a walkthrough {ARROW}</a>
  <a class="mail" href="mailto:crobiou@clarityvalue.co">or write to crobiou@clarityvalue.co</a></div>
</div></section>'''

# ============================================================== HOMEPAGE
LOGOS = [("nyc", "New York City"), ("georgia-dhs", "Georgia Department of Human Services"), ("florida-health", "Florida Department of Health"),
         ("miami-dade", "Miami-Dade County"), ("city-of-atlanta", "City of Atlanta"), ("hialeah", "City of Hialeah"),
         ("aurora-il", "City of Aurora, IL"), ("orange-county-ny", "Orange County, NY"), ("north-miami", "City of North Miami"),
         ("riviera-beach", "City of Riviera Beach"), ("granite-falls", "Granite Falls"), ("ga-opb", "Georgia Office of Planning and Budget")]

STORY = [  # (tab kicker, tab label, screen id, link, link label)
    ("Building", "Review the plans", "plive2", "/plan-review", "Plan review"),
    ("Utilities", "Bill the water account", "putil", "/utility-billing", "Utility billing"),
    ("Customer service", "Apply the payment", "par", "/billing", "Billing and receivables"),
    ("Purchasing", "Score the bids", "pproc", "/procurement", "Procurement"),
    ("Finance", "Close the month", "pgl", "/finance", "Finance"),
    ("IT", "See who opened the record", "pplat", "/platform", "Platform and security"),
]

def home():
    tabs = ''.join(
        f'<button role="tab" id="t-{s}" aria-controls="p-{s}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}"><small>{k}</small>{l}</button>'
        for i, (k, l, s, _, _) in enumerate(STORY))
    panels = ''.join(f'''<div class="panel" role="tabpanel" id="p-{s}" aria-labelledby="t-{s}"{"" if i == 0 else " hidden"}>
  <div class="panel-h"><div><div class="eyebrow">{status(META[s]["status"])}</div><h3 style="margin-top:12px">{META[s]["title"]}</h3></div>
  <a class="tlink" href="{href}">{ll} {ARROW}</a></div>
  {screen(s)}
  {notes(s)}
</div>''' for i, (k, l, s, href, ll) in enumerate(STORY))

    live = ''.join([
        tile('flow', 'Permitting and inspections', 'Applications, reviews, fees, inspections', '/land-management', True),
        tile('eye', 'Plan review', 'Markup and comment letters', '/plan-review', True),
        tile('badge', 'Licensing', 'Applications, issuance, renewals', '/licensing', True),
        tile('portal', 'Applicant portal', 'Residents file, pay and track', '/land-management', True)])
    erp = ''.join([
        tile('user', 'Customer accounts', 'One account per resident or business', '/billing'),
        tile('cycle', 'Billing', 'Cycles, invoices, renewals', '/billing'),
        tile('clock', 'Accounts receivable', 'Payments, aging, shutoff eligibility', '/billing'),
        tile('badge', 'Business licensing', 'Licenses, liens, notices', '/licensing'),
        tile('drop', 'Utility billing', 'Meters, reads, tiered rates', '/utility-billing'),
        tile('tag', 'Procurement', 'Bid requests, scoring, purchase orders', '/procurement'),
        tile('grid', 'General ledger', 'Funds, journals, trial balance', '/finance'),
        tile('bank', 'Payables and cash', 'Vendor payments, bank matching, 1099', '/finance'),
        tile('chart', 'Budget', 'Amendments, reserved funds, assets', '/finance'),
        tile('brief', 'Vendor contracts', 'Contracts, clauses, phases', '/procurement'),
        tile('people', 'HR', 'Employees, jobs, certifications', '/human-resources'),
        tile('folder', 'Records management', 'Retention, holds, destruction', '/records-management')])
    logos = ''.join(f'<div><img src="art/customers/{f}.png" alt="{n}" loading="lazy"></div>' for f, n in LOGOS)

    body = f'''
<section class="hero">
  <div class="hero-bg">{SUN}</div>
  <div class="wrap">
    <div class="eyebrow">Software for city, county and state government</div>
    <h1>One system, from the permit counter to the general ledger</h1>
    <p class="lede">Residents apply, pay and renew in one place. Staff review plans, send bills, buy equipment, approve vendor payments and close the books in the same system, with one sign-in and one audit trail.</p>
    <div class="cta"><a class="cbtn primary" href="/contacts">Request a walkthrough {ARROW}</a><a class="cbtn ghost" href="#platform">See the platform</a></div>
    <div class="hero-shot">
      <div class="cap"><span>S. Kim reviews Maria’s deck plans inside her permit record.</span>{status("live")}</div>
      {screen("plive2")}
    </div>
  </div>
</section>

<section class="sec after-hero" id="customers"><div class="wrap">
  <div class="logos-h"><div class="eyebrow">Agencies working with Clarity</div></div>
  <div class="logos rv">{logos}</div>
</div></section>

<section class="sec" id="platform" style="padding-top:24px"><div class="wrap">
  <div class="s-head rv"><div class="eyebrow">The platform</div>
    <h2>Start at the permit counter. Add departments when they are ready.</h2>
    <p>Cities run permitting, plan review and licensing on Clarity today. Twelve more modules for billing, purchasing, finance, HR and records are built into the same system. Each city sets up the ones it buys.</p></div>
  <div class="pmap rv">
    <div class="ccard pgroup live"><header><h3>Permitting and licensing</h3>{status("live")}</header><div class="tiles">{live}</div></div>
    <div class="ccard pgroup"><header><h3>Twelve modules a city can turn on</h3>{status("built")}</header><div class="tiles c4">{erp}</div></div>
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

<section class="sec" id="story" style="background:#fff;border-top:1px solid var(--hair);border-bottom:1px solid var(--hair)"><div class="wrap">
  <div class="s-head rv"><div class="eyebrow">One permit, six departments</div>
    <h2>Follow Maria Garcia’s deck permit across the city</h2>
    <p>Maria files a permit for a deck at 412 Oak Street. The same system holds her water account, her contractor’s business license, the city’s playground purchase and the general ledger.</p></div>
  <div data-tabs>
    <div class="dtabs" role="tablist" aria-label="Departments">{tabs}</div>
    {panels}
  </div>
  <p class="sample">Screens show a fictional city and sample records.</p>
</div></section>

<section class="sec" id="growth"><div class="wrap">
  <div class="s-head rv"><div class="eyebrow">How cities start</div>
    <h2>A city starts with one department and adds the next</h2>
    <p>Building goes first. When Planning joins, it gets its own workspace. When Utilities buys billing, Clarity turns that module on for the same city account. Nothing is reinstalled and existing records stay where they are.</p></div>
  <div class="steps rv">
    <div class="ccard step"><div class="n">Step 1</div><h3>Start</h3><p>Building Division</p>
      <ul><li>Workflow engine</li><li>Forms and rules</li><li>Applicant portal</li><li>Plan review</li></ul></div>
    <div class="ccard step"><div class="n">Step 2</div><h3>Add a department</h3><p>Planning joins</p>
      <ul><li>Permitting and plan review</li><li class="new">Planning workspace</li><li class="new">Parcel maps</li><li class="new">Reporting</li></ul></div>
    <div class="ccard step"><div class="n">Step 3</div><h3>Add utility billing</h3><p>Utilities joins</p>
      <ul><li>Permitting, maps, reporting</li><li class="new">Customer accounts</li><li class="new">Billing cycles</li><li class="new">Receivables</li><li class="new">Utility billing</li></ul></div>
    <div class="ccard step"><div class="n">Step 4</div><h3>Add city operations</h3><p>Finance, Purchasing, HR, Clerk</p>
      <ul><li>Everything above</li><li class="new">General ledger</li><li class="new">Payables and cash</li><li class="new">Budget</li><li class="new">Procurement and contracts</li><li class="new">HR</li><li class="new">Records management</li></ul></div>
  </div>
  <div class="keeps navy-band rv">
    <div>One organization<small>Every workspace sits inside it</small></div>
    <div>One sign-in and role model<small>Staff are added to a workspace</small></div>
    <div>Records stay in place<small>Staff see what their role allows</small></div>
    <div>One audit trail<small>Across every department</small></div>
  </div>
  <p class="sample">An example path. Gold marks what each step adds.</p>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap split">
  <div class="rv"><div class="eyebrow">For residents {status("built")}</div>
    <h2>Maria sees her water bill and her permit fee on one page</h2>
    <p>She signs in once, sees what she owes the city and pays by card. Customer service sees the same account she does.</p>
    <ul class="cfacts">
      <li><b>One balance</b><span>Utility charges and permit fees, listed by source.</span></li>
      <li><b>Her account</b><span>The statement staff see, ready to download.</span></li>
      <li><b>Her permit</b><span>A re-inspection fee appears the day the inspector adds it.</span></li>
    </ul></div>
  <div class="rv">{screen("ppay2")}</div>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="s-head rv"><div class="eyebrow">Next</div><h2>What we are building now</h2></div>
  <div class="dev rv">
    <div class="ccard">{status("flight")}<h3>Parks and recreation</h3><p>Parks staff review rentals, apply scholarships and check coach eligibility in one place.</p></div>
    <div class="ccard">{status("flight")}<h3>Grants</h3><p>Grant managers follow an award from progress reports and payments through closeout.</p></div>
    <div class="ccard">{status("flight")}<h3>Payroll preparation</h3><p>HR reviews time corrections and keeps the approval history before sending payroll to its provider.</p></div>
  </div>
</div></section>
{cta()}'''
    page('index.html', 'Clarity Value: one system for city, county and state government',
         'Permitting, plan review, licensing, billing, procurement, finance, HR and records in one system for city, county and state government.',
         body, '/')

# ============================================================== FINANCE
def mod(anchor, eyebrow, pid, title, lede, feats):
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in feats)
    return f'''<section class="mod" id="{anchor}"><div class="wrap">
  <div class="mod-h rv"><div><div class="eyebrow">{eyebrow} {status(META[pid]["status"])}</div><h2>{title}</h2></div><p>{lede}</p></div>
  <div class="rv">{screen(pid)}{notes(pid)}</div>
  <div class="ccard feat rv"><dl>{dl}</dl></div>
</div></section>'''

def finance():
    body = f'''
<section class="phero"><div class="wrap">
  <div class="crumb"><a href="/">Clarity Value</a> / Finance</div>
  <div class="eyebrow" style="margin-top:22px">General ledger · Payables and cash · Budget {status("built")}</div>
  <h1>Close the month in the system that sent the bills</h1>
  <p class="lede">Clarity records what the city is owed when it sends an invoice and records the cash when staff apply a payment. Finance checks each fund, matches the bank statement and closes the period.</p>
  <div class="cta"><a class="cbtn primary" href="/contacts?topic=finance">Request a walkthrough {ARROW}</a><a class="cbtn ghost" href="#ledger">See the screens</a></div>
</div></section>
<nav class="jump" aria-label="On this page"><div class="wrap"><a href="#ledger">General ledger</a><a href="#payables">Payables and cash</a><a href="#budget">Budget and assets</a><a href="#connects">What it connects to</a></div></nav>
{mod("ledger", "General ledger", "pgl", "D. Ruiz checks what December billing posted",
     "Each city fund has its own accounts. Posting rules set by the city decide how invoices and applied payments reach the ledger, and finance reviews the result before closing the period.",
     [("Funds and accounts", "A chart of accounts organized by fund, with fiscal years and accounting periods."),
      ("Journals", "Manual and system journals. A posted journal can be reversed, never edited."),
      ("Posting rules", "The city sets which accounts each kind of bill and payment posts to."),
      ("Trial balance", "Finance checks that every fund balances before the period closes."),
      ("Billing to ledger", "Sending an invoice records the receivable. Applying a payment records the cash."),
      ("Periods", "Finance opens and closes each accounting period by fiscal year.")])}
{mod("payables", "Payables and cash", "pap", "D. Ruiz matches bank payments to the city’s books",
     "Vendor invoices move from entry to approval to a payment run. The city’s bank moves the money, and Clarity matches the statement when it arrives.",
     [("Vendor invoices", "Entered for a vendor, approved, then included in a payment run."),
      ("Payment runs", "Approved invoices are grouped into a run for checks or bank transfer."),
      ("Bank files", "Clarity exports an ACH file and a positive-pay file. The city’s bank moves the money."),
      ("Bank matching", "Statement lines are matched to the books. Fees and differences are recorded before close."),
      ("Adjustments", "Credit memos, refunds and write-offs each need approval before they post."),
      ("1099 export", "Year-end 1099 forms come from the same vendor payments.")])}
{mod("budget", "Budget and assets", "pbud", "N. Haddad checks funds for the playground",
     "A contract or purchase order reserves its budget when it is approved, so a department sees what is left before it commits to the next purchase.",
     [("Budget versions", "Adopted budgets and amendments, each kept as its own version."),
      ("Reserved funds", "Contracts and purchase orders reserve budget. An order over the available amount stops at approval."),
      ("Fixed assets", "An asset register with monthly depreciation recorded in the ledger."),
      ("Payroll import", "Staff import the file from the city’s payroll provider, and Clarity records the results in the books."),
      ("Budget to actual", "Each account shows budget, reserved, spent and available."),
      ("Financial statements", "Government financial statements prepared from the ledger and the budget.")])}
<section class="mod" id="connects"><div class="wrap">
  <div class="s-head rv" style="margin-bottom:28px"><div class="eyebrow">What it connects to</div><h2>Finance sees the work other departments already did</h2></div>
  <div class="connect rv">
    {tile('cycle', 'Billing and receivables', 'Invoices and payments post to the ledger', '/billing')}
    {tile('drop', 'Utility billing', 'Sent invoices record to the ledger', '/utility-billing')}
    {tile('tag', 'Procurement', 'Purchase orders reserve budget', '/procurement')}
    {tile('chart', 'Reporting', 'Statements, exports and schedules', '/reports')}
  </div>
  <p class="sample">Screens show a fictional city and sample records.</p>
</div></section>
{cta("Bring last month’s close. See it in Clarity.", "Bring a fund, a billing cycle or a vendor payment run. We will show how it posts, how the bank statement matches and what your finance team would set up first.")}'''
    page('finance.html', 'Finance: general ledger, payables and budget | Clarity Value',
         'A fund-based general ledger, vendor payments, bank matching, budget and fixed assets in the same system as the city’s billing and purchasing.',
         body, '/finance')

if __name__ == '__main__':
    home(); finance()
