from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)
W = 880

COMMON_CSS = """
text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, Helvetica, sans-serif; }
.mono { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; letter-spacing: 1.1px; }
.pulse { animation: pulse 3.2s ease-in-out infinite; }
.pulse-slow { animation: pulse 5s ease-in-out infinite; }
.blink { animation: blink 1.15s steps(1, end) infinite; }
.ping { transform-box: fill-box; transform-origin: center; animation: ping 3s cubic-bezier(0, 0, 0.2, 1) infinite; }
.trace { stroke-dasharray: 46 420; animation: trace 5.4s linear infinite; }
.trace-dim { stroke-dasharray: 18 420; animation: trace 5.4s linear infinite; animation-delay: -0.35s; }
.trace-slow { stroke-dasharray: 80 560; animation: traceSlow 7.5s linear infinite; }
.sweep { animation: sweep 7s ease-in-out infinite; }
.sweep-rev { animation: sweepRev 8.5s ease-in-out infinite; }
.sheen { animation: sheen 9s ease-in-out infinite; }
.float-y { animation: floatY 4.2s ease-in-out infinite; }
.arrow-nudge { animation: arrowNudge 3.2s ease-in-out infinite; }
.rail-drop { stroke-dasharray: 12 44; animation: railDrop 2.8s linear infinite; }
.orb { animation: orbDrift 11s ease-in-out infinite; }
.bar-1 { transform-box: fill-box; transform-origin: bottom; animation: barBounce 1.8s ease-in-out infinite; }
.bar-2 { transform-box: fill-box; transform-origin: bottom; animation: barBounce 1.8s ease-in-out infinite -0.45s; }
.bar-3 { transform-box: fill-box; transform-origin: bottom; animation: barBounce 1.8s ease-in-out infinite -0.9s; }
.scan { animation: scanY 6s linear infinite; }

@keyframes pulse {
  0%, 100% { opacity: 0.45; }
  50% { opacity: 1; }
}
@keyframes blink {
  0%, 49% { opacity: 1; }
  50%, 100% { opacity: 0; }
}
@keyframes ping {
  0% { transform: scale(1); opacity: 0.8; }
  75%, 100% { transform: scale(3.2); opacity: 0; }
}
@keyframes trace {
  from { stroke-dashoffset: 46; }
  to { stroke-dashoffset: -420; }
}
@keyframes traceSlow {
  from { stroke-dashoffset: 80; }
  to { stroke-dashoffset: -560; }
}
@keyframes sweep {
  0% { transform: translateX(-220px); opacity: 0; }
  15% { opacity: 1; }
  85% { opacity: 1; }
  100% { transform: translateX(1020px); opacity: 0; }
}
@keyframes sweepRev {
  0% { transform: translateX(1020px); opacity: 0; }
  15% { opacity: 0.9; }
  85% { opacity: 0.9; }
  100% { transform: translateX(-220px); opacity: 0; }
}
@keyframes sheen {
  0%, 62% { transform: translateX(-340px); opacity: 0; }
  70% { opacity: 0.22; }
  88% { opacity: 0.12; }
  100% { transform: translateX(1180px); opacity: 0; }
}
@keyframes floatY {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-4px); }
}
@keyframes arrowNudge {
  0%, 65%, 100% { transform: translate(0px, 0px); opacity: 0.85; }
  80% { transform: translate(3px, -3px); opacity: 1; }
}
@keyframes railDrop {
  from { stroke-dashoffset: 56; }
  to { stroke-dashoffset: 0; }
}
@keyframes orbDrift {
  0%, 100% { transform: translate(0px, 0px) scale(1); opacity: 0.5; }
  50% { transform: translate(-28px, 16px) scale(1.12); opacity: 0.85; }
}
@keyframes barBounce {
  0%, 100% { transform: scaleY(0.35); opacity: 0.55; }
  50% { transform: scaleY(1); opacity: 1; }
}
@keyframes scanY {
  0% { transform: translateY(-10px); opacity: 0; }
  15% { opacity: 0.5; }
  85% { opacity: 0.5; }
  100% { transform: translateY(220px); opacity: 0; }
}
@media (prefers-reduced-motion: reduce) {
  .pulse, .pulse-slow, .blink, .ping, .trace, .trace-dim, .trace-slow,
  .sweep, .sweep-rev, .sheen, .float-y, .arrow-nudge, .rail-drop,
  .orb, .bar-1, .bar-2, .bar-3, .scan {
    animation: none !important;
  }
}
"""


