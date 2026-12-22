#!/usr/bin/env python3
"""Builds dist/activity-{dark,light}.svg from the GitHub GraphQL API. --mock uses fake data for testing."""
import json,os,sys,pathlib,datetime,urllib.request
from theme import *
def fetch():
    q='query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'
    r=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':q,'variables':{'u':os.environ.get('GH_USER','Nessrinee')}}).encode(),
        {'Authorization':'bearer '+os.environ['GITHUB_TOKEN']})
    d=json.load(urllib.request.urlopen(r,timeout=30))
    if 'errors' in d: sys.exit(str(d['errors']))
    return d['data']['user']['contributionsCollection']['contributionCalendar']
def mock():
    s=datetime.date(2026,1,1)
    return {'totalContributions':123,'weeks':[{'contributionDays':[{'date':str(s+datetime.timedelta(w*7+i)),'contributionCount':(w*i)%5} for i in range(7)]} for w in range(51)]}
cal=mock() if '--mock' in sys.argv else fetch()
days=[d for w in cal['weeks'] for d in w['contributionDays']]
month=sum(d['contributionCount'] for d in days if d['date'][:7]==days[-1]['date'][:7])
best=run=0
for d in days:
    run=run+1 if d['contributionCount'] else 0; best=max(best,run)
weeks=[sum(d['contributionCount'] for d in w['contributionDays']) for w in cal['weeks'][-16:]]
out=pathlib.Path('dist'); out.mkdir(exist_ok=True)
for m,c in T.items():
    b=box(1,1,898,238,c,18)
    for i,(v,l) in enumerate([(cal['totalContributions'],'contributions, last 12 months'),(month,'this month'),(best,'longest streak in days')]):
        b+=t(36,58+i*66,str(v),c['acc'],30,'font-weight="700"')+t(36,78+i*66,l,c['mute'],13)
    top=max(weeks) or 1
    for i,v in enumerate(weeks):
        h=max(3,int(v/top*140)); x=330+i*34
        b+=f'<rect class="b" x="{x}" y="{190-h}" width="22" height="{h}" rx="4" fill="{c["acc"]}" style="animation-delay:{i*.05:.2f}s"/>'
    b+=t(330,218,'Contributions per week, last 16 weeks',c['mute'],13)
    css='.b{transform-box:fill-box;transform-origin:bottom;animation:g .8s ease-out backwards}@keyframes g{from{transform:scaleY(0)}}'
    (out/f'activity-{m}.svg').write_text(svg(900,240,b,'GitHub contribution activity',css))
