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
    groups=[('Backend','{ }',['C#','.NET 8','.NET Framework','Java','REST APIs'],t['purple']),
            ('Datos · Mensajería' if es else 'Data · Messaging','≡',['SQL Server','T-SQL','MySQL','RabbitMQ'],t['blue']),
            ('Automatización · DevOps' if es else 'Automation · DevOps','⟳',['PowerShell','Azure DevOps','Git','Docker','n8n'],t['green']),
            ('Testing · Frontend','◇',['Selenium','Angular','JavaScript','HTML','CSS'],t['orange'])]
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

# ---------------------------------------------------------------- projects
def proj_title(t,title,sub,c,num):
    b=txt(28,44,title,t['fg'],26,800)
    x=28
    for s in sub:
        g,w=chip(x,58,s,t,c);b+=g;x+=w+8
    b+=txt(792,44,num,c,40,800,'end',True,'opacity=".18"')
    return b

def microservices(t,es):
    c=t['purple']
    b=proj_title(t,'Microservicios .NET' if es else '.NET Microservices',['C#','.NET','Docker'],c,'P1')
    # client
    b+=rect(28,152,98,58,t['panel'],t['line'],10)+txt(77,177,'Client',t['fg'],14,700,'middle')+txt(77,196,'HTTP',t['muted'],11,600,'middle',True)
    # gateway hexagon
    gx,gy=230,181
    hexp=[(gx+44*math.cos(math.radians(a)),gy+44*math.sin(math.radians(a))) for a in range(0,360,60)]
    b+=poly(hexp,mix(t['panel'],c,.15),c,'stroke-width="2"')+txt(gx,gy-2,'API',c,14,800,'middle',True)+txt(gx,gy+15,'Gateway',t['muted'],11,600,'middle')
    d0='M126 181H186';b+=path(d0,t['line'],2)+packet(d0,t['blue'],1.6)
    # docker boundary
    b+=rect(330,104,450,156,'none',t['blue'],14,'stroke-dasharray="6 5" stroke-opacity=".6"')+txt(766,252,'docker-compose',t['blue'],11,700,'end',True)
    svcs=[('orders',120),('catalog',166),('users',212)]
    for k,(name,y) in enumerate(svcs):
        d=f'M274 181 C304 181 310 {y+15} 350 {y+15}'
        b+=path(d,t['line'],1.8)+packet(d,c,2.2,k*.45)
        b+=rect(350,y,190,30,t['panel'],t['line'],8)+rect(350,y,4,30,c,'none',2)+txt(366,y+20,f'{name}-service',t['fg'],13,600,mono=True)+pulse(522,y+15,t['green'],3)
        # db cylinder
        dx=610;b+=path(f'M540 {y+15}H{dx}',t['line'],1.5,'stroke-dasharray="3 4"')
        b+=f'<path d="M{dx} {y+5} v20 a22 6 0 0 0 44 0 v-20" fill="{mix(t["panel"],t["blue"],.12)}" stroke="{t["blue"]}" stroke-width="1.3"/><ellipse cx="{dx+22}" cy="{y+5}" rx="22" ry="6" fill="{t["panel"]}" stroke="{t["blue"]}" stroke-width="1.3"/>'
        b+=txt(dx+56,y+21,'db',t['muted'],11,600,mono=True)
    b+=txt(28,284,'Servicios independientes · un datastore por servicio' if es else 'Independent services · one datastore per service',t['muted'],12,500,mono=True)
    return b

def pokedex(t,es):
    c=t['pink']
    b=proj_title(t,'Pokedex App',['REST API','Frontend','Backend'],t['blue'],'P2')
    # handheld device
    x,y=28,100
    b+=rect(x,y,190,150,mix(t['panel'],c,.22),c,16,'stroke-width="1.5"')+circle(x+24,y+22,10,t['blue'],f'stroke="{t["fg"]}" stroke-width="2"')
    for i,cc in enumerate([t['pink'],t['orange'],t['green']]): b+=circle(x+46+i*12,y+16,3.5,cc)
    b+=rect(x+16,y+40,158,96,t['bg'],t['line'],8)
    b+=txt(x+28,y+60,'#042',t['muted'],11,700,mono=True)+txt(x+28,y+78,'entry_42',t['fg'],14,700,mono=True)
    for i,(lab,v,cc) in enumerate([('HP',.72,t['green']),('ATK',.55,t['orange']),('DEF',.86,t['blue'])]):
        yy=y+94+i*13
        b+=txt(x+28,yy+7,lab,t['muted'],9,700,mono=True)+rect(x+56,yy,100,7,t['grid'],'none',3)
        b+=f'<rect x="{x+56}" y="{yy}" width="{100*v:.0f}" height="7" rx="3" fill="{cc}"><animate attributeName="width" values="0;{100*v:.0f};{100*v:.0f}" keyTimes="0;.25;1" dur="5s" repeatCount="indefinite"/></rect>'
    # request / response
    req='M240 150H400';res='M400 200H240'
    b+=path(req,t['line'],2)+path(res,t['line'],2,'stroke-dasharray="4 4"')
    b+=packet(req,t['blue'],2.2)+packet(res,t['green'],2.2,1.1)
    b+=txt(320,140,'GET /pokemon/{id}',t['blue'],12,700,'middle',True)+txt(320,222,'200 OK · JSON',t['green'],12,700,'middle',True)
    # json panel
    jx,jy=420,96
    b+=rect(jx,jy,372,158,t['panel'],t['line'],10)+txt(jx+14,jy+20,'response.json',t['muted'],11,600,mono=True)+path(f'M{jx} {jy+30}H{jx+372}',t['line'])
    rows=[[('{',t['fg'])],[('  "id": ',t['blue']),('42',t['orange']),(',',t['fg'])],[('  "name": ',t['blue']),('"entry_42"',t['green']),(',',t['fg'])],
          [('  "types": ',t['blue']),('["grass", "poison"]',t['green']),(',',t['fg'])],[('  "stats": ',t['blue']),('{ hp: 72, atk: 55, def: 86 }',t['purple'])],[('}',t['fg'])]]
    for i,parts in enumerate(rows):
        inner=''.join(f'<tspan fill="{cc}">{escape(s)}</tspan>' for s,cc in parts)
        b+=f'<text x="{jx+14}" y="{jy+52+i*18}" font-size="13" font-family="{MONO}" xml:space="preserve" class="reveal" style="animation-delay:{.3+i*.2:.1f}s">{inner}</text>'
    return b

