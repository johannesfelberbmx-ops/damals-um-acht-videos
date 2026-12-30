from art import *
# Farbwelt: heller Kalkstein und Kobaltblau, dazu Ziegelrot; Sommerhitze, am Ende Festnacht
MORGEN=[(0,(.27,.40,.68)),(.40,(.58,.66,.84)),(.58,(.97,.80,.72)),(.75,(1,.88,.70)),(1,(.98,.84,.68))]
MITTAG=[(0,(.12,.33,.66)),(.45,(.36,.62,.86)),(.72,(.80,.90,.94)),(1,(.92,.92,.86))]
HITZE=[(0,(.20,.30,.55)),(.45,(.60,.62,.70)),(.70,(.96,.84,.62)),(1,(.93,.80,.60))]
ABEND=[(0,(.22,.24,.50)),(.42,(.62,.42,.56)),(.62,(.97,.66,.44)),(.8,(1,.84,.54)),(1,(.98,.8,.55))]
FEST=[(0,(.02,.04,.14)),(.5,(.06,.10,.30)),(.8,(.16,.18,.44)),(1,(.2,.2,.42))]
KALK=[(.94,.88,.76),(.90,.82,.70),(.96,.92,.84),(.88,.80,.72),(.93,.85,.68)]
SCHIEFER=(.33,.39,.50); MAUER=(.74,.69,.62); HOLZ=(.50,.32,.19); SKIN=(.91,.71,.57); BLAU=(.16,.30,.62); ROT=(.80,.22,.20); WEISS=(.97,.95,.90); GOLD=(.93,.72,.28); LAMP=(1,.82,.45); EISEN=(.26,.27,.31)
spin=lambda a,b:(lambda t:a+(b-a)*ease(t/1.6))
SCENES=[
dict(say=[("Du wachst in Paris auf.",1),("Es ist acht Uhr früh.",1,"Es ist 8 Uhr früh."),("Das Jahr: siebzehnhundertneunundachtzig.",1,"Das Jahr 1789.")],txt=["Du wachst in Paris auf.","Es ist 8 Uhr früh.","Das Jahr: 1789"],hl=2,min=6,sfx=['bells']),
dict(say=[("Das Brot ist teuer.",1),("In der Stadt wächst die Wut.",2)],txt=["Das Brot ist teuer.","In der Stadt","wächst die Wut."],hl=0,min=4.1),
dict(say=[("Tausende holen sich am Morgen",2),("rund dreißigtausend Gewehre.",1,"rund 30.000 Gewehre.")],txt=["Tausende holen sich","am Morgen rund","30.000 Gewehre."],hl=2,hours=spin(8,10),sfx=['steps'],min=4.6),
dict(say=[("Doch das Pulver fehlt.",1),("Es liegt in der Bastije: zweihundertfünfzig Fässer.",2,"Es liegt in der Bastille 250 Fässer.")],txt=["Doch das Pulver fehlt.","Es liegt in der Bastille:","250 Fässer."],hl=2,hours=spin(10,11),min=5.4),
dict(say=[("Gegen halb zwei fallen die ersten Schüsse.",2)],txt=["Gegen halb zwei","fallen die ersten Schüsse."],hl=1,hours=spin(11,13.5),booms=[1.5,2.5,3.3],sfx=['rumble'],min=4.0),
dict(say=[("Am Nachmittag rollen fünf Kanonen vor das Tor.",3)],txt=["Am Nachmittag rollen","fünf Kanonen","vor das Tor."],hl=1,hours=spin(13.5,15.5),sfx=['rumble','steps'],min=4.2),
dict(say=[("Gegen siebzehn Uhr ergibt sich die Festung.",2,"Gegen 17 Uhr ergibt sich die Festung."),("Rund hundert Angreifer sind tot.",1,"Rund 100 Angreifer sind tot.")],txt=["Gegen 17 Uhr ergibt","sich die Festung. Rund","100 Angreifer sind tot."],hl=0,hours=spin(15.5,17),sfx=['wind'],min=5.2),
dict(say=[("In den Zellen sitzen",1),("nur sieben Gefangene.",1)],txt=["In den Zellen sitzen","nur sieben Gefangene."],hl=1,hours=spin(17,18),min=4.1),
dict(say=[("Dann wird die Festung",1),("Stein für Stein abgerissen.",1)],txt=["Dann wird die Festung","Stein für Stein abgerissen."],hl=1,sfx=['steps'],min=4.1),
dict(say=[("Seit achtzehnhundertachtzig ist der vierzehnte Juli",2,"Seit 1880 ist der 14. Juli"),("Frankreichs Nationalfeiertag.",1)],txt=["Seit 1880 ist","der 14. Juli Frankreichs","Nationalfeiertag."],hl=2,hours=21,booms=[.5,2.0,3.4],min=5.4),
]

def rect(c,x,y,w,h,col=None,a=1):
    if col: c.set_source_rgba(*col,a)
    c.rectangle(x,y,w,h); c.fill()
def kreis(c,x,y,r,col=None,a=1,sy=1):
    if col: c.set_source_rgba(*col,a)
    c.save(); c.translate(x,y); c.scale(1,sy); c.arc(0,0,r,0,2*pi); c.restore(); c.fill()
def linie(c,x0,y0,x1,y1,w,col=None):
    if col: c.set_source_rgb(*col)
    c.set_line_width(w); c.move_to(x0,y0); c.line_to(x1,y1); c.stroke()
def puff(c,x,y,u,s,col=(.93,.91,.88),seed=0,a=.9):
    "Pulverdampf, u=Sekunden seit dem Schuss"
    if u<0 or u>3: return
    r=random.Random(seed); m=ease(u/1.2); f=a*(1-u/3)
    for j in range(11): kreis(c,x+r.uniform(-1,1)*s*m,y-r.uniform(-.2,.8)*s*m-u*s*.2,s*r.uniform(.25,.5)*(.4+.6*m),mix(col,(.55,.52,.55),r.random()*.6),f)
def wolken(c,t,ys=(880,960),col=(1,1,1),a=.75):
    for x,y,s in((90,ys[0],1.1),(700,ys[1],1.35)):
        for d,e,r in((0,0,36),(46,16,50),(104,6,40),(54,-6,44),(150,-4,24)): kreis(c,x+d*s+t*9,y-e*s,r*s,col,a)
def bogen(c,x,b,w,h,col):
    "Rundbogenoeffnung"
    c.set_source_rgb(*col); c.move_to(x-w/2,b); c.line_to(x-w/2,b-h+w/2); c.arc(x,b-h+w/2,w/2,pi,2*pi); c.line_to(x+w/2,b); c.fill()