def base(h, body, defs='', extra_css='', clip_id='cardClip'):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0f1b29"/>
      <stop offset="55%" stop-color="#101824"/>
      <stop offset="100%" stop-color="#0d131d"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#355168"/>
      <stop offset="50%" stop-color="#253647"/>
      <stop offset="100%" stop-color="#1f3444"/>
    </linearGradient>
    <linearGradient id="glow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#5eead4" stop-opacity="0"/>
      <stop offset="50%" stop-color="#5eead4" stop-opacity="1"/>
      <stop offset="100%" stop-color="#5eead4" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glowCyan" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="sheenGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#5eead4" stop-opacity="0"/>
      <stop offset="50%" stop-color="#5eead4" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#5eead4" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="orbTeal" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#5eead4" stop-opacity="0.22"/>
      <stop offset="55%" stop-color="#0ea5e9" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#0f1b29" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbSky" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.16"/>
      <stop offset="60%" stop-color="#1e3a5f" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="#0f1b29" stop-opacity="0"/>
    </radialGradient>
    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="2.4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="{clip_id}">
      <rect x="1" y="1" width="{W-2}" height="{h-2}" rx="14"/>
    </clipPath>
    {defs}
  </defs>
  <style>{COMMON_CSS}{extra_css}</style>
  <rect x="1" y="1" width="{W-2}" height="{h-2}" rx="14" fill="url(#bg)" stroke="url(#borderGrad)" stroke-width="1.2"/>
  <g clip-path="url(#{clip_id})">
    {body}
  </g>
</svg>'''


def t(x, y, s, size=16, color='#c2cfdd', bold=False, cls='', style=''):
    st = f' style="{style}"' if style else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}" class="{cls}"{st}>{escape(s)}</text>'


def save(name, h, body, defs='', extra_css=''):
    (ASSETS / f'{name}.svg').write_text(base(h, body, defs=defs, extra_css=extra_css))


# ─── HERO ─────────────────────────────────────────────────────────────────────
grid = (
    ''.join(f'<path d="M{x} 18V232" stroke="#243a4f" stroke-width="1" opacity="0.38"/>' for x in range(566, 855, 32))
    + ''.join(f'<path d="M542 {y}H856" stroke="#243a4f" stroke-width="1" opacity="0.38"/>' for y in range(28, 232, 32))
)
hero_path = 'M566 196 H626 V132 H690 V76 H746 V132 H814 V42'
hero_fill = 'M566 196 H626 V132 H690 V76 H746 V132 H814 V42 V220 H566 Z'

hero_defs = '''
<linearGradient id="areaGrad" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0%" stop-color="#5eead4" stop-opacity="0.16"/>
  <stop offset="100%" stop-color="#5eead4" stop-opacity="0"/>
</linearGradient>
<clipPath id="gridClip">
  <rect x="542" y="18" width="314" height="212" rx="8"/>
</clipPath>
'''

hero = f'''
<!-- Ambient glowing orbs -->
<circle cx="745" cy="115" r="170" fill="url(#orbTeal)" class="orb"/>
<circle cx="150" cy="40" r="130" fill="url(#orbSky)" class="pulse-slow"/>

<!-- Subtle top border energy beam -->
<rect x="0" y="1" width="180" height="2" fill="url(#glow)" class="sweep"/>

