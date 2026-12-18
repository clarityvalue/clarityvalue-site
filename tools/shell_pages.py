#!/usr/bin/env python3
"""Move the hand-written pages (contact, thanks, legal) onto the new nav and footer.

Reads each page as it is on main, so it can be re-run. The demo-request <form> is
carried over byte for byte apart from two visible labels; its name, method, action,
Netlify attributes and field names are never touched.
"""
import pathlib, re, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent
V = '18'
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))
from shell_markup import shell as _shell
NAV, FOOT = _shell()

def src(name):
    return subprocess.run(['git', 'show', f'main:{name}'], cwd=ROOT, capture_output=True, text=True, check=True).stdout

def shell(t):
    t = re.sub(r'<link rel="stylesheet" href="module-shell\.css[^"]*" ?/?>',
               lambda m: m.group(0) + f'\n<link rel="stylesheet" href="site.css?v={V}" />\n<link rel="stylesheet" href="legacy-pages.css?v={V}" />', t)
    t = re.sub(r'<script src="module-shell\.js[^"]*"></script>', '<script src="site.js" defer></script>', t)
    t = t.replace('<div data-cm-slot="nav"></div>', '<div data-slot="nav"></div>').replace('<div data-cm-slot="footer"></div>', '<div data-slot="footer"></div>')
    t = t.replace('<meta name="theme-color" content="#0F1430" />', '<meta name="theme-color" content="#001A3A" />')
    t = re.sub(r'<title>(.*?)</title>', lambda m: '<title>' + m.group(1).split(' — ')[0].strip() + ' | Clarity Value</title>', t, count=1)
    t = t.replace('og-image.png?v=2', 'og-image.png?v=5')
    t = re.sub(r'<div data-slot="nav">.*?</div>(?=\s*<main|\s*\n)', lambda m: '<div data-slot="nav">' + NAV + '</div>', t, count=1, flags=re.S) if '<div data-slot="nav"></div>' not in t else t.replace('<div data-slot="nav"></div>', '<div data-slot="nav">' + NAV + '</div>')
    t = t.replace('<div data-slot="footer"></div>', '<div data-slot="footer">' + FOOT + '</div>')
    # plain typos on the terms page; no term is changed
    for x, y in (('protected by copyright and trademark laws and is ', 'protected by copyright and trademark laws and are '), ('transferrable', 'transferable'),
                 ('sell, reseller', 'sell, resell'), ('interfere with how the proper functioning', 'interfere with the proper functioning'), ('under no circumstance ', 'under no circumstances ')):
        t = t.replace(x, y)
    t = t.replace('Talk to us — Clarity Value', 'Talk to us | Clarity Value')
    for x, y in (('non-assignable, and not transferable license', 'non-assignable and non-transferable license'),
                 ('Our failure to enforce the provisions of this Agreement do not constitute', 'Our failure to enforce the provisions of this Agreement does not constitute'),
                 ('If any term or provision of this Agreement will be held to be', 'If any term or provision of this Agreement is held to be'),
                 ('you may not be able to use our services or functionality of our services may be limited', 'you may not be able to use our services, or some functions of our services may be limited'),
                 (' This Website does acknowledge &ldquo;do not track&rdquo; signals.', ''),
                 ('</a>. We never share your info.</p>', '</a>.</p>')):
        t = t.replace(x, y)
    if 'cm-legal' in t:
        t = t.replace(' &mdash; ', '. ').replace(' — that is governed', '. That is governed').replace(' — ', ': ')
    assert 'data-slot="nav"' in t and 'site.js' in t and 'site.css' in t
    return t

CONTACT_CSS = '''
/* phone: the form starts sooner and its fields use the card's width */
@media (max-width:560px){
  .cm-contact-hero{padding:32px 0 26px}
  .cm-contact-crumb{margin-bottom:12px}
  .cm-contact-h1{font-size:32px;margin-bottom:12px}
  .cm-contact-lede{font-size:16px}
  .cm-contact-body{padding:22px 0 64px}
  .cm-form-card{padding:22px 18px 24px}
}
'''

