"""Self-contained SVG design system; Python standard library only.

Modern, clean look: flat surfaces, rounded cards and a small set of colours.
Each technology carries a dot with its own colour; each project has its hue.
"""
from pathlib import Path
from html import escape
import textwrap
ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets'
THEMES={
'dark':dict(bg='#10151d',card='#171e29',line='#2a3342',fg='#eef2f7',muted='#9ba8ba',accent='#60a5fa',
            blue='#60a5fa',purple='#a78bfa',pink='#fb7185',green='#4ade80',orange='#fbbf24',
            heat=['#1b2431','#1e3a5f','#25568c','#3b82c4','#60a5fa']),
'light':dict(bg='#ffffff',card='#f6f8fb',line='#e1e6ee',fg='#151b26',muted='#566174',accent='#1d5fd1',
             blue='#1d5fd1',purple='#6d3fd1',pink='#c4304a',green='#157f3d',orange='#9a5b00',
             heat=['#edf1f6','#c9dcf7','#8fb6ee','#4f89de','#1d5fd1'])}
# colour of the dot shown next to each technology
TECH={'C#':'#9b4f96','.NET':'#6a45e0','.NET 8':'#6a45e0','Java':'#e76f00','Python · Flask':'#3776ab','PHP · Laravel':'#ff2d20',
 'SQL Server':'#d9453d','MySQL':'#3e8ab8','RabbitMQ':'#ff6600','APIs REST':'#12a594','REST APIs':'#12a594','REST':'#12a594',
 'PowerShell':'#5391fe','Azure DevOps':'#0078d4','Git':'#f05032','Docker':'#2496ed','Docker Compose':'#2496ed','n8n':'#ea4b71',
 'Angular':'#dd0031','React':'#1fa8d8','JavaScript':'#e8c100','HTML · CSS':'#e34f26','HTML':'#e34f26','CSS':'#7c4dcc','Selenium':'#43b02a',
 'Flask':'#7d8896','Jinja2':'#b41717','Bootstrap 5':'#7952b3','Bootstrap':'#7952b3','SQLite':'#0f80cc','SQLAlchemy':'#d71f00',
 'Laravel':'#ff2d20','PHP':'#777bb4','Apache':'#d22128','Lit':'#324fff','Web Components':'#29abe2','Vite':'#9135ff'}
W=820
SANS='system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif'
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
    return circle(x,y,r,c)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" class="motion"><animate attributeName="r" values="{r};{r+7}" dur="2.8s" repeatCount="indefinite"/><animate attributeName="opacity" values=".6;0" dur="2.8s" repeatCount="indefinite"/></circle>'
def packet(d,c,dur=4,delay=0,r=3.5):
    return f'<circle r="{r}" fill="{c}" class="motion" opacity="0"><set attributeName="opacity" to="1" begin="{delay}s"/><animateMotion path="{d}" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/></circle>'
def label(t,s,right=''):
    b=txt(28,36,s,t['fg'],16,700)
    if right: b+=txt(792,36,right,t['muted'],12,400,'end')
    return b
def text_width(s,size):
    """Close enough estimate of a sans-serif string width, to size the chips."""
    k=sum(.3 if ch in "iIl.:;|'1 " else .82 if ch in 'MWm' else .68 if ch.isupper() else .56 for ch in s)
    return k*size
def chip(x,y,name,t,size=12,h=26):
    w=text_width(name,size)+32
    b=rect(x,y,f'{w:.0f}',h,t['bg'],t['line'],h/2)+circle(x+14,y+h/2,4.5,TECH.get(name,t['muted']))+txt(x+24,y+h/2+size*.36,name,t['fg'],size,500)
    return b,w