<!-- Subtle diagonal sheen across hero -->
<polygon points="0,0 110,0 -30,256 -140,256" fill="url(#sheenGrad)" class="sheen"/>

<!-- Telemetry grid + animated scan line -->
<g clip-path="url(#gridClip)">
  {grid}
  <rect x="542" y="18" width="314" height="2" fill="url(#glowCyan)" class="scan"/>
  <path d="{hero_fill}" fill="url(#areaGrad)"/>
  <path d="{hero_path}" fill="none" stroke="#2d4c5e" stroke-width="2"/>
  <path class="trace-dim" d="{hero_path}" fill="none" stroke="#38bdf8" stroke-width="3" stroke-linecap="round"/>
  <path class="trace" d="{hero_path}" fill="none" stroke="#5eead4" stroke-width="3.6" stroke-linecap="round" filter="url(#softGlow)"/>
</g>

<!-- Milestone nodes with radar pings -->
<g fill="#5eead4">
  <circle cx="626" cy="132" r="5" class="ping" fill="none" stroke="#5eead4" stroke-width="1.6"/>
  <circle cx="626" cy="132" r="4.5" filter="url(#softGlow)"/>

  <circle cx="690" cy="76" r="5" class="ping" fill="none" stroke="#38bdf8" stroke-width="1.6" style="animation-delay:-1s"/>
  <circle cx="690" cy="76" r="4.5" fill="#38bdf8"/>

  <circle cx="746" cy="132" r="5" class="ping" fill="none" stroke="#5eead4" stroke-width="1.6" style="animation-delay:-1.9s"/>
  <circle cx="746" cy="132" r="4.5"/>

  <circle cx="814" cy="42" r="5.5" class="ping" fill="none" stroke="#5eead4" stroke-width="1.8" style="animation-delay:-0.5s"/>
  <circle cx="814" cy="42" r="5" filter="url(#softGlow)"/>
</g>

<!-- Small live telemetry tag bottom-right -->
<g transform="translate(692, 206)">
  <rect x="0" y="0" width="154" height="22" rx="11" fill="#132233" stroke="#2a4358"/>
  <circle cx="14" cy="11" r="3" fill="#5eead4" class="pulse"/>
  <text x="24" y="15" font-size="10.5" fill="#9fb6c8" class="mono">SYS · 2012—2026</text>
</g>