def haus(c,x,b,w,n,fh,seed=0,dark=0,tint=(.5,.55,.72),lit=0,laden=True):
    "Pariser Haus: heller Putz, hohe Fenster mit Laeden, Schieferdach mit Gauben"
    D=lambda q:mix(q,tint,dark); r=random.Random(seed); P=D(KALK[seed%5]); x0=x-w/2; H1=n*fh; y=b-H1
    rect(c,x0,y,w+1,H1,P); rect(c,x0+w*.93,y,w*.07,H1,mix(P,(0,0,0),.10)); LC=D([(.35,.50,.60),(.62,.36,.30),(.42,.52,.42),(.55,.55,.62)][seed%4])
    for k in range(n):
        yk=b-k*fh; rect(c,x0-3,yk-fh,w+6,fh*.05,mix(P,(1,1,1),.35))
        if k==0 and laden:
            rect(c,x0+w*.07,yk-fh*.80,w*.56,fh*.80,LC); rect(c,x0+w*.12,yk-fh*.60,w*.46,fh*.42,D((.24,.27,.34)) if r.random()>=lit else LAMP); rect(c,x0+w*.34,yk-fh*.60,w*.02,fh*.42,LC); rect(c,x0+w*.70,yk-fh*.72,w*.2,fh*.72,D((.34,.22,.17))); continue
        for u in(.20,.5,.80):
            ww=w*.13; hh=fh*.62; X=x0+w*u-ww/2; Y=yk-fh*.80; on=r.random()<lit
            rect(c,X-ww*.12,Y-ww*.12,ww*1.24,hh+ww*.24,mix(P,(1,1,1),.4)); rect(c,X,Y,ww,hh,LAMP if on else D((.33,.42,.54))); rect(c,X+ww*.45,Y,ww*.1,hh,WEISS if on else D((.85,.86,.86))); rect(c,X,Y+hh*.45,ww,ww*.1,WEISS if on else D((.85,.86,.86)))
            [rect(c,q,Y,ww*.5,hh,LC) for q in(X-ww*.64,X+ww*1.14)]
    S0=D(SCHIEFER); h=fh*.95; c.set_source_rgb(*S0); poly(c,[(x0-w*.03,y+1),(x0+w*.09,y-h),(x0+w*.91,y-h),(x0+w*1.03,y+1)]); rect(c,x0+w*.09,y-h-fh*.05,w*.82,fh*.06,mix(S0,(0,0,0),.2))
    for u in(.3,.7):
        X=x0+w*u; rect(c,X-w*.07,y-h*.70,w*.14,h*.52,mix(P,(1,1,1),.2)); rect(c,X-w*.045,y-h*.62,w*.09,h*.42,LAMP if r.random()<lit else D((.33,.42,.54))); c.set_source_rgb(*mix(S0,(0,0,0),.15)); poly(c,[(X-w*.10,y-h*.68),(X,y-h*.92),(X+w*.10,y-h*.68)])
    for u in(.12,.76): rect(c,x0+w*u,y-h*1.5,w*.12,h*.9,mix(P,(.6,.4,.35),.35)); [rect(c,x0+w*(u+.012+j*.038),y-h*1.62,w*.022,h*.14,D((.72,.40,.30))) for j in range(3)]
def zeile(c,x0,x1,b,w,seed,ns=(2,3),**k):
    r=random.Random(seed); x=x0; j=0
    while x<x1: w1=w*r.uniform(.85,1.15); haus(c,x+w1/2,b,w1,r.choice(ns),w*r.uniform(.40,.48),seed*7+j,**k); x+=w1+1; j+=1
def turm(c,x,b,w,h,col=MAUER,quader=True,seed=0,zinnen=True):
    "runder Festungsturm; x=Mitte"
    g=C.LinearGradient(x-w/2,0,x+w/2,0);
    for p,m,q in((0,(0,0,0),.22),(.3,(1,1,1),.22),(.6,(0,0,0),.02),(1,(0,0,0),.36)): g.add_color_stop_rgb(p,*mix(col,m,q))
    c.set_source(g); c.move_to(x-w*.54,b); c.line_to(x-w/2,b-h*.2); c.line_to(x-w/2,b-h); c.line_to(x+w/2,b-h); c.line_to(x+w/2,b-h*.2); c.line_to(x+w*.54,b); c.fill()
    if quader:
        r=random.Random(seed+5); q=w*.085
        for j in range(int(h/q)):
            c.set_source_rgba(.25,.2,.22,.13); rect(c,x-w/2,b-j*q,w,1.6)
            for _ in range(3): rect(c,x+r.uniform(-.46,.36)*w,b-(j+1)*q+2,w*.11,q-3,r.choice([(1,.97,.9),(.3,.25,.3)]),r.uniform(.06,.16))
    for v in(.30,.55,.78): rect(c,x-w*.03-w*.12,b-h*v,w*.06,h*.07,(.17,.16,.22)); rect(c,x+w*.18,b-h*(v-.12),w*.05,h*.06,(.17,.16,.22))
    if zinnen: krone(c,x,b-h,w,col)
def krone(c,x,y,w,col):
    g=C.LinearGradient(x-w/2,0,x+w/2,0)
    for p,m,q in((0,(0,0,0),.15),(.3,(1,1,1),.3),(1,(0,0,0),.3)): g.add_color_stop_rgb(p,*mix(col,m,q))
    n=7; W1=w*1.12
    for k in range(n): rect(c,x-W1/2+W1*(k+.2)/n,y,W1*.6/n,w*.10,mix(col,(0,0,0),.4))
    c.set_source(g); c.rectangle(x-W1/2,y-w*.12,W1,w*.13); c.fill()
    for k in range(5): c.set_source(g); c.rectangle(x-W1/2+W1*k*.2+W1*.02*(k>0),y-w*.26,W1*.13,w*.15); c.fill()
def bastille(c,x,b,h,col=MAUER,tor=True):
    "Lange Seite der Bastille: vier Tuerme, Mauern gleich hoch; h=Hoehe, Breite rund 2.2 h"
    w=h*.40; d=h*.60
    for k in range(3):
        X=x-d*1.5+d*k; m=mix(col,(0,0,0),.12); rect(c,X+w*.3,b-h*.97,d-w*.6,h*.97,m); krone(c,X+d/2,b-h*.97,d-w*.55,m); [rect(c,X+d/2-h*.012,b-h*v,h*.024,h*.07,(.17,.16,.22)) for v in(.35,.6,.8)]
    for k in range(4): turm(c,x-d*1.5+d*k,b,w,h,col,seed=k)
    if tor: bogen(c,x,b,h*.17,h*.30,mix(col,(1,1,1),.25)); bogen(c,x,b,h*.13,h*.27,(.20,.14,.14))
def gewehr(c,x0,y0,x1,y1,w,D=lambda q:q):
    "Muskete vom Kolben (x0,y0) zur Muendung"
    c.set_line_cap(C.LINE_CAP_ROUND); ux,uy=x1-x0,y1-y0; linie(c,x0,y0,x0+ux*.24,y0+uy*.24,w*2.3,D((.42,.24,.14))); linie(c,x0+ux*.2,y0+uy*.2,x0+ux*.82,y0+uy*.82,w*1.25,D((.52,.31,.18))); linie(c,x0+ux*.25,y0+uy*.25,x1,y1,w*.6,D((.66,.69,.74)))