def svg(h,t,title,body,defs=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><defs>{defs}</defs><style>.motion{{pointer-events:none}} .rise{{animation:rise .7s ease-out both}} .blink{{animation:blink 1.2s step-end infinite}} @keyframes rise{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}} @keyframes blink{{50%{{opacity:0}}}} @media(prefers-reduced-motion:reduce){{.motion{{display:none!important}} .rise,.blink{{animation:none!important}}}}</style>{rect(1,1,818,h-2,t['bg'],t['line'],16)}{body}</svg>'''
def save(name,theme,lang,h,title,body,defs=''):
    p=ASSETS/f'{name}-{lang}-{theme}.svg'; p.parent.mkdir(exist_ok=True); p.write_text(svg(h,THEMES[theme],title,body,defs),encoding='utf-8')

# ---------------------------------------------------------------- header
def header(t,es):
    status='Abierto a oportunidades' if es else 'Open to opportunities'
    sw=text_width(status,13)+38
    b=rect(36,32,f'{sw:.0f}',30,t['card'],t['line'],15)+pulse(54,47,t['green'],4.5)+txt(68,52,status,t['fg'],13,600)
    b+=txt(784,52,'Bogotá, CO',t['muted'],13,500,'end')
    b+=txt(36,128,'Andrés Bohórquez',t['fg'],54,800,extra='letter-spacing="-1.5" class="rise"')
    b+=txt(36,166,'Backend Developer',t['blue'],22,600)
    x=36
    for name in ['C#','.NET','APIs REST' if es else 'REST APIs','RabbitMQ','SQL Server']:
        g,w=chip(x,196,name,t,14,34);b+=g;x+=w+10
    return b

# ---------------------------------------------------------------- stack
def stack(t,es):
    b=label(t,'Stack')
    groups=[('Backend','blue',['C#','.NET','Java','Python · Flask','PHP · Laravel']),
            ('Datos' if es else 'Data','purple',['SQL Server','MySQL','RabbitMQ','APIs REST' if es else 'REST APIs']),
            ('DevOps','green',['PowerShell','Azure DevOps','Git','Docker','n8n']),
            ('Web · QA','orange',['Angular','React','JavaScript','HTML · CSS','Selenium'])]
    for i,(name,color,items) in enumerate(groups):
        x=28+i*194
        g=rect(x,56,182,196,t['card'],'none',14)+txt(x+18,86,name,t[color],15,700)+path(f'M{x+18} 100H{x+164}',t['line'])
        for j,item in enumerate(items):
            y=124+j*27
            g+=circle(x+23,y-5,5,TECH[item])+txt(x+38,y,item,t['fg'],14,500)
        b+=f'<g class="rise" style="animation-delay:{i*.12:.2f}s">{g}</g>'
    return b

# ---------------------------------------------------------------- pipeline
def pipeline(t,es):
    b=label(t,'Facturación electrónica' if es else 'Electronic invoicing','Esquema conceptual' if es else 'Conceptual flow')
    nodes=[('SQL Server','Procedures','#d9453d'),('DTO','Mapeo' if es else 'Mapping','#8b5cf6'),('UBL 2.1','XML / JSON','#12a594'),
           ('RabbitMQ','Queue','#ff6600'),('.NET Worker','Async','#6a45e0'),('Estupendo','REST API','#2496ed')]
    xs=[80+i*132 for i in range(6)]
    d=f'M{xs[0]} 92H{xs[-1]}'
    b+=path(d,t['line'],2)+packet(d,t['blue'],6,0)+packet(d,t['blue'],6,3)
    for i,(x,(name,sub,c)) in enumerate(zip(xs,nodes)):
        b+=circle(x,92,19,t['bg'])+circle(x,92,19,c,'fill-opacity=".16"')+circle(x,92,7,c)
        b+=txt(x,136,name,t['fg'],14,600,'middle')+txt(x,155,sub,t['muted'],12,400,'middle')
    b+=rect(28,176,764,32,t['card'],'none',10)
    b+=txt(410,197,'Validación  ·  Estados  ·  Excepciones  ·  Reintentos' if es else 'Validation  ·  Status  ·  Exceptions  ·  Retries',t['muted'],13,500,'middle',extra='xml:space="preserve"')
    return b

# ---------------------------------------------------------------- project cards
CARD_H=280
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
      desc=('Inicio de sesión y recuperación de contraseña con un token de un solo uso. Todo corre en el navegador (localStorage), con Lit y Vite.',
            'Login and password recovery with a single-use token. Everything runs in the browser (localStorage), built with Lit and Vite.'),
      chips=['Lit','Web Components','JavaScript','Vite']),
 dict(key='proj5',repo='Proyectos-JS',color='orange',visual='tiles',
      title=('Catálogo de mini proyectos en JavaScript','JavaScript mini projects catalog'),
      badge=None,date=('Nov 2023','Nov 2023'),
      desc=('14 aplicaciones pequeñas en HTML, CSS y JavaScript puro: calculadora, relojes analógico y digital, cronómetro, menús, cuenta regresiva de Navidad y más.',
            '14 small apps in plain HTML, CSS and JavaScript: calculator, analog and digital clocks, stopwatch, menus, a Christmas countdown and more.'),
      chips=['HTML','CSS','JavaScript']),
]

STEP=1.8
def _anim(attr,values,times,dur):
    return f'<animate attributeName="{attr}" values="{values}" keyTimes="{times}" calcMode="discrete" dur="{dur}s" repeatCount="indefinite"/>'
def _window(i,n):
    """Visibility animation: on only during step i of n."""
    a,b=i/n,(i+1)/n
    if i==0: return _anim('opacity','1;0',f'0;{b:.4f}',n*STEP)
    if i==n-1: return _anim('opacity','0;1',f'0;{a:.4f}',n*STEP)
    return _anim('opacity','0;1;0',f'0;{a:.4f};{b:.4f}',n*STEP)

def flow(t,es,nodes,links,steps,zones=()):
    """Diagram in a 352x226 panel. steps: (path or None, active node, es, en)."""
    a=t['accent'];n=len(steps);dur=n*STEP;b=''
    for x,y,w,h,name in zones:
        b+=rect(x,y,w,h,'none',t['muted'],12,'stroke-dasharray="3 5" stroke-opacity=".45"')+txt(x+10,y+15,name,t['muted'],10,500,mono=True)
    for d in links: b+=path(d,a,1.5,'stroke-opacity=".38"')
    for key,(x,y,w,h,title,sub_) in nodes.items():
        b+=rect(x,y,w,h,t['bg'],t['line'],10)+txt(x+w/2,y+h/2-2,title,t['fg'],12,600,'middle')+txt(x+w/2,y+h/2+13,sub_,t['muted'],10,500,'middle',True)
    for i,(d,key,cap_es,cap_en) in enumerate(steps):
        x,y,w,h=nodes[key][:4]
        b+=f'<g opacity="0">{rect(x,y,w,h,"none",a,10,chr(115)+"troke-width=\'1.8\'")}{_window(i,n)}</g>'
        if d:
            t0,t1=i/n,(i+.85)/n
            kt=f'0;{t0:.4f};{t1:.4f};1' if i else f'0;{t1:.4f};1'
            kp='0;0;1;1' if i else '0;1;1'
            b+=f'<g class="motion" opacity="0"><circle r="4.5" fill="{a}"><animateMotion path="{d}" dur="{dur}s" keyPoints="{kp}" keyTimes="{kt}" calcMode="linear" repeatCount="indefinite"/></circle>{_window(i,n)}</g>'
        cap=txt(14,213,f'{i+1}/{n}',a,11,700,mono=True)+txt(48,213,cap_es if es else cap_en,t['fg'],11,500,mono=True)
        b+=f'<g opacity="0">{cap}{_window(i,n)}</g>'
    return b+path('M12 194H340',t['line'])

def diagram(key,t,es):
    if key=='proj1':
        nodes=dict(web=(10,62,82,48,'Navegador' if es else 'Browser','HTML'),app=(132,62,92,48,'Flask','app.py'),
                   db=(262,62,80,48,'SQLite','tienda.db'),view=(132,134,92,44,'Jinja2','templates'))
        links=['M92 86H132','M224 86H262','M178 110V134']
        steps=[('M92 86H132','app','GET /productos','GET /productos'),
               ('M224 86H262','db','ProductoDAO.listar()','ProductoDAO.listar()'),
               ('M262 86H224','app','filas → ProductoDTO','rows → ProductoDTO'),
               ('M178 110V134','view','render_template()','render_template()'),
               ('M132 156C80 156 51 140 51 110','web','respuesta: página HTML','response: HTML page')]
        links.append('M132 156C80 156 51 140 51 110')
        return flow(t,es,nodes,links,steps,[(120,30,232,158,'una sola app' if es else 'single app')])
    if key=='proj2':
        nodes=dict(ui=(16,84,88,50,'React','axios'),api=(142,84,92,50,'Flask API',':5000'),db=(264,84,74,50,'SQLite','products.db'))
        up='M60 84C60 46 188 46 188 84';down='M188 134C188 172 60 172 60 134'
        steps=[(up,'api','GET /products','GET /products'),
               ('M234 109H264','db','controller → SQLAlchemy','controller → SQLAlchemy'),
               ('M264 109H234','api','filas → diccionarios','rows → dictionaries'),
               (down,'ui','respuesta JSON','JSON response'),
               (None,'ui','React pinta las tarjetas','React renders the cards')]
        return flow(t,es,nodes,[up,down,'M234 109H264'],steps,[(8,24,104,164,'frontend'),(130,24,214,164,'product-service')])
    if key=='proj3':
        nodes=dict(cli=(8,62,76,48,'Cliente' if es else 'Client','HTTP'),app=(126,62,96,48,'Laravel','Apache :8080'),
                   db=(256,62,86,48,'MySQL 8','mysql_data'),pma=(126,132,96,44,'phpMyAdmin',':8081'))
        pm='M222 154C270 154 299 140 299 110'
        steps=[('M84 86H126','app','GET /api/v1/products','GET /api/v1/products'),
               ('M222 86H256','db','ProductController → Eloquent','ProductController → Eloquent'),
               ('M256 86H222','app','registros de products','products records'),
               ('M126 86H84','cli','respuesta JSON','JSON response'),
               (pm,'db','phpMyAdmin administra la BD','phpMyAdmin manages the DB')]
        return flow(t,es,nodes,['M84 86H126','M222 86H256',pm],steps,[(108,28,242,160,'docker compose · laravel_net')])
    if key=='proj4':
        nodes=dict(user=(14,34,92,48,'Datos' if es else 'Details','verificar' if es else 'verify'),gen=(130,34,92,48,'Token','10 chars'),
                   check=(246,34,92,48,'Validar' if es else 'Validate','correo+token' if es else 'email+token'),
                   store=(118,128,116,48,'localStorage','navegador' if es else 'browser'),pw=(246,128,92,48,'Nueva clave' if es else 'New password','reset'))
        links=['M106 58H130','M222 58H246','M176 82V128','M292 82V128','M246 152H234']
        steps=[(None,'user','correo, nombre y dirección','email, name and address'),
               ('M106 58H130','gen','genera el token','generates the token'),
               ('M176 82V128','store','lo guarda en el navegador','stores it in the browser'),
               ('M222 58H246','check','compara correo y token','checks email and token'),
               ('M292 82V128','pw','cambia la clave y lo borra','resets and deletes token')]
        return flow(t,es,nodes,links,steps)
    return tiles(t,es)

def tiles(t,es):
    """Eight of the mini apps, each one in its own colour."""
    b=''
    colors=[t['blue'],t['purple'],t['pink'],t['green'],t['orange'],t['blue'],t['green'],t['pink']]
    names=['calculadora','reloj','digital','cronómetro','menú','toggle','progreso','navidad'] if es else ['calculator','clock','digital','stopwatch','menu','toggle','progress','xmas']
    for i,name in enumerate(names):
        a=colors[i];x=12+(i%4)*84;y=20+(i//4)*84;cx=x+38;cy=y+30
        b+=rect(x,y,76,74,t['bg'],t['line'],12)+txt(cx,y+66,name,t['muted'],10,500,'middle')
        if i==0:
            for k in range(9):
                kx=cx-17+(k%3)*12;ky=cy-17+(k//3)*12
                b+=rect(kx,ky,9,9,t['line'],'none',2)+f'<g opacity="0">{rect(kx,ky,9,9,a,"none",2)}{_window(k,9)}</g>'
        elif i in (1,3):
            sec=4 if i==3 else 12
            b+=circle(cx,cy,18,'none',f'stroke="{a}" stroke-width="2"')
            b+=f'<path d="M{cx} {cy}V{cy-13}" stroke="{t["fg"]}" stroke-width="2" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="{sec}s" repeatCount="indefinite"/></path>'
            if i==3: b+=path(f'M{cx} {cy-18}V{cy-23}',a,3)
        elif i==2:
            b+=txt(cx-14,cy+6,'12',a,17,700,'middle',True)+txt(cx,cy+5,':',t['fg'],17,700,'middle',True,'class="blink"')+txt(cx+14,cy+6,'30',a,17,700,'middle',True)
        elif i==4:
            for k,w in enumerate([34,24,30]):
                b+=f'<rect x="{cx-17}" y="{cy-11+k*10}" width="{w}" height="3" rx="1.5" fill="{a}"><animate attributeName="width" values="{w};14;{w}" dur="2.4s" begin="{k*.3}s" repeatCount="indefinite"/></rect>'
        elif i==5:
            b+=rect(cx-19,cy-10,38,20,a,'none',10,'fill-opacity=".3"')+f'<circle cx="{cx-9}" cy="{cy}" r="7" fill="{a}"><animate attributeName="cx" values="{cx-9};{cx+9};{cx+9};{cx-9};{cx-9}" keyTimes="0;.1;.5;.6;1" dur="3s" repeatCount="indefinite"/></circle>'
        elif i==6:
            b+=rect(cx-24,cy-3,48,6,t['line'],'none',3)+f'<rect x="{cx-24}" y="{cy-3}" width="30" height="6" rx="3" fill="{a}"><animate attributeName="width" values="4;48" dur="3s" repeatCount="indefinite"/></rect>'
        else:
            b+=txt(cx,cy+2,'25',a,20,800,'middle')+txt(cx,cy+17,'DIC' if es else 'DEC',t['fg'],10,600,'middle')
    return b+path('M12 194H340',t['line'])+txt(14,213,'HTML · CSS · JavaScript puro · 14 apps' if es else 'Plain HTML · CSS · JavaScript · 14 apps',t['fg'],12,500)

def project_card(p,t,es):
    i=0 if es else 1;c=t[p['color']];local=dict(t,accent=c)
    b=rect(28,22,36,28,c,'none',9,'fill-opacity=".16"')+txt(46,41,p['key'][-1].zfill(2),c,13,700,'middle')+txt(76,41,p['date'][i],t['muted'],12,500)
    y=82
    for line in textwrap.wrap(p['title'][i],32):
        b+=txt(28,y,line,t['fg'],21,700);y+=26
    y+=2
    for line in textwrap.wrap(p['desc'][i],56):
        b+=txt(28,y,line,t['muted'],13,400);y+=18
    x=28;cy=y+2
    for name in p['chips']:
        g,w=chip(x,cy,name,t,11,23)
        if x+w>424: x=28;cy+=28;g,w=chip(x,cy,name,t,11,23)
        b+=g;x+=w+6
    b+=txt(28,CARD_H-16,'Ver código en GitHub  ↗' if es else 'View code on GitHub  ↗',c,13,600,extra='xml:space="preserve"')
    b+=rect(440,27,352,226,t['card'],'none',14)+rect(440,27,352,226,c,c,14,'fill-opacity=".07" stroke-opacity=".35"')
    b+=f'<g transform="translate(440 27)">{diagram(p["key"],local,es)}</g>'
    return b

# ---------------------------------------------------------------- navigation buttons
NAV=[('nav1','Stack','Stack','blue'),('nav2','Experiencia','Experience','purple'),('nav3','Proyectos','Projects','pink'),('nav4','Contacto','Contact','green')]
def nav_button(t,text,color):
    w=text_width(text,15);x=100-(w+18)/2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="200" height="46" viewBox="0 0 200 46" role="img" aria-label="{text}">'
            +rect(1,1,198,44,t['card'],t['line'],12)+circle(f'{x+5:.0f}',23,5,t[color])+txt(f'{x+18:.0f}',28,text,t['fg'],15,600)+'</svg>')

# ---------------------------------------------------------------- footer
def footer(t,es):
    b=''
    for i,c in enumerate(['blue','purple','pink','orange','green']):
        b+=circle(378+i*16,28,4.5,t[c])
    b+=txt(410,62,'Gracias por visitar mi perfil' if es else 'Thanks for visiting my profile',t['fg'],17,600,'middle')
    b+=txt(410,84,'@Andres3105',t['muted'],12,500,'middle')
    return b

def generate():
    for lang in ['es','en']:
      es=lang=='es'
      for theme,t in THEMES.items():
        save('header',theme,lang,260,'Andrés Bohórquez — Backend Developer',header(t,es))
        save('stack',theme,lang,276,'Technologies grouped by specialty',stack(t,es))
        save('pipeline',theme,lang,228,'Conceptual electronic invoicing flow',pipeline(t,es))
        for p in PROJECTS:
            save(p['key'],theme,lang,CARD_H,p['title'][0 if es else 1],project_card(p,t,es))
        save('footer',theme,lang,106,'Profile footer',footer(t,es))
        for key,es_name,en_name,color in NAV:
            (ASSETS/f'{key}-{lang}-{theme}.svg').write_text(nav_button(t,es_name if es else en_name,color),encoding='utf-8')
if __name__=='__main__': generate()