<!-- Left accent bar -->
<rect x="24" y="26" width="6" height="22" rx="3" fill="#5eead4" class="pulse" filter="url(#softGlow)"/>
'''

hero += t(40, 42, 'MR / ENGINEERING PROFILE', 13.5, '#5eead4', True, 'mono')
hero += t(24, 102, 'Muhamad Ramdani', 46, '#f4f8fc', True)
hero += t(26, 139, 'SENIOR FRONTEND ENGINEER', 19.5, '#5eead4', True)
hero += t(26, 166, 'Full-Stack Development  /  Enterprise Applications', 16.5, '#c2cfdd')

# Divider with subtle glow
hero += '<path d="M24 190 H520" stroke="#293d50" stroke-width="1"/>'
hero += '<path d="M24 190 H140" stroke="#5eead4" stroke-width="1.5" opacity="0.65"/>'

# Metadata row
hero += t(26, 219, 'SINCE 2012', 13.5, '#e8f0f7', True, 'mono')
hero += t(152, 219, 'BOGOR, ID', 13.5, '#9db4c8', False, 'mono')
hero += '''
<circle cx="282" cy="214" r="5" class="ping" fill="none" stroke="#5eead4" stroke-width="1.5"/>
<circle cx="282" cy="214" r="4.2" fill="#5eead4" filter="url(#softGlow)"/>
'''
hero += t(296, 219, 'OPEN TO OPPORTUNITIES', 13, '#5eead4', True, 'mono')
hero += '<rect x="498" y="207" width="7" height="14" rx="1" fill="#5eead4" class="blink"/>'

save('hero', 248, hero, defs=hero_defs)


# ─── EXPERTISE ────────────────────────────────────────────────────────────────
expert = '<rect x="0" y="1" width="140" height="1.8" fill="url(#glow)" class="sweep" style="animation-delay:-2s"/>'
expert += t(24, 32, '01  /  ENGINEERING FOCUS', 13.5, '#5eead4', True, 'mono')
cols = [
    ('FRONTEND', 'Angular · Vue · Nuxt', 'React · Next.js · TypeScript'),
    ('ENTERPRISE', 'Liferay DXP · FreeMarker', 'Reusable CMS components'),
    ('FULL STACK', 'NestJS · Laravel · SQL', 'Secure authentication'),
]
for i, (cat, primary, secondary) in enumerate(cols):
    x = 24 + i * 280
    delay = f'{-i * 0.7:.1f}s'
    beam_delay = f'{i * 1.4:.1f}s'
    expert += f'''
    <rect x="{x}" y="49" width="272" height="106" rx="11" fill="#14202f" stroke="#2d4154" stroke-width="1"/>
    <clipPath id="expClip{i}">
      <rect x="{x}" y="49" width="272" height="106" rx="11"/>
    </clipPath>
    <g clip-path="url(#expClip{i})">
      <rect x="{x}" y="49" width="90" height="2" fill="url(#glow)" class="sweep" style="animation-duration:6s;animation-delay:{beam_delay}"/>
    </g>
    <rect x="{x+14}" y="63" width="4" height="24" rx="2" fill="#5eead4" class="pulse" style="animation-delay:{delay}" filter="url(#softGlow)"/>
    <!-- Signal equalizer bars -->
    <g transform="translate({x+238}, 64)" fill="#5eead4">
      <rect x="0" y="8" width="3" height="12" rx="1.5" class="bar-1" style="animation-delay:{delay}"/>
      <rect x="6" y="4" width="3" height="16" rx="1.5" class="bar-2" style="animation-delay:{delay}"/>
      <rect x="12" y="1" width="3" height="19" rx="1.5" class="bar-3" style="animation-delay:{delay}"/>
    </g>
    '''
    expert += t(x + 26, 80, cat, 13, '#5eead4', True, 'mono')
    expert += t(x + 14, 109, primary, 17, '#f1f5f9', True)
    expert += t(x + 14, 133, secondary, 14.5, '#adc0d1')

save('expertise', 176, expert)


# ─── PROJECTS ─────────────────────────────────────────────────────────────────
projects = [
    ('emc', '01', 'SEW+ / EMC Singapore', 'ANGULAR · TYPESCRIPT',
     'Settlement, compensation, financial & penalty reports',
     'Market advisories, PDF/print and cross-browser improvements',
     'https://sewplus.emcsg.com/', '#5eead4'),
    ('ksei', '02', 'AKSes KSEI', 'VUE · NUXT · SCSS',
     'Securities ownership reporting interfaces',
     'Reusable form inputs with integrated validation',
     'https://akses.ksei.co.id/', '#38bdf8'),
    ('bri', '03', 'Bank Rakyat Indonesia', 'LIFERAY DXP · FREEMARKER',
     'Two generations of custom Liferay themes and CMS components',
     'Exchange-rate tools and financial calculator interfaces',
     'https://bri.co.id/', '#5eead4'),
    ('axa', '04', 'AXA Mandiri', 'LIFERAY DXP · SCSS',
     'Figma implementation, custom themes and CMS content',
     'Reusable fragments and enterprise module styling',
     'https://axa-mandiri.co.id/', '#38bdf8'),
    ('emma', '05', 'Emma Customer Portal', 'LIFERAY DXP',
     'Customer portal theme and responsive frontend',
     'Reusable Liferay components and Figma implementation',
     'https://axa-mandiri.co.id/web/customer', '#5eead4'),
    ('dplk', '06', 'DPLK AXA Mandiri', 'LIFERAY DXP · FRAGMENTS',
     'Pension fund website and custom themes',
     'Responsive CMS pages with reusable content fragments',
     'https://dplk.axa-mandiri.co.id/', '#38bdf8'),
    ('lamar', '07', 'Lamar', 'NUXT 4 · MARIADB · REDIS · TURNSTILE',
     'Argon2id, RFC 6238 TOTP 2FA & AES-256-GCM encryption at rest',
     'Fail-closed rate limiting, CSRF protection & session guards',
     'https://lamar.muhramdani.com/', '#5eead4'),
    ('school', '08', 'SMA PGRI Cibadak', 'NUXT · LARAVEL · MYSQL',
     'School management system: attendance, geolocation and exams',
     'Face detection, report cards and learning management',
     'https://smapgricibadak.sch.id/', '#38bdf8'),
    ('pharma', '09', 'PharmaStock', 'NEXT.JS · NESTJS · POSTGRESQL',
     'Full-stack product, REST API and database integration',
     'Containerized deployment with Docker',
     'https://pharmastock.muhramdani.com/', '#5eead4'),
]

for idx, (name, num, title, stack, d1, d2, url, accent) in enumerate(projects):
    delay = f'{-idx * 0.55:.2f}s'
    beam_delay = f'{-idx * 0.9:.2f}s'
    grad_ref = 'glow' if accent == '#5eead4' else 'glowCyan'
    b = f'''
    <!-- Staggered top light beam -->
    <rect x="0" y="1" width="160" height="2" fill="url(#{grad_ref})" class="sweep" style="animation-duration:8s;animation-delay:{beam_delay}"/>
    <!-- Subtle right ambient glow -->
    <circle cx="840" cy="40" r="90" fill="url(#orbTeal)" opacity="0.45" class="pulse-slow" style="animation-delay:{delay}"/>

    <!-- Index badge -->
    <rect x="19" y="20" width="48" height="48" rx="11" fill="#182b3d" stroke="#2f4d63" stroke-width="1.1"/>
    '''
    b += t(29, 51, num, 21, accent, True, 'mono')
    b += t(82, 39, title, 24.5, '#f2f6fa', True)
    b += t(82, 63, stack, 13.5, accent, True, 'mono')
    b += t(82, 94, d1, 16.5, '#dfe7f0')
    b += t(82, 117, d2, 15.5, '#afc1d2')

    # Animated diagonal arrow
    b += f'''
    <g class="arrow-nudge" style="animation-delay:{delay}">
      <path d="M827 23 H854 V50 M854 23 L829 48" fill="none" stroke="{accent}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" filter="url(#softGlow)"/>
    </g>

    <!-- Animated timeline rail & traveling data packet -->
    <path d="M43 78 V122" stroke="#2a4355" stroke-width="2" stroke-linecap="round"/>
    <path d="M43 78 V122" stroke="{accent}" stroke-width="2.2" stroke-linecap="round" class="rail-drop" style="animation-delay:{delay}"/>
    <circle cx="43" cy="100" r="4" class="ping" fill="none" stroke="{accent}" stroke-width="1.2" style="animation-delay:{delay}"/>
    <circle cx="43" cy="100" r="3.4" fill="{accent}"/>
    '''
    save(name, 139, b)


# ─── FOOTER ───────────────────────────────────────────────────────────────────
footer = f'''
<circle cx="440" cy="54" r="220" fill="url(#orbTeal)" opacity="0.55" class="pulse-slow"/>
<rect x="0" y="1" width="160" height="1.8" fill="url(#glow)" class="sweep"/>
'''
footer += t(24, 31, '04  /  APPROACH', 13.5, '#5eead4', True, 'mono')
footer += '<rect x="174" y="20" width="6" height="12" rx="1" fill="#5eead4" class="blink"/>'
footer += t(24, 66, 'Maintainable interfaces. Reliable systems. Secure by design.', 23.5, '#f2f7fb', True)
footer += '''
<clipPath id="footerLine">
  <rect x="24" y="86" width="832" height="3" rx="1.5"/>