def mensch(c,x,y,s,k=0,dame=None,ph=0,geh=False,dir=1,dark=0,arm='ab',last=None,hut=True,kok=True,tint=(.10,.08,.18)):
    "Pariser um 1789; arm: ab, hoch, vor; last: gewehr, brot, korb, stein, pike"
    D=lambda q:mix(q,tint,dark); dame=(k%4==1) if dame is None else dame
    co=D([(.22,.34,.60),(.78,.36,.30),(.52,.36,.24),(.36,.46,.38),(.62,.56,.48),(.70,.50,.24),(.42,.34,.50)][k%7]); W0=D(WEISS); hose=D([(.88,.82,.70),(.40,.44,.56),(.70,.62,.52)][k%3])
    c.save(); c.translate(x,y-(abs(sin(ph))*s*.03 if geh else 0)); c.scale(s*dir,s); c.set_line_cap(C.LINE_CAP_ROUND); u=sin(ph)*.15 if geh else .05
    if last=='pike': linie(c,.24,-.02,.24,-1.55,.026,D(HOLZ)); c.set_source_rgb(*D((.75,.77,.8))); poly(c,[(.205,-1.52),(.24,-1.72),(.275,-1.52)])
    if dame:
        c.set_source_rgb(*co); c.move_to(-.08,-.64); c.curve_to(-.26,-.52,-.25,-.2,-.24,0); c.line_to(.24,0); c.curve_to(.25,-.2,.26,-.52,.08,-.64); c.fill(); c.set_source_rgb(*W0); poly(c,[(-.09,-.6),(.09,-.6),(.13,-.14),(-.13,-.14)])
        c.set_source_rgb(*mix(co,(0,0,0),.15)); poly(c,[(-.13,-.94),(.13,-.94),(.08,-.61),(-.08,-.61)]); c.set_source_rgb(*W0); poly(c,[(-.12,-.95),(.12,-.95),(.02,-.74),(-.02,-.74)])
    else:
        for q in(-1,1): linie(c,q*.055,-.45,q*(.055+u*.9),-.05,.105,hose); rect(c,q*(.055+u*.9)-.05,-.05,.13,.05,D((.15,.12,.12)))
        c.set_source_rgb(*co); c.move_to(-.14,-.95); c.line_to(.14,-.95); c.line_to(.16,-.55); c.line_to(.20,-.36); c.line_to(.07,-.40); c.line_to(0,-.60); c.line_to(-.07,-.40); c.line_to(-.20,-.36); c.line_to(-.16,-.55); c.fill()
        c.set_source_rgb(*D([(.93,.88,.76),(.80,.30,.26)][k%2])); poly(c,[(-.05,-.95),(.05,-.95),(.055,-.56),(-.055,-.56)]); c.set_source_rgb(*W0); poly(c,[(-.05,-.96),(.05,-.96),(.02,-.84),(-.02,-.84)])
    for q in(-1,1):
        c.set_source_rgb(*mix(co,(0,0,0),.2)); c.set_line_width(.078); c.move_to(q*.13,-.88)
        if arm=='hoch' and (q==1 or not last): c.line_to(q*.22,-1.08); c.line_to(q*.20,-1.27); hd=(q*.20,-1.30)
        elif arm=='vor' or (last=='stein'): c.line_to(.18+q*.03,-.72); c.line_to(.30,-.74+q*.05); hd=(.32,-.74+q*.05)
        elif last in('gewehr','pike') and q==1: c.line_to(.20,-.70); c.line_to(.14 if last=='gewehr' else .22,-.60 if last=='gewehr' else -.74); hd=(.19,-.62) if last=='gewehr' else (.24,-.74)
        else: c.line_to(q*.19,-.69); c.line_to(q*.18+(u*.5 if geh else 0),-.51); hd=(q*.18+(u*.5 if geh else 0),-.49)
        c.stroke(); kreis(c,*hd,.037,D(SKIN))
    if last=='gewehr': gewehr(c,.20,-.50,.30,-1.62,.024,D); kreis(c,.215,-.66,.037,D(SKIN))
    if last=='stein': rect(c,.24,-.92,.26,.19,D((.80,.75,.67))); rect(c,.24,-.78,.26,.05,D((.62,.57,.52)))
    if last=='brot': kreis(c,.20,-.62,.12,D((.78,.50,.24)),1,.6)
    H0=D([(.34,.21,.12),(.16,.12,.11),(.62,.42,.22),(.72,.70,.68)][k%4])
    if not dame: kreis(c,-.03,-1.03,.10,H0); kreis(c,0,-1.08,.10,H0)
    rect(c,-.03,-.99,.06,.06,D(SKIN)); kreis(c,.012,-1.07,.08,D(SKIN),1,1.15)
    if dame:
        kreis(c,-.01,-1.13,.12,W0,1,.8); [kreis(c,-.10+j*.045,-1.075-.012*(j%2),.022,W0) for j in range(5)]; rect(c,-.112,-1.165,.205,.022,D(BLAU if k%2 else ROT))
    elif hut:
        c.set_source_rgb(*D((.15,.13,.17))); c.move_to(-.20,-1.17); c.curve_to(-.12,-1.12,.12,-1.12,.21,-1.18); c.curve_to(.14,-1.22,.09,-1.31,0,-1.31); c.curve_to(-.09,-1.31,-.13,-1.22,-.20,-1.17); c.fill(); [kreis(c,.09,-1.20,r,D(q)) for r,q in((.036,ROT),(.019,BLAU)) if kok]
    [kreis(c,.015+q*.03,-1.075,.009,D((.18,.12,.1))) for q in(-1,1)]; c.restore()
def pflaster(c,y,col,w=1500):
    rect(c,0,y,w,H-y,col); r=random.Random(5)
    for j in range(14):
        yy=y+8+j*17+j*j*1.6
        for k in range(30): kreis(c,(k+.5*(j%2))*(48+j*5)-30,yy,20+j*2.1,mix(col,r.choice([(0,0,0),(1,.95,.85)]),r.uniform(.04,.16)),1,.42)
def fass(c,x,b,s,col=(.60,.38,.22)):
    "Pulverfass stehend; s=Hoehe"
    g=C.LinearGradient(x-s*.4,0,x+s*.4,0); g.add_color_stop_rgb(0,*mix(col,(0,0,0),.35)); g.add_color_stop_rgb(.35,*mix(col,(1,.9,.6),.28)); g.add_color_stop_rgb(1,*mix(col,(0,0,0),.45)); c.set_source(g)
    c.move_to(x-s*.31,b); c.curve_to(x-s*.44,b-s*.3,x-s*.44,b-s*.7,x-s*.31,b-s); c.line_to(x+s*.31,b-s); c.curve_to(x+s*.44,b-s*.7,x+s*.44,b-s*.3,x+s*.31,b); c.fill()
    for v,e in((.12,.36),(.30,.40),(.70,.40),(.88,.36)): rect(c,x-s*e,b-s*v-s*.03,s*e*2,s*.055,(.24,.20,.22))
    kreis(c,x,b-s,s*.31,mix(col,(1,.9,.6),.3),1,.16)
def rad(c,x,y,r,a,col=(.62,.24,.20)):
    c.set_source_rgb(*mix(col,(0,0,0),.25)); [linie(c,x,y,x+cos(a+k*pi/5)*r*.9,y+sin(a+k*pi/5)*r*.9,r*.10) for k in range(10)]
    c.set_source_rgb(*col); c.set_line_width(r*.16); c.arc(x,y,r*.9,0,2*pi); c.stroke(); c.set_source_rgb(*EISEN); c.set_line_width(r*.05); c.arc(x,y,r*.99,0,2*pi); c.stroke(); kreis(c,x,y,r*.2,EISEN); kreis(c,x,y,r*.09,GOLD)
def kanone(c,x,y,s,a):
    "Feldkanone nach rechts; x,y = Radaufstand, s=Raddurchmesser, a=Raddrehung"
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgb(.50,.18,.16); poly(c,[(-1.25,-.03),(-1.3,-.16),(-.1,-.62),(.38,-.62),(.38,-.45),(0,-.40)]); c.save(); c.translate(-.05,-.68); c.rotate(-.10)
    g=C.LinearGradient(0,-.17,0,.17); g.add_color_stop_rgb(0,.98,.82,.48); g.add_color_stop_rgb(.4,.80,.56,.24); g.add_color_stop_rgb(1,.42,.26,.12); c.set_source(g)
    poly(c,[(-.62,-.16),(-.62,.16),(1.12,.10),(1.12,-.10)]);
    for u,h,w in((-.62,.19,.07),(-.2,.165,.05),(.3,.145,.05),(1.06,.14,.10)): c.rectangle(u,-h,w,2*h); c.fill()
    kreis(c,-.70,0,.07,(.80,.56,.24)); rect(c,1.13,-.06,.03,.12,(.15,.1,.1)); c.restore(); c.restore(); rad(c,x,y-s*.5,s*.5,a)