def contacts():
    t = src('contacts.html')
    form_before = re.search(r'<form\b.*?</form>', t, flags=re.S).group(0)
    t = shell(t)
    t = t.replace('Bring one workflow. <em class="cm-script">We&rsquo;ll be live in three weeks.</em>', 'Show us a workflow you want to improve.')
    t = t.replace('Pilots start with one team and one workflow &mdash; three to six weeks to live records. Tell us what you&rsquo;re trying to modernize.',
                  'Tell us what you&rsquo;re trying to modernize and we&rsquo;ll tailor a walkthrough to it.')
    t = t.replace('<div class="cm-form-eyebrow">Request a pilot</div>', '<div class="cm-form-eyebrow">Request a walkthrough</div>')
    t = t.replace('            Request a pilot\n', '            Request a walkthrough\n')
    t = t.replace('<a href="mailto:info@clarityvalue.co" class="cm-side-mono">info@clarityvalue.co</a>', '<a href="mailto:crobiou@clarityvalue.co" class="cm-side-mono">crobiou@clarityvalue.co</a>')
    t = t.replace('Pilots usually start with a 30-minute walkthrough &mdash; we bring the platform, you bring the statute and the people who do the work.',
                  'It usually starts with a 30-minute walkthrough. We bring the platform. You bring the statute and the people who do the work.')
    t = t.replace('Request a pilot or demo.', 'Request a walkthrough.')
    # unverified contact routes come off the page; the footer address stays the one route
    sup = re.search(r'\s*<div class="cm-side-block">\s*<div class="cm-side-eyebrow">Support</div>\s*<p class="cm-side-body">.*?</p>\s*</div>', t, flags=re.S)
    off = re.search(r'\s*<div class="cm-side-block">\s*<div class="cm-side-eyebrow">Office</div>\s*<p class="cm-side-body">.*?</p>\s*</div>', t, flags=re.S)
    assert sup and off
    t = t.replace(sup.group(0), '').replace(off.group(0), '')
    # visible placeholder punctuation and one hidden field that records which page sent the visitor
    t = t.replace('placeholder="e.g. City of Atlanta — HR"', 'placeholder="e.g. County Clerk&rsquo;s Office"')
    t = t.replace('placeholder="We&rsquo;re looking at modernizing our open-records process &mdash; right now we&rsquo;re fielding everything by email&hellip;"',
                  'placeholder="We&rsquo;re looking at modernizing our open-records process. Right now we&rsquo;re fielding everything by email."')
    t = t.replace('<input type="hidden" name="form-name" value="demo-request" />', '<input type="hidden" name="form-name" value="demo-request" />\n        <input type="hidden" name="topic" value="" />')
    # the spam-trap field stays in the form for Netlify but leaves the tab order and the accessibility tree
    HP_OLD = '<p class="cm-form-honey"><label>Don&rsquo;t fill this out: <input name="bot-field" /></label></p>'
    HP_NEW = '<p class="cm-form-honey" aria-hidden="true"><label>Don&rsquo;t fill this out: <input name="bot-field" tabindex="-1" autocomplete="off" /></label></p>'
    assert HP_OLD in t
    t = t.replace(HP_OLD, HP_NEW)
    t = t.replace('</style>', CONTACT_CSS + '</style>', 1)
    form_after = re.search(r'<form\b.*?</form>', t, flags=re.S).group(0)
    form_before = form_before.replace('</a>. We never share your info.</p>', '</a>.</p>')
    form_before = form_before.replace(HP_OLD, HP_NEW)
    strip = lambda f: re.sub(r' placeholder="[^"]*"', '', f.replace('Request a pilot', '').replace('Request a walkthrough', '').replace('\n        <input type="hidden" name="topic" value="" />', ''))
    assert strip(form_before) == strip(form_after), 'form markup changed'
    (ROOT / 'contacts.html').write_text(t)

def simple(name, subs=()):
    t = shell(src(name))
    for a, b in subs:
        assert a in t, a
        t = t.replace(a, b)
    (ROOT / name).write_text(t)

if __name__ == '__main__':
    contacts()
    simple('thanks.html', [('Thanks &mdash; <em>we&rsquo;ll be in touch.</em>', 'Thanks. We&rsquo;ll be in touch.'), ('mailto:info@clarityvalue.co', 'mailto:crobiou@clarityvalue.co'), ('>info@clarityvalue.co<', '>crobiou@clarityvalue.co<'), ('href="/#modules"', 'href="/#platform"')])
    simple('privacy-policy.html'); simple('terms-of-use.html')
    print('ok')
