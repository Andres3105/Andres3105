"""Self-contained SVG design system; Python standard library only."""
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets'
THEMES={
'dark':dict(bg='#0d1117',panel='#161e2a',line='#303c50',fg='#f0f6fc',muted='#a5b4c8',blue='#65b5ff',purple='#b9a1ff',green='#56d88a',orange='#ffad71',pink='#ff8fac',grid='#263449',heat=['#1b2838','#164c48','#13766c','#15988a','#59dfbd']),
'light':dict(bg='#f6f8fc',panel='#ffffff',line='#d2dce9',fg='#18263c',muted='#52637a',blue='#0969da',purple='#7042bd',green='#187747',orange='#a64d0b',pink='#ae3463',grid='#dce5ef',heat=['#e0e8f0','#c1e9dd','#75c9b2','#29977c','#16654f'])}
W=820

def txt(x,y,s,c,size=18,weight=400,anchor='start',mono=False,extra=''):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" font-family="{"ui-monospace,Consolas,monospace" if mono else "system-ui,Segoe UI,Arial,sans-serif"}" {extra}>{escape(str(s))}</text>'
def rect(x,y,w,h,fill,stroke='none',r=12,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'
def path(d,c,width=1.5,extra=''):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def circle(x,y,r,c,extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def packet(d,c,dur=3,delay=0):
    return f'<circle r="4" fill="{c}" class="motion"><animateMotion path="{d}" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/></circle>'
def pulse(x,y,c):
    return circle(x,y,5,c)+f'<circle cx="{x}" cy="{y}" r="6" fill="none" stroke="{c}" class="motion"><animate attributeName="r" values="6;13;6" dur="2.8s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0;.7" dur="2.8s" repeatCount="indefinite"/></circle>'
def svg(h,t,title,body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" stroke="{t['grid']}" stroke-width="1" fill="none"/></pattern><linearGradient id="wash" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{t['blue']}" stop-opacity=".10"/><stop offset="1" stop-color="{t['purple']}" stop-opacity=".03"/></linearGradient><clipPath id="frame"><rect x="1" y="1" width="818" height="{h-2}" rx="16"/></clipPath></defs><style>.motion{{pointer-events:none}} .cursor{{animation:blink 1.3s step-end infinite}} .reveal{{animation:reveal .5s ease-out both}} @keyframes reveal{{from{{opacity:0}}to{{opacity:1}}}} @keyframes blink{{50%{{opacity:0}}}} @media(prefers-reduced-motion:reduce){{.motion{{display:none!important}} .cursor,.reveal{{animation:none!important;opacity:1!important}}}}</style><g clip-path="url(#frame)">{rect(1,1,818,h-2,t['bg'],t['line'],16)}<rect width="820" height="{h}" fill="url(#grid)" opacity=".38"/><rect width="820" height="{h}" fill="url(#wash)"/>{body}</g>{rect(1,1,818,h-2,'none',t['line'],16)}</svg>'''
def save(name,theme,lang,h,title,body):
    p=ASSETS/f'{name}-{lang}-{theme}.svg'; p.parent.mkdir(exist_ok=True); p.write_text(svg(h,THEMES[theme],title,body),encoding='utf-8')
def tag(x,y,w,label,t,c):
    return rect(x,y,w,32,t['panel'],t['line'],8)+circle(x+13,y+16,3,c)+txt(x+24,y+21,label,t['fg'],13,600,mono=True)
def section(t,num,label):
    return txt(28,33,num,t['blue'],13,700,mono=True)+txt(70,33,label,t['muted'],13,600,mono=True)+path('M28 46H792',t['line'])

def generate():
    for lang in ['es','en']:
      es=lang=='es'
      for theme,t in THEMES.items():
        b=section(t,'01 /','PERFIL DE INGENIERÍA' if es else 'ENGINEERING PROFILE')
        for d in ['M0 100H48L86 138H118','M0 222H48L86 184H118','M820 100H772L734 138H702','M820 222H772L734 184H702']:
            b+=path(d,t['blue'],1.4,'opacity=".4"')+packet(d,t['blue'],4)
        b+=txt(410,84,'DESARROLLADOR BACKEND' if es else 'BACKEND DEVELOPER',t['blue'],17,700,'middle',True,'letter-spacing="3"')
        b+=txt(410,141,'Andrés Bohórquez',t['fg'],48,750,'middle')
        b+=txt(410,177,'C# / .NET / REST APIs / RabbitMQ',t['purple'],20,600,'middle',True)
        b+=rect(239,202,342,40,t['panel'],t['line'],20)+pulse(263,222,t['green'])+txt(282,228,'Abierto a oportunidades' if es else 'Open to opportunities',t['fg'],17,600)
        b+=txt(410,270,'BOGOTÁ, COLOMBIA  //  @ANDRES3105',t['muted'],13,600,'middle',True)
        save('header',theme,lang,292,'Andrés Bohórquez — Backend Developer',b)
        b=rect(19,18,782,230,t['panel'],t['line'],12)+path('M19 58H801',t['line'])
        for i,c in enumerate([t['pink'],t['orange'],t['green']]): b+=circle(37+i*16,38,4.5,c)
        b+=txt(410,43,'andres@backend: ~',t['muted'],14,600,'middle',True)
        lines=[('$ whoami',t['blue']),('  Andrés Bohórquez | C# / .NET',t['fg']),('$ cat stack.txt',t['blue']),('  SQL Server · RabbitMQ · REST APIs · PowerShell',t['fg']),('$ echo $STATUS',t['blue']),('  '+('Abierto a oportunidades' if es else 'Open to opportunities'),t['green'])]
        for i,(s,c) in enumerate(lines):
            y=83+i*25;b+=txt(39,y,s,c,17,500,mono=True,extra=f'class="reveal" style="animation-delay:{i*.45}s"')
        b+=rect(40,223,9,15,t['blue'],'none',1,'class="cursor"')+txt(780,237,'DEMO',t['muted'],11,600,'end',True)
        save('terminal',theme,lang,266,'Terminal — professional profile, illustrative',b)
        b=section(t,'02 /','STACK TÉCNICO' if es else 'TECH STACK')
        groups=[('BACKEND',['C#','.NET 8','.NET Framework','Java','REST APIs'],t['purple']),('DATA & MESSAGING',['SQL Server','T-SQL','MySQL','RabbitMQ'],t['blue']),('AUTOMATION / DEVOPS',['PowerShell','Azure DevOps','Git','Docker','n8n'],t['green']),('TESTING / FRONTEND',['Selenium','Angular','JavaScript','HTML','CSS'],t['orange'])]
        for i,(label,items,c) in enumerate(groups):
            y=62+i*78;b+=txt(30,y+14,label,c,13,700,mono=True);x=30
            for item in items:
                w=max(64, len(item)*8+36);b+=f'<g class="reveal" style="animation-delay:{i*.12+(x-30)/2400:.2f}s">'+tag(x,y+24,w,item,t,c)+'</g>';x+=w+9
        save('stack',theme,lang,385,'Technologies grouped by specialty',b)
        b=section(t,'03 /','FACTURACIÓN ELECTRÓNICA · ESQUEMA CONCEPTUAL' if es else 'ELECTRONIC INVOICING · CONCEPTUAL FLOW')
        nodes=[('SQL Server','Stored procedures',t['blue']),('DTO','Mapeo / Mapping',t['purple']),('UBL 2.1','XML / JSON',t['blue']),('RabbitMQ','Message queue',t['orange']),('.NET Worker','Async processing',t['purple']),('Estupendo','REST API',t['green'])]
        pos=[(28,72),(317,72),(606,72),(606,214),(317,214),(28,214)]; nw=186;nh=68
        for d,c in [('M214 106H317',t['blue']),('M503 106H606',t['purple']),('M699 140V214',t['orange']),('M606 248H503',t['orange']),('M317 248H214',t['green'])]:b+=path(d,t['line'],2)+packet(d,c,2.8)
        for (x,y),(title,sub,c) in zip(pos,nodes):b+=rect(x,y,nw,nh,t['panel'],t['line'],10)+rect(x+1,y+1,4,nh-2,c,'none',2)+txt(x+nw/2,y+27,title,c,21,700,'middle')+txt(x+nw/2,y+49,sub,t['muted'],13,500,'middle')
        b+=txt(410,177,'Procesamiento asíncrono' if es else 'Asynchronous processing',t['muted'],17,600,'middle')
        b+=txt(410,310,'Validación · estados · excepciones · reintentos' if es else 'Validation · status tracking · exceptions · retries',t['muted'],15,500,'middle')
        save('pipeline',theme,lang,334,'Conceptual electronic invoicing flow',b)
        projects=[('microservices','Microservicios .NET' if es else '.NET Microservices','C#  /  .NET  /  Docker',t['purple'],['Service A','Service B','Service C']),('pokedex','Pokedex App','REST APIs  /  Frontend  /  Backend',t['blue'],['UI','API','Data']),('automation','Automatización de reportes' if es else 'Report automation','Excel  /  Macros  /  Automation',t['green'],['Input','Filter','Report'])]
        for name,title,sub,c,labels in projects:
            b=txt(28,42,title,t['fg'],27,700)+txt(28,69,sub,c,15,600,mono=True)
            for i,label in enumerate(labels):
                x=28+i*265;y=93;b+=rect(x,y,234,46,t['panel'],t['line'],9)+circle(x+20,y+23,5,c)+txt(x+36,y+29,label,t['fg'],16,600)
                if i<2:
                    d=f'M{x+234} 116H{x+265}';b+=path(d,t['line'],2)+packet(d,c,2.5,i*.5)
            save(name,theme,lang,159,title+' — conceptual illustration',b)
        b=path('M0 50H120L144 26H230',t['line'],2)+path('M820 50H700L676 26H590',t['line'],2)+packet('M0 50H120L144 26H230',t['blue'],5)+packet('M820 50H700L676 26H590',t['purple'],5)
        b+=txt(410,38,'Gracias por visitar mi perfil' if es else 'Thanks for visiting my profile',t['fg'],22,650,'middle')+txt(410,64,'@ANDRES3105  //  BOGOTÁ',t['muted'],13,600,'middle',True)
        save('footer',theme,lang,86,'Profile footer',b)
if __name__=='__main__': generate()
