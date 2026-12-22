#!/usr/bin/env python3
"""Regenerates assets/ and README.md. Edit the data below, then: python scripts/build.py"""
import json,pathlib
from theme import *
ROOT=pathlib.Path(__file__).resolve().parent.parent
ICONS=json.loads((ROOT/'scripts/icons.json').read_text())
GH='https://github.com/Nessrinee'
RAW='https://raw.githubusercontent.com/Nessrinee/Nessrinee/output'
LINKEDIN='https://www.linkedin.com/in/nesrine-marouani-547651143/'
EMAIL='nesrine.marouani22@hotmail.com'
PORTFOLIO='https://devops-portfolio-three-liart.vercel.app/'
CREDLY='https://www.credly.com/badges/6618a670-75d7-4602-ad23-bf817696286b/public_url'

ABOUT=("I design, automate and operate production infrastructure, with a focus on **Kubernetes, AWS, Terraform and GitOps**. "
       "4.5+ years in cloud and DevOps, based in Tunisia, and open to relocation and visa sponsorship.")
PANEL=[("Focus",["Cloud-native platforms on Kubernetes and EKS","GitOps, secrets management, observability"]),
       ("Certifications",["AWS Cloud Practitioner (CLF-02)","In progress: CKA, AWS SA Associate"]),
       ("Planned",["HashiCorp Terraform Associate (2026)"]),
       ("Open to",["Platform, DevOps and cloud roles","International and global projects"])]
STACK=[("Cloud & orchestration",[("Kubernetes","kubernetes"),("AWS",None),("EKS","amazoneks"),("Docker","docker"),("Helm","helm")]),
       ("IaC & GitOps",[("Terraform","terraform"),("Argo CD","argo"),("GitHub Actions","githubactions"),("GitLab CI","gitlab"),("Ansible","ansible")]),
       ("Observability",[("Prometheus","prometheus"),("Grafana","grafana"),("Loki",None)]),
       ("Scripting & security",[("Python","python"),("Bash","gnubash"),("AWS IAM",None),("K8s RBAC","kubernetes")]),
       ("Used in projects",[("Node.js","nodedotjs"),("React","react"),("Nginx","nginx"),("Playwright",None),("SQLite","sqlite")])]
# slug, repo, title, description lines, tags
FEATURE=('eks','Multi-Environment-Infrastructure-Orchestration','Multi-environment EKS platform',
  ["A Kubernetes platform design on AWS EKS with dev, staging and production isolation:",
   "Terraform for infrastructure, Argo CD for GitOps delivery, External Secrets Operator",
   "and IRSA for workload identity, with Prometheus, Grafana and Loki for observability."],
  ["Kubernetes","AWS EKS","Terraform","Argo CD","Helm"])
CARDS=[('jobs','DevOps-Job-Application-Automation-','Job application automation',
  ["A CLI pipeline that scrapes DevOps listings,","scores them with LLaMA on Groq, tailors the CV","and compiles a PDF. Source code is private."],
  ["Python","Playwright","SQLite","LaTeX"]),
 ('shipkit','ShipKit-red','ShipKit',
  ["A digital store for DevOps infrastructure","bundles, with JWT auth, HMAC-signed license","keys and GitHub Actions CI/CD."],
  ["Node.js","React","Docker","Nginx"])]
NAV=[('about','About'),('stack','Stack'),('projects','Projects'),('activity','Activity'),('contact','Contact')]
HEADS={'about':'About me','stack':'Tech stack','projects':'Featured projects','activity':'GitHub activity','contact':"Let's work together"}

