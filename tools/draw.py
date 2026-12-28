"""Generate the course maps. Coordinates are SVG pixels."""
from pathlib import Path
from html import escape

out = Path(__file__).resolve().parents[1] / 'diagrams'
ink = '#14283e'
grey = '#415976'
blue, green, purple, orange = '#1359b1', '#076c56', '#6643aa', '#974610'
fills = {blue:'#e5efff',green:'#daf5eb',purple:'#eee8ff',orange:'#ffedd7'}

def rect(x,y,w,h,fill,r=14):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')

def label(x,y,s,size=19,color=ink,bold=600,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{bold}" text-anchor="{anchor}">{escape(s)}</text>')

def start(title,sub,h):
    svg.clear()
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}" font-family="DejaVu Sans, sans-serif" role="img"><title>{title}</title><desc>{sub}</desc>')
    rect(0,0,960,h,'#f6f9fd',20)
    rect(0,0,960,104,ink,18)
    label(32,45,title,29,'white',700)
    label(32,79,sub,18,'#d0e3ff',400)

def save(name):
    (out / (name+'.svg')).write_text('\n'.join(svg+['</svg>'])+'\n')

def arrow(x,y,end,color=grey):
    d=1 if end>x else -1
    svg.append(f'<path d="M{x} {y} H{end} m{-10*d} -7 l{10*d} 7 l{-10*d} 7" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"/>')

def card(x,y,title,note,c,w=256):
    rect(x,y,w,84,fills[c])
    label(x+16,y+29,note,16,c,700)
    label(x+16,y+61,title,21)

svg=[]
start('How a product reaches the browser','Read each row from left to right. The arrows follow data on its way to the screen.',886)
for i,(heading,cards) in enumerate([
    ('01    Find a site and inspect HTTP', [('DNS lookup','F2B - 1',blue),('Telnet or curl','F2B - 2 / 3',blue),('HTTP response','STATUS + BODY',purple)]),
    ('02    Export a snapshot  /  chapters 8–13',[('PostgreSQL','B2F - 1 / 2   ·   SQL',green),('Shell export','B2F - 3   ·   JSON',green),('Server + JS','F2B - 4 / 5',blue)]),
    ('03    Filter the snapshot  /  chapter 17',[('products.json','SAVED FILE',green),('Python API','B2F - 4',purple),('curl','FILTERED JSON',blue)]),
    ('04    Read live stock  /  chapter 18',[('Admin + SQLite','B2F - 6',green),('Django API','B2F - 5',purple),('Angular or Vue','F2B - 6',blue)])]):
    y=154+i*154
    label(32,y-15,heading,19)
    for j,args in enumerate(cards):
        card(32+320*j,y,*args)
        if j: arrow(320*j-22,y+42,320*j+21)
label(32,759,'Programming logic across the course',19)
for i,topic in enumerate(['Structure','Variables','Operations','Loops','Scope','Binary']):
    x=32+151*i
    rect(x,777,141,80,fills[orange])
    label(x+12,805,'PL - '+str(i+1),16,orange)
    label(x+12,836,topic,17)
save('architecture')

for name,title,sub,steps in [
 ('dns','DNS resolution','An A record gives an IPv4 address. A name can have more than one.',[
 ('dig','DNS resolver','Ask for linuxforme.com',1),('dig','DNS resolver','Return the A records, if available',-1)]),
 ('http','Two HTTP requests','The same exchange is visible in the client and in the server log.',[
 ('curl','Python server','GET / HTTP/1.1',1),('curl','Python server','200 OK   +   index.html',-1),('curl','Python server','HEAD /missing HTTP/1.1',1),('curl','Python server','404 File not found   ·   headers only',-1)]),
 ('live','Follow a stock change','Save the change in Django admin first. Load products again to see it.',[
 ('Browser','Django','Admin saves Keyboard quantity 4',1),('Browser','Django','SQLite updated   ·   save confirmed',-1),('Browser','Django','Shop requests GET /product/',1),('Browser','Django','JSON includes quantity 4',-1)])]:
    start(title,sub,230+len(steps)*75)
    for x,t,c in [(135,steps[0][0],blue),(825,steps[0][1],green)]:
        rect(x-105,128,210,56,fills[c])
        label(x,164,t,21,c,700,'middle')
        svg.append(f'<path d="M{x} 184 v{len(steps)*75+18}" stroke="{c}" stroke-width="2" stroke-dasharray="5 6"/>')
    for i,(_,_,text,d) in enumerate(steps):
        y=244+i*75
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
svg.append('<path d="M463 308 H523 V252" stroke="#076c56" stroke-width="3" fill="none"/>')
save('relations')
