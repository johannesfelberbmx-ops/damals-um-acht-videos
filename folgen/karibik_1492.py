from art import *
# Farbwelt: Tuerkis, Palmgruen, Koralle und heller Sand; Nacht in tiefem Petrol
MORGEN=[(0,(.10,.42,.56)),(.42,(.42,.76,.78)),(.60,(.98,.85,.70)),(.75,(1,.80,.62)),(1,(.98,.84,.68))]
TAG=[(0,(.04,.42,.62)),(.45,(.30,.74,.84)),(.70,(.78,.94,.92)),(1,(.9,.96,.9))]
NACHT=[(0,(.01,.05,.10)),(.5,(.02,.13,.20)),(.72,(.06,.24,.30)),(1,(.04,.15,.2))]
ABEND=[(0,(.16,.16,.36)),(.40,(.52,.28,.42)),(.60,(.92,.46,.38)),(.74,(1,.72,.46)),(1,(.95,.7,.5))]
TUERKIS=(.10,.62,.66); TIEF=(.03,.36,.48); SAND=(.96,.86,.66); PALM=(.14,.48,.32); STAMM=(.52,.36,.23); STROH=(.80,.62,.34); HOLZ=(.46,.28,.16); HAUT=(.66,.42,.27); HELL=(.91,.71,.57); BAUMW=(.97,.94,.86); KORALLE=(.93,.42,.32); GOLD=(.93,.72,.28); LAMP=(1,.82,.45); PERG=(.93,.83,.62); TINTE=(.36,.22,.14)
spin=lambda a,b:(lambda t:a+(b-a)*ease(t/1.6))
SCENES=[
dict(say=[("Du wachst in der Karibik auf. Es ist acht Uhr früh.",2,"Du wachst in der Karibik auf. Es ist 8 Uhr früh."),("Das Jahr: vierzehnhundertzweiundneunzig.",1,"Das Jahr 1492.")],txt=["Du wachst in der Karibik","auf. Es ist 8 Uhr früh.","Das Jahr: 1492"],hl=2,min=6,sfx=['wind']),
dict(say=[("Deine Insel: Guanahani.",1),("Dein Volk lebt hier schon lange.",2)],txt=["Deine Insel: Guanahani.","Dein Volk lebt","hier schon lange."],hl=0,min=4.0,sfx=["wind"]),
dict(say=[("Doch heute liegen drei fremde Schiffe vor dem Strand.",3)],txt=["Doch heute liegen","drei fremde Schiffe","vor dem Strand."],hl=1,min=4.0,sfx=["wind"]),
dict(say=[("Vor zehn Wochen sind sie in Spanien gestartet.",3,"Vor 10 Wochen sind sie in Spanien gestartet.")],txt=["Vor zehn Wochen","sind sie in Spanien","gestartet."],hl=0,min=4.0),
dict(say=[("Um zwei Uhr nachts hat ein Matrose Land gesehen.",3,"Um 2 Uhr nachts hat ein Matrose Land gesehen.")],txt=["Um 2 Uhr nachts","hat ein Matrose","Land gesehen."],hl=0,hours=lambda t:8-6*ease(t/1.6),min=4.0,sfx=['wind']),
dict(say=[("Kolumbus geht an Land.",1),("Er nimmt die Insel für Spanien in Besitz.",2)],txt=["Kolumbus geht an Land.","Er nimmt die Insel","für Spanien in Besitz."],hl=2,hours=spin(2,8),min=5,sfx=['wind']),
dict(say=[("Ihr bringt Papageien und Baumwolle.",2),("Er verschenkt Perlen.",1)],txt=["Ihr bringt Papageien","und Baumwolle.","Er verschenkt Perlen."],hl=2,min=4.4),
dict(say=[("Er glaubt, er sei in Asien.",1),("Doch bis Asien fehlt noch ein Ozean.",2)],txt=["Er glaubt, er sei in Asien.","Doch bis Asien fehlt","noch ein Ozean."],hl=0,min=5),
dict(say=[("Keine vierzig Jahre später sind die Inseln fast leer.",2,"Keine 40 Jahre später sind die Inseln fast leer."),("Der Grund: Sklaverei und Krankheiten.",1)],txt=["Keine 40 Jahre später","sind die Inseln fast leer.","Sklaverei, Krankheiten."],hl=1,hours=19,min=5.6,sfx=['wind']),
dict(say=[("Doch Nachfahren der Ureinwohner leben bis heute in der Karibik.",3)],txt=["Doch Nachfahren","der Ureinwohner leben","bis heute in der Karibik."],hl=2,min=4.4,sfx=['steps']),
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
def wolken(c,t,ys=(880,980),col=(1,1,1),a=.75):
    for x,y,s in((60,ys[0],1.1),(700,ys[1],1.35)):
        for d,e,r in((0,0,36),(46,16,50),(104,6,40),(54,-6,44),(150,-4,24)): kreis(c,x+d*s+t*9,y-e*s,r*s,col,a)
def meer(c,y,t,y1=H,col=TIEF,hi=TUERKIS,a=.45,sp=30):
    g=C.LinearGradient(0,y,0,y1); g.add_color_stop_rgb(0,*col); g.add_color_stop_rgb(1,*hi); c.set_source(g); c.rectangle(-80,y,W+160,y1-y); c.fill(); r=random.Random(9); c.set_line_cap(C.LINE_CAP_ROUND)
    for k in range(60):
        v=r.random()**1.5; Y=y+8+v*(y1-y-16); w=(14+90*v)*r.uniform(.6,1.4); X=(r.uniform(0,1300)+t*sp*(.3+v))%1300-110; c.set_source_rgba(*mix(hi,(1,1,1),.55),a*(.35+.65*abs(sin(t*1.1+k)))); c.set_line_width(1.5+4*v); c.move_to(X,Y); c.curve_to(X+w*.3,Y-3-5*v,X+w*.6,Y+3+4*v,X+w,Y); c.stroke()
def strand(c,y,t,col=SAND,amp=26,schaum=True):
    f=lambda x,o:y+o+amp*sin(x/260+.6)+9*sin(x/90+1)+7*sin(t*1.3+x/300)
    if schaum:
        for o,q,a in((-26,(.55,.88,.84),.7),(-11,(1,1,1),.9)):
            c.set_source_rgba(*q,a); c.move_to(-90,H); [c.line_to(x,f(x,o)) for x in range(-90,W+100,12)]; c.line_to(W+90,H); c.fill()
    c.set_source_rgb(*mix(col,(.5,.35,.2),.18)); c.move_to(-90,H); [c.line_to(x,f(x,0)) for x in range(-90,W+100,12)]; c.line_to(W+90,H); c.fill()
    c.set_source_rgb(*col); c.move_to(-90,H); [c.line_to(x,y+34+amp*sin(x/260+.6)+9*sin(x/90+1)) for x in range(-90,W+100,12)]; c.line_to(W+90,H); c.fill()
    r=random.Random(3); [kreis(c,r.uniform(0,W),r.uniform(y+90,H),r.uniform(2,5),mix(col,(.5,.3,.2),.35),.6,.6) for _ in range(90)]
def palme(c,x,b,h,t,lean=.18,seed=0,dark=0,tint=(.05,.12,.2)):
    D=lambda q:mix(q,tint,dark); n=16; P=[(x+lean*h*(k/n)**1.7,b-h*k/n) for k in range(n+1)]; w=h*.055
    for k in range(n):
        u=1-.45*k/n; c.set_source_rgb(*D(mix(STAMM,(0,0,0) if k%2 else (1,.9,.7),.12))); poly(c,[(P[k][0]-w*u*.62,P[k][1]+1),(P[k+1][0]-w*u*.45,P[k+1][1]),(P[k+1][0]+w*u*.45,P[k+1][1]),(P[k][0]+w*u*.62,P[k][1]+1)])
    X,Y=P[-1]; r=random.Random(seed); A=[-2.95,-2.45,-1.95,-1.35,-.8,-.25,.18,-3.35]
    for j,a in enumerate(A):
        a+=.05*sin(t*1.4+j+seed)+r.uniform(-.08,.08); L0=h*.46*r.uniform(.9,1.1); dx,dy=cos(a)*L0,sin(a)*L0*.72; ex,ey=X+dx,Y+dy+L0*.42; mx,my=X+dx*.55,Y+dy*1.15-L0*.05
        B=lambda u:((1-u)**2*X+2*u*(1-u)*mx+u*u*ex,(1-u)**2*Y+2*u*(1-u)*my+u*u*ey); q=D(mix(PALM,(.55,.75,.30) if j%2 else (0,.15,.15),.28)); c.set_source_rgb(*q); m=11
        for side in(-1,1):
            for k in range(1,m+1):
                u=k/m; px,py=B(u); l=L0*.24*(1-abs(u-.42)**1.3*1.2); fx=(1 if dx>0 else -1)*l*.45; poly(c,[(px-L0*.035,py),(px+L0*.035,py),(px+fx,py+(l if side>0 else -l*.35))])
        c.set_line_width(h*.012); c.move_to(X,Y); c.curve_to(X+(mx-X)*.67,Y+(my-Y)*.67,ex+(mx-ex)*.67,ey+(my-ey)*.67,ex,ey); c.stroke()
    for d in(-1,0,1): kreis(c,X+d*h*.028,Y+h*.03+(h*.012 if d==0 else 0),h*.024,D((.42,.26,.14)))
def huette(c,x,b,w,dark=0,tint=(.1,.12,.25),seed=0,tuer=True,kaputt=False):
    "runde Huette der Lucayer mit kegelfoermigem Palmdach"
    D=lambda q:mix(q,tint,dark); h=w*.40; r=random.Random(seed); x0=x-w*.40
    c.set_source_rgb(*D((.70,.52,.30))); c.rectangle(x0,b-h,w*.8,h); c.fill()
    for k in range(17): 
        u=k/16; e=.5-.5*cos(u*pi); rect(c,x0+w*.79*e,b-h,w*.014,h,D(mix((.70,.52,.30),(.2,.1,.05),.35)))
    for v in(.3,.72): rect(c,x0,b-h*v,w*.8,h*.035,D((.45,.30,.18)))
    if tuer: rect(c,x-w*.10,b-h*.86,w*.20,h*.86,D((.45,.30,.18))); rect(c,x-w*.08,b-h*.82,w*.16,h*.82,D((.20,.12,.10)))
    top=(x,b-h-w*.62)
    for j in range(5):
        v=j/5; y1=b-h*.88-w*.60*v; y2=b-h*.88-w*.60*(v+.30); w1=w*.60*(1-v); w2=w*.60*max(0,1-v-.30); c.set_source_rgb(*D(mix(STROH,(.35,.22,.10) if j%2 else (1,.9,.6),.18))); n=18
        P=[(x-w2,y2)]+[(x-w1+2*w1*k/n,y1+(w*.022 if k%2 else 0)+r.uniform(0,w*.012)) for k in range(n+1)]+[(x+w2,y2)]; poly(c,P)
    if kaputt:
        c.set_source_rgb(*D((.16,.12,.16))); poly(c,[(x+w*.10,b-h-w*.30),(x+w*.22,b-h-w*.26),(x+w*.26,b-h-w*.10),(x+w*.14,b-h-w*.12)]); [linie(c,x+w*(.10+.05*k),b-h-w*.30,x+w*(.12+.05*k),b-h-w*.10,w*.012,D((.45,.30,.18))) for k in range(3)]
    c.set_source_rgb(*D((.55,.40,.22))); poly(c,[(x-w*.05,top[1]+w*.10),(x,top[1]-w*.02),(x+w*.05,top[1]+w*.10)])
def mensch(c,x,y,s,k=0,frau=None,ph=0,geh=False,dir=1,arm='ab',last=None,dark=0,tint=(.10,.08,.2),heute=False,kind=False):
    "Lucayer in Baumwolltuechern; heute=True: Menschen von heute. arm: ab, hoch, vor, zeig"
    D=lambda q:mix(q,tint,dark); frau=(k%2==1) if frau is None else frau; hs=D(mix(HAUT,(.35,.2,.12) if heute else (.8,.55,.35),(k*37%10)/22)); st=D([BAUMW,(.88,.52,.34),(.94,.80,.52),(.80,.86,.76)][k%4]) if not heute else D([(.16,.60,.64),KORALLE,(.98,.78,.30),(.95,.95,.92),(.36,.36,.64),(.40,.70,.42)][k%6])
    c.save(); c.translate(x,y-(abs(sin(ph))*s*.03 if geh else 0)); c.scale(s*dir,s); c.set_line_cap(C.LINE_CAP_ROUND); u=sin(ph)*.15 if geh else .05
    if frau and not heute: c.set_source_rgb(*D((.12,.08,.09))); c.move_to(-.11,-1.1); c.curve_to(-.17,-.95,-.15,-.8,-.12,-.72); c.line_to(.07,-.78); c.line_to(.09,-1.1); c.fill()
    for q in(-1,1): linie(c,q*.055,-.45,q*(.055+u*.9),-.03,.088,hs if not(heute and not frau) else D((.26,.32,.46))); rect(c,q*(.055+u*.9)-.045,-.035,.12,.035,hs if not heute else D((.96,.94,.9)))
    c.set_source_rgb(*st)
    if frau: c.move_to(-.11,-.94); c.line_to(.11,-.94); c.line_to(.09,-.66); c.curve_to(.17,-.5,.18,-.35,.18,-.24); c.line_to(-.18,-.24); c.curve_to(-.18,-.35,-.17,-.5,-.09,-.66); c.fill()
    elif heute: c.move_to(-.14,-.95); c.line_to(.14,-.95); c.line_to(.13,-.46); c.line_to(-.13,-.46); c.fill(); rect(c,-.13,-.48,.26,.17,D((.26,.32,.46)))
    else:
        c.set_source_rgb(*hs); poly(c,[(-.14,-.94),(.14,-.94),(.10,-.55),(-.10,-.55)]); c.set_source_rgb(*st); poly(c,[(-.14,-.95),(-.03,-.95),(.12,-.55),(-.11,-.55)]); poly(c,[(-.115,-.60),(.115,-.60),(.16,-.30),(-.16,-.30)])
    if not heute:
        rect(c,-.10,-.645,.20,.035,D(KORALLE)); [kreis(c,-.055+.022*j,-.925+.03*sin(j/5*pi),.013,D((.98,.95,.88))) for j in range(6)]
    hd=(.18,-.5)
    for q in(-1,1):
        c.set_source_rgb(*mix(hs,(0,0,0),.10)); c.set_line_width(.066); c.move_to(q*.125,-.89)
        if arm=='hoch' or (arm=='zeig' and q==1): w=.03*sin(ph*1.5+q); h1=(.42,-1.02) if arm=='zeig' else (q*.22+w,-1.30); c.line_to(q*.23,-.96 if arm=='zeig' else -1.08); c.line_to(*h1)
        elif arm=='vor': c.line_to(.17+q*.03,-.70); c.line_to(.33,-.74+q*.03); h1=(.34,-.74+q*.03)
        else: h1=(q*.17+(u*.5 if geh else 0),-.50); c.line_to(q*.19,-.69); c.line_to(*h1)
        c.stroke(); kreis(c,*h1,.036,hs)
        if q==1: hd=h1
    if heute: c.set_source_rgb(*st); [linie(c,q*.125,-.91,q*(.16 if arm!='hoch' else .19),-.80 if arm!='hoch' else -1.0,.085) for q in(-1,1)]
    H0=D((.12,.08,.09)); rect(c,-.03,-.99,.06,.06,hs)
    if heute and frau: kreis(c,-.01,-1.09,.135,H0)
    kreis(c,-.008,-1.10,.098,H0,1,1.1); kreis(c,.012,-1.065,.078,hs,1,1.12); c.set_source_rgb(*H0); c.move_to(-.085,-1.06); c.curve_to(-.09,-1.2,.09,-1.2,.093,-1.09); c.curve_to(.05,-1.125,-.03,-1.125,-.085,-1.06); c.fill()
    [kreis(c,.017+q*.03,-1.06,.009,D((.12,.07,.06))) for q in(-1,1)]; c.set_source_rgb(*D((.45,.2,.15))); c.set_line_width(.008); c.arc(.017,-1.03,.022,.3,pi-.3); c.stroke()
    if last=='baumwolle': [kreis(c,.36+a,-.80+b,.07,D(BAUMW)) for a,b in((-.06,.02),(.06,.02),(0,-.05))]; [kreis(c,.36+a,-.80+b,.05,D((1,1,.97))) for a,b in((-.06,0),(.05,0),(0,-.07))]
    c.restore(); return x+dir*s*hd[0],y+s*hd[1]
def spanier(c,x,y,s,k=0,ph=0,geh=False,dir=1,arm='ab',last=None,dark=0,tint=(.05,.12,.2),chef=False):
    "Seeleute um 1492; chef=Kolumbus mit rotem Mantel und Kappe"
    D=lambda q:mix(q,tint,dark); co=D((.70,.16,.16) if chef else [(.30,.40,.52),(.56,.42,.26),(.38,.46,.34),(.60,.32,.24)][k%4]); hose=D((.24,.22,.30) if chef else [(.72,.66,.54),(.36,.30,.28)][k%2]); hs=D(HELL)
    c.save(); c.translate(x,y-(abs(sin(ph))*s*.03 if geh else 0)); c.scale(s*dir,s); c.set_line_cap(C.LINE_CAP_ROUND); u=sin(ph)*.15 if geh else .05
    for q in(-1,1): linie(c,q*.055,-.45,q*(.055+u*.9),-.04,.09,hose); rect(c,q*(.055+u*.9)-.05,-.05,.13,.05,D((.18,.12,.10)))
    if chef: c.set_source_rgb(*mix(co,(0,0,0),.25)); c.move_to(-.13,-.96); c.curve_to(-.27,-.7,-.28,-.4,-.29,-.12); c.line_to(.10,-.12); c.line_to(.13,-.96); c.fill()
    c.set_source_rgb(*co if not chef else D((.20,.26,.40))); poly(c,[(-.14,-.95),(.14,-.95),(.12,-.62),(.19,-.33),(-.19,-.33),(-.12,-.62)]); rect(c,-.125,-.65,.25,.045,D((.24,.15,.10))); 
    if chef: c.set_source_rgb(*co); poly(c,[(-.15,-.96),(-.02,-.96),(-.10,-.15),(-.24,-.15)]); poly(c,[(.15,-.96),(.05,-.96),(.13,-.5),(.18,-.5)]); [kreis(c,-.05+.02*j,-.90+.035*sin(j/5*pi),.013,D(GOLD)) for j in range(6)]
    for q in(-1,1):
        c.set_source_rgb(*mix(co,(0,0,0),.18)); c.set_line_width(.076); c.move_to(q*.13,-.88)
        if arm=='zeig' and q==1: h1=(.44,-1.04); c.line_to(.25,-.95); c.line_to(*h1)
        elif arm=='hoch': h1=(q*.22,-1.3); c.line_to(q*.23,-1.08); c.line_to(*h1)
        elif arm=='vor': h1=(.34,-.76+q*.03); c.line_to(.18+q*.03,-.70); c.line_to(*h1)
        elif arm=='stab' and q==1: h1=(.27,-.86); c.line_to(.22,-.72); c.line_to(*h1)
        else: h1=(q*.18+(u*.5 if geh else 0),-.50); c.line_to(q*.20,-.69); c.line_to(*h1)
        c.stroke(); kreis(c,*h1,.036,hs)
    H0=D((.72,.68,.64) if chef else [(.34,.21,.12),(.16,.12,.11),(.55,.36,.2)][k%3]); rect(c,-.03,-.99,.06,.06,hs); kreis(c,-.005,-1.075,.10,H0,1,1.1); kreis(c,.014,-1.065,.078,hs,1,1.12)
    if not chef: c.set_source_rgb(*H0); c.arc(.014,-1.04,.066,0,pi); c.fill(); kreis(c,.02,-1.035,.028,hs,1,.6)
    c.set_source_rgb(*D((.16,.13,.18) if chef else [(.72,.24,.2),(.3,.36,.42)][k%2])); c.move_to(-.115,-1.115); c.curve_to(-.12,-1.26,.12,-1.26,.12,-1.115); c.fill()
    if chef: rect(c,-.135,-1.135,.27,.035)
    [kreis(c,.02+q*.03,-1.075,.009,D((.18,.12,.1))) for q in(-1,1)]; c.restore()
def schiff(c,x,y,s,t=0,segel=True,dark=0,tint=(.05,.12,.2),dir=1,seed=0):
    "Karavelle, Bug rechts; y=Wasserlinie, s=Rumpflaenge. segel=False: gerefft"
    D=lambda q:mix(q,tint,dark); c.save(); c.translate(x,y+s*.008*sin(t*1.5+seed)); c.scale(s*dir,s); c.rotate(.012*sin(t*1.1+seed)); c.set_line_cap(C.LINE_CAP_ROUND)
    M=((-.30,.62),(.0,.95),(.30,.74))
    c.set_line_width(.004); c.set_source_rgb(*D((.30,.22,.18)))
    for m,h in M: [(c.move_to(m,-h),c.line_to(m+d,-.12),c.stroke()) for d in(-.13,-.09,.09,.13)]
    c.move_to(.30,-.74); c.line_to(.70,-.30); c.move_to(0,-.95); c.line_to(.30,-.74); c.move_to(-.30,-.62); c.line_to(0,-.85); c.stroke()
    for m,h in M: linie(c,m,-.1,m,-h-.03,.018,D(HOLZ))
    linie(c,.44,-.18,.72,-.31,.016,D(HOLZ))
    def tuch(m,y0,w,h,kreuz):
        b=.05+.012*sin(t*2+m*5); g=C.LinearGradient(m-w/2,0,m+w/2+b,0); g.add_color_stop_rgb(0,*D((.84,.77,.64))); g.add_color_stop_rgb(.55,*D((.99,.96,.88))); g.add_color_stop_rgb(1,*D((.88,.82,.70))); c.set_source(g)
        c.move_to(m-w/2,-y0); c.line_to(m+w/2,-y0); c.curve_to(m+w/2+b*1.5,-y0+h*.4,m+w/2+b,-y0+h*.8,m+w/2+.01,-y0+h); c.curve_to(m+w*.2,-y0+h*.90,m-w*.2,-y0+h*.90,m-w/2,-y0+h); c.curve_to(m-w/2+b,-y0+h*.6,m-w/2+b,-y0+h*.3,m-w/2,-y0); c.fill()
        if kreuz: q=D((.78,.20,.18)); rect(c,m+b*.6-w*.05,-y0+h*.16,w*.10,h*.62,q); rect(c,m+b*.6-w*.25,-y0+h*.40,w*.5,h*.13,q)
        linie(c,m-w/2-.02,-y0,m+w/2+.02,-y0,.014,D(HOLZ))
    def roll(m,y0,w):
        linie(c,m-w/2-.02,-y0,m+w/2+.02,-y0,.014,D(HOLZ)); [kreis(c,m-w/2+w*(k+.5)/6,-y0+.018,w*.095,D((.95,.90,.80)),1,.5) for k in range(6)]
    if segel: tuch(0,.90,.20,.13,0); tuch(0,.74,.36,.42,1); tuch(.30,.62,.25,.34,1)
    else: roll(0,.88,.20); roll(0,.68,.36); roll(.30,.56,.26)
    # Lateinersegel
    c.set_source_rgb(*D((.93,.87,.76)))
    if segel: c.move_to(-.44,-.26); c.line_to(-.17,-.68); c.curve_to(-.10,-.5,-.13,-.35,-.18,-.22); c.fill()
    linie(c,-.46,-.23,-.16,-.70,.013,D(HOLZ))
    if not segel: linie(c,-.43,-.26,-.19,-.64,.028,D((.95,.90,.80)))
    # Rumpf
    K=D((.50,.30,.17)); c.set_source_rgb(*K); c.move_to(-.50,-.31); c.line_to(-.24,-.27); c.line_to(-.22,-.17); c.curve_to(0,-.13,.15,-.13,.26,-.16); c.line_to(.28,-.24); c.line_to(.50,-.27); c.curve_to(.47,-.12,.40,-.02,.33,.02); c.line_to(-.36,.02); c.curve_to(-.44,-.05,-.48,-.18,-.50,-.31); c.fill()
    c.set_line_width(.007); c.set_source_rgb(*mix(K,(0,0,0),.30)); [(c.move_to(-.47+.03*j,-.20+.055*j),c.curve_to(-.2,-.115+.045*j,.2,-.10+.04*j,.46-.04*j,-.18+.055*j),c.stroke()) for j in range(3)]
    linie(c,-.51,-.32,-.23,-.28,.018,D((.76,.50,.24))); linie(c,.27,-.25,.51,-.28,.018,D((.76,.50,.24))); c.set_line_width(.016); c.move_to(-.22,-.17); c.curve_to(0,-.13,.15,-.13,.27,-.16); c.stroke()
    [rect(c,-.42+.07*k,-.245+.008*k,.028,.032,D((.18,.12,.12))) for k in range(3)]
    w=.02*sin(t*4+seed); c.set_source_rgb(*D((.82,.24,.2))); poly(c,[(0,-1.03),(0,-.97),(-.16,-.985+w),(-.10,-1.0+w)]); c.restore()
def kanu(c,x,y,s,t,leute=3,k0=0,dark=0,dir=1):
    c.save(); c.translate(0,5*sin(t*1.7+k0))
    for k in range(leute):
        X=x+dir*s*(-.26+.26*k); mensch(c,X,y+s*.06,s*.36,k0+k,ph=t*3+k,arm='vor',dir=dir,dark=dark); a=.35*sin(t*3+k); hx,hy=X+dir*s*.12,y-s*.20
        linie(c,hx-dir*s*.02,hy-s*.10,hx+dir*s*(.05+.10*a),hy+s*.27,s*.012,mix((.70,.50,.30),(0,0,0),dark)); kreis(c,hx+dir*s*(.05+.10*a),hy+s*.27,s*.028,mix((.70,.50,.30),(0,0,0),dark),1,1.8)
    c.set_source_rgb(*mix((.52,.31,.17),(.1,.08,.2),dark)); c.move_to(x-s*.5,y-s*.15); c.curve_to(x-s*.35,y-s*.09,x+s*.35,y-s*.09,x+s*.5,y-s*.15); c.curve_to(x+s*.44,y,x+s*.36,y+s*.03,x+s*.28,y+s*.03); c.line_to(x-s*.28,y+s*.03); c.curve_to(x-s*.36,y+s*.03,x-s*.44,y,x-s*.5,y-s*.15); c.fill()
    c.set_source_rgb(*mix((.72,.48,.28),(.1,.08,.2),dark)); c.set_line_width(s*.016); c.move_to(x-s*.5,y-s*.15); c.curve_to(x-s*.35,y-s*.09,x+s*.35,y-s*.09,x+s*.5,y-s*.15); c.stroke(); c.restore()
def papagei(c,x,y,s,t,flug=False):
    c.save(); c.translate(x,y); c.scale(s,s); G=(.22,.66,.34); f=sin(t*12)
    c.set_source_rgb(.10,.45,.55); poly(c,[(-.10,.25),(.06,.30),(-.16,.85),(-.26,.80)])
    c.set_source_rgb(*G); c.save(); c.rotate(.2); c.scale(.24,.42); c.arc(0,0,1,0,2*pi); c.restore(); c.fill(); kreis(c,.12,-.42,.20,G); kreis(c,.16,-.36,.13,(.90,.30,.24)); kreis(c,.17,-.50,.10,(.98,.98,.94)); kreis(c,.19,-.48,.032,(.08,.06,.08))
    c.set_source_rgb(.95,.80,.48); c.move_to(.28,-.50); c.curve_to(.46,-.50,.44,-.34,.36,-.27); c.curve_to(.36,-.36,.32,-.38,.27,-.37); c.fill()
    c.set_source_rgb(*mix(G,(0,.2,.1),.35))
    if flug: [poly(c,[(-.05,-.2),(-.15,.15),(-.75,-.15-.6*f+d*.1),(-.55,-.35-.6*f+d*.1)]) for d in(0,1)]
    else: c.save(); c.translate(-.10,.02); c.rotate(.3+.05*sin(t*3)); c.scale(.14,.36); c.arc(0,0,1,0,2*pi); c.restore(); c.fill()
    c.restore()
def fahne(c,x,y,w,h,t,cols,amp=.08):
    n=30; Y=lambda u:sin(u*5-t*5)*h*amp*(.3+u)
    for k in range(n):
        u=k/n; v=(k+1)/n; j=0 if u<.5 else 1; o=w*.006
        for r0 in(0,1): c.set_source_rgb(*mix(cols[(j+r0)%2],(.2,.15,.3),.2*(.5+.5*sin(u*5-t*5+1)))); poly(c,[(x+w*u,y+h*.5*r0+Y(u)),(x+w*v+o,y+h*.5*r0+Y(v)),(x+w*v+o,y+h*.5*(r0+1)+Y(v)),(x+w*u,y+h*.5*(r0+1)+Y(u))])
def matte(c,x0,x1,y,d,t,leer=False):
    "Haengematte aus Baumwolle"
    s=8*sin(t*1.2); m=(x0+x1)/2+s; c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(.62,.46,.28); c.set_line_width(7); w=x1-x0
    for a,b in((x0,x0+w*.16),(x1,x1-w*.16)): [(c.move_to(a,y),c.line_to(b,y+d*e),c.stroke()) for e in(.42,.55,.68)]
    c.set_source_rgb(.95,.90,.78); c.move_to(x0+w*.15,y+d*.36); c.curve_to(m-w*.15,y+d*.95,m+w*.15,y+d*.95,x1-w*.15,y+d*.36); c.line_to(x1-w*.15,y+d*.70); c.curve_to(m+w*.15,y+d*1.5,m-w*.15,y+d*1.5,x0+w*.15,y+d*.70); c.fill(); c.set_line_width(6)
    for e,q in((.44,KORALLE),(.54,(.20,.55,.55)),(.64,KORALLE)): c.set_source_rgb(*q); c.move_to(x0+w*.15,y+d*e); c.curve_to(m-w*.15,y+d*(e*1.62+.36),m+w*.15,y+d*(e*1.62+.36),x1-w*.15,y+d*e); c.stroke()
def land(c,P,col,rand=TINTE,w=5):
    c.set_line_join(C.LINE_JOIN_ROUND); n=len(P); c.move_to((P[0][0]+P[-1][0])/2,(P[0][1]+P[-1][1])/2)
    for k in range(n): a=P[k]; b=P[(k+1)%n]; m=((a[0]+b[0])/2,(a[1]+b[1])/2); c.curve_to(*a,*a,*m)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*rand); c.set_line_width(w); c.stroke()