</clipPath>
<rect x="24" y="86" width="832" height="3" rx="1.5" fill="#233747"/>
<g clip-path="url(#footerLine)">
  <rect x="24" y="86" width="130" height="3" rx="1.5" fill="url(#glow)" class="sweep" style="animation-duration:5.5s"/>
  <rect x="24" y="86" width="110" height="3" rx="1.5" fill="url(#glowCyan)" class="sweep-rev" style="animation-duration:6.5s"/>
</g>
<circle cx="24" cy="87.5" r="3" fill="#5eead4" class="pulse"/>
<circle cx="440" cy="87.5" r="2.5" fill="#38bdf8" class="pulse" style="animation-delay:-1s"/>
<circle cx="856" cy="87.5" r="3" fill="#5eead4" class="pulse" style="animation-delay:-2s"/>
'''
save('footer', 110, footer)


# ─── README.MD ────────────────────────────────────────────────────────────────
lines = [
    '<p align="center">',
    '  <img src="assets/hero.svg" alt="Muhamad Ramdani — Senior Frontend Engineer, Full-Stack Development and Enterprise Applications" width="100%" />',
    '</p>',
    '',
    '<p align="center">',
    '  <a href="https://muhramdani.com"><img src="https://img.shields.io/badge/Portfolio-View%20work-0e7490?style=for-the-badge&amp;labelColor=111c2b" alt="Portfolio"/></a>',
    '  <a href="https://linkedin.com/in/mrramdani"><img src="https://img.shields.io/badge/LinkedIn-Connect-0e7490?style=for-the-badge&amp;logo=linkedin&amp;logoColor=5eead4&amp;labelColor=111c2b" alt="LinkedIn"/></a>',
    '  <a href="mailto:mr.ramdani@outlook.com"><img src="https://img.shields.io/badge/Email-Get%20in%20touch-0f766e?style=for-the-badge&amp;labelColor=111c2b" alt="Email"/></a>',
    '</p>',
    '',
    'Senior Frontend Engineer with experience since 2012 delivering enterprise interfaces across banking, securities, insurance, energy, and education. I also build independent full-stack applications with secure authentication and maintainable architecture.',
    '',
    '<img src="assets/expertise.svg" width="100%" alt="Frontend, enterprise CMS and full-stack engineering skills" />',
    '',
    '## 02 / Enterprise projects',
    '',
]

for idx, (name, num, title, stack, d1, d2, url, _) in enumerate(projects):
    if idx == 6:
        lines += ['## 03 / Independent projects', '']
    lines += [
        f'<a href="{url}"><img src="assets/{name}.svg" width="100%" alt="{escape(title + " — " + stack + ". " + d1 + ". " + d2)}" /></a>',
        '',
    ]
    if name == 'lamar':
        lines += [
            '[Source code](https://github.com/mramdhani/lamar) · [Live demo](https://lamar.muhramdani.com/)',
            '',
        ]
    if name == 'pharma':
        lines += [
            '[API documentation](https://pharmastock.muhramdani.com/api/docs/)',
            '',
        ]

lines += [
    '## GitHub Activity',
    '',
    '<picture>',
    '  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mramdhani/mramdhani/output/github-contribution-grid-snake-dark.svg" />',
    '  <img alt="Animated contribution graph" src="https://raw.githubusercontent.com/mramdhani/mramdhani/output/github-contribution-grid-snake.svg" />',
    '</picture>',
    '',
    '<img src="assets/footer.svg" width="100%" alt="Maintainable interfaces, reliable systems, secure by design" />',
    '',
]

(ROOT / 'README.md').write_text('\n'.join(lines))
print(f'Generated {len(list(ASSETS.glob("*.svg")))} SVG assets and updated README.md')
