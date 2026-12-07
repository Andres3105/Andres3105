"""Generate profile metrics using GitHub GraphQL and REST, no dependencies.
Without --placeholder the script requires GH_TOKEN. On API error it exits
before writing any assets, retaining the previous successful snapshot.
"""
import argparse, datetime as dt, json, math, os, urllib.request, urllib.parse
from collections import Counter
from design import THEMES, SANS, section, txt, rect, path, circle, poly, pulse, mix, save
QUERY='''query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){contributionsCollection(from:$from,to:$to){totalCommitContributions totalPullRequestContributions totalIssueContributions contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount contributionLevel}}}}}}'''
LEVELS={'NONE':0,'FIRST_QUARTILE':1,'SECOND_QUARTILE':2,'THIRD_QUARTILE':3,'FOURTH_QUARTILE':4}

def request(url,token,payload=None):
    data=json.dumps(payload).encode() if payload is not None else None
    req=urllib.request.Request(url,data=data,headers={'Authorization':f'Bearer {token}','Accept':'application/vnd.github+json','User-Agent':'andres3105-profile-generator','Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=40) as res: return json.load(res)
def fetch(login,token):
    now=dt.datetime.now(dt.timezone.utc); start=now-dt.timedelta(days=364)
    result=request('https://api.github.com/graphql',token,{'query':QUERY,'variables':{'login':login,'from':start.replace(hour=0,minute=0,second=0,microsecond=0).isoformat(),'to':now.isoformat()}})
    if result.get('errors'): raise RuntimeError('GitHub GraphQL returned errors: '+str(result['errors']))
    coll=result['data']['user']['contributionsCollection']; langs=Counter(); page=1; repos=[]
    while True:
        items=request(f'https://api.github.com/users/{urllib.parse.quote(login,safe="")}/repos?type=owner&per_page=100&page={page}',token)
        repos.extend(items)
        if len(items)<100: break
        page+=1
    for repo in repos:
        if repo['fork'] or repo['private']: continue
        langs.update(request(f'https://api.github.com/repos/{urllib.parse.quote(login,safe="")}/{urllib.parse.quote(repo["name"],safe="")}/languages',token))
    return coll,langs,len([r for r in repos if not r['private']]),now.date().isoformat()

MONTHS={'es':['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic'],'en':['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']}

def streaks(days):
    best=cur=0
    for d in days:
        cur=cur+1 if d['contributionCount']>0 else 0; best=max(best,cur)
    cur=0
    for d in reversed(days):
        if d['contributionCount']>0: cur+=1
        elif cur==0 and d is days[-1]: continue  # today may still be empty
        else: break
    return best,cur

def overview(t,es,coll,nrepos,date,weeks,total):
    b=section(t,'04 /','ACTIVIDAD EN GITHUB' if es else 'GITHUB ACTIVITY')
    # main panel: big total + weekly area chart from real calendar data
    b+=rect(28,62,476,196,t['panel'],t['line'],14)
    b+=txt(48,94,'Contribuciones · 365 días' if es else 'Contributions · 365 days',t['muted'],13,600,mono=True)
    b+=f'<text x="46" y="146" font-size="50" font-weight="800" font-family="{SANS}" fill="url(#ink)" class="rise">{total:,}</text>'
    sums=[sum(d['contributionCount'] for d in w['contributionDays']) for w in weeks] or [0]
    top=max(sums) or 1; x0,x1,y0,y1=48,484,240,166; n=max(1,len(sums)-1)
    pts=[(x0+(x1-x0)*i/n, y0-(y0-y1)*v/top) for i,v in enumerate(sums)]
    line='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
    b+=f'<path d="{line} L{x1} {y0} L{x0} {y0} Z" fill="url(#area)"/>'
    b+=f'<path d="{line}" fill="none" stroke="{t["blue"]}" stroke-width="2" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" values="1;0;0" keyTimes="0;.35;1" dur="8s" repeatCount="indefinite"/></path>'
    i=max(range(len(sums)),key=lambda k:sums[k]); b+=pulse(round(pts[i][0],1),round(pts[i][1],1),t['purple'],3.5)
    b+=txt(484,94,'↑ '+(f'{top} máx/sem' if es else f'{top} max/wk'),t['purple'],12,700,'end',True)
    # side tiles
    best,cur=streaks([d for w in weeks for d in w['contributionDays']])
    tiles=[('Commits',coll['totalCommitContributions'],t['blue'],coll['totalCommitContributions']/max(1,total)),
           ('Pull requests',coll['totalPullRequestContributions'],t['purple'],coll['totalPullRequestContributions']/max(1,total)),
           ('Repos públicos' if es else 'Public repos',nrepos,t['green'],None),
           ('Mejor racha' if es else 'Best streak',f'{best}d',t['orange'],None)]
    for k,(label,value,c,ratio) in enumerate(tiles):
        x=520+(k%2)*140; y=62+(k//2)*100
        b+=rect(x,y,132,92,t['panel'],t['line'],12)+rect(x+14,y+16,8,8,c,'none',2)
        b+=txt(x+28,y+24,label,t['muted'],11,600)+txt(x+14,y+60,f'{value:,}' if isinstance(value,int) else value,c,28,800)
        if ratio is not None:
            b+=rect(x+14,y+72,104,5,t['grid'],'none',2)+rect(x+14,y+72,max(3,104*min(1,ratio)),5,c,'none',2)
        else:
            b+=txt(x+14,y+80,('racha actual: ' if es else 'current: ')+f'{cur}d' if k==3 else ('propios · sin forks' if es else 'owned · no forks'),t['muted'],10,500,mono=True)
    b+=txt(792,276,date,t['muted'],11,500,'end',True)
    defs=f'<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{t["blue"]}" stop-opacity=".35"/><stop offset="1" stop-color="{t["blue"]}" stop-opacity="0"/></linearGradient>'
    return b,defs

def languages(t,es,langs):
    b=section(t,'05 /','LENGUAJES · REPOSITORIOS PÚBLICOS' if es else 'LANGUAGES · PUBLIC REPOSITORIES')
    colors=[t['blue'],t['purple'],t['green'],t['orange'],t['pink'],t['muted']]; denom=sum(langs.values()); items=langs.most_common(5)
    other=denom-sum(v for _,v in items)
    if other: items.append(('Otros' if es else 'Other',other))
    if not denom: return b+txt(410,140,'Sin datos de lenguajes' if es else 'No language data',t['muted'],20,600,'middle')
    cx,cy,r=150,160,74; circ=2*math.pi*r; acc=0
    b+=circle(cx,cy,r,'none',f'stroke="{t["grid"]}" stroke-width="26"')
    for i,(name,v) in enumerate(items):
        seg=circ*v/denom; gap=2 if len(items)>1 else 0
        b+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{colors[i]}" stroke-width="26" stroke-dasharray="{max(0.1,seg-gap):.2f} {circ:.2f}" stroke-dashoffset="{-acc:.2f}" transform="rotate(-90 {cx} {cy})" class="reveal" style="animation-delay:{i*.15:.2f}s"/>'
        acc+=seg
    b+=f'<circle cx="{cx}" cy="{cy}" r="{r+20}" fill="none" stroke="{t["line"]}" stroke-dasharray="2 6" class="spin"/>'
    b+=txt(cx,cy-4,f'{100*items[0][1]/denom:.0f}%',t['fg'],28,800,'middle')+txt(cx,cy+18,items[0][0][:12],colors[0],13,700,'middle',True)
    top=items[0][1]
    for i,(name,v) in enumerate(items):
        y=78+i*30; x=300
        b+=circle(x+5,y+9,5,colors[i])+txt(x+18,y+14,name[:22],t['fg'],14,600)
        b+=rect(x+150,y+4,250,10,t['grid'],'none',5)
        bw=max(4,250*v/top)
        b+=f'<rect x="{x+150}" y="{y+4}" width="{bw:.1f}" height="10" rx="5" fill="{colors[i]}"><animate attributeName="width" from="0" to="{bw:.1f}" dur="1.2s" begin="{i*.12:.2f}s" fill="freeze"/></rect>'
        b+=txt(792,y+14,f'{100*v/denom:.1f}%',t['muted'],13,600,'end',True)
    b+=txt(300,272,'Bytes de código · excluye forks · no mide dominio' if es else 'Code bytes · excludes forks · not a proficiency score',t['muted'],11,500,mono=True)
    return b

def grid_layout(weeks,x0=64,y0=88,cell=13.4):
    step=min(cell,(792-x0)/max(1,len(weeks)));size=step-2.4
    return step,size,[(i,d,x0+i*step,y0+d['weekday']*step) for i,w in enumerate(weeks) for d in w['contributionDays']]

def month_labels(t,es,weeks,step,x0,y):
    out='';last=None
    for i,w in enumerate(weeks):
        m=int(w['contributionDays'][0]['date'][5:7])
        if m!=last and i<len(weeks)-2:
            out+=txt(x0+i*step,y,MONTHS['es' if es else 'en'][m-1],t['muted'],11,600,mono=True);last=m
    return out

def legend(t,es,y,label):
    b=txt(28,y,label,t['fg'],13,600)+txt(650,y,'Menos' if es else 'Less',t['muted'],11,500,'end')
    for i,c in enumerate(t['heat']):b+=rect(658+i*17,y-11,13,13,c,'none',3)
    return b+txt(746,y,'Más' if es else 'More',t['muted'],11,500)

def contributions(t,es,weeks,total):
    b=section(t,'06 /','MAPA DE CONTRIBUCIONES' if es else 'CONTRIBUTION MAP')
    step,size,cells=grid_layout(weeks)
    b+=month_labels(t,es,weeks,step,64,78)
    for k,lab in [(1,'Lun' if es else 'Mon'),(3,'Mié' if es else 'Wed'),(5,'Vie' if es else 'Fri')]:
        b+=txt(28,88+k*step+size-2,lab,t['muted'],10,600,mono=True)
    best=max(cells,key=lambda c:c[1]['contributionCount'],default=None)
    for i,d,x,y in cells:
        lev=LEVELS.get(d['contributionLevel'],0)
        b+=rect(f'{x:.1f}',f'{y:.1f}',f'{size:.1f}',f'{size:.1f}',t['heat'][lev],'none',3,f'class="reveal" style="animation-delay:{i*.012:.2f}s"')
    if best and best[1]['contributionCount']:
        _,d,x,y=best
        b+=rect(f'{x-2:.1f}',f'{y-2:.1f}',f'{size+4:.1f}',f'{size+4:.1f}','none',t['orange'],4,'stroke-width="1.5"')
        b+=txt(792,33,('mejor día: ' if es else 'best day: ')+f"{d['date']} · {d['contributionCount']}",t['orange'],11,700,'end',True)
    last=cells[-1] if cells else None
    if last:
        _,_,x,y=last;b+=pulse(round(x+size/2,1),round(y+size/2,1),t['blue'],2.5)
    b+=legend(t,es,214,(f'{total} contribuciones en el último año' if es else f'{total} contributions in the last year'))
    return b

def snake(t,es,weeks,total):
    b=section(t,'06 /','RECORRIDO ANIMADO' if es else 'ANIMATED CONTRIBUTION TRAIL')
    step,size,_=grid_layout(weeks,48,70,14)
    ordered=[]
    for i,w in enumerate(weeks):
        for d in sorted(w['contributionDays'],key=lambda d:d['weekday'],reverse=bool(i%2)):
            ordered.append((48+i*step,70+d['weekday']*step,d))
    n=max(1,len(ordered)); dur=40; eat_end=.85; lead=.15
    for k,(x,y,d) in enumerate(ordered):
        lev=LEVELS.get(d['contributionLevel'],0); c=t['heat'][lev]
        if lev:
            f=eat_end*(k+.5)/n+5*lead/dur
            b+=f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" rx="3" fill="{c}"><animate attributeName="fill" values="{c};{c};{t["heat"][0]};{t["heat"][0]};{c}" keyTimes="0;{f:.4f};{min(.999,f+.004):.4f};.97;1" dur="{dur}s" repeatCount="indefinite"/></rect>'
        else:
            b+=rect(f'{x:.1f}',f'{y:.1f}',f'{size:.1f}',f'{size:.1f}',c,'none',3)
    if ordered:
        pts=[(x+size/2,y+size/2) for x,y,_ in ordered]
        d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
        kt=f'keyPoints="0;1;1" keyTimes="0;{eat_end};1" calcMode="linear"'
        segs=''
        for j in range(6,0,-1):
            col=t['purple'] if j>1 else t['pink']
            # negative begin puts the head ahead of the tail; no element waits off-path
            segs+=f'<rect x="{-size/2:.1f}" y="{-size/2:.1f}" width="{size:.1f}" height="{size:.1f}" rx="4" fill="{col}" opacity="{1-(j-1)*.13:.2f}"><animateMotion path="{d}" dur="{dur}s" begin="{-(6-j)*lead:.2f}s" {kt} repeatCount="indefinite"/></rect>'
        b+=f'<g class="motion">{segs}</g>'
    b+=legend(t,es,206,(f'{total} contribuciones · la serpiente recorre el calendario real' if es else f'{total} contributions · the snake walks the real calendar'))
    return b

def isometric(t,es,weeks,total):
    b=section(t,'06 /','CONTRIBUCIONES EN RELIEVE' if es else 'CONTRIBUTION RELIEF')
    ux,uy=12.2,3.1; vx,vy=-11,6.6; ox=110; oy=96
    cells=[(i,d) for i,w in enumerate(weeks) for d in w['contributionDays']]
    cells.sort(key=lambda c:(c[1]['weekday'],c[0]))
    shade=lambda c,k:mix(c,'#000000',k)
    for i,d in cells:
        wd=d['weekday'];lev=LEVELS.get(d['contributionLevel'],0);c=t['heat'][lev]
        h=2+lev*9
        px=ox+i*ux+wd*vx; py=oy+i*uy+wd*vy
        p0=(px,py-h);p1=(px+ux,py+uy-h);p2=(px+ux+vx,py+uy+vy-h);p3=(px+vx,py+vy-h)
        down=lambda p:(p[0],p[1]+h)
        g=poly([p3,p2,down(p2),down(p3)],shade(c,.28))+poly([p1,p2,down(p2),down(p1)],shade(c,.45))+poly([p0,p1,p2,p3],c,shade(c,.15),'stroke-width=".6"')
        b+=f'<g class="rise" style="animation-delay:{i*.01:.2f}s">{g}</g>' if lev else g
    b+=legend(t,es,312,(f'{total} contribuciones · altura según nivel de GitHub' if es else f'{total} contributions · height by GitHub level'))
    return b

def render(data=None):
    for lang in ['es','en']:
      es=lang=='es'
      for theme,t in THEMES.items():
        if not data:
            b=section(t,'04 /','ACTIVIDAD EN GITHUB' if es else 'GITHUB ACTIVITY')
            b+=txt(410,95,'Estadísticas pendientes de actualización' if es else 'Statistics awaiting first update',t['fg'],23,650,'middle')+txt(410,129,'Se generarán con datos de GitHub Actions.' if es else 'Generated from GitHub data by GitHub Actions.',t['muted'],16,400,'middle')
            for name in ['overview','languages','contributions','snake','isometric']:
                save(name,theme,lang,160,'Statistics pending first update',b)
            continue
        coll,langs,nrepos,date=data; cal=coll['contributionCalendar']; weeks=cal['weeks']; total=cal['totalContributions']
        b,defs=overview(t,es,coll,nrepos,date,weeks,total)
        save('overview',theme,lang,290,'GitHub contribution overview',b,'glow',defs)
        save('languages',theme,lang,290,'Public repository language distribution',languages(t,es,langs),'dots')
        save('contributions',theme,lang,234,'GitHub contribution calendar',contributions(t,es,weeks,total),'grid')
        save('snake',theme,lang,226,'Animated contribution trail',snake(t,es,weeks,total),'lines')
        save('isometric',theme,lang,332,'GitHub contribution relief',isometric(t,es,weeks,total),'plain')

def main():
    p=argparse.ArgumentParser();p.add_argument('--placeholder',action='store_true');p.add_argument('--login',default='Andres3105');args=p.parse_args()
    if args.placeholder:render();return
    token=os.getenv('GH_TOKEN')
    if not token:raise SystemExit('GH_TOKEN is required for live updates.')
    render(fetch(args.login,token))
if __name__=='__main__':main()