def masse(c,x0,x1,y,s,seed,t,dark=0,geh=False,v=0,dir=1,arms=('ab',),lasts=('gewehr',None,'gewehr','pike'),dx=.42):
    n=int((x1-x0)/(s*dx))
    r=random.Random(seed)
    for k in range(n): mensch(c,x0+(k+r.uniform(-.2,.2))*s*dx+v*t,y+r.uniform(-.06,.08)*s,s*r.uniform(.94,1.06),seed+k*3,ph=t*7+k*1.7,geh=geh,dir=dir,dark=dark,arm=arms[k%len(arms)],last=lasts[(k*3+seed)%len(lasts)] if (seed+k*3)%4!=1 else None)
def feuerwerk(c,x,y,u,R0,col,seed=0,n=34):
    if u<0:
        if u>-.55: q=-u/.55; [kreis(c,x+4*sin(j),y+q*520+j*16,5-j*.6,(1,.9,.6),.9-j*.11) for j in range(7)]
        return
    if u>2: return
    e=1-math.exp(-u*3.2); f=max(0,1-(u/2)**2)
    glow(c,x,y,R0*1.7,col,.7*f); c.set_line_cap(C.LINE_CAP_ROUND)
    for ring,m in((1,1),(.62,.8)):
        for k in range(int(n*m)):
            a=2*pi*k/int(n*m)+seed+ring; r1=R0*ring*e; r0=r1*(.55+.35*min(1,u)); g=70*u*u; q=mix(col,(1,1,1),.55 if ring<1 else .1)
            c.set_source_rgba(*q,f); c.set_line_width(7*f+2); c.move_to(x+cos(a)*r0,y+sin(a)*r0+g*.7); c.line_to(x+cos(a)*r1,y+sin(a)*r1+g); c.stroke(); kreis(c,x+cos(a)*r1,y+sin(a)*r1+g,8*f+1,mix(q,(1,1,1),.5),f*(.6+.4*sin(u*30+k)))
