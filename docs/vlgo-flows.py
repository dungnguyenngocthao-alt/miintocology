"""Draws the four VLGo user flows as inline SVG and writes them into project-vlgo.html.
Run from the site folder: python3 docs/vlgo-flows.py
Colours and type come from CSS classes (project.css, "user flow drawings"), so the styleguide tokens apply."""
import re
from html import escape as e
R = 14   # corner radius of the lines
G = 8    # gap between a line and a shape

class Flow:
    def __init__(s, n, w, h): s.n, s.w, s.h, s.nodes, s.under, s.over = n, w, h, {}, [], []
    def node(s, k, kind, x, y, text, w=150, h=60):
        if kind == 'd': w, h = (w if w != 150 else 184), (h if h != 60 else 108)
        if kind == 'end': w = h = 92
        s.nodes[k] = dict(kind=kind, x=x, y=y, w=w, h=h, t=text.split('|'))
    def p(s, k, side, gap=G):
        n = s.nodes[k]; x, y, w, h = n['x'], n['y'], n['w']/2+gap, n['h']/2+gap
        return {'l': (x-w, y), 'r': (x+w, y), 't': (x, y-h), 'b': (x, y+h)}[side]
    def line(s, *pts, label=None, at=None, arrow=True):
        """pts: 'node.side' or (x, y); None keeps the previous point's coordinate"""
        q = []
        for a in pts:
            if isinstance(a, str): a = s.p(*a.split('.'))
            elif q: a = (q[-1][0] if a[0] is None else a[0], q[-1][1] if a[1] is None else a[1])
            q.append(a)
        # last bend lines up with the target
        d = f'M{q[0][0]:g} {q[0][1]:g}'
        for i in range(1, len(q)-1):
            (x0, y0), (x1, y1), (x2, y2) = q[i-1:i+2]
            l0, l1 = abs(x1-x0)+abs(y1-y0), abs(x2-x1)+abs(y2-y1); r = min(R, l0/2 if i > 1 else l0, l1/2 if i < len(q)-2 else l1)
            u = lambda a, b: (b > a)-(b < a)
            assert (x0 == x1 or y0 == y1) and (x1 == x2 or y1 == y2), (s.n, pts, q)
            d += f'L{x1-u(x0,x1)*r:g} {y1-u(y0,y1)*r:g}Q{x1:g} {y1:g} {x1+u(x1,x2)*r:g} {y1+u(y1,y2)*r:g}'
        d += f'L{q[-1][0]:g} {q[-1][1]:g}'
        s.under.append(f'<path d="{d}"' + (f' marker-end="url(#ah{s.n})"' if arrow else '') + '/>')
        if label:
            if at is None: (x0, y0), (x1, y1) = q[0], q[1]; at = ((x0+x1)/2, (y0+y1)/2)
            if abs(x1-x0)+abs(y1-y0) < 90: at = (at[0], at[1]-22) if y0 == y1 else (at[0]+32, at[1])   # short line: label sits beside it
            w = 44 if label == 'Yes' else 38
            s.over.append(f'<g class="fw-{label.lower()}"><rect x="{at[0]-w/2:g}" y="{at[1]-13:g}" width="{w}" height="26" rx="13"/><text x="{at[0]:g}" y="{at[1]+5:g}">{label}</text></g>')
    def svg(s, alt):
        o = [f'<svg class="fw" viewBox="12 0 964 {s.h}" role="img" aria-label="{e(alt)}">',
             f'<defs><marker id="ah{s.n}" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path class="fw-ah" d="M4 1.5 10 6l-6 4.5"/></marker></defs>',
             '<g class="fw-l">'+''.join(s.under)+'</g>']
        for n in s.nodes.values():
            x, y, w, h, k = n['x'], n['y'], n['w'], n['h'], n['kind']
            if k == 'd':
                a, b, r = w/2, h/2, .1
                c = [(x, y-b), (x+a, y), (x, y+b), (x-a, y)]; d = ''
                for i, (px, py) in enumerate(c):
                    (ax, ay), (bx, by) = c[i-1], c[(i+1) % 4]
                    d += f'{"L" if d else "M"}{px+(ax-px)*r:.1f} {py+(ay-py)*r:.1f}Q{px:g} {py:g} {px+(bx-px)*r:.1f} {py+(by-py)*r:.1f}'
                sh = f'<path d="{d}Z"/>'
            else:
                rx = h/2 if k in ('end', 'opt') else 12
                sh = f'<rect x="{x-w/2:g}" y="{y-h/2:g}" width="{w:g}" height="{h:g}" rx="{rx:g}"/>'
            t0 = y+5.5-(len(n['t'])-1)*10
            o.append(f'<g class="fw-{k}">{sh}<text>' + ''.join(f'<tspan x="{x:g}" y="{t0+i*20:g}">{e(t)}</tspan>' for i, t in enumerate(n['t'])) + '</text></g>')
        return ''.join(o + s.over) + '</svg>'