def hero(c):
    b=box(1,1,898,298,c,20)
    # decorative cluster: linked hexagons
    pts=[(720,80),(800,126),(720,172),(800,218),(640,126)]
    for a,z in [(0,1),(1,2),(2,3),(0,4),(4,2)]:
        b+=f'<path class="f" d="M{pts[a][0]} {pts[a][1]}L{pts[z][0]} {pts[z][1]}" stroke="{c["acc"]}" stroke-opacity=".5" stroke-width="1.5" stroke-dasharray="5 7" fill="none"/>'
    for i,(x,y) in enumerate(pts):
        col=c['acc'] if i%2==0 else c['acc2']
        b+=f'<path class="p" style="animation-delay:{i*.5}s" d="M{x} {y-24}l21 12v24l-21 12-21-12v-24z" fill="{c["card"]}" stroke="{col}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="5" fill="{col}"/>'
    b+=t(44,62,'$ kubectl get engineer',c['acc'],15,'class="m"')
    b+=t(42,122,'Nesrine Marouani',c['text'],48,'font-weight="700"')
    b+=t(44,156,'Cloud DevOps & Platform Engineer',c['acc2'],22,'font-weight="600"')
    lines=['I run Kubernetes platforms on AWS','I ship infrastructure as Terraform code','I deliver through GitOps with Argo CD']
    for i,s in enumerate(lines):
        b+=f'<g class="r" style="animation-delay:{i*3}s;opacity:{1 if i==0 else 0}">'+t(44,200,'> '+s,c['text'],17,'class="m"')+'</g>'
    b+=t(44,248,'Tunisia · Open to relocation and visa sponsorship',c['mute'],15)
    css=('.r{animation:r 9s infinite}@keyframes r{0%,30%{opacity:1}33.4%,100%{opacity:0}}'
         '.f{animation:f 1.5s linear infinite}@keyframes f{to{stroke-dashoffset:-24}}'
         '.p{animation:p 3s ease-in-out infinite}@keyframes p{50%{stroke-opacity:.35}}')
    return svg(900,300,b,'Nesrine Marouani, Cloud DevOps and Platform Engineer',css)
def nav(c,l): return svg(110,38,box(3,3,104,32,c,16)+t(55,24,l,c['acc'],14,'text-anchor="middle" font-weight="600"'),l)
def head(c,n,l):
    return svg(900,66,t(2,42,n,c['acc'],16,'class="m"')+t(34,44,l,c['text'],26,'font-weight="700"')+
      f'<rect x="{52+len(l)*13.6}" y="35" width="{846-len(l)*13.6}" height="1.5" fill="{c["line"]}"/>',l)
def about(c):
    b=''
    for i,(k,v) in enumerate(PANEL):
        x=1+(i%2)*454; y=1+(i//2)*108
        b+=box(x,y,444,98,c)+t(x+22,y+31,k,c['acc'],15,'font-weight="700"')
        for j,s in enumerate(v): b+=t(x+22,y+58+j*23,s,c['text'],15)
    return svg(900,216,b,'. '.join(k+': '+', '.join(v) for k,v in PANEL))
def stack(c):
    b=''
    for i,(g,items) in enumerate(STACK):
        y=4+i*52; x=196
        b+=t(4,y+25,g,c['mute'],14,'font-weight="600"')
        for name,ic in items:
            w=int(len(name)*8.2)+(46 if ic else 28)
            b+=box(x,y,w,38,c,10)
            if ic: b+=f'<path transform="translate({x+12},{y+11}) scale(.667)" d="{ICONS[ic]}" fill="{c["acc"]}"/>'
            b+=t(x+(36 if ic else 14),y+24,name,c['text'],14)
            x+=w+10
    return svg(900,264,b,'. '.join(g+': '+', '.join(n for n,_ in it) for g,it in STACK))
def tags(c,x,y,items):
    b=''
    for s in items:
        w=int(len(s)*7.6)+22
        b+=f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="13" fill="none" stroke="{c["line"]}"/>'+t(x+w/2,y+17,s,c['acc'],12,'text-anchor="middle" class="m"')
        x+=w+8
    return b
def card(c,p,w,h,flag=False):
    _,_,title,desc,tg=p
    b=box(1,1,w-2,h-2,c,16,c['acc'] if flag else None)+t(24,42,title,c['text'],23 if flag else 20,'font-weight="700"')
    if flag: b+=t(w-24,42,'Flagship',c['acc2'],14,'text-anchor="end" font-weight="600"')
    for i,s in enumerate(desc): b+=t(24,74+i*23,s,c['mute'],15)
    return svg(w,h,b+tags(c,24,h-46,tg),title+'. '+' '.join(desc))
def cta(c):
    b=box(1,1,898,148,c,20,c['acc'])+t(450,52,"Let's build a platform that holds up",c['text'],27,'text-anchor="middle" font-weight="700"')
    b+=t(450,84,'Platform, DevOps and cloud roles · international projects',c['mute'],15,'text-anchor="middle"')
    b+=f'<rect x="355" y="102" width="190" height="30" rx="15" fill="{c["acc"]}"/>'+t(450,122,'Connect on LinkedIn',c['bg'],14,'text-anchor="middle" font-weight="700"')
    return svg(900,150,b,'Connect on LinkedIn')
def social(c,k,v): return svg(300,74,box(5,5,290,64,c)+t(150,32,k,c['text'],16,'text-anchor="middle" font-weight="700"')+t(150,54,v,c['mute'],13,'text-anchor="middle"'),k+': '+v)

(ROOT/'assets').mkdir(exist_ok=True)
def asset(name,fn):
    for m,c in T.items(): (ROOT/f'assets/{name}-{m}.svg').write_text(fn(c))
def pic(name,alt,attr,base='assets'):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{base}/{name}-dark.svg">'
            f'<source media="(prefers-color-scheme: light)" srcset="{base}/{name}-light.svg">'
            f'<img alt="{e(alt)}" src="{base}/{name}-dark.svg" {attr}></picture>')
