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
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><defs>{defs}</defs><style>.motion{{pointer-events:none}} .rise{{animation:rise .7s ease-out both}} .blink{{animation:blink 1.2s step-end infinite}} .dash{{animation:dash 1.2s linear infinite}} @keyframes dash{{to{{stroke-dashoffset:-16}}}} @keyframes rise{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}} @keyframes blink{{50%{{opacity:0}}}} @media(prefers-reduced-motion:reduce){{.motion{{display:none!important}} .rise,.blink,.dash{{animation:none!important}}}}</style>{rect(1,1,818,h-2,t['bg'],t['line'],16)}{body}</svg>'''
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
    groups=[('Backend','blue',['C#','.NET','Java','Python · Flask']),
            ('Datos' if es else 'Data','purple',['SQL Server','MySQL','RabbitMQ','APIs REST' if es else 'REST APIs']),
            ('DevOps','green',['Azure DevOps','Git','Docker','n8n']),
            ('Web · QA','orange',['React','JavaScript','HTML · CSS','Selenium'])]
    for i,(name,color,items) in enumerate(groups):
        x=28+i*194
        g=rect(x,56,182,172,t['card'],'none',14)+txt(x+18,86,name,t[color],15,700)+path(f'M{x+18} 100H{x+164}',t['line'])
        for j,item in enumerate(items):
            y=124+j*27
            g+=circle(x+23,y-5,5,TECH[item])+txt(x+38,y,item,t['fg'],14,500)
        b+=f'<g class="rise" style="animation-delay:{i*.12:.2f}s">{g}</g>'
    return b

# ---------------------------------------------------------------- pipeline
def pipeline(t,es):
    b=label(t,'Facturación electrónica' if es else 'Electronic invoicing','Esquema conceptual' if es else 'Conceptual flow')
    nodes=[('SQL Server','Procedimientos' if es else 'Procedures','#d9453d','SQL'),('DTO','Mapeo de datos' if es else 'Data mapping','#8b5cf6','{ }'),
           ('UBL 2.1','XML / JSON','#12a594','</>'),('RabbitMQ','Cola de mensajes' if es else 'Message queue','#ff6600','MQ'),
           ('.NET Worker','Asíncrono' if es else 'Async','#6a45e0','.NET'),('Estupendo','API REST' if es else 'REST API','#2496ed','API')]
    carried=['datos','DTO','XML','mensaje','factura'] if es else ['data','DTO','XML','message','invoice']
    n=len(nodes);w,h,y=110,108,60;xs=[28+i*131 for i in range(n)];cy=y+h/2
    for i in range(n-1):
        x1=xs[i]+w;b+=path(f'M{x1} {cy}H{x1+21}',t['line'],2)+path(f'M{x1+8} {cy-4}L{x1+13} {cy}L{x1+8} {cy+4}',t['muted'],1.5)
    cx3,cx4=xs[3]+w/2,xs[4]+w/2
    b+=f'<path d="M{cx4} {y+h}C{cx4} {y+h+30} {cx3} {y+h+30} {cx3} {y+h+4}" fill="none" stroke="#ff6600" stroke-width="1.5" stroke-dasharray="4 4" class="dash"/>'
    b+=path(f'M{cx3-4} {y+h+10}L{cx3} {y+h+4}L{cx3+4} {y+h+10}','#ff6600',1.5)+txt((cx3+cx4)/2,y+h+40,'reintentos' if es else 'retries',t['muted'],11,500,'middle')
    for i,(x,(name,sub_,c,glyph)) in enumerate(zip(xs,nodes)):
        b+=rect(x,y,w,h,t['card'],t['line'],14)+rect(x+14,y+14,34,34,c,'none',10,'fill-opacity=".16"')+txt(x+31,y+35,glyph,c,11,700,'middle',True)
        b+=txt(x+w-14,y+30,f'{i+1:02d}',t['muted'],11,600,'end',True)+txt(x+14,y+74,name,t['fg'],14,700)+txt(x+14,y+92,sub_,t['muted'],11,400)
        a_,b_=i/n,(i+1)/n;bar=w-28
        grow=f'<animate attributeName="width" values="0;{bar}" keyTimes="0;1" dur="{STEP*.9:.2f}s" begin="0s" fill="freeze"/>'
        prog=f'<rect x="{x+14}" y="{y+h-10}" width="{bar}" height="3" rx="1.5" fill="{c}"><animate attributeName="width" values="0;{bar};{bar}" keyTimes="0;.85;1" dur="{STEP}s" repeatCount="indefinite"/></rect>'
        b+=_on(i,n,rect(x,y,w,h,c,c,14,'fill-opacity=".10" stroke-width="2"')+rect(x+14,y+h-10,bar,3,t['line'],'none',1.5)+prog)
        if i:
            px=xs[i-1]+w-10
            b+=_travel(f'M{px} {cy}H{x+12}',i,n,carried[i-1],c,'#ffffff')
    chips=[('Validación' if es else 'Validation','#157f3d' if t['bg']=='#ffffff' else '#4ade80'),('Estados' if es else 'Status',t['blue']),('Excepciones' if es else 'Exceptions',t['pink']),('Reintentos' if es else 'Retries',t['orange'])]
    ws=[text_width(c[0],12)+34 for c in chips];x=410-(sum(ws)+10*3)/2
    for (lab,c),cw in zip(chips,ws):
        b+=rect(f'{x:.0f}',232,f'{cw:.0f}',28,t['card'],t['line'],14)+circle(f'{x+15:.0f}',246,4.5,c)+txt(f'{x+25:.0f}',250.5,lab,t['fg'],12,500);x+=cw+10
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
def _on(i,n,body): return f'<g opacity="0">{body}{_window(i,n)}</g>'
def _since(i,n,body):
    """Visible from step i until the loop restarts."""
    if i==0: return body
    return f'<g opacity="0">{body}{_anim("opacity","0;1",f"0;{i/n:.4f}",n*STEP)}</g>'
def _between(i,j,n,body):
    """Visible from step i up to (not including) step j."""
    return f'<g opacity="0">{body}{_anim("opacity","0;1;0",f"0;{i/n:.4f};{j/n:.4f}",n*STEP)}</g>'
def _pill(lab,c,fg,size=10):
    w=len(lab)*size*.62+16
    return rect(f'{-w/2:.1f}',-9,f'{w:.1f}',18,c,'none',9)+txt(0,size*.36,lab,fg,size,700,'middle',True)
def _travel(d,i,n,lab,c,fg):
    """A labelled packet that moves along d during step i."""
    t0,t1=i/n,(i+.75)/n
    kt=f'0;{t0:.4f};{t1:.4f};1' if i else f'0;{t1:.4f};1'
    kp='0;0;1;1' if i else '0;1;1'
    return _on(i,n,f'<g class="motion">{_pill(lab,c,fg)}<animateMotion path="{d}" dur="{n*STEP}s" keyPoints="{kp}" keyTimes="{kt}" calcMode="linear" repeatCount="indefinite"/></g>')
def _hl(i,n,box,c):
    x,y,w,h,r=box
    return _on(i,n,rect(x,y,w,h,c,c,r,'fill-opacity=".12" stroke-width="2"'))
def _box(x,y,w,h,t,title,sub,c,glyph):
    b=rect(x,y,w,h,t['bg'],t['line'],10)+rect(x+8,y+(h-24)/2,24,24,c,'none',7,'fill-opacity=".18"')+txt(x+20,y+h/2+3,glyph,c,8.5,700,'middle',True)
    return b+txt(x+39,y+h/2-1,title,t['fg'],11.5,600)+txt(x+39,y+h/2+12,sub,t['muted'],9.5,500)
def _cyl(x,y,w,h,t,c):
    rx=w/2;ry=6
    b=f'<path d="M{x} {y+ry}V{y+h-ry}A{rx} {ry} 0 0 0 {x+w} {y+h-ry}V{y+ry}" fill="{t["bg"]}" stroke="{c}" stroke-width="1.5"/>'
    b+=f'<ellipse cx="{x+rx}" cy="{y+ry}" rx="{rx}" ry="{ry}" fill="{c}" fill-opacity=".25" stroke="{c}" stroke-width="1.5"/>'
    return b+path(f'M{x} {y+h/2}A{rx} {ry} 0 0 0 {x+w} {y+h/2}',c,1,'stroke-opacity=".5"')
def _browser(x,y,w,h,t,url):
    b=rect(x,y,w,h,t['bg'],t['line'],10)+path(f'M{x} {y+20}H{x+w}',t['line'])
    for k,c in enumerate(['pink','orange','green']): b+=circle(x+10+k*8,y+10,2.6,t[c])
    return b+rect(x+36,y+5,w-44,10,t['card'],'none',5)+txt(x+42,y+12.5,url,t['muted'],7.5,500,mono=True)
def _cards(t,n,since,x0,y0,cw=48,ch=58,gx=8,gy=10,cols=2,rows=2):
    """Product cards: grey skeleton first, coloured from step `since`."""
    sk='';col='';colors=[t['blue'],t['pink'],t['green'],t['orange']]
    for k in range(cols*rows):
        x=x0+(k%cols)*(cw+gx);y=y0+(k//cols)*(ch+gy)
        sk+=rect(x,y,cw,ch,t['card'],'none',6)+rect(x+5,y+5,cw-10,ch-30,t['line'],'none',4)+rect(x+5,y+ch-20,cw-18,4,t['line'],'none',2)+rect(x+5,y+ch-11,cw-26,4,t['line'],'none',2)
        c=colors[k%4]
        col+=rect(x,y,cw,ch,t['card'],'none',6)+rect(x+5,y+5,cw-10,ch-30,c,'none',4,'fill-opacity=".75"')+rect(x+5,y+ch-20,cw-18,4,t['fg'],'none',2,'fill-opacity=".7"')+rect(x+5,y+ch-11,cw-26,4,c,'none',2)
    return sk+_since(since,n,col)
def _zone(x,y,w,h,t,name):
    return rect(x,y,w,h,'none',t['muted'],12,'stroke-dasharray="3 5" stroke-opacity=".45"')+txt(x+10,y+14,name,t['muted'],9,600,mono=True)
def _caption(t,es,caps):
    n=len(caps);a=t['accent'];b=path('M12 190H340',t['line'])
    for k in range(n): b+=circle(18+k*11,207,3,t['line'])
    for i,(ce,cn) in enumerate(caps):
        b+=_on(i,n,rect(13+i*11,203,10,8,a,'none',4)+txt(20+n*11,211,ce if es else cn,t['fg'],11,500,mono=True))
    return b
def _run(t,es,steps,links):
    """steps: (path or None, packet label, highlight box, caption es, caption en)."""
    a=t['accent'];n=len(steps);b=''.join(path(d,a,1.5,'stroke-opacity=".4" stroke-dasharray="4 4"') for d in links)
    for i,(d,lab,box,ce,cn) in enumerate(steps):
        b+=_hl(i,n,box,a)
        if d: b+=_travel(d,i,n,lab,a,t['bg'])
    return b+_caption(t,es,[(s[3],s[4]) for s in steps])

def diagram(key,t,es):
    a=t['accent'];n=5
    if key=='proj1':
        b=_browser(10,14,124,168,t,'/productos')+_cards(t,n,4,20,46)
        b+=_zone(150,14,192,168,t,'Flask · app.py')
        b+=_box(160,32,118,32,t,'Rutas' if es else 'Routes','app.py',a,'/')
        b+=_box(160,84,118,32,t,'DAO + DTO','producto_dao',a,'DAO')
        b+=_box(160,136,118,32,t,'Jinja2','templates',a,'{%}')
        b+=_cyl(294,86,38,40,t,a)+txt(313,140,'SQLite',t['fg'],10,600,'middle')
        links=['M134 48H160','M219 64V84','M278 100H294','M313 126V152H278','M160 152H134']
        steps=[('M134 48H160','GET',(160,32,118,32,10),'GET /productos','GET /productos'),
               ('M219 64V84','listar',(160,84,118,32,10),'ProductoDAO.listar()','ProductoDAO.listar()'),
               ('M278 100H294','SQL',(292,84,42,44,8),'SELECT en SQLite','SELECT on SQLite'),
               ('M313 126V152H278','DTO',(160,136,118,32,10),'Jinja2 arma la vista','Jinja2 builds the view'),
               ('M160 152H134','HTML',(10,14,124,168,10),'página HTML lista','HTML page ready')]
        return b+_run(t,es,steps,links)
    if key=='proj2':
        b=_browser(10,14,124,168,t,'tienda-react')+_cards(t,n,4,20,46)
        b+=_zone(176,14,166,168,t,'product-service')
        b+=_box(188,34,144,32,t,'Flask API','/products',a,'API')
        b+=_box(188,86,144,32,t,'Controlador' if es else 'Controller','SQLAlchemy',a,'C')
        b+=_cyl(240,134,40,36,t,a)+txt(290,156,'SQLite',t['fg'],10,600)
        links=['M134 46H188','M260 66V86','M260 118V134','M188 108H134']
        steps=[('M134 46H188','GET',(188,34,144,32,10),'GET /products','GET /products'),
               ('M260 66V86','query',(188,86,144,32,10),'ProductController','ProductController'),
               ('M260 118V136','SQL',(238,132,44,40,8),'SQLAlchemy consulta','SQLAlchemy queries'),
               ('M188 108H134','JSON',(10,14,124,168,10),'la API responde JSON','API responds with JSON'),
               (None,'',(16,42,112,134,8),'React pinta las tarjetas','React renders the cards')]
        return b+_run(t,es,steps,links)
    if key=='proj3':
        b=rect(14,70,58,40,t['bg'],t['line'],5)+rect(20,76,46,28,t['card'],'none',3)+path('M8 116H78L72 110H14Z',t['line'],1.5)
        b+=txt(43,134,'Cliente' if es else 'Client',t['fg'],10,600,'middle')
        b+=_zone(96,14,246,168,t,'docker compose')
        def container(x,y,w,h,title,sub):
            g=rect(x,y,w,h,t['bg'],t['line'],8)+rect(x,y,w,12,a,'none',8,'fill-opacity=".22"')+rect(x,y+6,w,6,a,'none',0,'fill-opacity=".22"')
            for k in range(1,int(w/10)): g+=path(f'M{x+k*10} {y+2}V{y+10}',a,1,'stroke-opacity=".45"')
            return g+pulse(x+w-9,y+6,t['green'],2.5)+txt(x+10,y+30,title,t['fg'],11.5,600)+txt(x+10,y+h-8,sub,t['muted'],9,500,mono=True)
        b+=container(108,34,104,50,'Laravel','api/v1')+container(230,34,104,50,'MySQL 8','laravel_db')+container(108,120,104,50,'phpMyAdmin','admin BD' if es else 'DB admin')
        b+=_cyl(262,118,40,34,t,a)+txt(282,166,'mysql_data',t['muted'],9,500,'middle',True)+path('M282 84V118',a,1,'stroke-opacity=".4"')
        links=['M72 82C90 82 90 56 108 56','M212 56H230','M212 74H230','M108 74C92 74 92 98 72 98','M212 140C232 140 236 100 250 84']
        steps=[('M72 82C90 82 90 56 108 56','GET',(108,34,104,50,8),'GET /api/v1/products','GET /api/v1/products'),
               ('M212 56H230','SQL',(230,34,104,50,8),'Eloquent consulta MySQL','Eloquent queries MySQL'),
               ('M230 74H212','rows',(108,34,104,50,8),'MySQL devuelve registros','MySQL returns records'),
               ('M108 74C92 74 92 98 72 98','JSON',(10,64,66,56,8),'respuesta JSON','JSON response'),
               ('M212 140C232 140 236 100 250 84','admin',(230,34,104,50,8),'phpMyAdmin revisa la BD','phpMyAdmin checks the DB')]
        return b+_run(t,es,steps,links)
    if key=='proj4':
        x0,y0=12,12
        b=rect(x0,y0,168,172,t['bg'],t['line'],14)+txt(x0+14,y0+22,'Recuperar contraseña' if es else 'Password recovery',t['fg'],11,700)
        def field(y,lab,val,c=None):
            return txt(x0+14,y,lab,t['muted'],8.5,500)+rect(x0+14,y+4,140,20,t['card'],c or t['line'],6)+txt(x0+22,y+17.5,val,t['fg'],9.5,500,mono=True)
        def button(y,lab):
            return rect(x0+14,y,140,22,a,'none',7)+txt(x0+84,y+15,lab,t['bg'],10,700,'middle')
        tok='K7Q2M9XA1F'
        screens=[field(48,'Correo' if es else 'Email','andres@mail.com')+field(84,'Nombre' if es else 'Name','Andrés')+field(120,'Dirección' if es else 'Address','Cra 7 # 12')+button(150,'Generar token' if es else 'Generate token'),
                 txt(x0+84,66,'Tu token' if es else 'Your token',t['muted'],10,500,'middle')+rect(x0+14,76,140,40,a,a,10,'fill-opacity=".12"')+txt(x0+84,102,tok,a,15,700,'middle',True,'letter-spacing="1"')+txt(x0+84,138,'un solo uso' if es else 'single use',t['muted'],9.5,500,'middle'),
                 txt(x0+84,66,'Tu token' if es else 'Your token',t['muted'],10,500,'middle')+rect(x0+14,76,140,40,a,a,10,'fill-opacity=".12"')+txt(x0+84,102,tok,a,15,700,'middle',True,'letter-spacing="1"')+txt(x0+84,138,'guardado ✓' if es else 'saved ✓',t['green'],10,600,'middle'),
                 field(48,'Correo' if es else 'Email','andres@mail.com')+field(84,'Token',tok,a)+circle(x0+84,142,13,t['green'],'fill-opacity=".18"')+path(f'M{x0+78} 142L{x0+82} 146L{x0+90} 138',t['green'],2),
                 field(48,'Nueva clave' if es else 'New password','••••••••')+field(84,'Confirmar' if es else 'Confirm','••••••••')+button(124,'Clave actualizada' if es else 'Password updated')]
        for i,s in enumerate(screens): b+=_on(i,n,s)
        sx=198
        b+=rect(sx,30,144,140,t['bg'],t['line'],12)+rect(sx+10,40,22,22,a,'none',6,'fill-opacity=".18"')+txt(sx+21,54,'LS',a,8.5,700,'middle',True)+txt(sx+38,55,'localStorage',t['fg'],11,600)
        row=lambda y,k,v,c: rect(sx+10,y,124,28,t['card'],c,6)+txt(sx+18,y+12,k,t['fg'],9,600,mono=True)+txt(sx+18,y+23,v,t['muted'],8,500,mono=True)
        b+=row(74,'usuarios','[ {correo, …} ]',t['line'])
        b+=_between(2,4,n,row(110,'andres_token',tok,a))
        b+=_on(4,n,rect(sx+10,110,124,28,'none',t['pink'],6,'stroke-dasharray="3 3"')+txt(sx+72,128,'token eliminado' if es else 'token deleted',t['pink'],9,600,'middle'))
        links=['M180 98H198']
        steps=[(None,'',(x0,y0,168,172,14),'verifica correo, nombre y dirección' if es else '','checks email, name and address'),
               (None,'',(x0,y0,168,172,14),'genera un token aleatorio','generates a random token'),
               ('M180 98H198','token',(sx,30,144,140,12),'lo guarda en localStorage','stores it in localStorage'),
               ('M198 98H180','check',(x0,y0,168,172,14),'valida correo y token','validates email and token'),
               (None,'',(sx,30,144,140,12),'nueva clave, token borrado','new password, token removed')]
        steps[0]=(None,'',(x0,y0,168,172,14),'verifica sus datos','checks the user details')
        return b+_run(t,es,steps,links)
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
        save('stack',theme,lang,252,'Technologies grouped by specialty',stack(t,es))
        save('pipeline',theme,lang,282,'Conceptual electronic invoicing flow',pipeline(t,es))
        for p in PROJECTS:
            save(p['key'],theme,lang,CARD_H,p['title'][0 if es else 1],project_card(p,t,es))
        save('footer',theme,lang,106,'Profile footer',footer(t,es))
        for key,es_name,en_name,color in NAV:
            (ASSETS/f'{key}-{lang}-{theme}.svg').write_text(nav_button(t,es_name if es else en_name,color),encoding='utf-8')
if __name__=='__main__': generate()