# 1 · register & log in
a = Flow(1, 980, 640)
a.node('s', 'start', 78, 74, 'Register|or log in', 124)
a.node('has', 'd', 270, 74, 'Already have|an account?', 196, 116)
a.node('reg', 'step', 478, 74, 'Register', 120)
a.node('teams', 'd', 672, 74, 'Teams|account?', 168)
a.node('mail', 'step', 886, 74, 'Register using|email & password', 164)
a.node('in', 'step', 270, 220, 'Log in')
a.node('pw', 'd', 270, 360, 'Forgot|password?')
a.node('new', 'step', 510, 360, 'Create a new|password')
a.node('first', 'd', 270, 520, 'First time|login?')
a.node('prof', 'step', 510, 520, 'Create profile')
a.node('home', 'end', 720, 520, 'Go to|Home')
a.line('s.r', 'has.l'); a.line('has.r', 'reg.l', label='No'); a.line('reg.r', 'teams.l'); a.line('teams.r', 'mail.l', label='No')
a.line('has.b', 'in.t', label='Yes'); a.line('mail.b', (None, 220), 'in.r'); a.line('teams.b', (None, 220), (640, 220), label='Yes', arrow=False)
a.line('in.b', 'pw.t'); a.line('pw.r', 'new.l', label='Yes'); a.line('pw.b', 'first.t', label='No')
a.line('first.r', 'prof.l', label='Yes'); a.line('prof.r', 'home.l'); a.line('first.b', (None, 620), (720, None), 'home.b', label='No', at=(495, 620))

# 2 · parking & top-up
b = Flow(2, 980, 1150)
b.node('s', 'start', 92, 62, 'Parking fee|payment')
b.node('bal', 'd', 324, 62, 'Balance|sufficient?')
b.node('auto', 'step', 120, 220, 'Proceed|automatically')
b.node('rem', 'step', 324, 220, 'Send a top-up|reminder')
b.node('ok', 'd', 324, 354, 'Top-up|successful?')
b.node('rem2', 'step', 324, 490, 'Send a second|reminder')
b.node('cash', 'd', 324, 614, 'Pay by|cash?')
b.node('sec', 'step', 324, 756, 'Security staff|records the payment', 186)
b.node('conf', 'step', 324, 856, 'Send a|confirmation', 186)
b.node('oth', 'd', 324, 980, 'Other|features?')
b.node('home', 'end', 120, 1096, 'Back to|Home')
b.line('s.r', 'bal.l'); b.line('bal.b', 'rem.t', label='No'); b.line((324, 142), (120, None), 'auto.t', label='Yes', at=(210, 142))
b.line('rem.b', 'ok.t'); b.line('ok.l', (120, None), 'auto.b', label='Yes', at=(176, 354)); b.line('ok.b', 'rem2.t', label='No')
b.line('rem2.b', 'cash.t'); b.line('cash.r', (476, None), (None, 220), 'rem.r', label='No', at=(476, 430)); b.line('cash.b', 'sec.t', label='Yes')
b.line('sec.b', 'conf.t'); b.line('conf.b', 'oth.t'); b.line('auto.l', (18, None), (None, 980), 'oth.l'); b.line('oth.b', (None, 1096), 'home.r', label='Yes', at=(250, 1096))
b.node('t', 'start', 760, 62, 'Top-up balance')
b.node('sel', 'step', 760, 180, 'Select the points|to top up', 186)
b.node('va', 'step', 760, 296, 'Generate a virtual|account number', 186)
b.node('copy', 'step', 760, 412, 'User copies the|account number', 186)
b.node('tr', 'step', 760, 528, 'User enters transfer|details from the app', 186)
b.node('ver', 'step', 760, 644, 'Verify completed|payment', 186)
b.node('again', 'd', 760, 776, 'Top up|again?')
b.node('use', 'd', 760, 938, 'Use other|features?')
b.node('thome', 'end', 760, 1096, 'Back to|Home')
for x, y in (('t', 'sel'), ('sel', 'va'), ('va', 'copy'), ('copy', 'tr'), ('tr', 'ver'), ('ver', 'again')): b.line(x+'.b', y+'.t')
b.line('again.r', (940, None), (None, 180), 'sel.r', label='Yes', at=(940, 484)); b.line('again.b', 'use.t', label='No')
b.line('use.l', (580, None), (None, 62), 't.l', label='No', at=(580, 511)); b.line('use.b', 'thome.t', label='Yes')

