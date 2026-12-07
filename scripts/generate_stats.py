"""Generate profile metrics using GitHub GraphQL and REST, no dependencies.
Without --placeholder the script requires GH_TOKEN. On API error it exits
before writing any assets, retaining the previous successful snapshot.
"""
import argparse, datetime as dt, json, os, urllib.request, urllib.parse
from collections import Counter
from design import THEMES, section, txt, rect, path, circle, packet, save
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

def render(data=None):
    for lang in ['es','en']:
      es=lang=='es'
      for theme,t in THEMES.items():
        b=section(t,'04 /','ACTIVIDAD EN GITHUB' if es else 'GITHUB ACTIVITY')
        if not data:
            b+=txt(410,95,'Estadísticas pendientes de actualización' if es else 'Statistics awaiting first update',t['fg'],23,650,'middle')+txt(410,129,'Se generarán con datos de GitHub Actions.' if es else 'Generated from GitHub data by GitHub Actions.',t['muted'],16,400,'middle')
            for name in ['overview','languages','contributions','snake','isometric']:
                save(name,theme,lang,160,'Statistics pending first update',b)
            continue
        coll,langs,nrepos,date=data; cal=coll['contributionCalendar']; weeks=cal['weeks']; total=cal['totalContributions']
        fields=[('Contribuciones' if es else 'Contributions',total),('Commits',coll['totalCommitContributions']),('Pull requests',coll['totalPullRequestContributions']),('Repos públicos' if es else 'Public repos',nrepos)]
        for i,(label,value) in enumerate(fields):
            x=28+(i%2)*388;y=60+(i//2)*88
            b+=rect(x,y,376,76,t['panel'],t['line'],10)+txt(x+16,y+25,label,t['muted'],15,600)+txt(x+16,y+57,f'{value:,}',t['blue'] if i!=3 else t['purple'],28,700)
        b+=txt(28,253,('Actividad de 365 días · repositorios públicos actuales' if es else '365-day activity · current public repository count'),t['muted'],13)+txt(792,253,date,t['muted'],12,500,'end',True)
        save('overview',theme,lang,272,'GitHub contribution overview',b)
        b=section(t,'05 /','LENGUAJES · REPOSITORIOS PÚBLICOS' if es else 'LANGUAGES · PUBLIC REPOSITORIES')
        colors=[t['blue'],t['purple'],t['green'],t['orange'],t['pink'],t['muted']]; denom=sum(langs.values()); items=langs.most_common(5)
        other=denom-sum(v for _,v in items)
        if other: items.append(('Otros' if es else 'Other',other))
        if not denom: b+=txt(410,103,'Sin datos de lenguajes' if es else 'No language data',t['muted'],20,600,'middle')
        else:
            x=28
            for i,(name,value) in enumerate(items):
                w=value/denom*764;b+=rect(x,62,w,15,colors[i],'none',0);x+=w
            for i,(name,value) in enumerate(items):
                y=106+(i//2)*34;x=28+(i%2)*388
                b+=circle(x+6,y-5,5,colors[i])+txt(x+20,y,name[:25],t['fg'],16,600)+txt(x+355,y,f'{100*value/denom:.1f}%',t['muted'],15,500,'end',True)
        b+=txt(28,223,'Bytes de código · excluye forks · no mide dominio' if es else 'Code bytes · excludes forks · not a proficiency score',t['muted'],13)
        save('languages',theme,lang,243,'Public repository language distribution',b)
        # Contribution data plotted using GitHub quartile levels, no synthetic counts.
        for name in ['contributions','snake','isometric']:
            b=section(t,'06 /',{'contributions':'MAPA DE CONTRIBUCIONES' if es else 'CONTRIBUTION MAP','snake':'RECORRIDO ANIMADO' if es else 'ANIMATED CONTRIBUTION TRAIL','isometric':'CONTRIBUCIONES EN RELIEVE' if es else 'CONTRIBUTION RELIEF'}[name]); coords=[]
            step=min(14,764/max(1,len(weeks))); size=step-2
            for i,week in enumerate(weeks):
                for day in week['contributionDays']:
                    x=28+i*step;y=75+day['weekday']*17;lev=LEVELS.get(day['contributionLevel'],0);c=t['heat'][lev];count=day['contributionCount'];coords.append((x+size/2,y+size/2))
                    if name=='isometric':
                        height=lev*3; b+=rect(x,y-height,size,size+height,c,t['bg'],2)+path(f'M{x} {y-height+size}H{x+size}',t['bg'],1)
                    else:b+=rect(x,y,size,size,c,'none',2)
            if name=='snake' and coords:
                # Serpentine route across actual dates, preserving original contributions.
                ordered=[]
                for i,week in enumerate(weeks):
                    days=sorted(week['contributionDays'],key=lambda d:d['weekday'],reverse=bool(i%2))
                    ordered.extend([(28+i*step+size/2,75+d['weekday']*17+size/2) for d in days])
                d='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in ordered)
                b+=f'<g class="motion"><circle r="5" fill="{t["purple"]}" stroke="{t["fg"]}" stroke-width="1"><animateMotion path="{d}" dur="36s" repeatCount="indefinite"/></circle><circle r="3" fill="{t["blue"]}"><animateMotion path="{d}" dur="36s" begin=".25s" repeatCount="indefinite"/></circle><circle r="2" fill="{t["blue"]}"><animateMotion path="{d}" dur="36s" begin=".5s" repeatCount="indefinite"/></circle></g>'
            b+=txt(28,222,('365 días · '+str(total)+' contribuciones' if es else '365 days · '+str(total)+' contributions'),t['fg'],14,600)
            b+=txt(620,222,'Menos' if es else 'Less',t['muted'],12,400,'end')
            for i,c in enumerate(t['heat']):b+=rect(630+i*18,209,14,14,c,'none',2)
            b+=txt(729,222,'Más' if es else 'More',t['muted'],12)
            save(name,theme,lang,241,'GitHub contribution calendar',b)

def main():
    p=argparse.ArgumentParser();p.add_argument('--placeholder',action='store_true');p.add_argument('--login',default='Andres3105');args=p.parse_args()
    if args.placeholder:render();return
    token=os.getenv('GH_TOKEN')
    if not token:raise SystemExit('GH_TOKEN is required for live updates.')
    render(fetch(args.login,token))
if __name__=='__main__':main()