def setup(i):
    q=leer(); c=q.c
    if i==0:
        sky(c,W,H,MORGEN); glow(c,300,1290,520,(1,.9,.6),.9)
        def stadt(c):
            zeile(c,-20,1500,1490,110,3,dark=.52,tint=(.70,.68,.82)); bastille(c,770,1500,330,(.62,.58,.66),False); zeile(c,-60,1500,1600,165,8,(1,2),dark=.22,tint=(.66,.60,.74)); zeile(c,-90,1500,1760,250,15,(1,1,2),dark=.04)
        q.a=L(1500,H,stadt)
        def room(c):
            rect(c,0,0,1300,H,(.36,.44,.62));
            for k in range(9): rect(c,k*150+10,0,56,H,(.40,.48,.66)); [kreis(c,k*150+38,60+j*120,11,(.80,.76,.72),.55) for j in range(16)]
            rect(c,0,1690,1300,300,(.42,.27,.19)); rect(c,0,1690,1300,16,(.88,.84,.76))
            c.set_operator(C.OPERATOR_CLEAR); c.rectangle(310,880,680,760); c.fill(); c.set_operator(C.OPERATOR_OVER); w=(.93,.90,.83)
            for a in((262,832,776,50),(262,832,50,850),(988,832,50,850),(262,1636,776,50)): rect(c,*a,w)
            rect(c,240,1636,820,22,(.80,.76,.70)); rect(c,300,870,700,10,(.78,.74,.68))
            # Krug und Brotkanten auf dem Sims
            c.set_source_rgb(.72,.36,.26); c.move_to(850,1636); c.curve_to(810,1590,820,1550,860,1535); c.line_to(856,1505); c.line_to(914,1505); c.line_to(910,1535); c.curve_to(950,1550,960,1590,920,1636); c.fill(); c.set_line_width(11); c.arc(945,1560,28,-1.6,1.5); c.stroke(); rect(c,848,1498,74,12,(.84,.48,.36)); kreis(c,430,1618,62,(.74,.46,.22),1,.42); kreis(c,425,1610,50,(.88,.62,.32),1,.34)
        q.f=L(1300,H,room)
    if i==1:
        c.set_source_rgb(.55,.33,.24); c.paint(); [rect(c,0,860+k*52,W,3,(.44,.25,.18)) for k in range(22)]; [rect(c,(k*108+(j%2)*54),860+j*52,3,52,(.44,.25,.18)) for j in range(22) for k in range(11)]
        rect(c,60,870,960,520,(.30,.19,.15)); rect(c,85,895,910,470,(.62,.74,.86)); q.w=L(910,470,lambda c:(sky(c,910,470,[(0,(.60,.72,.90)),(1,(1,.90,.76))]),zeile(c,-10,920,440,180,7,(2,3),dark=.25,tint=(.75,.75,.85)),rect(c,0,440,910,40,(.72,.66,.60))))
        def vorn(c):
            rect(c,0,1640,W,300,(.56,.35,.21)); rect(c,0,1640,W,18,(.72,.48,.30)); [rect(c,k*180,1658,4,300,(.42,.25,.15)) for k in range(7)]
            rect(c,520,1010,40,600,GOLD); rect(c,530,1010,10,600,(1,.88,.55)); kreis(c,540,1000,34,GOLD); kreis(c,532,992,12,(1,.92,.7)); c.set_source_rgb(*mix(GOLD,(0,0,0),.15)); poly(c,[(400,1644),(450,1604),(630,1604),(680,1644)])
        q.v=L(W,H,vorn)
    if i==2:
        sky(c,W,H,MORGEN); glow(c,900,1000,520,(1,.93,.7),.7)
        def inv(c):
            K1=(.90,.83,.70); K2=mix(K1,(0,0,0),.18); x=600; dk=(.36,.40,.52)
            # Kuppel
            rect(c,x-150,1130,300,190,K1)
            for k in range(8): rect(c,x-150+k*40,1130,14,190,mix(K1,(1,1,1),.4)); rect(c,x-128+k*40 if k<7 else 0,1165,14,110,dk) if k<7 else None
            rect(c,x-166,1118,332,18,mix(K1,(1,1,1),.3)); rect(c,x-128,1070,256,50,K2); [rect(c,x-112+k*42,1080,18,34,dk) for k in range(6)]; rect(c,x-138,1062,276,12,K1)
            g=C.LinearGradient(x-130,0,x+130,0); g.add_color_stop_rgb(0,.62,.46,.22); g.add_color_stop_rgb(.35,1,.86,.46); g.add_color_stop_rgb(1,.55,.40,.22); c.set_source(g); c.move_to(x-130,1064); c.curve_to(x-128,950,x-60,905,x-24,892); c.line_to(x+24,892); c.curve_to(x+60,905,x+128,950,x+130,1064); c.fill()
            c.set_source_rgb(.40,.44,.54); c.set_line_width(6)
            for u in(-.75,-.4,0,.4,.75): c.move_to(x+130*u,1062); c.curve_to(x+128*u,960,x+66*u,915,x+22*u,893); c.stroke()
            rect(c,x-22,846,44,48,K1); rect(c,x-12,854,8,34,dk); rect(c,x+4,854,8,34,dk); c.set_source_rgb(*GOLD); poly(c,[(x-20,848),(x,770),(x+20,848)]); rect(c,x-2,745,4,34,GOLD)
            # langer Bau davor
            rect(c,-20,1330,1400,240,K1); c.set_source_rgb(*SCHIEFER); poly(c,[(-30,1332),(-10,1262),(1390,1262),(1400,1332)]); rect(c,-20,1326,1400,12,mix(K1,(1,1,1),.4)); rect(c,-20,1440,1400,8,mix(K1,(1,1,1),.4))
            for k in range(20):
                X=20+k*62
                if abs(X-x+10)>110: rect(c,X,1358,24,60,dk); bogen(c,X+12,1560,30,90,dk); rect(c,X+2,1280,20,30,K1); rect(c,X+6,1286,12,24,dk)
            rect(c,x-110,1250,220,320,mix(K1,(1,1,1),.25)); c.set_source_rgb(*mix(K1,(1,1,1),.35)); c.arc(x,1252,110,pi,2*pi); c.fill(); c.set_source_rgb(*K2); c.arc(x,1252,86,pi,2*pi); c.fill(); kreis(c,x,1222,32,GOLD); [rect(c,x+d,1270,12,300,K2) for d in(-104,-74,62,92)]; bogen(c,x,1572,100,210,(.50,.40,.36))
            pflaster(c,1568,(.80,.72,.62))
        q.a=L(1400,H,inv)
    if i==3:
        sky(c,W,H,MITTAG); q.b=L(W,H,lambda c:(zeile(c,-20,1100,1330,100,13,dark=.45,tint=(.75,.80,.90)),bastille(c,540,1332,440)))
        def keller(c):
            rect(c,0,1326,W,H,(.42,.31,.24)); rect(c,0,1326,W,16,(.62,.58,.42)); r=random.Random(3); [kreis(c,r.uniform(0,W),r.uniform(1350,1920),r.uniform(5,20),mix((.42,.31,.24),r.choice([(0,0,0),(1,.9,.7)]),.18),1,.7) for _ in range(120)]
            c.set_source_rgb(.62,.57,.52); c.move_to(50,1840); c.line_to(50,1480); c.curve_to(200,1360,880,1360,1030,1480); c.line_to(1030,1840); c.fill(); c.set_source_rgb(.17,.13,.17); c.move_to(82,1812); c.line_to(82,1500); c.curve_to(220,1392,860,1392,998,1500); c.line_to(998,1812); c.fill()
            c.set_source_rgb(.45,.41,.40); c.set_line_width(3); [linie(c,50,1500+k*40,82,1500+k*40,3) or linie(c,998,1500+k*40,1030,1500+k*40,3) for k in range(9)]; rect(c,82,1800,916,14,(.40,.34,.32))
        q.k=L(W,H,keller)
        def fs(c):
            for j,n in enumerate((9,8,7)):
                for k in range(n): fass(c,540+(k-(n-1)/2)*96,1802-j*104,112)
        q.f=L(W,H,fs)
    if i==4:
        sky(c,W,H,HITZE); glow(c,300,1150,600,(1,.92,.7),.6)
        def burg(c):
            zeile(c,-20,700,1480,130,17,dark=.40,tint=(.88,.80,.74)); turm(c,1010,1640,330,820,MAUER,seed=2); m=mix(MAUER,(0,0,0),.10); rect(c,700,1010,190,640,m)
            for j in range(23): rect(c,700,1010+j*28,190,2,(.3,.25,.25),.3)
            krone(c,795,1012,200,m); bogen(c,790,1610,128,330,mix(MAUER,(1,1,1),.3)); bogen(c,790,1610,104,308,(.17,.13,.15)); [rect(c,770+k*36-14,1130,14,90,(.17,.16,.22)) for k in(0,1)]
            # Graben und Ufer
            rect(c,420,1650,900,400,(.36,.42,.46)); rect(c,690,1608,640,60,mix(MAUER,(0,0,0),.2)); rect(c,690,1660,640,170,mix(MAUER,(0,0,0),.33)); [rect(c,430+k*83,1800+(k%3)*20,60,5,(.62,.70,.74),.6) for k in range(11)]; pf=L(500,H,lambda c:pflaster(c,1608,(.76,.66,.54),470)); put(c,pf); rect(c,440,1608,30,400,(.50,.42,.38))
        q.a=L(1300,H,burg)
    if i==5:
        sky(c,W,H,HITZE); glow(c,200,1100,500,(1,.94,.7),.7); q.a=L(1400,H,lambda c:(zeile(c,-20,1400,1500,120,23,dark=.42,tint=(.90,.82,.74)),bastille(c,860,1520,560),pflaster(c,1512,(.80,.69,.55))))
    if i==6:
        sky(c,W,H,ABEND); glow(c,230,1300,620,(1,.86,.5),.9)
        q.a=L(1300,H,lambda c:(zeile(c,-20,1300,1640,120,27,dark=.45,tint=(.80,.52,.52)),turm(c,300,1700,330,470,(.70,.57,.56),seed=1),turm(c,960,1700,330,470,(.70,.57,.56),seed=3),rect(c,440,1260,380,460,(.56,.44,.47)),krone(c,630,1262,330,(.56,.44,.47)),turm(c,630,1720,400,560,(.80,.68,.62),seed=4),pflaster(c,1700,(.62,.46,.46))))
    if i==7:
        c.set_source_rgb(.20,.18,.26); c.paint(); r=random.Random(8)
        for j in range(21):
            for k in range(9): rect(c,k*150-(j%2)*75,820+j*54,146,50,mix((.27,.25,.34),r.choice([(0,0,0),(.6,.6,.8)]),r.uniform(.02,.16)))
        c.set_source_rgb(.16,.14,.20); c.rectangle(0,1650,W,400); c.fill(); [linie(c,540+(k-6)*70,1650,540+(k-6)*190,H,4,(.24,.21,.29)) for k in range(13)]
        bogen(c,540,1660,560,790,(.42,.39,.46)); bogen(c,540,1660,490,750,(1,.90,.66)); q.t=L(260,760,lambda c:(rect(c,0,0,245,750,(.40,.25,.17)),[rect(c,k*61,0,4,750,(.27,.16,.11)) for k in range(5)],[rect(c,0,y,245,34,EISEN) for y in(150,560)],[kreis(c,20+k*50,y+17,8,(.55,.56,.6)) for y in(150,560) for k in range(5)],rect(c,80,300,90,80,(.12,.1,.13)),[rect(c,96+k*22,300,7,80,EISEN) for k in range(3)]))
    if i==8:
        sky(c,W,H,MITTAG); glow(c,850,950,400,(1,1,.85),.7); q.z=L(1200,H,lambda c:zeile(c,-20,1200,1560,125,37,dark=.35,tint=(.80,.86,.94))); q.a=L(1200,H,lambda c:bastille(c,560,1600,600)); q.g=L(1200,H,lambda c:pflaster(c,1596,(.80,.73,.62)))
    if i==9:
        sky(c,W,H,FEST); r=random.Random(4); [kreis(c,r.uniform(0,W),r.uniform(0,1100),r.uniform(1,3),CREAM,r.uniform(.3,.8)) for _ in range(70)]
        q.a=L(1300,H,lambda c:(zeile(c,-20,1300,1560,165,43,(2,3),dark=.62,tint=(.08,.10,.28),lit=.6),pflaster(c,1556,(.26,.25,.42))))
    return q
