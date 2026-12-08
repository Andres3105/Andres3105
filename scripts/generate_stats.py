"""Generate profile metrics using GitHub GraphQL and REST, no dependencies.
Without --placeholder the script requires GH_TOKEN. On API error it exits
before writing any assets, retaining the previous successful snapshot.
"""
import argparse, datetime as dt, json, os, urllib.request, urllib.parse
from collections import Counter
from design import THEMES, SANS, label, txt, rect, path, pulse, save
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
    a=t['accent']
    b=label(t,'ACTIVIDAD · 365 DÍAS' if es else 'ACTIVITY · 365 DAYS',date)
    best,cur=streaks([d for w in weeks for d in w['contributionDays']])
    stats=[('Contribuciones' if es else 'Contributions',total),('Commits',coll['totalCommitContributions']),
           ('Pull requests',coll['totalPullRequestContributions']),('Repos públicos' if es else 'Public repos',nrepos),
           ('Mejor racha' if es else 'Best streak',f'{best}d')]
    for k,(name,v) in enumerate(stats):
        x=28+k*156
        b+=f'<text x="{x}" y="86" font-size="34" font-weight="300" font-family="{SANS}" fill="{a if k==0 else t["fg"]}" class="rise" style="animation-delay:{k*.1:.1f}s">{v:{"," if isinstance(v,int) else ""}}</text>'
        b+=txt(x,108,name,t['muted'],12,500,mono=True)
    sums=[sum(d['contributionCount'] for d in w['contributionDays']) for w in weeks] or [0]
    top=max(sums) or 1;n=max(1,len(sums)-1)
    pts=[(28+764*i/n,190-56*v/top) for i,v in enumerate(sums)]
    line='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
    b+=f'<path d="{line} L792 190 L28 190 Z" fill="url(#area)"/>'+path(line,a,1.5)
    i=max(range(len(sums)),key=lambda k:sums[k]);b+=pulse(round(pts[i][0],1),round(pts[i][1],1),a,3)
    defs=f'<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{a}" stop-opacity=".25"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></linearGradient>'
    return b,defs

def languages(t,es,langs):
    b=label(t,'LENGUAJES' if es else 'LANGUAGES','bytes · repos públicos sin forks' if es else 'bytes · public repos, no forks')
    denom=sum(langs.values());items=langs.most_common(5)
    if not denom: return b+txt(410,130,'Sin datos de lenguajes' if es else 'No language data',t['muted'],16,500,'middle')
    other=denom-sum(v for _,v in items)
    if other: items.append(('Otros' if es else 'Other',other))
    top=max(v for _,v in items)
    for i,(name,v) in enumerate(items):
        y=66+i*27;bw=max(3,540*v/top)
        b+=txt(28,y+5,name[:18],t['fg'],13,500,mono=True)+rect(180,y,540,2,t['line'],'none',0)
        b+=f'<rect x="180" y="{y-1}" width="{bw:.1f}" height="4" fill="{t["accent"]}"><animate attributeName="width" from="0" to="{bw:.1f}" dur="1.2s" fill="freeze"/></rect>'
        b+=txt(792,y+5,f'{100*v/denom:.1f}%',t['muted'],12,500,'end',True)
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

def legend(t,es,y,text):
    b=txt(28,y,text,t['muted'],12,500,mono=True)+txt(670,y,'Menos' if es else 'Less',t['muted'],11,500,'end')
    for i,c in enumerate(t['heat']):b+=rect(678+i*15,y-10,11,11,c,'none',1)
    return b+txt(758,y,'Más' if es else 'More',t['muted'],11,500)

def snake(t,es,weeks,total):
    b=label(t,'CONTRIBUCIONES' if es else 'CONTRIBUTIONS')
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
            b+=f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" rx="1" fill="{c}"><animate attributeName="fill" values="{c};{c};{t["heat"][0]};{t["heat"][0]};{c}" keyTimes="0;{f:.4f};{min(.999,f+.004):.4f};.97;1" dur="{dur}s" repeatCount="indefinite"/></rect>'
        else:
            b+=rect(f'{x:.1f}',f'{y:.1f}',f'{size:.1f}',f'{size:.1f}',c,'none',1)
    if ordered:
        pts=[(x+size/2,y+size/2) for x,y,_ in ordered]
        d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
        kt=f'keyPoints="0;1;1" keyTimes="0;{eat_end};1" calcMode="linear"'
        segs=''
        for j in range(6,0,-1):
            col=t['accent'] if j>1 else t['fg']
            # negative begin puts the head ahead of the tail; no element waits off-path
            segs+=f'<rect x="{-size/2:.1f}" y="{-size/2:.1f}" width="{size:.1f}" height="{size:.1f}" rx="1" fill="{col}" opacity="{1-(j-1)*.13:.2f}"><animateMotion path="{d}" dur="{dur}s" begin="{-(6-j)*lead:.2f}s" {kt} repeatCount="indefinite"/></rect>'
        b+=f'<g class="motion">{segs}</g>'
    b+=legend(t,es,206,(f'{total} contribuciones · la serpiente recorre el calendario real' if es else f'{total} contributions · the snake walks the real calendar'))
    return b

def render(data=None):
    for lang in ['es','en']:
      es=lang=='es'
      for theme,t in THEMES.items():
        if not data:
            b=label(t,'ACTIVIDAD' if es else 'ACTIVITY')
            b+=txt(410,95,'Estadísticas pendientes de actualización' if es else 'Statistics awaiting first update',t['fg'],20,500,'middle')+txt(410,129,'Se generarán con datos de GitHub Actions.' if es else 'Generated from GitHub data by GitHub Actions.',t['muted'],16,400,'middle')
            for name in ['overview','languages','snake']:
                save(name,theme,lang,160,'Statistics pending first update',b)
            continue
        coll,langs,nrepos,date=data; cal=coll['contributionCalendar']; weeks=cal['weeks']; total=cal['totalContributions']
        b,defs=overview(t,es,coll,nrepos,date,weeks,total)
        save('overview',theme,lang,212,'GitHub contribution overview',b,defs)
        save('languages',theme,lang,232,'Public repository language distribution',languages(t,es,langs))
        save('snake',theme,lang,226,'Animated contribution trail',snake(t,es,weeks,total))

def main():
    p=argparse.ArgumentParser();p.add_argument('--placeholder',action='store_true');p.add_argument('--login',default='Andres3105');args=p.parse_args()
    if args.placeholder:render();return
    token=os.getenv('GH_TOKEN')
    if not token:raise SystemExit('GH_TOKEN is required for live updates.')
    render(fetch(args.login,token))
if __name__=='__main__':main()
