"""Generate the course maps. Coordinates are SVG pixels."""
from pathlib import Path
from html import escape

out = Path(__file__).resolve().parents[1] / 'diagrams'
ink = '#193e33'
grey = '#536558'
blue, green, purple, orange = '#28575c', '#285a3b', '#69457b', '#90481b'
fills = {blue:'#d4e8e8',green:'#d6e9ce',purple:'#e9dff0',orange:'#f9ddab'}

def rect(x,y,w,h,fill,r=14):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')

def label(x,y,s,size=19,color=ink,bold=600,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{bold}" text-anchor="{anchor}">{escape(s)}</text>')

def start(title,sub,h):
    svg.clear()
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}" font-family="DejaVu Sans, sans-serif" role="img"><title>{title}</title><desc>{sub}</desc>')
    rect(0,0,960,h,'#fbf5e8',20)
    rect(0,0,960,104,ink,18)
    label(32,45,title,29,'white',700)
    label(32,79,sub,18,'#f3deae',400)

def save(name):
    (out / (name+'.svg')).write_text('\n'.join(svg+['</svg>'])+'\n')

def arrow(x,y,end,color=grey):
    d=1 if end>x else -1
    svg.append(f'<path d="M{x} {y} H{end} m{-10*d} -7 l{10*d} 7 l{-10*d} 7" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"/>')

svg=[]
def icon(x,y,kind,c):
    """Draw a small ink illustration around a local origin."""
    svg.append(f'<g transform="translate({x} {y})" stroke="{ink}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" fill="#fffdf3">')
    svg.append(f'<path fill="{fills[c]}" stroke="none" d="M-58 5 Q-72 -39 -16 -45 T57 -12 Q80 30 20 42 T-58 5"/>')
    paths = {
        'globe':'M0 -34 A34 34 0 1 1 -0.1 -34 Z M0 -34 C-30 -17 -16 29 0 34 C16 29 30 -17 0 -34 M-33 0 H33 M-28 -18 Q0 -10 28 -18 M-28 18 Q0 10 28 18',
        'terminal':'M-42 -29 H42 V28 H-42 Z M-42 -15 H42 M-27 -4 L-16 5 -27 14 M-9 14 H10',
        'mail':'M-41 -23 H41 V25 H-41 Z M-41 -23 L0 7 41 -23 M-40 24 L-12 0 M40 24 L12 0',
        'db':'M-33 -23 V23 C-33 40 33 40 33 23 V-23 Z M-33 -23 C-33 -39 33 -39 33 -23 S-33 -7 -33 -23 M-33 -7 C-33 9 33 9 33 -7 M-33 9 C-33 25 33 25 33 9',
        'file':'M-24 -35 H9 L26 -18 V34 H-24 Z M9 -35 V-18 H26 M-12 -7 H11 M-12 5 H14 M-12 17 H5',
        'web':'M-38 -28 H38 V19 H-38 Z M-38 -16 H38 M-16 -7 L-25 1 -16 9 M16 -7 L25 1 16 9 M4 -9 L-4 11 M-38 19 L-48 29 H48 L38 19',
        'server':'M-35 -28 H35 V-4 H-35 Z M-35 3 H35 V27 H-35 Z M-25 -16 H-11 M-25 15 H-11 M17 -16 H24 M17 15 H24',
        'shop':'M-30 -8 V30 H30 V-8 M-40 -8 L-30 -30 H30 L40 -8 Q30 8 20 -8 Q10 8 0 -8 Q-10 8 -20 -8 Q-30 8 -40 -8 Z M-18 30 V8 H-3 V30 M8 8 H21 V18 H8 Z'
    }
    svg.append(f'<path d="{paths[kind]}"/><circle cx="40" cy="-29" r="6" fill="#f3b54c" stroke="none"/></g>')