def fahne(c,x,y,w,h,t,cols,amp=.08):
    "wehende Fahne mit senkrechten Streifen; x,y = oben am Mast"
    n=30; Y=lambda u:sin(u*5-t*5)*h*amp*(.3+u)
    for k in range(n):
        u=k/n; v=(k+1)/n; col=cols[int(u*len(cols))]; sh=.5+.5*sin(u*5-t*5+1); c.set_source_rgb(*mix(col,(.2,.15,.3),.22*sh)); o=w*.006; poly(c,[(x+w*u,y+Y(u)),(x+w*v+o,y+Y(v)),(x+w*v+o,y+h+Y(v)),(x+w*u,y+h+Y(u))])
def draw(q,i,t,p,c,F):
    if i==0:
        wolken(c,t,(1010,1090),(1,.95,.9),.7); birds(c,t,7,1080,(.36,.36,.52),50); put(c,q.a,-90-50*p); [smoke(c,x-40*p,1385,t+k*4,(.72,.70,.80),.25,8,.45,40,k) for k,x in enumerate((330,760))]
        z=1+.08*p*p; c.translate(540,1280); c.scale(z,z); c.translate(-650,-1280); put(c,q.f); o=ease((t-.2)/1.4)
        for d in(-1,1):   # Fensterfluegel
            w=338*(1-o*.82); x=650+d*340; X=lambda u:x-d*w*u; s=26*o; c.set_source_rgba(.80,.90,1,.30); poly(c,[(X(0),884),(X(1),884-s),(X(1),1636+s),(X(0),1636)]); c.set_source_rgb(.90,.87,.80); c.set_line_width(20); c.move_to(X(0),884); c.line_to(X(1),884-s); c.line_to(X(1),1636+s); c.line_to(X(0),1636); c.close_path(); c.stroke(); [linie(c,X(0),884+752*v,X(1),884-s+(752+2*s)*v,9) for v in(.25,.5,.75)]
    elif i==1:
        put(c,q.w,85,895); c.save(); c.rectangle(85,895,910,470); c.clip()
        for k in range(9): mensch(c,120+k*118-26*t+6*sin(t*2+k),1420,330,k+1,(k%3)!=2,ph=t*3+k,geh=True,dir=-1,arm='hoch' if (k%3==2 and sin(t*2+k)>0) else 'ab')
        c.restore(); [rect(c,85+k*303-7,895,14,470,(.30,.19,.15)) for k in(1,2)]; rect(c,40,1370,1000,40,(.46,.29,.19)); put(c,q.v)
        N=7; T=[.35+.42*k for k in range(N)]; g=sum(ease((t-u-.32)/.35) for u in T); an=-.20+.40*g/N+.012*sin(t*5)*(g<N)
        bx,by=540,1050; R0=330
        for d in(-1,1):
            ex=bx+d*R0*cos(an); ey=by+d*R0*sin(an); py=ey+330; c.set_source_rgb(*mix(GOLD,(0,0,0),.25)); [linie(c,ex,ey,ex+m*150,py,5) for m in(-1,0,1)]
            if d<0:
                kreis(c,ex,py-62,138,(.66,.38,.17),1,.60); kreis(c,ex-6,py-72,126,(.84,.54,.26),1,.54); c.set_source_rgb(.97,.80,.52); c.set_line_width(12); [(c.move_to(ex+m*52-22,py-112),c.curve_to(ex+m*52,py-104,ex+m*52+14,py-80,ex+m*52+16,py-48),c.stroke()) for m in(-1,0,1)]
            else:
                for k,u in enumerate(T):
                    f=max(0,min(1,(t-u)/.34));
                    if f>0: cx=ex+(-66,0,66,-34,34,0,0)[k]; cy=py-14-(0,0,0,24,24,48,72)[k]-(1-f*f)*330; kreis(c,cx,cy+9,50,(.62,.42,.14),1,.32); kreis(c,cx,cy,50,(.97,.80,.38),1,.32); kreis(c,cx,cy,34,(.86,.64,.26),1,.32)
            c.set_source_rgb(*GOLD); c.move_to(ex-165,py); c.curve_to(ex-120,py+62,ex+120,py+62,ex+165,py); c.fill(); rect(c,ex-168,py-6,336,13,(1,.86,.5))
        c.save(); c.translate(bx,by); c.rotate(an); c.set_source_rgb(*GOLD); poly(c,[(-R0-12,-9),(0,-26),(R0+12,-9),(R0+12,9),(0,26),(-R0-12,9)]); [kreis(c,d*R0,0,18,(1,.86,.5)) for d in(-1,1)]; kreis(c,0,0,24,(1,.88,.55)); c.restore()
        for k in range(2): kreis(c,150+k*760,1800,120,(.80,.50,.24),1,.5); kreis(c,146+k*760,1790,104,(.92,.66,.36),1,.42)
    elif i==2:
        wolken(c,t,(930,1010),(1,.96,.92),.7); birds(c,t,6,960,(.35,.36,.5),50); z=1+.05*p; c.translate(540,1500); c.scale(z,z); c.translate(-540,-1500); put(c,q.a,-60-20*p)
        masse(c,-220,1100,1650,165,3,t,.14,True,38,lasts=('gewehr',)); masse(c,60,1500,1735,225,8,t,.05,True,-58,-1,lasts=('gewehr','gewehr',None)); masse(c,-420,1100,1870,320,12,t,0,True,78,lasts=('gewehr',),dx=.5)
    elif i==3:
        wolken(c,t,(900,960)); put(c,q.b); put(c,q.k); e=ease((t-.3)/1.0); a=.16*sin(t*1.8); lx=540+110*sin(a); ly=1405+110*cos(a)
        glow(c,lx,1600,560,(1,.72,.35),.55*e); put(c,q.f,0,0); c.set_source_rgba(.10,.06,.12,.62*(1-e)+.10); c.move_to(82,1812); c.line_to(82,1500); c.curve_to(220,1392,860,1392,998,1500); c.line_to(998,1812); c.fill()
        linie(c,540,1412,lx,ly-28,5,EISEN); rect(c,lx-24,ly-28,48,8,EISEN); rect(c,lx-20,ly-20,40,48,LAMP,.5+.5*e); [rect(c,lx+d,ly-20,5,48,EISEN) for d in(-22,-2,17)]; rect(c,lx-24,ly+26,48,9,EISEN); glow(c,lx,ly,230,LAMP,.75*e)
        for k in range(4): mensch(c,(150,340,760,930)[k]+30*sin(t*.8+k)*(k%2),1330,86,(0,4,0,4)[k],False,kok=False,ph=t*5+k,geh=k%2==1,last='gewehr')
    elif i==4:
        f=max(0,min(1,(t-.7)/.8)); f=f*f; J=9*math.exp(-(t-1.5)*5)*sin(t*60) if t>1.5 else 0; c.translate(0,J); put(c,q.a,-20)
        # Zugbruecke in Seitenansicht: Gelenk am Tor, Spitze faellt zum Ufer
        hx,hy=700,1612; LL=250; ex=hx-sin(pi/2*f)*LL; ey=hy-cos(pi/2*f)*LL
        for d in(0,14): c.set_source_rgb(*EISEN); c.set_line_width(6); c.set_dash([13,7]); c.move_to(716+d,1290); c.curve_to(700+d,1290+60*f,ex+40,ey-70+60*f,ex+10+d,ey-6); c.stroke(); c.set_dash([])
        c.set_line_cap(C.LINE_CAP_BUTT); linie(c,hx+12*f,hy,ex,ey,34,(.40,.25,.16)); nx,ny=(ex-hx)/LL,(ey-hy)/LL; [linie(c,hx+nx*(k*42+20)-ny*17,hy+ny*(k*42+20)+nx*17,hx+nx*(k*42+20)+ny*17,hy+ny*(k*42+20)-nx*17,5,(.26,.15,.10)) for k in range(6)]
        if t>1.5: [kreis(c,455+(k-5)*30*min(1,(t-1.5)*2),1625-40*min(1,(t-1.5)*2)*(1+sin(k)),34+20*min(1,t-1.5),(.86,.78,.66),.6*max(0,1-(t-1.5)/1.6)) for k in range(11)]
        # Verteidiger oben, Schuetzen unten
        for k,(x,y) in enumerate(((760,985),(960,785),(1040,785))): c.save(); c.rectangle(0,0,W,y-28); c.clip(); mensch(c,x,y+60,170,0 if k%2 else 4,False,kok=False,dir=-1,arm='vor'); c.restore(); gewehr(c,x-20,y-70,x-160,y-20,5)
        v=max(0,t-1.7)*62
        for k in range(5): mensch(c,40+k*82+v*(1 if k>1 else .6),1700+(k%2)*45,250,k*3+2,k==3,ph=t*8+k,geh=t>1.7,arm='hoch' if k in(1,3) else 'ab',last=None if k in(1,3) else 'gewehr')
        for x,y,ts,s in((600,960,1.5,60),(300,1430,2.5,70),(800,762,2.5,60),(880,762,3.3,60),(150,1440,3.3,70),(470,1450,1.9,60)):
            u=t-ts
            if 0<=u<.12: glow(c,x,y,190,(1,.85,.4),1); kreis(c,x,y,26,(1,.95,.7))
            puff(c,x,y,u,s*1.6,seed=int(x))
        for k in range(3): mensch(c,60+k*150+v*.5,1905,330,k*2+3,False,ph=t*7+k,geh=t>1.7,last=('gewehr','pike','gewehr')[k])
    elif i==5:
        wolken(c,t,(950,1000),(1,.96,.88),.55); put(c,q.a,-180-30*p); [smoke(c,x,1500,t+k*3,(.86,.82,.78),.30,10,.8,60,k) for k,x in enumerate((420,980))]
        masse(c,-100,1200,1575,120,5,t,.25,lasts=('gewehr','pike'))
        e=ease(t/3.4)
        for k,(x,y,s) in enumerate(((760,1590,92),(470,1625,118),(170,1665,150),(560,1745,205),(280,1880,300))):
            X=x-430*(1-e)*(1+.1*k); a=-(1-e)*430*(1+.1*k)/(s*.5)+0; mensch(c,X-s*1.55,y+4,s*1.12,k*2,False,ph=t*8+k,geh=e<.985,arm='vor',dark=.12-.03*k); mensch(c,X-s*.95,y-s*.06,s*1.08,k*2+4,False,ph=t*8+k+2,geh=e<.985,arm='vor',dark=.12-.03*k); kanone(c,X,y,s,a)
            [kreis(c,X-s*(.3+j*.25)-20*sin(t*3+j),y-6-j*5,s*(.13+.05*j),(.90,.80,.66),.45*(1-e)) for j in range(4)]
        mensch(c,900,1890,350,5,False,arm='hoch',dir=-1,ph=t);
    elif i==6:
        wolken(c,t,(1000,900),(1,.80,.66),.5); [smoke(c,x,1560,t+k*4,(.80,.62,.62),.28,10,.9,70,k) for k,x in enumerate((120,700))]; z=1+.06*p; c.translate(540,1300); c.scale(z,z); c.translate(-540,-1300); put(c,q.a,-90)
        e=ease((t-.3)/1.3); y0=1110-250*e+20; linie(c,540,1110,540,y0-20,14,HOLZ); kreis(c,540,y0-24,13,GOLD); fahne(c,547,y0-8,330,175,t,[WEISS],.10); krone(c,540,1160,400,(.80,.68,.62)); mensch(c,440,1108,120,0,False,kok=False,arm='hoch',dark=.2); rect(c,352,1062,58,60,(.86,.75,.69)); rect(c,430,1062,54,60,(.86,.75,.69))
        masse(c,-40,1150,1770,200,6,t,.30,lasts=(None,'gewehr',None,'pike'))
        [mensch(c,90+k*225,1905+(k%2)*20,320,k*3+2,k==2,dark=.34,hut=k%2==0,last='gewehr' if k in(0,4) else None,ph=t) for k in range(5)]
    elif i==7:
        o=ease((t-.25)/1.3); c.save(); bogenclip(c,540,1660,490,750); glow(c,540,1300,520,(1,1,.9),.9)
        c.restore()
        c.set_source_rgba(1,.88,.6,.26*o); poly(c,[(310,1660),(770,1660),(1010,H),(70,H)])
        for d in(-1,1):   # Torfluegel oeffnen
            w=245*(1-.80*o); c.save(); bogenclip(c,540,1660,490,750) if o<.02 else None; c.translate(540+d*245,910+0); c.scale(-d*w/245,1); s=q.t; c.rectangle(0,0,245,750);
            c.clip(); put(c,s); c.restore()
        c.save(); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(290,860,500,300); c.move_to(295,1160); c.line_to(295,1155); c.arc(540,1155,245,pi,2*pi); c.line_to(785,1160); c.close_path(); c.clip(); c.set_fill_rule(C.FILL_RULE_WINDING); bogen(c,540,1660,560,790,(.42,.39,.46)); c.restore()
        P=((540,1665,255),(385,1685,265),(695,1685,265),(235,1840,340),(440,1860,345),(650,1860,345),(855,1840,340))
        for k,(x,y,s) in enumerate(P):
            e=ease((t-.9-.28*k)/.7)
            if e<=0: continue
            X=540+(x-540)*e; Y=1600+(y-1600)*e; S1=200+(s-200)*e; c.push_group(); kreis(c,X,Y+4,S1*.24,(0,0,0),.35,.25); mensch(c,X,Y,S1,(2,6,4,3,0,5,10)[k],False,hut=False,ph=t*5+k,geh=e<.97,dir=(1,-1)[k%2],dark=.12)
            if k==4: c.set_source_rgb(.88,.87,.85); poly(c,[(X-S1*.07,Y-S1*1.03),(X+S1*.09,Y-S1*1.03),(X+S1*.02,Y-S1*.72)])
            c.pop_group_to_source(); c.paint_with_alpha(min(1,e*2))
        a=.22*sin(t*3)*math.exp(-t*.25); c.save(); c.translate(130,1130); kreis(c,0,0,10,EISEN); c.rotate(a); c.set_source_rgb(.70,.66,.58); c.set_line_width(9); c.arc(0,58,54,0,2*pi); c.stroke()
        for k in(-1,0,1): c.save(); c.translate(k*20,112); c.rotate(-k*.28); rect(c,-6,0,12,125,(.74,.68,.55)); rect(c,0,92,32,11); rect(c,0,112,26,11); c.set_line_width(8); c.arc(0,-8,15,0,2*pi); c.stroke(); c.restore()
        c.restore()
    elif i==8:
        wolken(c,t,(900,970)); birds(c,t,5,940,(.25,.35,.5),45); put(c,q.z,-60-20*p); r=random.Random(6); st=8; e=min(1,t/4.2); pts=[]
        X0=20; bw=1040/st; hs=[r.uniform(.0,.32) for _ in range(st)]
        for k in range(st): y=1010+hs[k]*300+(170+60*(k%3))*e; pts.append((X0+k*bw,y))
        c.save(); c.move_to(-60,1620);
        for x,y in pts: c.line_to(x,y+10); c.line_to(x+bw*.45,y); c.line_to(x+bw*.45,y+16); c.line_to(x+bw,y+16)
        c.line_to(1140,1620); c.close_path(); c.clip(); put(c,q.a,-20); c.restore()
        for k,(x,y) in enumerate(pts):
            [rect(c,x+bw*(.02+.24*j),y-6-(j%2)*9,bw*.22,22,mix(MAUER,(1,1,1),.2+.1*(j%2))) for j in range(4)]
            if k%2==0 or k==5:
                a=sin(t*5+k); mensch(c,x+bw*.42,y+4,128,k+2,False,arm='vor',dir=(1,-1)[k//2%2]); d=(1,-1)[k//2%2]; hx=x+bw*.42+d*38; hy=y-92; q1=-.9+.8*a; c.save(); c.translate(hx,hy); c.scale(d,1); c.rotate(q1); linie(c,0,14,0,-74,7,HOLZ); c.set_source_rgb(*EISEN); c.set_line_width(9); c.move_to(-34,-60); c.curve_to(-14,-78,14,-78,36,-58); c.stroke(); c.restore()
        for k in range(8):
            u=(t*.75+k*.37)%1.5; x=X0+bw*(k+.5)+(r.uniform(-1,1))*50*u; y=pts[k][1]+640*u*u*.8
            if y<1600: c.save(); c.translate(x,y); c.rotate(u*4+k); rect(c,-24,-17,48,34,mix(MAUER,(1,1,1),.25)); rect(c,-24,7,48,10,mix(MAUER,(0,0,0),.25)); c.restore()
            else: kreis(c,x,1600,30+60*(u-1),(.88,.82,.72),.4)
        c.save(); c.rectangle(0,1590,W,400); c.clip(); put(c,q.g,-30); c.restore()
        [rect(c,20+(k%6)*66+(k//6)*33,1650-(k//6)*40,62,37,mix(MAUER,(1,1,1),.12+.06*(k%3))) for k in range(6+5+4) if (k//6)<2 or k<15]
        # Steinkarren und Helfer
        X=520+60*t; rad(c,X+215,1800,78,t*1.0,(.55,.36,.22)); c.set_source_rgb(*HOLZ); poly(c,[(X,1690),(X+430,1690),(X+400,1775),(X+30,1775)]); [rect(c,X+30+(k%5)*74+(k//5)*37,1652-(k//5)*42,68,39,mix(MAUER,(1,1,1),.1+.07*(k%3))) for k in range(9)]; linie(c,X+10,1740,X-150,1700,13,HOLZ); rad(c,X+215,1800,80,t*1.0,(.55,.36,.22)); mensch(c,X-150,1880,300,2,False,geh=True,ph=t*6,arm='vor')
        mensch(c,70+62*t,1895,310,5,False,geh=True,ph=t*6+1,last='stein');
    elif i==9:
        B=[(300,1010,.5,210,(.45,.62,1)),(790,950,2.0,230,(1,.96,.86)),(480,1120,3.4,220,(1,.34,.32)),(880,1180,1.1,130,(1,.42,.38)),(150,1200,2.7,130,(1,.95,.85)),(700,1220,4.3,150,(.5,.65,1))]
        for k,(x,y,ts,R0,col) in enumerate(B): feuerwerk(c,x,y,t-ts,R0,col,k)
        put(c,q.a,-60-30*p)
        for j,(y,h) in enumerate(((1290,70),(1400,95))):   # Wimpelketten und Lampions
            f=lambda u:y+h*4*u*(1-u)+5*sin(t*1.5+u*9+j); c.set_source_rgb(.8,.8,.9); c.set_line_width(4); c.move_to(-20,f(0)); [c.line_to(-20+1120*k/40,f(k/40)) for k in range(41)]; c.stroke()
            for k in range(15):
                u=(k+.5)/15; x=-20+1120*u; yy=f(u); w=26; s=5*sin(t*4+k); c.set_source_rgb(*((.25,.42,.90),WEISS,(.90,.25,.24))[k%3]); poly(c,[(x-w,yy),(x+w,yy),(x+s,yy+62)])
        for k in range(5): x=110+k*215; yy=1520+10*sin(t*1.7+k); glow(c,x,yy,150,LAMP,.6); kreis(c,x,yy,36,(1,.72,.36),1,1.15); [rect(c,x-30+abs(d)*.1,yy+d,60-abs(d)*.2,3,(.85,.45,.2)) for d in(-20,0,20)]; rect(c,x-14,yy-46,28,8,(.3,.2,.2)); linie(c,x,yy-46,x,yy-85,3,(.6,.6,.7))
        heute(c,t)
def bogenclip(c,x,b,w,h): c.new_path(); c.move_to(x-w/2,b); c.line_to(x-w/2,b-h+w/2); c.arc(x,b-h+w/2,w/2,pi,2*pi); c.line_to(x+w/2,b); c.close_path(); c.clip()
def heute(c,t):
    "Tanzende Leute von heute (frei erfunden)"
    CO=[(.90,.28,.26),(.98,.80,.35),(.30,.55,.90),(.95,.95,.92),(.35,.70,.60),(.92,.50,.30),(.60,.45,.85)]; HA=[(.20,.13,.10),(.80,.58,.28),(.45,.24,.14),(.10,.09,.12)]; SK=[(.93,.74,.60),(.62,.42,.30),(.85,.64,.48),(.45,.30,.22)]
    for k,(x,y,s) in enumerate(((110,1690,215),(330,1675,215),(560,1690,215),(780,1675,215),(980,1690,215),(190,1860,310),(400,1885,320),(690,1885,320),(900,1860,310))):
        b=abs(sin(t*4.2+k*1.1)); w=sin(t*4.2+k*1.1); co=CO[k*3%7]; sk=SK[k*5%4]; c.save(); c.translate(x+w*s*.05,y-b*s*.07); c.scale(s,s); c.rotate(w*.06); c.set_line_cap(C.LINE_CAP_ROUND); kl=k%2==0
        for q in(-1,1): linie(c,q*.05,-.45,q*(.09+.05*b),-.04,.07 if kl else .10,sk if kl else (.20,.24,.42)); rect(c,q*(.09+.05*b)-.05,-.05,.12,.05,WEISS)
        c.set_source_rgb(*co); poly(c,[(-.12,-.92),(.12,-.92),(.10,-.62),(.23,-.28),(-.23,-.28),(-.10,-.62)] if kl else [(-.14,-.92),(.14,-.92),(.13,-.42),(-.13,-.42)])
        for q in(-1,1): c.set_source_rgb(*sk); c.set_line_width(.06); c.move_to(q*.12,-.87); c.line_to(q*.25,-.98-.05*w*q); c.line_to(q*.24,-1.20-.06*w*q); c.stroke(); kreis(c,q*.24,-1.22-.06*w*q,.037,sk)
        if kl: kreis(c,0,-1.03,.12,HA[k%4],1,1.25)
        else: kreis(c,0,-1.09,.10,HA[k%4])
        rect(c,-.028,-.98,.056,.07,sk); kreis(c,0,-1.05,.08,sk,1,1.12); c.set_source_rgb(*HA[k%4]); c.arc(0,-1.09,.085,pi*1.0,2*pi); c.fill(); [kreis(c,q*.03,-1.045,.009,(.12,.09,.1)) for q in(-1,1)]; c.set_source_rgb(.6,.2,.2); c.set_line_width(.012); c.arc(0,-1.02,.03,.2*pi,.8*pi); c.stroke()
        if k in(1,6): linie(c,.24,-1.22-.06*w,.24,-1.62-.06*w,.018,HOLZ); fahne(c,.245,-1.62-.06*w,.33,.21,t+k,[(.16,.32,.75),WEISS,(.88,.22,.22)],.10)
        c.restore()