def link(url,inner): return f'<a href="{url}">{inner}</a>'
def heading(k):
    n=f'{[a for a,_ in NAV].index(k)+1:02d}'; asset('h-'+k,lambda c:head(c,n,HEADS[k]))
    return f'<a name="{k}"></a>\n'+pic('h-'+k,HEADS[k],'width="100%"')
def center(x): return f'<p align="center">\n{x}\n</p>'
full='width="100%"'
asset('hero',hero); asset('about',about); asset('stack',stack); asset('cta',cta)
out=[pic('hero','Nesrine Marouani, Cloud DevOps and Platform Engineer. Kubernetes, AWS, Terraform, GitOps.',full)]
items=[]
for k,l in NAV:
    asset('nav-'+k,lambda c,l=l:nav(c,l)); items.append(link('#'+k,pic('nav-'+k,l,'height="38"')))
out.append(center('\n'.join(items)))
panel_alt='. '.join(k+': '+', '.join(v) for k,v in PANEL)
out+=[heading('about'),ABOUT,pic('about',panel_alt,full),f'<p align="right"><a href="{CREDLY}">Verify my AWS certification</a></p>',
      heading('stack'),pic('stack','. '.join(g+': '+', '.join(n for n,_ in i) for g,i in STACK),full),heading('projects')]
asset('feature-eks',lambda c:card(c,FEATURE,900,200,True))
out.append(center(link(f'{GH}/{FEATURE[1]}',pic('feature-eks',FEATURE[2]+'. '+' '.join(FEATURE[3]),full))))
cs=[]
for p in CARDS:
    asset('card-'+p[0],lambda c,p=p:card(c,p,440,200))
    cs.append(link(f'{GH}/{p[1]}',pic('card-'+p[0],p[2]+'. '+' '.join(p[3]),'width="49%"')))
out.append(center('\n'.join(cs)))
out+=[heading('activity'),center(pic('activity','My GitHub contributions over the last 12 months, updated every 12 hours',full,RAW)),
      center(pic('snake','Snake animation eating my contribution graph',full,RAW)),
      heading('contact'),center(link(LINKEDIN,pic('cta','Connect with me on LinkedIn',full)))]
so=[]
for k,n,v,u in [('linkedin','LinkedIn','Nesrine Marouani',LINKEDIN),('email','Email','Say hello','mailto:'+EMAIL),('portfolio','Portfolio','See my work',PORTFOLIO)]:
    asset('social-'+k,lambda c,n=n,v=v:social(c,n,v)); so.append(link(u,pic('social-'+k,n,'width="33%"')))
out.append(center(''.join(so)))
(ROOT/'README.md').write_text('\n\n'.join(out)+'\n\n<!-- Generated by scripts/build.py. Icons: Simple Icons (CC0). -->\n')