# 3 · activity
c = Flow(3, 980, 950)
c.node('s', 'start', 76, 180, 'Activity', 124)
for k, x, l in (('o1', 336, 'All'), ('o2', 456, 'Parking'), ('o3', 576, 'Store')): c.node(k, 'opt', x, 34, l, 100, 44)
c.node('un', 'feat', 268, 180, 'Unpaid|activities', 136)
c.node('pd', 'feat', 268, 310, 'Paid|activities', 136)
c.node('hi', 'feat', 268, 440, 'Transaction|history', 136)
c.node('ch', 'step', 456, 180, 'Choose a|specific activity', 148)
c.node('fi', 'step', 660, 180, 'Find the activity|to be paid', 152)
c.node('co', 'step', 878, 180, 'Select “Complete|payment”', 152)
c.node('cf', 'step', 878, 290, 'Confirm|payment', 152)
c.node('bal', 'd', 878, 418, 'Balance|sufficient?')
c.node('se', 'd', 462, 440, 'Search|history?', 168)
c.node('f1', 'step', 662, 372, 'Filter', 112, 52)
c.node('f2', 'step', 662, 508, 'Keywords', 112, 52)
c.node('y', 'step', 776, 608, 'Payment|successful', 124)
c.node('n', 'step', 914, 608, 'Payment|failed', 112)
c.node('vw', 'step', 776, 736, 'View transaction|details', 144)
c.node('tu', 'step', 914, 736, 'Top up|balance', 112)
c.node('use', 'd', 510, 736, 'Use other|features?')
c.node('home', 'end', 510, 898, 'Back to|Home')
c.line('s.r', 'un.l'); c.line((146, 180), (168, None), (None, 310), 'pd.l'); c.line((168, 290), (None, 440), 'hi.l')
c.line('un.r', 'ch.l'); c.line('ch.r', 'fi.l'); c.line('fi.r', 'co.l'); c.line('co.b', 'cf.t'); c.line('cf.b', 'bal.t')
c.line('o2.b', 'ch.t'); c.line('o1.b', (None, 94), (456, None), (None, 130), arrow=False); c.line('o3.b', (None, 94), (456, None), (None, 130), arrow=False)
c.line('hi.r', 'se.l'); c.line('se.r', (576, None), (None, 372), 'f1.l'); c.line((556, 440), (576, None), (None, 508), 'f2.l')
c.line('bal.b', (None, 516), (776, None), 'y.t', label='Yes', at=(826, 516)); c.line((878, 498), (None, 516), (914, None), 'n.t', label='No', at=(946, 542))
c.line('y.b', 'vw.t'); c.line('n.b', 'tu.t'); c.line('vw.l', 'use.r'); c.line('use.l', (76, None), 's.b', label='No', at=(240, 736)); c.line('use.b', 'home.t', label='Yes')

# 4 · profile & support
d = Flow(4, 980, 800)
d.node('s', 'start', 82, 50, 'Profile & other|features', 140)
d.node('ed', 'feat', 284, 50, 'Edit profile')
d.node('up', 'step', 470, 50, 'Update personal|& contact details', 152)
d.node('sv', 'step', 638, 50, 'Click “Save”', 116)
d.node('ok', 'step', 794, 50, '“Saved|successfully”', 124)
d.node('pw', 'feat', 284, 164, 'Change|password')
d.node('cu', 'step', 470, 164, 'Enter current|password', 152)
d.node('nw', 'step', 638, 164, 'Enter new|password', 116)
d.node('otp', 'step', 794, 164, 'Enter OTP', 124)
d.node('su', 'feat', 284, 278, 'Support &|user guide')
d.node('ct', 'opt', 470, 278, 'Contact|support', 152)
d.node('tm', 'step', 638, 278, 'Via Teams|or email', 116)
d.node('fl', 'step', 794, 278, 'Fill in details,|click “Send”', 124)
d.node('ho', 'step', 638, 382, 'Via hotline', 116)
d.node('gu', 'opt', 284, 486, 'User guide')
d.node('vg', 'step', 470, 486, 'Select a guide|to view', 152)
d.node('po', 'feat', 284, 590, 'Policies')
d.node('vp', 'step', 470, 590, 'View policy|information', 152)
d.node('use', 'd', 886, 718, 'Use other|features?', 176)
d.node('home', 'end', 638, 718, 'Back to|Home')
for x, y in (('s', 'ed'), ('ed', 'up'), ('up', 'sv'), ('sv', 'ok'), ('pw', 'cu'), ('cu', 'nw'), ('nw', 'otp'), ('su', 'ct'), ('ct', 'tm'), ('tm', 'fl'), ('gu', 'vg'), ('po', 'vp')): d.line(x+'.r', y+'.l')
d.line('su.b', 'gu.t'); d.line('ct.b', (None, 382), 'ho.l')
d.line('s.b', (None, 590), 'po.l'); d.line((82, 140), (None, 164), 'pw.l'); d.line((82, 254), (None, 278), 'su.l')
d.line('ok.r', (886, None), 'use.t')
for k, y in (('otp', 164), ('fl', 278), ('ho', 382), ('vg', 486), ('vp', 590)): d.line(k+'.r', (886, None), (None, y+26), arrow=False)
d.line('use.l', 'home.r', label='Yes')

f = 'project-vlgo.html'
t = open(f, encoding='utf8').read()
for i, fl in enumerate((a, b, c, d), 1):
    pat = re.compile(rf'(id="fp{i}".*?<div class="fl-s"[^>]*>)(.*?)(</div>\n  </div>)', re.S)
    m = pat.search(t)
    alt = re.search(r'(?:alt|aria-label)="([^"]*)"', m[2])[1].replace('&amp;', '&')
    t = t[:m.start(2)] + fl.svg(alt) + t[m.end(2):]
open(f, 'w', encoding='utf8').write(t)
print('ok')