def setup(i):
    q=leer(); c=q.c
    if i==0:
        sky(c,W,H,MORGEN); glow(c,430,1330,460,(1,.95,.75),.9)
        def room(c):
            rect(c,0,0,1300,H,(.42,.27,.16)); 
            for k in range(33):
                x=k*40; rect(c,x,0,30,H,mix((.56,.37,.21),(.3,.17,.1),(k*7%5)/9)); rect(c,x+6,0,4,H,(.68,.47,.28),.7)
            for y in(180,520,860,1260,1600): rect(c,0,y,1300,16,(.34,.21,.12)); [linie(c,k*80+10,y-6,k*80+34,y+22,6,(.74,.58,.36)) for k in range(17)]
            c.set_source_rgb(.80,.66,.44); rect(c,0,1720,1300,300); rect(c,0,1720,1300,14,(.60,.45,.28))
            c.set_operator(C.OPERATOR_CLEAR); c.rectangle(330,880,640,850); c.fill(); c.set_operator(C.OPERATOR_OVER); c.set_source_rgb(.80,.66,.44); poly(c,[(330,1722),(970,1722),(1110,H),(190,H)])
            for x in(300,960): rect(c,x,850,44,880,(.36,.22,.13)); rect(c,x+8,850,8,880,(.56,.38,.22))
            rect(c,280,840,744,46,(.36,.22,.13)); r=random.Random(2); c.set_source_rgb(*STROH)
            for k in range(46): x=300+k*15; poly(c,[(x-9,884),(x+9,884),(x+r.uniform(-8,8),884+r.uniform(40,95))])
        q.f=L(1300,H,room)
        q.p=L(1300,H,lambda c:(huette(c,860,1560,270,.10,(.9,.7,.6),1),))
    if i==1: sky(c,W,H,MORGEN); glow(c,800,1250,500,(1,.95,.75),.8); q.a=L(1300,H,lambda c:(huette(c,190,1500,270,.16,(.7,.8,.78),1),huette(c,560,1480,230,.24,(.7,.8,.78),2),huette(c,960,1540,400,.03,seed=3)))
    if i==2: sky(c,W,H,TAG); glow(c,830,1040,420,(1,1,.85),.7)
    if i==3:
        c.set_source_rgb(.25,.15,.10); c.paint(); [rect(c,0,k*150,W,4,(.18,.10,.07)) for k in range(13)]
        def karte(c):
            r=random.Random(6); top=[(40+k*50,868+r.uniform(-9,9)) for k in range(21)]; bot=[(1040-k*50,1690+r.uniform(-9,9)) for k in range(21)]; c.set_source_rgba(0,0,0,.35); poly(c,[(x+14,y+18) for x,y in top+bot]); c.set_source_rgb(*PERG); poly(c,top+bot); glow(c,540,1280,620,(1,.95,.8),.4)
            c.save(); c.rectangle(52,882,976,796); c.clip(); c.set_source_rgba(.45,.60,.55,.30); c.paint(); c.set_source_rgba(*TINTE,.22); c.set_line_width(2)
            for k in range(16): a=k*pi/8; c.move_to(420,1440); c.line_to(420+1200*cos(a),1440+1200*sin(a)); c.stroke()
            # Europa/Iberien, Afrika
            land(c,[(1100,860),(900,870),(905,950),(860,985),(790,985),(775,1045),(790,1120),(830,1150),(880,1140),(925,1090),(960,1040),(1010,1000),(1100,1010)],(.86,.66,.40)); land(c,[(1100,1165),(960,1155),(880,1180),(830,1250),(790,1330),(745,1420),(740,1500),(770,1580),(840,1640),(960,1660),(1100,1720)],(.80,.58,.34))
            # Kanaren, Inseln im Westen
            [kreis(c,x,y,r0,TINTE) or kreis(c,x,y,r0-3,(.86,.66,.40)) for x,y,r0 in((712,1330,11),(690,1318,8),(735,1322,8),(188,1262,12),(168,1235,8),(205,1290,8),(178,1300,7))]; land(c,[(90,1375),(150,1345),(230,1375),(300,1415),(260,1425),(170,1395)],(.70,.66,.42)); land(c,[(315,1440),(370,1430),(405,1455),(350,1470)],(.70,.66,.42))
            c.restore(); c.set_source_rgb(*TINTE); c.set_line_width(5); c.rectangle(66,896,948,768); c.stroke(); c.set_line_width(2); c.rectangle(78,908,924,744); c.stroke()
            # Kompassrose
            for k in range(8): a=k*pi/4; R1=74 if k%2==0 else 46; c.set_source_rgb(*(KORALLE if k%2==0 else TINTE)); poly(c,[(420+R1*cos(a),1550+R1*sin(a)),(420+16*cos(a+.4),1550+16*sin(a+.4)),(420+16*cos(a-.4),1550+16*sin(a-.4))])
            kreis(c,420,1550,14,PERG); text(c,'Spanien',874,1072,36,TINTE); text(c,'Atlantik',470,1130,58,mix(TINTE,(.2,.4,.45),.5)); text(c,'Guanahani',215,1040,40,TINTE)
        q.a=L(W,H,karte)
    if i==4: sky(c,W,H,NACHT); r=random.Random(4); [kreis(c,r.uniform(0,W),r.uniform(0,1360),r.uniform(1,3.4),CREAM,r.uniform(.3,.9)) for _ in range(150)]; glow(c,240,960,300,(.8,.95,1),.55); kreis(c,240,960,62,(.97,.97,.88)); kreis(c,222,946,13,(.86,.88,.82)); kreis(c,262,980,9,(.86,.88,.82))
    if i==5: sky(c,W,H,TAG); glow(c,250,1050,460,(1,1,.85),.7)
    if i==6: sky(c,W,H,TAG); glow(c,540,1150,560,(1,1,.85),.6)
    if i==7:
        c.set_source_rgb(.30,.18,.12); c.paint(); [rect(c,0,800+k*92,W,5,(.20,.11,.08)) for k in range(10)]; [kreis(c,x,846+k*92,5,(.16,.1,.08)) for k in range(9) for x in(60,1020)]; glow(c,520,1200,720,LAMP,.45)
        c.set_source_rgb(.52,.33,.19); c.rectangle(0,1640,W,300); c.fill(); rect(c,0,1640,W,20,(.68,.46,.28)); [rect(c,0,1740+k*70,W,4,(.36,.22,.13)) for k in range(3)]
        def ost(c):   # abgewickelte Weltkarte, scrollt ueber die Kugel
            rect(c,0,0,1800,620,(.36,.68,.70)); LC=(.90,.74,.44)
            land(c,[(60,60),(280,40),(420,110),(400,220),(330,260),(350,350),(290,380),(230,280),(150,300),(120,380),(70,260),(30,160)],LC)          # Asien
            [kreis(c,x,y,r,TINTE) or kreis(c,x,y,r-4,LC) for x,y,r in((450,190,24),(440,350,20),(400,400,22),(470,300,12))]
            land(c,[(860,30),(1130,40),(1190,120),(1110,210),(1060,240),(1020,220),(1010,290),(1070,330),(1180,350),(1240,420),(1170,540),(1110,600),(1080,480),(1050,390),(960,300),(900,190)],(.60,.72,.42))  # Amerika
        q.k=L(1800,620,ost)
    if i==8:
        sky(c,W,H,ABEND); glow(c,300,1330,520,(1,.80,.5),1); kreis(c,300,1330,80,(1,.92,.72)); q.a=L(1300,H,lambda c:(huette(c,820,1570,400,.42,(.28,.14,.24),3,kaputt=True),huette(c,1130,1540,270,.50,(.28,.14,.24),1)))
    if i==9:
        sky(c,W,H,TAG); glow(c,250,1000,460,(1,1,.85),.7)
        def st(c):
            x=-20
            for k,w in enumerate((190,220,180,210,200,190)):
                co=[(.98,.76,.36),(.36,.72,.72),(.95,.52,.44),(.60,.78,.52),(.96,.88,.70),(.55,.58,.82)][k]; h=(330,280,350,300,340,290)[k]; b=1600; rect(c,x,b-h,w,h,co); rect(c,x-4,b-h-14,w+8,18,(.98,.97,.92)); rect(c,x,b-h*.48,w,10,(.98,.97,.92))
                for u in(.18,.60): rect(c,x+w*u-6,b-h*.88,w*.24+12,h*.30,(.98,.97,.92)); rect(c,x+w*u,b-h*.86,w*.24,h*.28,(.24,.42,.50)); [rect(c,x+w*u,b-h*.86+j*12,w*.24,3,(.7,.85,.86)) for j in range(1,7)]
                rect(c,x+w*.36,b-h*.38,w*.28,h*.38,(.98,.97,.92)); rect(c,x+w*.39,b-h*.36,w*.22,h*.36,mix(co,(.2,.1,.1),.55)); [linie(c,x+8+j*14,b-h*.46,x+8+j*14,b-h*.60,3,(.98,.97,.92)) for j in range(int(w/14))]; rect(c,x,b-h*.60,w,5,(.98,.97,.92)); x+=w
        q.a=L(1300,H,st)
    return q
