from pathlib import Path
from html import escape
P=Path(__file__).parent/'assets'
P.mkdir(exist_ok=True)
W=880
def base(h,body,extra=''):
 return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img">
 <defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#101c2a"/><stop offset="1" stop-color="#10151f"/></linearGradient>
 <linearGradient id="glow"><stop stop-color="#5eead4" stop-opacity="0"/><stop offset=".5" stop-color="#5eead4"/><stop offset="1" stop-color="#5eead4" stop-opacity="0"/></linearGradient></defs>
 <style>text{{font-family:Arial,Helvetica,sans-serif}}.mono{{font-family:monospace;letter-spacing:1px}}.pulse{{animation:pulse 4s ease-in-out infinite}}.trace{{stroke-dasharray:6 420;animation:trace 7s linear infinite}}.sweep{{animation:sweep 8s linear infinite}}@keyframes pulse{{0%,100%{{opacity:.4}}50%{{opacity:1}}}}@keyframes trace{{to{{stroke-dashoffset:-426}}}}@keyframes sweep{{0%{{transform:translateX(-180px)}}100%{{transform:translateX(1000px)}}}}@media(prefers-reduced-motion:reduce){{.pulse,.trace,.sweep{{animation:none}}}}{extra}</style>
 <rect x="1" y="1" width="{W-2}" height="{h-2}" rx="14" fill="url(#bg)" stroke="#2c3b4c"/>
 {body}
 </svg>'''
def t(x,y,s,size=16,color='#c2cfdd',bold=False,cls=''):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}" class="{cls}">{escape(s)}</text>'
def save(name,h,b):
 (P/f'{name}.svg').write_text(base(h,b))
grid=''.join(f'<path d="M{x} 20V236" stroke="#294054" opacity=".35"/>' for x in range(570,851,32))+''.join(f'<path d="M550 {y}H850" stroke="#294054" opacity=".35"/>' for y in range(30,237,32))
hero=grid+'''<path d="M580 200H630V136H690V78H740V136H810V39" fill="none" stroke="#3b5665" stroke-width="2"/>
<path class="trace" d="M580 200H630V136H690V78H740V136H810V39" fill="none" stroke="#5eead4" stroke-width="4" stroke-linecap="round"/>
<g fill="#5eead4"><circle cx="630" cy="136" r="5" class="pulse"/><circle cx="690" cy="78" r="5"/><circle cx="740" cy="136" r="5" class="pulse"/><circle cx="810" cy="39" r="5"/></g>
<rect x="24" y="25" width="7" height="24" rx="3" fill="#5eead4"/>
'''
hero+=t(42,42,'MR / ENGINEERING PROFILE',14,'#5eead4',True,'mono')
hero+=t(24,104,'Muhamad Ramdani',46,'#f2f6fa',True)
hero+=t(26,141,'SENIOR FRONTEND ENGINEER',20,'#5eead4',True)
hero+=t(26,167,'Full-Stack Development  /  Enterprise Applications',17,'#c2cfdd')
hero+=t(26,218,'SINCE 2012',14,'#e5edf5',True,'mono')+t(180,218,'BOGOR, ID',14,'#b2c4d4',False,'mono')
hero+='<circle cx="327" cy="213" r="5" fill="#5eead4" class="pulse"/>'+t(342,218,'OPEN TO OPPORTUNITIES',13,'#5eead4',False,'mono')
hero+='<path d="M24 190H520" stroke="#324557"/>'
save('hero',248,hero)

expert=t(24,32,'01  /  ENGINEERING FOCUS',14,'#5eead4',True,'mono')
cols=[('FRONTEND','Angular · Vue · Nuxt','React · Next.js · TypeScript'),('ENTERPRISE','Liferay DXP · FreeMarker','Reusable CMS components'),('FULL STACK','NestJS · Laravel · SQL','Secure authentication')]
for i,(a,b,c) in enumerate(cols):
 x=24+i*280
 expert+=f'<rect x="{x}" y="49" width="272" height="104" rx="10" fill="#172332" stroke="#344658"/><rect x="{x+12}" y="62" width="4" height="26" rx="2" fill="#5eead4" class="pulse"/>'
 expert+=t(x+24,79,a,14,'#5eead4',True,'mono')+t(x+14,107,b,17,'#f1f5f9',True)+t(x+14,130,c,15,'#bac9d6')
save('expertise',176,expert)

projects=[
('emc','01','SEW+ / EMC Singapore','ANGULAR · TYPESCRIPT','Settlement, compensation, financial & penalty reports','Market advisories, PDF/print and cross-browser improvements','https://sewplus.emcsg.com/'),
('ksei','02','AKSes KSEI','VUE · NUXT · SCSS','Securities ownership reporting interfaces','Reusable form inputs with integrated validation','https://akses.ksei.co.id/'),
('bri','03','Bank Rakyat Indonesia','LIFERAY DXP · FREEMARKER','Two generations of custom Liferay themes and CMS components','Exchange-rate tools and financial calculator interfaces','https://bri.co.id/'),
('axa','04','AXA Mandiri','LIFERAY DXP · SCSS','Figma implementation, custom themes and CMS content','Reusable fragments and enterprise module styling','https://axa-mandiri.co.id/'),
('emma','05','Emma Customer Portal','LIFERAY DXP','Customer portal theme and responsive frontend','Reusable Liferay components and Figma implementation','https://axa-mandiri.co.id/web/customer'),
('dplk','06','DPLK AXA Mandiri','LIFERAY DXP · FRAGMENTS','Pension fund website and custom themes','Responsive CMS pages with reusable content fragments','https://dplk.axa-mandiri.co.id/'),
('lamar','07','Lamar','NUXT · REDIS · TURNSTILE','Argon2id, TOTP 2FA, AES-256-GCM encryption','Rate limiting, CSRF protection and route guards','https://lamar.muhramdani.com/'),
('school','08','SMA PGRI Cibadak','NUXT · LARAVEL · MYSQL','School management system: attendance, geolocation and exams','Face detection, report cards and learning management','https://smapgricibadak.sch.id/'),
('pharma','09','PharmaStock','NEXT.JS · NESTJS · POSTGRESQL','Full-stack product, REST API and database integration','Containerized deployment with Docker','https://pharmastock.muhramdani.com/')]
for name,n,title,stack,d1,d2,url in projects:
 b=f'<rect x="19" y="20" width="47" height="47" rx="10" fill="#203545" stroke="#345368"/>'+t(29,50,n,22,'#5eead4',True,'mono')
 b+=t(81,36,title,25,'#f2f6fa',True)+t(81,63,stack,14,'#5eead4',True,'mono')
 b+=t(81,94,d1,17,'#e1e8f0')+t(81,117,d2,16,'#b8c8d6')
 b+='<path d="M827 23H856V52M856 23L831 48" fill="none" stroke="#5eead4" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M24 83V121" stroke="#395263" stroke-width="2"/><circle cx="24" cy="108" r="4" fill="#5eead4" class="pulse"/>'
 save(name,139,b)
footer=t(24,31,'04  /  APPROACH',14,'#5eead4',True,'mono')+t(24,65,'Maintainable interfaces. Reliable systems. Secure by design.',24,'#f1f5f9',True)
footer+='<rect x="24" y="84" width="832" height="3" rx="2" fill="#2d4352"/><rect x="24" y="84" width="90" height="3" rx="2" fill="url(#glow)" class="sweep"/>'
# no moving shape outside canvas, clip sweep
footer=footer.replace('<rect x="24" y="84" width="90"','<clipPath id="line"><rect x="24" y="84" width="832" height="3"/></clipPath><g clip-path="url(#line)"><rect x="24" y="84" width="90"').replace('class="sweep"/>','class="sweep"/></g>')
save('footer',108,footer)

lines=['<p align="center">','  <img src="assets/hero.svg" alt="Muhamad Ramdani — Senior Frontend Engineer, Full-Stack Development and Enterprise Applications" width="100%" />','</p>','','<p align="center">','  <a href="https://muhramdani.com"><img src="https://img.shields.io/badge/Portfolio-View%20work-155e75?style=for-the-badge" alt="Portfolio"/></a>','  <a href="https://linkedin.com/in/mrramdani"><img src="https://img.shields.io/badge/LinkedIn-Connect-155e75?style=for-the-badge&amp;logo=linkedin" alt="LinkedIn"/></a>','  <a href="mailto:mr.ramdani@outlook.com"><img src="https://img.shields.io/badge/Email-Get%20in%20touch-155e75?style=for-the-badge" alt="Email"/></a>','</p>','','Senior Frontend Engineer with experience since 2012 delivering enterprise interfaces across banking, securities, insurance, energy, and education. I also build independent full-stack applications with secure authentication and maintainable architecture.','','<img src="assets/expertise.svg" width="100%" alt="Frontend, enterprise CMS and full-stack engineering skills" />','','## 02 / Enterprise projects','']
for idx,(name,n,title,stack,d1,d2,url) in enumerate(projects):
 if idx==6:
  lines+=['## 03 / Independent projects','']
 lines += [f'<a href="{url}"><img src="assets/{name}.svg" width="100%" alt="{escape(title+" — "+stack+". "+d1+". "+d2)}" /></a>','']
 if name=='lamar': lines+=['[Source code](https://github.com/mramdhani/lamar) · [Live demo](https://lamar.muhramdani.com/)','']
 if name=='pharma': lines+=['[API documentation](https://pharmastock.muhramdani.com/api/docs/)','']
lines+=['## GitHub Activity','','<picture>','  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mramdhani/mramdhani/output/github-contribution-grid-snake-dark.svg" />','  <img alt="Animated contribution graph" src="https://raw.githubusercontent.com/mramdhani/mramdhani/output/github-contribution-grid-snake.svg" />','</picture>','','<img src="assets/footer.svg" width="100%" alt="Maintainable interfaces, reliable systems, secure by design" />','']
(Path(__file__).parent/'README.md').write_text('\n'.join(lines))