start('From a web address to a product list','Follow each dotted trail from left to right. Each stop has a job to do.',1110)
routes = [
 ('Where does the request go?', [('globe','Find an address','F2B - 1',blue),('terminal','Telnet or curl','F2B - 2 / 3',blue),('mail','HTTP response','STATUS + BODY',purple)]),
 ('How does a snapshot reach the page?', [('db','PostgreSQL','B2F - 1 / 2',green),('file','Shell exports JSON','B2F - 3',green),('web','Server + JavaScript','F2B - 4 / 5',blue)]),
 ('Which products are in stock?', [('file','products.json','SAVED SNAPSHOT',green),('server','Python filters rows','B2F - 4',purple),('terminal','curl reads JSON','HTTP CLIENT',blue)]),
 ('What changes when you sell a keyboard?', [('db','Admin + SQLite','B2F - 6',green),('server','Django API','B2F - 5',purple),('shop','Angular or Vue','F2B - 6',blue)])]
for i,(heading,stops) in enumerate(routes):
    y=212+211*i
    label(35,y-65,f'0{i+1}',20,orange)
    label(85,y-65,heading,23)
    for j,(kind,action,track,c) in enumerate(stops):
        x=162+318*j
        icon(x,y,kind,c)
        label(x,y+72,action,20,ink,700,'middle')
        label(x,y+98,track,16,c,700,'middle')
        if j<2:
            bend=38 if (i+j)%2 else -38
            svg.append(f'<path d="M{x+79} {y} c60 {bend} 95 {-bend} 157 0" fill="none" stroke="{grey}" stroke-width="3" stroke-dasharray="4 7" stroke-linecap="round"/>')
            arrow(x+235,y,x+247)
    svg.append(f'<path d="M34 {y+117} H926" stroke="#d4d1ba"/>')
label(35,1004,'Programming logic along the way',21)
for i,topic in enumerate(['Structure','Variables','Operations','Loops','Scope','Binary']):
    x=94+154*i
    label(x,1045,'PL - '+str(i+1),17,orange,700,'middle')
    label(x,1075,topic,17,ink,500,'middle')
save('architecture')


for name,title,sub,steps in [
 ('dns','DNS resolution','An A record gives an IPv4 address. A name can have more than one.',[
 ('dig','DNS resolver','Ask for linuxforme.com',1),('dig','DNS resolver','Return the A records, if available',-1)]),
 ('http','Two HTTP requests','The same exchange is visible in the client and in the server log.',[
 ('curl','Python server','GET / HTTP/1.1',1),('curl','Python server','200 OK   +   index.html',-1),('curl','Python server','HEAD /missing HTTP/1.1',1),('curl','Python server','404 File not found   ·   headers only',-1)]),
 ('live','Follow a stock change','Save the change in Django admin first. Load products again to see it.',[
 ('Browser','Django','Admin saves Keyboard quantity 4',1),('Browser','Django','SQLite updated   ·   save confirmed',-1),('Browser','Django','Shop requests GET /product/',1),('Browser','Django','JSON includes quantity 4',-1)])]:
    start(title,sub,300+len(steps)*75)
    for x,t,c in [(135,steps[0][0],blue),(825,steps[0][1],green)]:
        icon(x,172,('web' if name=='live' else 'terminal') if x==135 else ('globe' if name=='dns' else 'server'),c)
        label(x,240,t,19,c,700,'middle')
        svg.append(f'<path d="M{x} 253 v{len(steps)*75+18}" stroke="{c}" stroke-width="2" stroke-dasharray="5 6"/>')
    for i,(_,_,text,d) in enumerate(steps):
        y=310+i*75
        label(480,y-13,text,20,ink,500,'middle')
        arrow(480-342*d,y,480+342*d,blue if d==1 else green)
    save(name)

start('Two tables, one brand','Follow brand_id across to the matching id. Both products refer to Apple.',376)
for x,t,c,rows in [(32,'product',blue,[('id','name','brand_id'),('1','iMac','10'),('2','MacBook','10')]),(594,'brand',green,[('id','name'),('10','Apple')])]:
    label(x,150,t,24,c)
    for i,row in enumerate(rows):
        rect(x,170+56*i,426 if x==32 else 334,52,fills[c] if i!=1 else '#fff',6)
        for j,value in enumerate(row):
            label(x+[18,100,292][j],203+56*i,value,19,c if i==0 else ink)
arrow(463,252,586,green)
svg.append('<path d="M463 308 H523 V252" stroke="#285a3b" stroke-width="3" fill="none"/>')
icon(800,324,'db',green)
save('relations')