def draw(q,i,t,p,c,F):
    if i==0:
        wolken(c,t,(1010,1100),(1,.96,.92),.7); meer(c,1390,t,1640); strand(c,1590,t,amp=10); put(c,q.p,-110-30*p); palme(c,350,1640,430,t,.25,1); birds(c,t,6,1080,(.98,.97,.93),50)
        z=1+.10*p*p; c.translate(540,1300); c.scale(z,z); c.translate(-650,-1300); put(c,q.f); matte(c,215,1085,1440,190,t)
        kreis(c,1040,1800,64,(.62,.33,.20),1,.75); kreis(c,1040,1764,50,(.32,.16,.10),1,.25); kreis(c,1028,1768,30,(.95,.55,.30),1,.3)
    elif i==1:
        wolken(c,t,(900,1010),(1,.96,.92),.7); meer(c,1370,t,1560); kanu(c,-150+95*t,1440,240,t,3,4,.1); c.set_source_rgb(*mix(SAND,(.4,.6,.35),.12)); c.move_to(0,H); [c.line_to(x,1486+10*sin(x/120)) for x in range(0,W+20,20)]; c.line_to(W,H); c.fill(); rect(c,0,1530,W,500,SAND)
        r=random.Random(5); [kreis(c,r.uniform(0,W),r.uniform(1540,1900),r.uniform(2,5),(.78,.62,.42),.6,.6) for _ in range(80)]
        palme(c,40,1500,520,t,.16,2,.08); palme(c,1090,1500,560,t+1,-.22,3,.08); put(c,q.a,-20*p); [smoke(c,390-20*p,1640,t+k*4,(.80,.80,.78),.30,8,.45,30,k) for k in range(2)]
        for k in range(3): linie(c,350+k*30-20*p,1672,410-k*30-20*p,1650,14,HOLZ)
        for k,(d,h) in enumerate(((0,56),(-18,36),(18,38))): c.set_source_rgb(*mix((1,.75,.3),(.95,.35,.15),k/2)); X=380+d-20*p; w=h*(1+.18*sin(t*11+k*2)); poly(c,[(X-14,1652),(X+4*sin(t*9+k),1652-w),(X+14,1652)])
        mensch(c,150,1720,330,1,ph=t,arm='ab'); mensch(c,1180-65*t,1760,340,2,ph=t*6,geh=True,dir=-1); mensch(c,560,1800,350,0,ph=t,arm='zeig' if t>1.6 else 'ab'); mensch(c,720,1790,210,3,ph=t*5,arm='hoch'); kreis(c,255,1716,46,(.62,.33,.20),1,.8); kreis(c,255,1688,34,(.32,.16,.10),1,.25)
    elif i==2:
        wolken(c,t,(880,980)); meer(c,1330,t,1640); [schiff(c,x,y,s,t,False,.06,(.7,.85,.88),dr,k) for k,(x,y,s,dr) in enumerate(((165,1372,250,1),(880,1382,280,-1),(520,1420,390,1)))]
        c.set_source_rgba(1,1,1,.35); [rect(c,520-190+k*14,1428+k*7,380-28*k,3) for k in range(5)]; strand(c,1600,t); palme(c,-10,1760,760,t,.20,1); palme(c,1100,1740,680,t+2,-.16,4)
        for k,(x,y,s,a) in enumerate(((330,1800,350,'zeig'),(560,1760,320,'ab'),(690,1840,250,'zeig'),(840,1790,340,'hoch'))): mensch(c,x,y,s,k,ph=t*3+k,arm=a if t>.5+.3*k else 'ab')
    elif i==3:
        z=1+.05*p; c.translate(540,1280); c.scale(z,z); c.translate(-540,-1280); put(c,q.a); K=[(795,1115),(760,1215),(712,1300),(560,1290),(400,1262),(215,1258)]; n=len(K)-1
        def B(u): u=max(0,min(.9999,u))*n; k=int(u); f=u-k; P=[K[max(0,k-1)],K[k],K[k+1],K[min(n,k+2)]]; return tuple(.5*(2*P[1][j]+(P[2][j]-P[0][j])*f+(2*P[0][j]-5*P[1][j]+4*P[2][j]-P[3][j])*f*f+(3*P[1][j]-P[0][j]-3*P[2][j]+P[3][j])*f**3) for j in(0,1))
        u=min(1,max(0,(t-.4)/3.3)); u=u*u*(3-2*u); [kreis(c,*B(k/44),6,KORALLE) for k in range(45) if k/44<=u]; kreis(c,795,1115,13,KORALLE)
        X,Y=B(u); schiff(c,X,Y+10,190,t*1.6,True,0,dir=-1)
        if u>.97: c.set_source_rgba(*KORALLE,1); c.set_line_width(6); c.arc(188,1262,24+5*sin(t*6),0,2*pi); c.stroke()
        c.set_source_rgb(.62,.50,.34); 
        for x,y in((70,1712),): kreis(c,x+60,y+40,60,(.70,.52,.26)); kreis(c,x+60,y+40,48,(.95,.92,.82)); a=.5*sin(t*1.7)*math.exp(-t*.4)-.6; c.set_source_rgb(*KORALLE); poly(c,[(x+60+40*sin(a),y+40-40*cos(a)),(x+60+8*cos(a),y+40+8*sin(a)),(x+60-8*cos(a),y+40-8*sin(a))]); c.set_source_rgb(*TINTE); poly(c,[(x+60-40*sin(a),y+40+40*cos(a)),(x+60+8*cos(a),y+40+8*sin(a)),(x+60-8*cos(a),y+40-8*sin(a))])
    elif i==4:
        e=ease((t-.8)/2.2); c.set_source_rgba(.16,.36,.36,.2+.8*e); c.move_to(560,1402); [c.line_to(x,1398-(34+16*sin(x/60)+8*sin(x/23))*min(1,(x-560)/160)) for x in range(560,W+20,12)]; c.line_to(W,1402); c.fill()
        for k in range(7): palme(c,730+k*56,1372-6*(k%2),120+22*(k%3),t,.12*(-1)**k,k,.35,(.10,.30,.32)) if e>.4 else None
        meer(c,1395,t,H,(.03,.20,.27),(.04,.27,.34),.30); c.set_source_rgba(.9,1,.95,.35); [rect(c,240-60-4*k+12*sin(t*2+k),1410+k*17,120+8*k,4) for k in range(16)]
        c.translate(4*sin(t*1.1),6*sin(t*1.4)); D=(.03,.09,.14)
        # Mast mit Rah, gerafftem Segel und Mastkorb
        rect(c,408,820,30,1200,mix(HOLZ,D,.35)); rect(c,412,820,8,1200,mix((.7,.5,.3),D,.4)); c.set_source_rgb(*mix((.6,.5,.4),D,.45)); c.set_line_width(5); [(c.move_to(423,1240),c.line_to(423+d,H),c.stroke()) for d in(-330,-250,250,330)]; [linie(c,423-(270+22)*u-0,1240+680*u,423-(250-16)*u*.86,1240+680*u,5) for u in(.3,.42,.54,.66,.78,.9)]
        linie(c,60,1545,800,1545,24,mix(HOLZ,D,.35)); [kreis(c,95+k*62,1568,42,mix((.90,.86,.76),D,.42),1,.6) for k in range(12)]; [linie(c,126+k*62,1540,126+k*62,1592,6,mix((.6,.45,.3),D,.4)) for k in range(11)]
        spanier(c,423,1270,300,1,ph=t,arm='zeig' if t>1.5 else 'ab',dark=.18)
        c.set_source_rgb(*mix((.62,.40,.23),D,.25)); poly(c,[(283,1150),(563,1150),(523,1300),(323,1300)]); [linie(c,300+k*41,1150,336+k*29,1300,4,mix((.35,.2,.12),D,.3)) for k in range(7)]; rect(c,272,1138,302,20,mix((.78,.55,.33),D,.2)); rect(c,300,1222,246,10,mix((.35,.2,.12),D,.3))
        glow(c,310,1105,170+8*sin(t*8),LAMP,.6); rect(c,294,1082,32,46,(1,.86,.5)); [rect(c,x,1078,5,54,(.2,.14,.1)) for x in(292,308,324)]; rect(c,288,1074,44,8,(.2,.14,.1)); rect(c,288,1128,44,8,(.2,.14,.1))
    elif i==5:
        wolken(c,t,(880,990)); meer(c,1330,t,1660); [schiff(c,x,y,s,t,False,.10,(.7,.88,.9),dr,k) for k,(x,y,s,dr) in enumerate(((930,1365,190,-1),(180,1372,220,1),(700,1385,260,1)))]
        # Beiboot
        c.set_source_rgb(.50,.31,.18); c.move_to(690,1530); c.curve_to(760,1560,940,1560,1020,1520); c.curve_to(1000,1600,960,1625,900,1625); c.line_to(790,1625); c.curve_to(730,1620,700,1590,690,1530); c.fill(); c.set_source_rgb(.74,.50,.29); c.set_line_width(11); c.move_to(690,1530); c.curve_to(760,1560,940,1560,1020,1520); c.stroke(); strand(c,1610,t)
        u=ease(t/2.0); X=760-250*u; plant=ease((t-1.9)/.35); g=t<2.0
        spanier(c,900-120*u,1735,320,0,ph=t*7+1,geh=g,dir=-1); spanier(c,1010-120*u,1770,330,1,ph=t*7+2,geh=g,dir=-1)
        px=X-.27*370; py=1790-26*(1-plant); linie(c,px,py+6,px,py-640,13,(.62,.42,.24)); kreis(c,px,py-645,13,GOLD); fahne(c,px+6,py-630,250,190,t,((.96,.93,.84),(.80,.20,.20))); spanier(c,X,1790,370,0,ph=t*7,geh=g,dir=-1,arm='stab',chef=True)
        for k,(x,y,s) in enumerate(((70,1720,300),(190,1790,340),(60,1860,330))): mensch(c,x+8*sin(t+k),y,s,k+1,ph=t*2+k)
        palme(c,-30,1700,640,t,.10,2)
    elif i==6:
        wolken(c,t,(900,1000)); meer(c,1330,t,1600); schiff(c,600,1375,240,t,False,.12,(.7,.88,.9),1,2); strand(c,1560,t); palme(c,1120,1700,760,t,-.2,3)
        mensch(c,262,1680,320,1,ph=t*2); mensch(c,105,1830,450,3,ph=t,arm='vor',last='baumwolle'); hx,hy=mensch(c,410,1850,480,2,ph=t,arm='vor'); papagei(c,hx-8,hy-62+4*sin(t*3),120,t)
        spanier(c,1010,1720,350,3,ph=t,dir=-1); spanier(c,800,1850,490,0,ph=t,dir=-1,arm='vor',chef=True)
        e=ease((t-2.6)/.6); a=.5+.5*e; cx,cy=800-.34*490,1850-.76*490; c.set_source_rgba(.4,.3,.3,.8*a); c.set_line_width(3); n=17
        for k in range(n): u=k/(n-1); x=cx-52+104*u; y=cy+6+(92+7*sin(t*4))*(1-(2*u-1)**2); kreis(c,x,y,10.5,[(.18,.50,.85),(.93,.32,.28),(.98,.80,.30),(.24,.70,.52)][k%4],a); kreis(c,x-3,y-3,3.4,(1,1,1),a)
        if e>0:
            for k in range(5): f=max(0,sin(t*4+k*1.7)); x=cx-70+k*35; y=cy+60+30*sin(k*2.3); c.set_source_rgba(1,1,.9,f*e); poly(c,[(x,y-22*f),(x+5,y-5),(x+22*f,y),(x+5,y+5),(x,y+22*f),(x-5,y+5),(x-22*f,y),(x-5,y-5)])
        for k in range(2): papagei(c,-150+(t*190+k*330)%1500,1040+k*110+20*sin(t*2+k),70,t+k*.4,True)
    elif i==7:
        # Laterne
        a=.05*sin(t*1.3); c.save(); c.translate(900,760); c.rotate(a); linie(c,0,0,0,170,6,(.15,.1,.08)); glow(c,0,230,330,LAMP,.55); rect(c,-34,180,68,90,(1,.88,.55)); [rect(c,x,176,7,98,(.18,.12,.1)) for x in(-37,-4,30)]; rect(c,-44,170,88,12,(.18,.12,.1)); rect(c,-44,268,88,12,(.18,.12,.1)); c.restore()
        gx,gy,R0=360,1310,285; rect(c,gx-26,gy+R0-10,52,70,(.55,.36,.20)); kreis(c,gx,1650,150,(.40,.24,.14),1,.2); kreis(c,gx,1640,150,(.62,.42,.24),1,.2); c.set_source_rgb(*GOLD); c.set_line_width(16); c.arc(gx,gy,R0+16,-.5*pi-.4,.5*pi+.4); c.stroke()
        e=max(0,min(1,(t-1.9)/2.2)); e=e*e*(3-2*e); off=760-640*e; S=2*R0/620*1.0   # erst Amerika vorn, dann ueber den Ozean nach Asien
        c.save(); c.arc(gx,gy,R0,0,2*pi); c.clip(); c.translate(gx-R0,gy-R0); c.scale(S,S); put(c,q.k,-off,0); c.restore()
        c.save(); c.arc(gx,gy,R0,0,2*pi); c.clip(); g=C.RadialGradient(gx-90,gy-110,30,gx,gy,R0); g.add_color_stop_rgba(0,1,1,.9,.28); g.add_color_stop_rgba(.6,0,0,0,.02); g.add_color_stop_rgba(1,.05,.05,.12,.55); c.set_source(g); c.paint(); c.restore(); kreis(c,gx,gy-R0-20,14,GOLD)
        ph=lambda wx,wy:(gx-R0+(wx-off)*S,gy-R0+wy*S)
        for (wx,wy,s,co) in((1080,262,'hier ist er',KORALLE),(330,200,'Asien',(.80,.20,.18))):
            x,y=ph(wx,wy); al=max(0,min(1,(R0*.80-abs(x-gx))/50))
            if al>0: kreis(c,x,y,15,co,al); kreis(c,x,y,6,(1,1,1),al); font(c,44); w=c.text_extents(s)[2]; c.set_source_rgba(1,.97,.88,.93*al); c.rectangle(x-w/2-14,y-78,w+28,52); c.fill(); text(c,s,x,y-37,44,TINTE,al)
        spanier(c,850,1880,640,0,ph=t,dir=-1,arm='vor' if t<2.2 else 'ab',chef=True)
        rect(c,0,1650,W,H,(.52,.33,.19)); rect(c,0,1640,W,20,(.68,.46,.28)); [rect(c,0,1740+k*70,W,4,(.36,.22,.13)) for k in range(3)]; c.set_source_rgb(*PERG); poly(c,[(560,1700),(960,1690),(1010,1790),(600,1806)]); c.set_source_rgb(*TINTE); c.set_line_width(4); c.move_to(620,1770); c.curve_to(700,1710,820,1780,930,1715); c.stroke(); kreis(c,gx,1650,150,(.40,.24,.14),1,.2); kreis(c,gx,1640,150,(.62,.42,.24),1,.2); rect(c,gx-26,gy+R0+6,52,46,(.55,.36,.20))
    elif i==8:
        birds(c,t,7,1040,(.30,.16,.28),45); meer(c,1390,t,1620,(.50,.28,.38),(.80,.45,.42),.4,14); c.set_source_rgba(1,.88,.65,.5); [rect(c,300-60-5*k+12*sin(t*1.6+k),1400+k*15,120+10*k,4) for k in range(12)]; S2=(.56,.36,.34); strand(c,1570,t,S2,14); put(c,q.a,-30*p); palme(c,70,1690,680,t,.22,1,.55,(.20,.10,.20)); palme(c,470,1690,560,t+1,-.12,5,.55,(.20,.10,.20))
        c.push_group(); matte(c,176,452,1490,130,t*.8); g=c.pop_group(); c.set_source(g); c.paint(); c.set_source_rgba(.28,.14,.24,.38); c.mask(g)
        c.save(); c.translate(660,1790); c.rotate(-.10); c.set_source_rgb(.36,.20,.20); c.move_to(-230,-60); c.curve_to(-160,-28,160,-28,230,-60); c.curve_to(200,20,160,30,120,30); c.line_to(-120,30); c.curve_to(-160,30,-200,20,-230,-60); c.fill(); c.set_source_rgb(.55,.33,.28); c.set_line_width(8); c.move_to(-230,-60); c.curve_to(-160,-28,160,-28,230,-60); c.stroke(); c.restore(); kreis(c,665,1822,250,S2,1,.10)
        for k in range(9): u=(t*.16+k/9)%1; x=1100-1200*u+40*sin(t+k); y=1500+260*((k*.37)%1)+30*sin(t*2+k*2); c.save(); c.translate(x,y); c.rotate(t*2+k); kreis(c,0,0,11,(.75,.45,.28),.8,.4); c.restore()
    elif i==9:
        wolken(c,t,(880,970)); palme(c,130,1600,650,t,.14,2); palme(c,985,1600,690,t+1,-.12,5); put(c,q.a,-40*p); birds(c,t,6,1040,(1,1,1),60)
        rect(c,0,1596,W,400,(.90,.80,.66)); r=random.Random(5); [kreis(c,(k%12)*96+(k//12%2)*48,1625+(k//12)*46,40,mix((.90,.80,.66),(.6,.4,.3),r.uniform(.03,.16)),1,.42) for k in range(84)]
        for k in range(8): x=70+k*140; y=1010+50*sin(k/7*pi); 
        c.set_source_rgb(.95,.95,.9); c.set_line_width(4); c.move_to(-10,1130); c.curve_to(300,1230,780,1230,1090,1120); c.stroke()
        for k in range(15): u=(k+.5)/15; x=-10+1100*u; y=1130+75*4*u*(1-u)*1.0-4; s=8*sin(t*4+k); c.set_source_rgb(*[KORALLE,(.98,.80,.32),(.16,.62,.66),(1,1,.95)][k%4]); poly(c,[(x-24,y),(x+24,y),(x+s,y+56)])
        for k in range(5): mensch(c,48+k*245,1690,310,k+1,ph=t*5+k,arm='hoch' if k%2==0 else 'ab',heute=True)
        for k in range(4): mensch(c,170+k*245+10*sin(t*3+k),1850,(390,370,260,390)[k],k*3+k//2,frau=(k in(0,2)),ph=t*5+k*1.4,arm=('hoch','ab','hoch','hoch')[k],heute=True)
