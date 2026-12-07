"""Self-contained SVG design system; Python standard library only.

Each graphic has its own visual language (orbit header, kanban stack,
circuit pipeline, topology, device mockup, spreadsheet, etc.) so the
profile does not repeat the same card template over and over.
"""
from pathlib import Path
from html import escape
import math
ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets'
THEMES={
'dark':dict(bg='#0d1117',panel='#161e2a',line='#303c50',fg='#f0f6fc',muted='#a5b4c8',blue='#65b5ff',purple='#b9a1ff',green='#56d88a',orange='#ffad71',pink='#ff8fac',grid='#263449',heat=['#1b2838','#164c48','#13766c','#15988a','#59dfbd']),
'light':dict(bg='#f6f8fc',panel='#ffffff',line='#d2dce9',fg='#18263c',muted='#52637a',blue='#0969da',purple='#7042bd',green='#187747',orange='#a64d0b',pink='#ae3463',grid='#dce5ef',heat=['#e0e8f0','#c1e9dd','#75c9b2','#29977c','#16654f'])}
W=820
SANS='system-ui,Segoe UI,Arial,sans-serif'
MONO='ui-monospace,Consolas,monospace'

def txt(x,y,s,c,size=18,weight=400,anchor='start',mono=False,extra=''):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" font-family="{MONO if mono else SANS}" {extra}>{escape(str(s))}</text>'
def rect(x,y,w,h,fill,stroke='none',r=12,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'
def path(d,c,width=1.5,extra=''):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def circle(x,y,r,c,extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def poly(pts,fill,stroke='none',extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="{fill}" stroke="{stroke}" {extra}/>'
def packet(d,c,dur=3,delay=0,r=4):
    return f'<circle r="{r}" fill="{c}" class="motion"><animateMotion path="{d}" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/></circle>'
def pulse(x,y,c,r=5):
    return circle(x,y,r,c)+f'<circle cx="{x}" cy="{y}" r="{r+1}" fill="none" stroke="{c}" class="motion"><animate attributeName="r" values="{r+1};{r+8};{r+1}" dur="2.8s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0;.7" dur="2.8s" repeatCount="indefinite"/></circle>'
def mix(a,b,k):
    """Blend hex colour a toward b by k (0..1)."""
    a=[int(a[i:i+2],16) for i in (1,3,5)];b=[int(b[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join(f'{round(x+(y-x)*k):02x}' for x,y in zip(a,b))
def wave(y,amp,period,width,c,opacity,dur,reverse=False,fill_to=None):
    """Seamless horizontal wave, translated by one period block for looping."""
    half=period/2;n=int((width+W)/half)+2
    d=f'M0 {y} q{half/2} {-amp} {half} 0'+f' t{half} 0'*(n-1)
    if fill_to is not None: d+=f' V{fill_to} H0 Z'
    shift=-(W//period)*period if not reverse else 0
    start=0 if not reverse else -(W//period)*period
    end=shift if not reverse else 0
    f=c if fill_to is not None else 'none'
    s='none' if fill_to is not None else c
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="1.5" opacity="{opacity}"><animateTransform attributeName="transform" type="translate" from="{start} 0" to="{end} 0" dur="{dur}s" repeatCount="indefinite"/></path>'

BG={'grid','dots','plain','glow','lines'}
def svg(h,t,title,body,bg='grid',defs=''):
    pattern={'grid':f'<pattern id="bgp" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" stroke="{t["grid"]}" stroke-width="1" fill="none"/></pattern>',
             'dots':f'<pattern id="bgp" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{t["grid"]}"/></pattern>',
             'lines':f'<pattern id="bgp" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><path d="M0 0V14" stroke="{t["grid"]}" stroke-width="1"/></pattern>'}.get(bg,'')
    layer=f'<rect width="820" height="{h}" fill="url(#bgp)" opacity=".55"/>' if pattern else ''
    glow=f'<radialGradient id="glow" cx="78%" cy="40%" r="60%"><stop stop-color="{t["purple"]}" stop-opacity=".22"/><stop offset=".55" stop-color="{t["blue"]}" stop-opacity=".07"/><stop offset="1" stop-color="{t["bg"]}" stop-opacity="0"/></radialGradient>'
    glowrect=f'<rect width="820" height="{h}" fill="url(#glow)"/>' if bg in ('glow','plain') else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><defs>{pattern}{glow}<linearGradient id="ink" x1="0" y1="0" x2="1" y2="0"><stop stop-color="{t['blue']}"/><stop offset=".55" stop-color="{t['purple']}"/><stop offset="1" stop-color="{t['pink']}"/></linearGradient><clipPath id="frame"><rect x="1" y="1" width="818" height="{h-2}" rx="16"/></clipPath>{defs}</defs><style>.motion{{pointer-events:none}} .cursor{{animation:blink 1.3s step-end infinite}} .reveal{{animation:reveal .6s ease-out both}} .rise{{animation:rise .7s cubic-bezier(.2,.8,.2,1) both}} .spin{{transform-box:fill-box;transform-origin:center;animation:spin 9s linear infinite}} @keyframes reveal{{from{{opacity:0}}to{{opacity:1}}}} @keyframes rise{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}} @keyframes blink{{50%{{opacity:0}}}} @keyframes spin{{to{{transform:rotate(360deg)}}}} @media(prefers-reduced-motion:reduce){{.motion{{display:none!important}} .cursor,.reveal,.rise,.spin{{animation:none!important;opacity:1!important}}}}</style><g clip-path="url(#frame)">{rect(1,1,818,h-2,t['bg'],'none',16)}{layer}{glowrect}{body}</g>{rect(1,1,818,h-2,'none',t['line'],16)}</svg>'''
def save(name,theme,lang,h,title,body,bg='grid',defs=''):
    p=ASSETS/f'{name}-{lang}-{theme}.svg'; p.parent.mkdir(exist_ok=True); p.write_text(svg(h,THEMES[theme],title,body,bg,defs),encoding='utf-8')
def tag(x,y,w,label,t,c):
    return rect(x,y,w,32,t['panel'],t['line'],8)+circle(x+13,y+16,3,c)+txt(x+24,y+21,label,t['fg'],13,600,mono=True)
def section(t,num,label):
    return txt(28,33,num,t['blue'],13,700,mono=True)+txt(70,33,label,t['muted'],13,600,mono=True)+path('M28 46H792',t['line'])
def chip(x,y,label,t,c):
    """Small pill label with a coloured outline, returns (svg, width)."""
    w=len(label)*7.6+22
    return rect(x,y,w,24,mix(t['bg'],c,.12),c,12,'stroke-opacity=".55"')+txt(x+w/2,y+16.5,label,c,12,600,'middle',True),w

# ---------------------------------------------------------------- header
def header(t,es):
    b=''
    # orbit system on the right
    cx,cy=650,152
    for r,dash,dur,c,label_r in [(118,'2 7',40,t['line'],None),(86,'4 6',26,t['line'],None),(54,'none',18,t['line'],None)]:
        b+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="1.2" stroke-dasharray="{dash}"/>'
    orbs=[(54,0,t['blue'],7,'C#'),(54,180,t['purple'],7,'.NET 8'),(86,60,t['orange'],12,'RabbitMQ'),(86,250,t['green'],12,'SQL Server'),(118,130,t['pink'],18,'REST'),(118,320,t['blue'],18,'PowerShell')]
    for r,a0,c,dur,label in orbs:
        x=cx+r*math.cos(math.radians(a0));y=cy+r*math.sin(math.radians(a0))
        b+=f'<g><circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{c}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{c}" opacity=".18"/><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="{dur*3}s" repeatCount="indefinite"/></g>'
    b+=circle(cx,cy,32,t['panel'],f'stroke="{t["purple"]}" stroke-width="1.5"')+circle(cx,cy,40,'none',f'stroke="url(#ink)" stroke-width="1" opacity=".6"')
    b+=txt(cx,cy+6,'</>',t['purple'],17,700,'middle',True)
    # left column
    b+=txt(44,70,'<BackendDeveloper />' if not es else '<DesarrolladorBackend />',t['blue'],15,600,mono=True,extra='class="reveal"')
    b+=txt(42,132,'Andrés',t['fg'],56,800,extra='class="rise" letter-spacing="-1"')
    b+=f'<text x="42" y="190" font-size="56" font-weight="800" font-family="{SANS}" fill="url(#ink)" letter-spacing="-1" class="rise" style="animation-delay:.12s">Bohórquez</text>'
    b+=txt(44,224,'C# · .NET · APIs REST · RabbitMQ · SQL Server' if es else 'C# · .NET · REST APIs · RabbitMQ · SQL Server',t['muted'],15,500,mono=True,extra='class="reveal" style="animation-delay:.3s"')
    w=212 if es else 194
    b+=rect(42,244,w,32,mix(t['bg'],t['green'],.14),t['green'],16,'stroke-opacity=".5"')+pulse(60,260,t['green'],4)+txt(74,265,'Abierto a oportunidades' if es else 'Open to opportunities',t['green'],13,700)
    b+=txt(42+w+16,265,'Bogotá, CO',t['muted'],13,600,mono=True)
    b+=wave(296,5,164,W,t['purple'],.35,12)+wave(300,4,205,W,t['blue'],.35,16,True)
    return b

# ---------------------------------------------------------------- terminal
def terminal(t,es):
    b=rect(19,18,782,250,t['panel'],t['line'],12)+rect(19,18,782,40,mix(t['panel'],t['line'],.35),'none',12)+rect(19,46,782,12,mix(t['panel'],t['line'],.35),'none',0)+path('M19 58H801',t['line'])
    for i,c in enumerate([t['pink'],t['orange'],t['green']]): b+=circle(39+i*18,38,5.5,c)
    b+=txt(410,43,'andres@backend: ~/perfil' if es else 'andres@backend: ~/profile',t['muted'],13,600,'middle',True)
    b+=txt(785,43,'bash',t['muted'],12,500,'end',True)
    lines=[[('➜ ',t['green']),('~ ',t['blue']),('dotnet run --profile',t['fg'])],
           [('  name    ',t['muted']),('"Andrés Bohórquez"',t['orange'])],
           [('  role    ',t['muted']),('"Backend Developer · C# / .NET"' ,t['orange'])],
           [('  stack   ',t['muted']),('[SQL Server, RabbitMQ, REST, PowerShell]',t['purple'])],
           [('  status  ',t['muted']),('✔ ',t['green']),('Abierto a oportunidades' if es else 'Open to opportunities',t['green'])],
           [('➜ ',t['green']),('~ ',t['blue']),('git commit -m ',t['fg']),('"seguir aprendiendo"' if es else '"keep learning"',t['orange'])]]
    for i,parts in enumerate(lines):
        y=88+i*27
        inner=''.join(f'<tspan fill="{c}">{escape(s)}</tspan>' for s,c in parts)
        b+=f'<text x="40" y="{y}" font-size="16" font-weight="500" font-family="{MONO}" xml:space="preserve" class="reveal" style="animation-delay:{i*.5}s">{inner}</text>'
    b+=rect(40,239,10,17,t['green'],'none',1,'class="cursor"')
    return b

# ---------------------------------------------------------------- stack (kanban columns)
def stack(t,es):
    b=section(t,'02 /','STACK TÉCNICO' if es else 'TECH STACK')
    groups=[('Backend','{ }',['C#','.NET','Java','Python · Flask','PHP · Laravel'],t['purple']),
            ('Datos · Mensajería' if es else 'Data · Messaging','≡',['SQL Server','MySQL','RabbitMQ','APIs REST' if es else 'REST APIs'],t['blue']),
            ('Automatización · DevOps' if es else 'Automation · DevOps','⟳',['PowerShell','Azure DevOps','Git','Docker','n8n'],t['green']),
            ('Testing · Frontend','◇',['Selenium','React','Angular','JavaScript','HTML · CSS'],t['orange'])]
    cw=(764-3*14)/4
    for i,(label,icon,items,c) in enumerate(groups):
        x=28+i*(cw+14);y=66
        g=rect(x,y,cw,262,t['panel'],t['line'],14)+rect(x,y,cw,5,c,'none',2)
        g+=rect(x+14,y+20,34,34,mix(t['panel'],c,.18),'none',9)+txt(x+31,y+43,icon,c,17,700,'middle',True)
        g+=txt(x+58,y+34,label.split(' · ')[0],t['fg'],14,700)
        g+=txt(x+58,y+50,(label.split(' · ')[1] if ' · ' in label else ('Servicios' if es else 'Services')),t['muted'],11,600,mono=True)
        for j,item in enumerate(items):
            yy=y+72+j*36
            g+=f'<g class="rise" style="animation-delay:{i*.15+j*.08:.2f}s">'+rect(x+12,yy,cw-24,28,mix(t['bg'],c,.06),'none',7)+rect(x+12,yy,3,28,c,'none',1.5)+txt(x+26,yy+19,item,t['fg'],13,600,mono=True)+'</g>'
        b+=g
    return b

# ---------------------------------------------------------------- pipeline (circuit)
def pipeline(t,es):
    b=section(t,'03 /','FACTURACIÓN ELECTRÓNICA · ESQUEMA CONCEPTUAL' if es else 'ELECTRONIC INVOICING · CONCEPTUAL FLOW')
    nodes=[('SQL','SQL Server','Stored procedures',t['blue']),('DTO','DTO','Mapeo' if es else 'Mapping',t['purple']),('XML','UBL 2.1','XML / JSON',t['blue']),
           ('MQ','RabbitMQ','Message queue',t['orange']),('⚙','.NET Worker','Async',t['purple']),('API','Estupendo','REST API',t['green'])]
    pos=[(130,112),(410,112),(690,112),(690,262),(410,262),(130,262)]
    track='M130 112 H690 C778 112 778 262 690 262 H130'
    b+=path(track,t['line'],10,'opacity=".45"')+path(track,t['grid'],2,'stroke-dasharray="1 9"')
    for k,c in enumerate([t['blue'],t['purple'],t['orange'],t['green']]):
        b+=packet(track,c,8,k*2,5)
    for (x,y),(glyph,title,sub,c) in zip(pos,nodes):
        b+=circle(x,y,38,t['bg'])+circle(x,y,34,mix(t['panel'],c,.14),f'stroke="{c}" stroke-width="2"')
        b+=f'<circle cx="{x}" cy="{y}" r="42" fill="none" stroke="{c}" stroke-width="1" stroke-dasharray="3 6" class="spin" opacity=".7"/>'
        b+=txt(x,y+6,glyph,c,17 if len(glyph)<3 else 15,800,'middle',True)
        ly=y+60 if y<200 else y+60
        b+=txt(x+(0),ly,title,t['fg'],15,700,'middle')+txt(x,ly+17,sub,t['muted'],12,500,'middle',True)
    b+=txt(410,214,'⇢ procesamiento asíncrono ⇢' if es else '⇢ asynchronous processing ⇢',t['muted'],12,600,'middle',True)
    b+=txt(410,370,'validación · estados · excepciones · reintentos' if es else 'validation · status tracking · exceptions · retries',t['muted'],13,500,'middle',True)
    return b

# ---------------------------------------------------------------- project cards
import textwrap
CARD_H=222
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

def _node(x,y,w,h,label,t,c,sub=None):
    b=rect(x,y,w,h,mix(t['panel'],c,.14),c,8,'stroke-opacity=".7"')
    if sub: return b+txt(x+w/2,y+h/2-1,label,t['fg'],12,700,'middle',True)+txt(x+w/2,y+h/2+13,sub,t['muted'],10,600,'middle',True)
    return b+txt(x+w/2,y+h/2+4,label,t['fg'],12,700,'middle',True)

def project_visual(kind,t,c,es,ox,oy,w,h):
    b=rect(ox,oy,w,h,t['panel'],t['line'],12)
    if kind=='monolith':
        for i,lab in enumerate(['Jinja2 · templates','Flask · routes','SQLite · data']):
            b+=_node(ox+24,oy+14+i*40,w-48,32,lab,t,c,None)
        for i in range(2): b+=path(f'M{ox+w/2} {oy+46+i*40}V{oy+54+i*40}',c,2)
    elif kind=='split':
        b+=_node(ox+10,oy+36,66,46,'React',t,c,'UI')+_node(ox+w-76,oy+36,66,46,'Flask',t,t['blue'],'API')
        req=f'M{ox+76} {oy+50}H{ox+w-76}';res=f'M{ox+w-76} {oy+70}H{ox+76}'
        b+=path(req,t['line'],2)+path(res,t['line'],2,'stroke-dasharray="4 4"')+packet(req,t['blue'],2,0,3)+packet(res,t['green'],2,1,3)
        b+=txt(ox+w/2,oy+44,'GET',t['blue'],10,700,'middle',True)+txt(ox+w/2,oy+86,'JSON',t['green'],10,700,'middle',True)
        b+=txt(ox+w/2,oy+h-26,'models · controllers',t['muted'],10,600,'middle',True)+txt(ox+w/2,oy+h-12,'routes',t['muted'],10,600,'middle',True)
    elif kind=='docker':
        b+=rect(ox+10,oy+12,w-20,h-34,'none',t['blue'],10,'stroke-dasharray="5 4" stroke-opacity=".7"')
        for i,lab in enumerate(['laravel','mysql','phpmyadmin']):
            y=oy+22+i*30
            b+=rect(ox+24,y,w-48,22,mix(t['panel'],c,.12),t['line'],6)+rect(ox+24,y,3,22,c,'none',1.5)+txt(ox+36,y+15,lab,t['fg'],11,600,'start',True)+pulse(ox+w-34,y+11,t['green'],3)
        b+=txt(ox+w-16,oy+h-6,'docker-compose',t['blue'],10,700,'end',True)
    elif kind=='token':
        y=oy+h/2-8
        xs=[ox+30,ox+w/2,ox+w-30]
        for x,lab in zip(xs,['login','token','acceso' if es else 'access']):
            b+=circle(x,y,22,mix(t['panel'],c,.16),f'stroke="{c}" stroke-width="1.5"')+txt(x,y+4,lab,t['fg'],10,700,'middle',True)
        for a,bb in [(xs[0]+22,xs[1]-22),(xs[1]+22,xs[2]-22)]:
            d=f'M{a} {y}H{bb}';b+=path(d,t['line'],2)+packet(d,c,1.8,0,3)
        b+=txt(ox+w/2,oy+h-20,'eyJhbGciOi…',t['muted'],10,600,'middle',True)
    else:
        n=0
        for r in range(2):
            for k in range(7):
                x=ox+9+k*28;y=oy+22+r*30
                b+=f'<rect x="{x}" y="{y}" width="24" height="24" rx="6" fill="{mix(t["panel"],c,.18)}" stroke="{c}" stroke-opacity=".5"><animate attributeName="opacity" values=".35;1;.35" dur="3.2s" begin="{n*.22:.2f}s" repeatCount="indefinite"/></rect>'
                n+=1
        b+=txt(ox+w/2,oy+h-24,'14 mini apps' if not es else '14 mini apps',t['muted'],11,700,'middle',True)+txt(ox+w/2,oy+h-9,'HTML · CSS · JS',t['muted'],10,600,'middle',True)
    return b

def project_card(p,t,es):
    c=t[p['color']];i=0 if es else 1
    b=rect(1,1,8,CARD_H-2,c,'none',0)
    b+=txt(30,44,p['title'][i],t['fg'],22,800)
    x=30
    if p['badge']:
        g,wd=chip(x,58,p['badge'][i],t,c);b+=g;x+=wd+12
    b+=txt(x,75,p['date'][i],t['muted'],12,600,mono=True)
    for j,line in enumerate(textwrap.wrap(p['desc'][i],74)):
        b+=txt(30,108+j*19,line,t['muted'],14,500)
    x=30
    for s in p['chips']:
        g,wd=chip(x,162,s,t,c);b+=g;x+=wd+8
    b+=txt(30,CARD_H-14,'↗ github.com/Andres3105/'+p['repo'],t['blue'],11,600,mono=True)
    b+=project_visual(p['visual'],t,c,es,590,26,202,CARD_H-52)
    return b

# ---------------------------------------------------------------- footer
def footer(t,es):
    h=120
    b=wave(78,8,205,W,t['blue'],.10,14,False,h)+wave(88,6,164,W,t['purple'],.12,10,True,h)+wave(98,5,410,W,t['pink'],.10,18,False,h)
    b+=txt(410,44,'Gracias por visitar mi perfil' if es else 'Thanks for visiting my profile',t['fg'],22,750,'middle')
    b+=txt(410,70,'@ANDRES3105  ·  BOGOTÁ, COLOMBIA',t['muted'],12,600,'middle',True,'letter-spacing="2"')
    return b

def generate():
    for lang in ['es','en']:
      es=lang=='es'
      for theme,t in THEMES.items():
        save('header',theme,lang,312,'Andrés Bohórquez — Backend Developer',header(t,es),'glow')
        save('terminal',theme,lang,286,'Terminal — professional profile, illustrative',terminal(t,es),'lines')
        save('stack',theme,lang,346,'Technologies grouped by specialty',stack(t,es),'dots')
        save('pipeline',theme,lang,392,'Conceptual electronic invoicing flow',pipeline(t,es),'grid')
        for p in PROJECTS:
            save(p['key'],theme,lang,CARD_H,p['title'][0 if es else 1],project_card(p,t,es),'dots')
        save('footer',theme,lang,120,'Profile footer',footer(t,es),'plain')
if __name__=='__main__': generate()
