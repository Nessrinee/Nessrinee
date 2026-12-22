from html import escape as e
T={'dark':dict(bg='#0d1117',card='#111a27',line='#233247',text='#e6edf3',mute='#9aa8b8',acc='#22d3ee',acc2='#a78bfa'),
   'light':dict(bg='#ffffff',card='#f6f8fa',line='#d0d7de',text='#1f2328',mute='#57606a',acc='#0e7490',acc2='#6d28d9')}
SANS="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
def svg(w,h,body,label,css=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{e(label)}">'
            f'<style>text{{font-family:{SANS}}}.m{{font-family:{MONO}}}{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>')
def t(x,y,s,fill,size=15,extra=''):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" {extra}>{e(s)}</text>'
def box(x,y,w,h,c,r=14,stroke=None):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c["card"]}" stroke="{stroke or c["line"]}"/>'
