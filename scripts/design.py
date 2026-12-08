"""Self-contained SVG design system; Python standard library only.

One visual language for the whole profile: neutral greys, a single accent
colour, hairlines, HUD corner marks and slow, discreet motion.
"""
from pathlib import Path
from html import escape
import textwrap
ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets'
THEMES={
'dark':dict(bg='#0b0f15',line='#1e2937',fg='#e6edf3',muted='#8493a6',accent='#5ce1e6',dot='#1a2430',
            heat=['#151d28','#163a44','#22656f','#35979f','#5ce1e6']),
'light':dict(bg='#ffffff',line='#dbe2ea',fg='#0f1a2a',muted='#5a6879',accent='#0b7285',dot='#e3e9f0',
             heat=['#edf1f5','#c3e3e8','#82c3cd','#3d98a8','#0b7285'])}
W=820
SANS='system-ui,Segoe UI,Arial,sans-serif'
MONO='ui-monospace,SFMono-Regular,Consolas,monospace'

def txt(x,y,s,c,size=15,weight=400,anchor='start',mono=False,extra=''):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" font-family="{MONO if mono else SANS}" {extra}>{escape(str(s))}</text>'
def rect(x,y,w,h,fill,stroke='none',r=2,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'
def path(d,c,width=1,extra=''):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def circle(x,y,r,c,extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def pulse(x,y,c,r=4):
    return circle(x,y,r,c)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" class="motion"><animate attributeName="r" values="{r};{r+9}" dur="2.8s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0" dur="2.8s" repeatCount="indefinite"/></circle>'
def packet(d,c,dur=4,delay=0,r=3):
    return f'<circle r="{r}" fill="{c}" class="motion" opacity="0"><set attributeName="opacity" to="1" begin="{delay}s"/><animateMotion path="{d}" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/></circle>'
def label(t,s,right=''):
    """Small HUD caption used at the top of a panel."""
    b=rect(28,25,6,6,t['accent'],'none',0)+txt(44,32,s,t['muted'],12,600,mono=True,extra='letter-spacing="2.5"')
    if right: b+=txt(792,32,right,t['muted'],11,500,'end',True)
    return b

def svg(h,t,title,body,defs=''):
    c=t['accent']
    corners=''.join(path(d,c,1.5) for d in (f'M1 17V1H17',f'M803 1H819V17',f'M819 {h-17}V{h-1}H803',f'M17 {h-1}H1V{h-17}'))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><defs><pattern id="bgp" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{t['dot']}"/></pattern>{defs}</defs><style>.motion{{pointer-events:none}} .rise{{animation:rise .8s cubic-bezier(.2,.8,.2,1) both}} .blink{{animation:blink 1.2s step-end infinite}} .spin{{transform-box:fill-box;transform-origin:center;animation:spin 30s linear infinite}} .back{{animation-direction:reverse;animation-duration:44s}} @keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}} @keyframes blink{{50%{{opacity:0}}}} @keyframes spin{{to{{transform:rotate(360deg)}}}} @media(prefers-reduced-motion:reduce){{.motion{{display:none!important}} .rise,.blink,.spin{{animation:none!important}}}}</style>{rect(1,1,818,h-2,t['bg'],'none',0)}{rect(1,1,818,h-2,'url(#bgp)','none',0)}{body}{rect(1,1,818,h-2,'none',t['line'],0)}{corners}</svg>'''
def save(name,theme,lang,h,title,body,defs=''):
    p=ASSETS/f'{name}-{lang}-{theme}.svg'; p.parent.mkdir(exist_ok=True); p.write_text(svg(h,THEMES[theme],title,body,defs),encoding='utf-8')

# ---------------------------------------------------------------- header
def header(t,es):
    a=t['accent']
    b=txt(44,60,'BACKEND DEVELOPER',a,13,600,mono=True,extra='letter-spacing="6"')
    b+=f'<text x="41" y="124" font-size="52" font-family="{SANS}" fill="{t["fg"]}" letter-spacing="-1" class="rise"><tspan font-weight="300">Andrés </tspan><tspan font-weight="700">Bohórquez</tspan></text>'
    b+=txt(44,162,'C#  /  .NET  /  APIs REST  /  RabbitMQ  /  SQL Server' if es else 'C#  /  .NET  /  REST APIs  /  RabbitMQ  /  SQL Server',t['muted'],14,500,mono=True,extra='xml:space="preserve"')
    b+=path('M44 188H520',t['line'])+path('M44 188H104',a,2)
    b+=pulse(49,218,a,3.5)+txt(66,223,('Abierto a oportunidades' if es else 'Open to opportunities')+'  ·  Bogotá, CO',t['fg'],13,500,mono=True,extra='xml:space="preserve"')
    cx,cy=682,130
    b+=circle(cx,cy,92,'none',f'stroke="{t["line"]}"')
    b+=circle(cx,cy,92,'none',f'stroke="{a}" stroke-width="1.5" stroke-dasharray="70 508" class="spin"')
    b+=circle(cx,cy,72,'none',f'stroke="{t["muted"]}" stroke-opacity=".5" stroke-dasharray="2 8" class="spin back"')
    b+=circle(cx,cy,52,'none',f'stroke="{a}" stroke-opacity=".6" stroke-dasharray="110 53" class="spin"')
    b+=path(f'M{cx} {cy-32}L{cx+28} {cy-16}V{cy+16}L{cx} {cy+32}L{cx-28} {cy+16}V{cy-16}Z',a,1.5)
    b+=txt(cx,cy+7,'AB',t['fg'],20,700,'middle',True)
    return b

# ---------------------------------------------------------------- stack
def stack(t,es):
    b=label(t,'STACK')
    groups=[('Backend',['C#','.NET','Java','Python · Flask','PHP · Laravel']),
            ('Datos' if es else 'Data',['SQL Server','MySQL','RabbitMQ','APIs REST' if es else 'REST APIs']),
            ('DevOps',['PowerShell','Azure DevOps','Git','Docker','n8n']),
            ('Web · QA',['Angular','React','JavaScript','HTML · CSS','Selenium'])]
    for i,(name,items) in enumerate(groups):
        x=28+i*196
        g=txt(x,76,name,t['fg'],17,600)+path(f'M{x} 90H{x+172}',t['line'])+path(f'M{x} 90H{x+28}',t['accent'],2)
        for j,item in enumerate(items): g+=txt(x,119+j*27,item,t['muted'],14,500,mono=True)
        b+=f'<g class="rise" style="animation-delay:{i*.15:.2f}s">{g}</g>'
    return b

# ---------------------------------------------------------------- pipeline
def pipeline(t,es):
    a=t['accent']
    b=label(t,'FACTURACIÓN ELECTRÓNICA' if es else 'ELECTRONIC INVOICING','esquema conceptual' if es else 'conceptual flow')
    nodes=[('SQL Server','Procedures'),('DTO','Mapeo' if es else 'Mapping'),('UBL 2.1','XML / JSON'),('RabbitMQ','Queue'),('.NET Worker','Async'),('Estupendo','REST API')]
    xs=[80+i*132 for i in range(6)]
    d=f'M{xs[0]} 92H{xs[-1]}'
    b+=path(d,t['line'],1.5)+packet(d,a,6,0)+packet(d,a,6,2)+packet(d,a,6,4)
    for i,(x,(name,sub)) in enumerate(zip(xs,nodes)):
        b+=path(f'M{x} 76L{x+16} 92L{x} 108L{x-16} 92Z',a,1.5,f'style="fill:{t["bg"]}"')
        b+=txt(x,96,i+1,t['fg'],11,600,'middle',True)
        b+=txt(x,138,name,t['fg'],14,600,'middle')+txt(x,157,sub,t['muted'],11,500,'middle',True)
    b+=txt(410,196,'validación  ·  estados  ·  excepciones  ·  reintentos' if es else 'validation  ·  status  ·  exceptions  ·  retries',t['muted'],12,500,'middle',True,'xml:space="preserve"')
    return b

# ---------------------------------------------------------------- project rows
CARD_H=136
PROJECTS=[
 dict(key='proj1',repo='Tienda_Tecnologia_Monolitica',color='blue',visual='monolith',
      title=('Tienda tecnológica con Flask y Jinja2','Tech store with Flask and Jinja2'),
      badge=('Monolito','Monolith'),date=('Mar 2026','Mar 2026'),
      desc=('Una sola app Flask con plantillas Jinja2: CRUD, carga de imágenes, control dinámico de stock e interfaz responsive con Bootstrap 5.',
            'A single Flask app with Jinja2 templates: CRUD, image upload, dynamic stock control and a responsive Bootstrap 5 interface.'),
      chips=['Flask','Jinja2','Bootstrap 5','SQLite']),
 dict(key='proj2',repo='Tienda_Tecnologia_Microservicios',color='purple',visual='split',
      title=('Tienda tecnológica con React y Flask','Tech store with React and Flask'),
      badge=('Frontend y API separados','Separated frontend and API'),date=('Mar 2026','Mar 2026'),
      desc=('Frontend React y API REST en Flask comunicados por HTTP, con carga de imágenes y arquitectura por capas (modelos, controladores, rutas).',
            'React frontend and Flask REST API communicating over HTTP, with image upload and a layered architecture (models, controllers, routes).'),
      chips=['React','Flask','SQLAlchemy','SQLite','REST','Bootstrap']),
 dict(key='proj3',repo='Api-Rest-Laravel-Docker',color='pink',visual='docker',
      title=('API REST con Laravel y Docker','REST API with Laravel and Docker'),
      badge=None,date=('Abr 2026','Apr 2026'),
      desc=('API REST (v1) para el CRUD de productos con Laravel y MySQL, orquestada con Docker Compose junto a phpMyAdmin, con red interna aislada y datos persistentes.',
            'Product CRUD REST API (v1) built with Laravel and MySQL, orchestrated with Docker Compose alongside phpMyAdmin, with an isolated internal network and persistent data.'),
      chips=['Laravel','PHP','MySQL','Docker Compose','Apache']),
 dict(key='proj4',repo='Sistema-Generacion-Tokens-Acceso',color='green',visual='token',
      title=('Sistema de acceso con tokens','Token-based access system'),
      badge=None,date=('Oct 2023','Oct 2023'),
      desc=('Inicio de sesión con tokens, recuperación de contraseña y gestión de usuarios, con Web Components (Lit) y Vite.',
            'Token login, password recovery and user management, built with Web Components (Lit) and Vite.'),
      chips=['Lit','Web Components','JavaScript','Vite']),
 dict(key='proj5',repo='Proyectos-JS',color='orange',visual='tiles',
      title=('Catálogo de mini proyectos en JavaScript','JavaScript mini projects catalog'),
      badge=None,date=('Nov 2023','Nov 2023'),
      desc=('14 aplicaciones pequeñas en HTML, CSS y JavaScript puro: calculadora, relojes analógico y digital, cronómetro, menús, cuenta regresiva de Navidad y más.',
            '14 small apps in plain HTML, CSS and JavaScript: calculator, analog and digital clocks, stopwatch, menus, a Christmas countdown and more.'),
      chips=['HTML','CSS','JavaScript']),
]

def project_card(p,t,es):
    i=0 if es else 1;a=t['accent']
    b=txt(28,44,p['key'][-1].zfill(2),a,14,600,mono=True)+path('M72 24V112',t['line'])
    b+=txt(92,44,p['title'][i],t['fg'],19,600)
    for j,line in enumerate(textwrap.wrap(p['desc'][i],88)[:3]):
        b+=txt(92,69+j*18,line,t['muted'],13,400)
    b+=txt(92,122,'  /  '.join(p['chips']),a,11,500,mono=True,extra='xml:space="preserve"')
    b+=txt(792,44,p['date'][i],t['muted'],11,500,'end',True)
    b+=path('M774 122L788 108M776 108H788V120',a,1.5)
    return b

# ---------------------------------------------------------------- footer
def footer(t,es):
    d='M28 30H792'
    b=path(d,t['line'])+packet(d,t['accent'],7)
    b+=txt(410,64,'Gracias por visitar mi perfil' if es else 'Thanks for visiting my profile',t['fg'],16,300,'middle')
    b+=txt(410,86,'@ANDRES3105',t['muted'],11,500,'middle',True,'letter-spacing="4"')
    return b

def generate():
    for lang in ['es','en']:
      es=lang=='es'
      for theme,t in THEMES.items():
        save('header',theme,lang,260,'Andrés Bohórquez — Backend Developer',header(t,es))
        save('stack',theme,lang,252,'Technologies grouped by specialty',stack(t,es))
        save('pipeline',theme,lang,218,'Conceptual electronic invoicing flow',pipeline(t,es))
        for p in PROJECTS:
            save(p['key'],theme,lang,CARD_H,p['title'][0 if es else 1],project_card(p,t,es))
        save('footer',theme,lang,106,'Profile footer',footer(t,es))
if __name__=='__main__': generate()