def automation(t,es):
    c=t['green']
    b=proj_title(t,'Automatización de reportes' if es else 'Report automation',['Excel','VBA','Macros'],c,'P3')
    # spreadsheet
    x,y=28,98;cols=[34,70,70,70];rh=21
    b+=rect(x,y,264,rh*7+2,t['panel'],t['line'],6)
    keep={1,3,4,6}
    for r in range(7):
        yy=y+1+r*rh
        if r==0: b+=rect(x+1,yy,262,rh,mix(t['panel'],c,.25),'none',5)
        elif r in keep: b+=rect(x+1,yy,262,rh,mix(t['panel'],c,.08),'none',0)
        xx=x
        for k,w in enumerate(cols):
            if r==0: b+=txt(xx+w/2,yy+15,['#','A','B','C'][k],c,11,700,'middle',True)
            elif k==0: b+=txt(xx+w/2,yy+15,str(r),t['muted'],10,600,'middle',True)
            else: b+=rect(xx+10,yy+8,w-20-(r*k%3)*8,5,t['line'],'none',2)
            xx+=w
        b+=path(f'M{x} {yy+rh}H{x+264}',t['line'],1)
    b+=f'<rect x="{x}" y="{y+rh}" width="264" height="{rh}" fill="{c}" opacity=".22" class="motion"><animate attributeName="y" values="{";".join(str(y+1+r*rh) for r in range(1,7))}" dur="3s" calcMode="discrete" repeatCount="indefinite"/></rect>'
    # gear
    gx,gy=400,172
    b+=path(f'M292 {gy}H362',t['line'],2)+packet(f'M292 {gy}H362',c,1.6)+path(f'M438 {gy}H508',t['line'],2)+packet(f'M438 {gy}H508',c,1.6,.8)
    b+=f'<g class="spin"><circle cx="{gx}" cy="{gy}" r="30" fill="none" stroke="{c}" stroke-width="10" stroke-dasharray="7 5.2"/></g>'
    b+=circle(gx,gy,24,mix(t['panel'],c,.15),f'stroke="{c}" stroke-width="2"')+txt(gx,gy+5,'VBA',c,13,800,'middle',True)
    b+=txt(gx,gy+56,'filtrar · transformar' if es else 'filter · transform',t['muted'],11,600,'middle',True)
    # report document with bar chart
    rx,ry=508,92
    b+=f'<path d="M{rx} {ry+8} a8 8 0 0 1 8 -8 h236 l20 20 v142 a8 8 0 0 1 -8 8 h-248 a8 8 0 0 1 -8 -8 z" fill="{t["panel"]}" stroke="{t["line"]}"/>'
    b+=txt(rx+16,ry+26,'reporte.xlsx' if es else 'report.xlsx',t['fg'],13,700,mono=True)+rect(rx+16,ry+36,120,5,t['line'],'none',2)
    vals=[.45,.7,.55,.9,.65,.8,1.0]
    for i,v in enumerate(vals):
        bh=80*v;bx=rx+22+i*34;by=ry+150-bh
        b+=f'<rect x="{bx}" y="{by:.0f}" width="22" height="{bh:.0f}" rx="3" fill="{c if i==6 else mix(t["panel"],c,.55)}"><animate attributeName="height" values="0;{bh:.0f};{bh:.0f}" keyTimes="0;.3;1" dur="6s" begin="{i*.1:.1f}s" repeatCount="indefinite"/><animate attributeName="y" values="{ry+150};{by:.0f};{by:.0f}" keyTimes="0;.3;1" dur="6s" begin="{i*.1:.1f}s" repeatCount="indefinite"/></rect>'
    b+=path(f'M{rx+16} {ry+151}H{rx+262}',t['line'])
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
        save('microservices',theme,lang,300,'.NET microservices — conceptual illustration',microservices(t,es),'dots')
        save('pokedex',theme,lang,272,'Pokedex App — conceptual illustration',pokedex(t,es),'lines')
        save('automation',theme,lang,272,'Report automation — conceptual illustration',automation(t,es),'grid')
        save('footer',theme,lang,120,'Profile footer',footer(t,es),'plain')
if __name__=='__main__': generate()
