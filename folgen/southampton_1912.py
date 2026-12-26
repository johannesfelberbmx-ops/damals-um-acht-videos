from art import *
MORN=[(0,(.30,.48,.55)),(.4,(.58,.74,.74)),(.6,(.86,.87,.76)),(.74,(.98,.88,.68)),(1,(.95,.86,.72))]
NOON=[(0,(.24,.46,.62)),(.45,(.52,.74,.82)),(.75,(.86,.93,.90)),(1,(.9,.93,.88))]
EVE=[(0,(.20,.20,.38)),(.4,(.55,.33,.42)),(.62,(.93,.55,.36)),(.76,(1,.80,.50)),(1,(.95,.75,.5))]
NIGHT=[(0,(.015,.03,.08)),(.5,(.03,.07,.16)),(.72,(.07,.14,.25)),(1,(.05,.10,.18))]
DAWN=[(0,(.22,.28,.45)),(.4,(.55,.50,.62)),(.6,(.95,.68,.62)),(.72,(1,.86,.70)),(1,(.9,.8,.75))]
HULL=(.09,.10,.13); WHITE=(.95,.94,.89); BUFF=(.86,.62,.30); LAMP=(1,.82,.48); SKIN=(.88,.69,.55); NAVY=(.11,.16,.29); BRICK=(.62,.31,.23)
spin=lambda a,b:(lambda t:a+(b-a)*ease(t/1.6))
SCENES=[
dict(say=[("Du wachst in England auf.",1),("Es ist acht Uhr früh.",1,"Es ist 8 Uhr früh."),("Das Jahr: neunzehnhundertzwölf.",1,"Das Jahr 1912.")],txt=["Du wachst in England auf.","Es ist 8 Uhr früh.","Das Jahr: 1912"],hl=2,min=6),
dict(say=[("Im Hafen liegt ein neues Schiff,",2),("zweihundertneunundsechzig Meter lang.",1,"269 Meter lang.")],txt=["Im Hafen liegt","ein neues Schiff,","269 Meter lang."],hl=2,min=5,sfx=['steps']),
dict(say=[("Am Morgen tritt die Mannschaft an.",2)],txt=["Am Morgen tritt","die Mannschaft an."],hl=1,hours=spin(8,8.5),sfx=['wind'],min=4.2),
dict(say=[("Zwei Sonderzüge bringen Reisende aus London.",3,"2 Sonderzüge bringen Reisende aus London.")],txt=["Zwei Sonderzüge","bringen Reisende","aus London."],hl=0,hours=spin(8.5,11),sfx=['rumble'],min=3.9),
dict(say=[("Gegen Mittag",1),("legt die Titanic ab.",1)],txt=["Gegen Mittag","legt die Titanic ab."],hl=1,hours=spin(11,12),sfx=['bells','steps'],min=4.2),
dict(say=[("Rund zweitausendzweihundert Menschen fahren mit.",2,"Rund 2200 Menschen fahren mit."),("Die Boote reichen nicht für alle.",1)],txt=["Rund 2.200 Menschen","fahren mit.","Die Boote reichen nicht."],hl=2,hours=spin(12,19),min=5),
dict(say=[("Vier Tage später, kurz vor Mitternacht:",2,"4 Tage später, kurz vor Mitternacht."),("ein Eisberg.",1)],txt=["Vier Tage später,","kurz vor Mitternacht:","ein Eisberg."],hl=2,hours=spin(19,23.67),booms=[4.2],sfx=['wind'],min=5.3),
dict(say=[("Funker rufen um Hilfe.",1),("Doch die Retter sind Stunden entfernt.",2)],txt=["Funker rufen um Hilfe.","Doch die Retter","sind Stunden entfernt."],hl=2,hours=spin(23.67,24.4),min=4.6),
dict(say=[("Um zwanzig nach zwei versinkt das Schiff.",2,"Um 20 nach 2 versinkt das Schiff."),("Rund fünfzehnhundert Menschen sterben.",1,"Rund 1500 Menschen sterben.")],txt=["Um 2:20 Uhr","versinkt das Schiff.","Rund 1.500 sterben."],hl=0,hours=spin(24.4,26.33),sfx=['wind'],min=5.7),
dict(say=[("Gegen vier Uhr früh kommt Rettung.",2,"Gegen 4 Uhr früh kommt Rettung."),("Rund siebenhundert Menschen überleben.",1,"Rund 700 Menschen überleben.")],txt=["Gegen 4 Uhr früh","kommt Rettung.","Rund 700 überleben."],hl=2,hours=spin(26.33,28.1),min=5),
]
def rect(c,x,y,w,h,col=None,a=1):
    if col: c.set_source_rgba(*col,a)
    c.rectangle(x,y,w,h); c.fill()
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path(); c.fill()
def hgrad(c,x0,x1,col,hi=.25,lo=.35):
    g=C.LinearGradient(x0,0,x1,0); g.add_color_stop_rgb(0,*mix(col,(0,0,0),lo*.6)); g.add_color_stop_rgb(.35,*mix(col,(1,1,1),hi)); g.add_color_stop_rgb(1,*mix(col,(0,0,0),lo)); c.set_source(g)
def schlot(c,x,b,w,h,dark=0,rake=.12,col=BUFF):
    "Schornstein, nach links geneigt"
    d=h*rake; q=mix(col,(.03,.05,.1),dark); k=mix((.10,.10,.12),(.03,.05,.1),dark)
    hgrad(c,x-w/2-d,x+w/2,q); poly(c,[(x-w/2,b),(x-w/2-d,b-h),(x+w/2-d,b-h),(x+w/2,b)])
    hgrad(c,x-w/2-d,x+w/2,k,.15); poly(c,[(x-w/2-d*.76,b-h*.76),(x-w/2-d,b-h),(x+w/2-d,b-h),(x+w/2-d*.76,b-h*.76)])
def liner(c,s,e=1.5,lit=0,dark=0,n=4,seed=1,mh=.235):
    "Dampfer von der Seite, Bug rechts; Ursprung Heck/Wasserlinie, s=Laenge"
    D=lambda q:mix(q,(.03,.05,.10),dark); u=s*e; r=random.Random(seed)
    c.set_source_rgb(*D((.30,.28,.26))); c.set_line_width(max(1.5,s*.0016))
    for x,h in((.13,mh),(.86,mh)): c.move_to(s*x,-.07*u); c.line_to(s*(x-.012),-h*u); c.stroke()
    c.set_line_width(max(1,s*.0006)); c.move_to(s*.005,-.08*u); c.line_to(s*.118,-(mh-.005)*u); c.line_to(s*.848,-(mh-.005)*u); c.line_to(s*.995,-.085*u); c.stroke()
    for k in range(n): schlot(c,s*(.31+k*.125) if n==4 else s*.5,-.10*u,s*.034,.098*u,dark,col=BUFF if n==4 else (.74,.26,.16))
    # Aufbauten
    for x0,x1,y0,y1,co in((.20,.80,.075,.092,WHITE),(.22,.775,.092,.107,WHITE),(.24,.765,.107,.114,(.80,.76,.66)),(.735,.775,.105,.124,(.72,.52,.33)),(.06,.17,.072,.082,WHITE),(.89,.955,.078,.082,WHITE)): rect(c,s*x0,-y1*u,s*(x1-x0),(y1-y0)*u+1,D(co))
    rect(c,s*.198,-.0935*u,s*.604,.0022*u,D((.55,.5,.42)))
    for j,y in enumerate((.081,.097)):
        for k in range(88):
            x=.206+k*.0066
            if x>.79-j*.02 or x<.206+j*.02: continue
            on=r.random()<lit; rect(c,s*x,-(y+.006)*u,s*.0036,.006*u,LAMP if on else D((.24,.30,.36)))
    for k in range(8):                                  # Boote auf dem Bootsdeck
        x=(.262+k*.021) if k<4 else (.60+k*.021); rect(c,s*x,-.1185*u,s*.0165,.0055*u,D(WHITE)); rect(c,s*x,-.119*u,s*.0165,.0014*u,D((.45,.33,.22)))
    # Rumpf
    c.set_source_rgb(*D(HULL)); c.move_to(s*.045,.012*u); c.curve_to(s*.03,-.02*u,s*.012,-.035*u,0,-.072*u); c.curve_to(s*.2,-.064*u,s*.7,-.064*u,s*1.0,-.084*u); c.line_to(s*.985,.012*u); c.close_path(); c.fill()
    c.set_source_rgb(*D((.80,.62,.28))); c.set_line_width(max(1.2,.0022*u)); c.move_to(s*.003,-.0665*u); c.curve_to(s*.2,-.0585*u,s*.7,-.0585*u,s*.997,-.0785*u); c.stroke()
    rect(c,s*.043,-.002*u,s*.944,.014*u,D((.52,.17,.13)))
    for j,y in enumerate((.048,.034,.020)):
        for k in range(72):
            x=.075+k*.0122+.003*(j%2); on=r.random()<lit; c.set_source_rgb(*(LAMP if on else D((.42,.46,.48)))); c.arc(s*x,-y*u,max(1.1,.0021*u),0,2*pi); c.fill()
    c.set_source_rgb(*D((.4,.4,.42))); rect(c,s*.957,-.056*u,s*.007,.014*u)
def figur(c,x,y,s,k=0,art=None,arm='ab',ph=0,dark=0,dir=1,geh=False):
    "Menschen um 1912; art: dame, herr, matrose, offizier"
    D=lambda q:mix(q,(.03,.05,.11),dark); art=art or('dame','herr','herr','dame','herr')[k%5]
    CO=[(.48,.16,.20),(.22,.24,.30),(.38,.30,.24),(.24,.42,.42),(.30,.33,.26),(.72,.62,.48),(.33,.24,.40)]; co=D(CO[k%7] if art in('dame','herr') else NAVY)
    c.save(); c.translate(x,y-(abs(sin(ph))*s*.025 if geh else 0)); c.scale(s*dir,s); c.set_line_cap(C.LINE_CAP_ROUND); u=sin(ph)*.13 if geh else .05
    if art=='dame':
        c.set_source_rgb(*co); c.move_to(-.09,-.66); c.curve_to(-.12,-.4,-.17,-.2,-.2-.02*u,0); c.line_to(.2,0); c.curve_to(.17,-.2,.12,-.4,.09,-.66); c.close_path(); c.fill(); c.set_source_rgb(*mix(co,(1,1,1),.12)); c.move_to(-.09,-.62); c.curve_to(-.17,-.8,-.14,-.96,-.05,-.97); c.line_to(.05,-.97); c.curve_to(.14,-.96,.17,-.8,.09,-.62); c.fill(); rect(c,-.09,-.66,.18,.04,D((.85,.78,.62)))
    else:
        c.set_source_rgb(*D((.12,.13,.18))); c.set_line_width(.10)
        for q in(-1,1): c.move_to(q*.05,-.5); c.line_to(q*(.05+u*.8),-.05); c.stroke()
        c.set_source_rgb(*co); c.move_to(-.16,-.38); c.curve_to(-.17,-.7,-.2,-.95,-.07,-.97); c.line_to(.07,-.97); c.curve_to(.2,-.95,.17,-.7,.16,-.38); c.close_path(); c.fill(); c.set_source_rgb(*D(WHITE)); poly(c,[(-.045,-.97),(.045,-.97),(0,-.80)])
        if art!='herr': c.set_source_rgb(*D((.90,.74,.35))); [(c.arc(q*.055,-.72+j*.09,.012,0,2*pi),c.fill()) for j in range(3) for q in(-1,1)]
    c.set_source_rgb(*mix(co,(0,0,0),.18)); c.set_line_width(.08); w=.05*sin(ph*1.4+k)
    for q in(-1,1):
        c.move_to(q*.13,-.9)
        if arm=='wink' and q>0: c.line_to(.25,-1.08); c.line_to(.23+w,-1.32); c.stroke(); c.set_source_rgb(*D(WHITE)); poly(c,[(.23+w,-1.38),(.40+w*2.5,-1.45+w),(.36+w*2,-1.27)])
        else: c.line_to(q*.19,-.7); c.line_to(q*.17+(u*.4 if geh else 0),-.52); c.stroke()
        c.set_source_rgb(*mix(co,(0,0,0),.18))
    c.set_source_rgb(*D(SKIN)); rect(c,-.035,-1.02,.07,.07); c.save(); c.translate(0,-1.1); c.scale(.085,.105); c.arc(0,0,1,0,2*pi); c.restore(); c.fill()
    if art=='dame':
        c.set_source_rgb(*D([(.35,.2,.12),(.62,.44,.22),(.15,.1,.08)][k%3])); c.arc(0,-1.14,.105,pi*.9,2.1*pi); c.fill(); c.set_source_rgb(*D((.93,.87,.74) if k%2 else mix(CO[k%7],(1,1,1),.25))); c.save(); c.translate(0,-1.19); c.scale(.22,.045); c.arc(0,0,1,0,2*pi); c.restore(); c.fill(); c.arc(0,-1.2,.10,pi,2*pi); c.fill(); c.set_source_rgb(*D(RED)); c.arc(.09,-1.225,.045,0,2*pi); c.fill()
    elif art=='herr':
        c.set_source_rgb(*D((.13,.12,.14) if k%2 else (.42,.34,.25)))
        if k%2: c.arc(0,-1.17,.095,pi,2*pi); c.fill(); rect(c,-.135,-1.185,.27,.025)
        else: c.save(); c.translate(.01,-1.175); c.scale(.125,.05); c.arc(0,0,1,0,2*pi); c.restore(); c.fill()
    else:
        rect(c,-.09,-1.2,.18,.05,D(NAVY)); c.set_source_rgb(*D(WHITE if art=='offizier' else (.17,.23,.37))); c.save(); c.translate(0,-1.215); c.scale(.12,.04); c.arc(0,0,1,0,2*pi); c.restore(); c.fill(); rect(c,-.02,-1.195,.04,.035,D((.92,.75,.35)))
    if art in('matrose','offizier') or art=='herr': c.set_source_rgb(*D((.2,.14,.12))); [(c.arc(q*.03,-1.105,.009,0,2*pi),c.fill()) for q in(-1,1)]
    if art=='offizier': c.set_source_rgb(*D((.85,.83,.80))); c.arc(0,-1.045,.065,0,pi); c.fill()
    c.restore()
def boot(c,x,y,s,col=WHITE,dark=0,volk=0,ruder=False,t=0,seed=1):
    "Rettungsboot von der Seite; y=Kiel, s=Laenge"
    D=lambda q:mix(q,(.03,.05,.11),dark); r=random.Random(seed); c.save(); c.translate(x,y); c.scale(s,s)
    for k in range(volk):
        X=-.36+.72*(k+.5)/volk; c.set_source_rgb(*D([(.45,.2,.2),(.2,.24,.36),(.7,.62,.5),(.25,.38,.36),(.36,.28,.24)][r.randrange(5)])); h=r.uniform(.0,.03); rr(c,X-.045,-.27-h,.09,.16,.035); c.set_source_rgb(*D(SKIN)); c.arc(X,-.305-h,.032,0,2*pi); c.fill(); c.set_source_rgb(*D((.2,.16,.16))); c.arc(X,-.312-h,.035,pi,2*pi); c.fill()
    c.set_source_rgb(*D(col)); c.move_to(-.5,-.225); c.curve_to(-.46,-.05,-.38,0,-.28,0); c.line_to(.28,0); c.curve_to(.38,0,.46,-.05,.5,-.225); c.curve_to(.3,-.165,-.3,-.165,-.5,-.225); c.fill()
    c.set_line_width(.007); c.set_source_rgb(*D(mix(col,(0,0,0),.28)))
    for k in(.3,.55,.78): c.move_to(-.48+.08*k,-.2*(1-k)-.02); c.curve_to(-.3,-.16*(1-k),.3,-.16*(1-k),.48-.08*k,-.2*(1-k)-.02); c.stroke()
    c.set_source_rgb(*D((.45,.30,.18))); c.set_line_width(.022); c.move_to(-.5,-.225); c.curve_to(-.3,-.165,.3,-.165,.5,-.225); c.stroke()
    if ruder:
        c.set_source_rgb(*D((.72,.55,.36))); c.set_line_width(.014)
        for k in range(3): a=.12*sin(t*2); X=-.25+k*.25; c.move_to(X,-.2); c.line_to(X-.12+a,.06); c.stroke()
    c.restore()
def meer(c,y,t,col,hi,sp=40,n=26,a=.5):
    g=C.LinearGradient(0,y,0,H); g.add_color_stop_rgb(0,*hi); g.add_color_stop_rgb(.35,*col); g.add_color_stop_rgb(1,*mix(col,(0,0,0),.35)); c.set_source(g); c.rectangle(-60,y,W+120,H-y); c.fill(); r=random.Random(9); c.set_line_cap(C.LINE_CAP_ROUND)
    for k in range(n*3):
        v=r.random()**1.7; Y=y+8+v*(H-y); w=(14+110*v)*r.uniform(.6,1.4); X=(r.uniform(0,1300)+t*sp*(.3+v))%1300-110; c.set_source_rgba(*mix(hi,(1,1,1),.3),a*(.35+.65*abs(sin(t*1.1+k)))); c.set_line_width(1.5+4*v); c.move_to(X,Y); c.curve_to(X+w*.3,Y-4-8*v,X+w*.6,Y+4+6*v,X+w,Y); c.stroke()
def sterne(c,t,y1,n=130,seed=2):
    r=random.Random(seed)
    for k in range(n): c.set_source_rgba(1,1,1,r.uniform(.25,.9)*(.7+.3*sin(t*2+k))); c.arc(r.uniform(0,W),r.uniform(0,1)**.8*y1,r.uniform(1,3.4),0,2*pi); c.fill()
def eisberg(c,x,b,s,nacht=.5):
    N=(.03,.06,.14); F=lambda q:mix(q,N,nacht); P=[(-.62,0),(-.50,-.22),(-.40,-.26),(-.27,-.60),(-.16,-.68),(-.05,-.98),(.06,-.90),(.15,-.62),(.28,-.55),(.38,-.30),(.52,-.22),(.64,0)]
    q=lambda u:(x+u[0]*s,b+u[1]*s); c.set_source_rgb(*F((.72,.86,.93))); poly(c,[q(u) for u in P])
    c.set_source_rgb(*F((.93,.97,1))); poly(c,[q(u) for u in((-.40,-.26),(-.27,-.60),(-.16,-.68),(-.05,-.98),(-.02,-.60),(-.14,-.36),(-.10,0),(-.45,0))])
    c.set_source_rgb(*F((.45,.66,.80))); poly(c,[q(u) for u in((.06,-.90),(.15,-.62),(.28,-.55),(.38,-.30),(.52,-.22),(.64,0),(.22,0),(.16,-.30),(.05,-.52))])
    c.set_source_rgb(*F((.60,.78,.88))); poly(c,[q(u) for u in((-.62,0),(-.50,-.22),(-.40,-.26),(-.45,0))])
def kran(c,x,b,h,col):
    c.set_source_rgb(*col); c.set_line_width(h*.035); [(c.move_to(x+q*h*.12,b),c.line_to(x+q*h*.04,b-h*.6),c.stroke()) for q in(-1,1)]; rect(c,x-h*.1,b-h*.72,h*.2,h*.14); c.set_line_width(h*.028); c.move_to(x,b-h*.62); c.line_to(x+h*.42,b-h*1.05); c.stroke(); c.set_line_width(h*.01); c.move_to(x+h*.42,b-h*1.05); c.line_to(x+h*.42,b-h*.7); c.stroke()
def reihe(c,x0,x1,b,h,seed,col):
    "englische Backsteinreihe mit Erkern und Kaminen"
    x=x0; r=random.Random(seed); w=h*.8
    while x<x1:
        q=mix(col,(0,0,0),r.uniform(0,.14)); rect(c,x,b-h,w,h+4,q); c.set_source_rgb(.33,.36,.42); poly(c,[(x-4,b-h+1),(x+w*.12,b-h*1.36),(x+w*.88,b-h*1.36),(x+w+4,b-h+1)]); rect(c,x+w*.78,b-h*1.56,w*.17,h*.34,mix(q,(0,0,0),.12)); [rect(c,x+w*(.79+.08*j),b-h*1.64,w*.055,h*.09,(.75,.45,.3)) for j in range(2)]
        for X in(.13,.58): rect(c,x+w*X-4,b-h*.8-4,w*.28+8,h*.34+8,WHITE); rect(c,x+w*X,b-h*.8,w*.28,h*.34,LAMP if r.random()<.35 else (.33,.42,.48)); rect(c,x+w*(X+.13),b-h*.8,w*.02,h*.34,WHITE); rect(c,x+w*X,b-h*.64,w*.28,h*.015,WHITE)
        x+=w
def lok(c,x,b,s,t):
    "Dampflok nach rechts; x=vorn, b=Schiene"
    c.save(); c.translate(x,b); c.scale(s,s); G=(.20,.38,.28); K=(.10,.11,.13)
    rect(c,-2.62,-.62,.72,.44,G); rect(c,-2.62,-.70,.72,.08,K); c.set_source_rgb(.07,.07,.08); c.move_to(-2.58,-.7); c.curve_to(-2.4,-.86,-2.1,-.86,-1.94,-.7); c.fill(); rect(c,-1.92,-.24,.16,.06,K)
    rect(c,-1.80,-1.02,.46,.82,G); rect(c,-1.70,-.92,.24,.24,(.95,.82,.55)); rect(c,-1.86,-1.08,.58,.07,K); c.set_source_rgb(*SKIN); c.arc(-1.57,-.74,.06,0,2*pi); c.fill(); c.set_source_rgb(*K); c.arc(-1.57,-.765,.065,pi,2*pi); c.fill()
    g=C.LinearGradient(0,-.86,0,-.36); g.add_color_stop_rgb(0,*mix(G,(1,1,1),.1)); g.add_color_stop_rgb(.3,*mix(G,(1,1,1),.32)); g.add_color_stop_rgb(1,*mix(G,(0,0,0),.45)); c.set_source(g); c.rectangle(-1.36,-.84,1.14,.48); c.fill(); [rect(c,X,-.845,.025,.49,(.82,.66,.30)) for X in(-1.1,-.82,-.55)]
    rect(c,-.26,-.86,.2,.52,K); c.set_source_rgb(*K); poly(c,[(-.25,-.84),(-.22,-1.16),(-.08,-1.16),(-.05,-.84)]); rect(c,-.26,-1.19,.22,.05,K); c.set_source_rgb(.85,.68,.30); c.arc(-.72,-.83,.09,pi,2*pi); c.fill()
    rect(c,-1.85,-.38,1.86,.08,K); rect(c,-.02,-.34,.05,.16,(.65,.2,.15)); c.set_source_rgb(*K); c.arc(.05,-.27,.05,0,2*pi); c.fill()
    for X,R0 in((-1.35,.26),(-.88,.26),(-.42,.13),(-.14,.13),(-2.45,.14),(-2.08,.14)):
        c.set_source_rgb(*K); c.arc(X,-R0,R0,0,2*pi); c.fill(); c.set_source_rgb(.62,.22,.16); c.arc(X,-R0,R0*.82,0,2*pi); c.fill(); c.set_source_rgb(*K); c.set_line_width(.022)
        for j in range(8): a=t*5*.26/R0+j*pi/4; c.move_to(X,-R0); c.line_to(X+cos(a)*R0*.85,-R0+sin(a)*R0*.85); c.stroke()
        c.arc(X,-R0,R0*.2,0,2*pi); c.fill()
    a=t*5; c.set_source_rgb(.75,.76,.78); c.set_line_width(.045); c.move_to(-1.35+.13*cos(a),-.26+.13*sin(a)); c.line_to(-.88+.13*cos(a),-.26+.13*sin(a)); c.line_to(-.35,-.28); c.stroke(); c.restore()
def wagen(c,x,b,s,t,k):
    c.save(); c.translate(x,b); c.scale(s,s); rect(c,0,-.92,2.5,.70,(.52,.20,.18)); rect(c,0,-.92,2.5,.36,(.90,.80,.62)); c.set_source_rgb(.30,.30,.32); c.move_to(-.03,-.92); c.curve_to(.1,-1.03,2.4,-1.03,2.53,-.92); c.fill(); rect(c,-.12,-.3,2.7,.06,(.1,.1,.12)); r=random.Random(k)
    for j in range(6):
        X=.12+j*.4; rect(c,X,-.86,.28,.27,(.30,.40,.45)); c.set_source_rgb(*[(.45,.2,.2),(.2,.25,.38),(.6,.5,.35)][r.randrange(3)]); c.arc(X+.14,-.60,.09,pi,2*pi); c.fill(); c.set_source_rgb(*SKIN); c.arc(X+.14,-.71,.045,0,2*pi); c.fill(); c.set_source_rgb(.18,.15,.16); c.arc(X+.14,-.73,.05,pi,2*pi); c.fill()
    for X in(.3,.62,1.88,2.2): c.set_source_rgb(.10,.11,.13); c.arc(X,-.14,.14,0,2*pi); c.fill(); c.set_source_rgb(.45,.42,.4); c.arc(X,-.14,.06,0,2*pi); c.fill()
    c.restore()
def davit(c,x,b,h,d,dark=0):
    c.set_source_rgb(*mix((.86,.86,.82),(.05,.07,.15),dark)); c.set_line_width(h*.05); c.move_to(x,b); c.line_to(x,b-h*.7); c.curve_to(x,b-h,x+d*h*.12,b-h*1.02,x+d*h*.26,b-h*.93); c.stroke()
def setup(i):
    q=leer(); c=q.c
    if i==0:
        sky(c,W,H,MORN); glow(c,820,1280,520,(1,.92,.70),.8)
        def hafen(c):
            [kran(c,x,1530,300,(.40,.47,.50)) for x in(90,1180)]; c.save(); c.translate(-330,1620); liner(c,1750,2.0,.12,0); c.restore(); rect(c,0,1600,1500,200,(.42,.36,.33)); reihe(c,-20,1500,1720,120,3,BRICK)
        q.a=L(1500,H,hafen)
        def room(c):
            c.set_source_rgb(.34,.46,.40); c.paint()
            for k in range(30):
                rect(c,k*46,0,20,H,(.39,.52,.45)); c.set_source_rgb(.80,.72,.50)
                for y in range(20,H,120): c.arc(k*46+33,y+(k%2)*60,6,0,2*pi); c.fill()
            c.set_operator(C.OPERATOR_CLEAR); c.rectangle(300,900,700,740); c.fill(); c.set_operator(C.OPERATOR_OVER); w=(.90,.86,.76)
            for a in((264,862,772,42),(264,870,40,790),(996,870,40,790),(638,890,24,360),(300,1240,700,30)): rect(c,*a,w)
            rect(c,220,1640,860,46,w); rect(c,220,1686,860,12,(.55,.50,.42)); rect(c,0,1800,1300,200,(.38,.24,.16)); rect(c,0,1800,1300,12,(.55,.37,.24))
            c.set_source_rgb(.92,.93,.92); c.move_to(400,1640); c.curve_to(350,1590,365,1530,405,1500); c.line_to(395,1455); c.line_to(480,1455); c.line_to(468,1500); c.curve_to(512,1530,520,1590,475,1640); c.fill(); c.set_source_rgb(.30,.42,.62); [(c.arc(437+18*cos(k*1.26),1568+18*sin(k*1.26),9,0,2*pi),c.fill()) for k in range(5)]; c.set_source_rgb(.92,.93,.92); c.set_line_width(12); c.arc(502,1530,34,-1.6,1.5); c.stroke()
            c.set_source_rgb(.78,.58,.26); poly(c,[(850,1640),(866,1585),(914,1585),(930,1640)]); c.set_source_rgba(.95,.92,.80,.55); c.move_to(870,1585); c.curve_to(835,1530,866,1500,872,1440); c.line_to(908,1440); c.curve_to(914,1500,945,1530,910,1585); c.fill()
        q.f=L(1300,H,room)
    if i==1:
        sky(c,W,H,MORN); glow(c,300,1150,500,(1,.93,.74),.7)
        def schiff(c): c.translate(60,1600); liner(c,3300,1.4,.10,0,mh=.185)
        q.a=L(3500,H,schiff); q.b=L(2400,H,lambda c:[kran(c,x,1560,520,(.55,.64,.65)) for x in(200,900,1600,2200)])
    if i==2:
        sky(c,W,H,MORN); glow(c,900,1100,420,(1,.93,.74),.7); [schlot(c,x,1420,210,520,0,.10) for x in(330,930)]; rect(c,0,1340,W,130,WHITE); [ (rect(c,40+k*150,1368,70,62,(.30,.40,.46)),rect(c,40+k*150,1396,70,5,WHITE)) for k in range(8)]; rect(c,0,1332,W,14,(.70,.55,.38))
        for x in(270,820): boot(c,x,1335,430); [davit(c,x+d*195,1470,330,-d) for d in(-1,1)]
        rect(c,0,1470,W,500,(.76,.60,.42)); c.set_line_width(3); c.set_source_rgba(.50,.36,.23,.7)
        for k in range(-14,15): c.move_to(540+k*62,1470); c.line_to(540+k*150,H); c.stroke()
    if i==3:
        sky(c,W,H,MORN); glow(c,200,1130,500,(1,.93,.72),.8)
        def land(c):
            for y,h,co in((1330,60,(.60,.71,.60)),(1420,50,(.50,.65,.42))):
                c.set_source_rgb(*co); c.move_to(0,H); [c.line_to(x,y+h*sin(x/210+y)+h*.4*sin(x/90)) for x in range(0,2012,12)]; c.line_to(2000,H); c.fill()
            r=random.Random(4)
            for k in range(26): x=k*78; y=1420+r.uniform(-20,40); c.set_source_rgb(*mix((.27,.44,.30),(.5,.6,.35),r.random())); [(c.arc(x+d,y-e,26,0,2*pi),c.fill()) for d,e in((0,30),(24,14),(-24,14))]
            tower(c,1000,1400,44,120)
        q.a=L(2000,H,land)
    if i==4: sky(c,W,H,NOON); [ (c.set_source_rgba(1,1,1,.55),[ (c.arc(x+d*s,y-e*s,r*s,0,2*pi),c.fill()) for d,e,r in((0,0,40),(50,14,52),(110,4,42),(55,-10,46))]) for x,y,s in((80,880,1.1),(760,830,1.3))]; q.a=L(1700,H,lambda c:(c.translate(20,1560),liner(c,1600,2.0,.05,0)))
    if i==5: sky(c,W,H,EVE); glow(c,300,1340,560,(1,.85,.55),1); c.set_source_rgb(1,.93,.75); c.arc(300,1330,74,0,2*pi); c.fill()
    if i==6: sky(c,W,H,NIGHT)
    if i==7:
        c.set_source_rgb(.20,.17,.15); c.paint(); [rect(c,k*108,0,100,H,(.25,.21,.18)) for k in range(10)]; glow(c,800,1020,640,LAMP,.65); rect(c,0,1580,W,400,(.38,.23,.14)); rect(c,0,1580,W,14,(.58,.37,.22))
        rect(c,620,1290,400,290,(.30,.17,.10)); rect(c,640,1310,360,250,(.42,.26,.15)); [ (c.set_source_rgb(.80,.62,.28),c.arc(700+k*120,1380,40,0,2*pi),c.fill(),c.set_source_rgb(.95,.92,.82),c.arc(700+k*120,1380,31,0,2*pi),c.fill()) for k in range(3)]
        c.set_source_rgb(.55,.33,.16); [rr(c,660+k*42,1455,32,85,8) for k in range(8)]; c.set_source_rgb(.80,.62,.28); [(c.arc(676+k*42,1450,9,0,2*pi),c.fill()) for k in range(8)]
        c.set_source_rgb(.6,.5,.3); c.set_line_width(5); c.move_to(800,700); c.line_to(800,930); c.stroke(); c.set_source_rgb(.25,.45,.36); poly(c,[(720,1000),(760,925),(840,925),(880,1000)])
        c.set_source_rgb(1,.95,.8); c.arc(800,1003,24,0,pi); c.fill()
    if i==8: sky(c,W,H,NIGHT); q.a=L(1000,900,lambda c:(c.translate(50,560),liner(c,900,2.0,.8,.45))); q.b=L(1000,900,lambda c:(c.translate(50,560),liner(c,900,2.0,0,.62)))
    if i==9: sky(c,W,H,DAWN); glow(c,760,1330,560,(1,.88,.68),1); q.a=L(800,700,lambda c:(c.translate(30,500),liner(c,700,2.2,.3,.12,1)))
    return q
def draw(q,i,t,p,c,F):
    if i==0:
        for k in range(2): smoke(c,430+k*280,1180,t+k*5+3,(.45,.46,.48),.28,9,.5,70,k)
        put(c,q.a,-200-50*p); [smoke(c,260+k*200,1530,t+k*4,(.75,.75,.74),.25,7,.3,50,k+4) for k in range(4)]; birds(c,t,7,1040,(.95,.95,.92),50); z=1+.08*p*p; c.translate(540,1300); c.scale(z,z); c.translate(-650,-1300); put(c,q.f); o=ease((t-.15)/1.4)
        for d in(-1,1):
            w=350*(1-o*.72); x=650+d*350; g=C.LinearGradient(x-d*w,0,x,0); g.add_color_stop_rgba(0,.97,.93,.84,.8); g.add_color_stop_rgba(1,.93,.88,.78,.97); c.set_source(g); s=8*sin(t*1.3+d); c.move_to(x+d*30,890); c.line_to(x-d*w,890); c.curve_to(x-d*w*.95+s,1150,x-d*w*.9+s,1400,x-d*w*.85+s,1625); c.line_to(x+d*30,1625); c.fill(); c.set_source_rgba(.70,.62,.50,.5); c.set_line_width(4)
            for k in range(1,6): c.move_to(x-d*w*k/6,892); c.line_to(x-d*w*k/6*.88+s*k/6,1622); c.stroke()
        rect(c,240,866,820,22,(.42,.27,.16))
    elif i==1:
        u=p*p*(3-2*p); put(c,q.b,-150-250*u); X=-100-2230*u; [smoke(c,X+60+3300*(.435+k*.125)-60,970,t+k*3,(.38,.38,.40),.30,9,.6,-60,k) for k in range(3)]; put(c,q.a,X)
        rect(c,0,1600,W,400,(.62,.58,.52)); rect(c,0,1600,W,18,(.80,.76,.68)); r=random.Random(5); c.set_source_rgba(.45,.41,.36,.6); c.set_line_width(3)
        for k in range(6): y=1640+k*k*9; c.move_to(0,y); c.line_to(W,y); c.stroke()
        SX=1500-2700*u; [rect(c,SX+d,1500,14,230,(.35,.28,.22)) for d in(30,456)]; rect(c,SX,1425,500,96,(.16,.27,.38)); c.set_source_rgb(*CREAM); c.set_line_width(4); c.rectangle(SX+9,1434,482,78); c.stroke(); text(c,'Southampton',SX+250,1492,62)
        for k in range(26):
            x=k*150-X*0-(100+2700*u)+60; 
            if -100<x<1200: figur(c,x,1680+r.uniform(-25,45),120,k,None,'wink' if k%4==0 else 'ab',t*5+k,.05)
            else: r.random()
        for k in range(9): c.set_source_rgb(.45,.29,.17); x=k*430-3200*u+250; rr(c,x,1770,120,86,8); rr(c,x+70,1735,90,50,8); rect(c,x,1806,120,10,(.75,.58,.32))
        birds(c,t,8,1000,(.97,.97,.94),70)
    elif i==2:
        put(c,q.bg); [smoke(c,x-60,900,t+x,(.4,.4,.42),.3,9,.5,70,x) for x in(330,930)]; birds(c,t,6,1010,(.97,.97,.94),60)
        for k in range(8): figur(c,60+k*138,1610,250,k,'matrose',ph=t*2+k,dark=.05)
        for k in range(6): figur(c,90+k*182,1750+6*sin(t+k),310,k,'matrose',ph=t+k)
        figur(c,-60+230*t,1880,390,1,'offizier',ph=t*6,geh=True)
    elif i==3:
        put(c,q.bg); put(c,q.a,-90*t-60); [ (rect(c,((k*420-520*t)%1680)-200,1180,14,420,(.42,.32,.24)),rect(c,((k*420-520*t)%1680)-245,1210,104,10,(.42,.32,.24))) for k in range(4)]
        c.set_source_rgb(.45,.38,.32); c.move_to(0,H); c.line_to(0,1640); c.line_to(W,1640); c.line_to(W,H); c.fill(); rect(c,0,1622,W,9,(.5,.52,.55)); [rect(c,((k*70-700*t)%1190)-70,1632,40,16,(.32,.22,.15)) for k in range(17)]
        x=350+650*ease(t/3.2)+20*t; s=290; b=1624+2*sin(t*22); [wagen(c,x-s*(2.75+2.65*(k+1)),b,s,t,k) for k in range(2)]; lok(c,x,b,s,t); [glow(c,x-s*.3-r2*330-60,1624-s*1.2-r2*210+20*sin(k*3),45+140*r2,(.96,.96,.95),.6*(1-r2)) for k in range(16) for r2 in[((t*.55+k/16)%1)]]; glow(c,x-40,1610,80,(1,1,1),.35)
        c.set_source_rgb(.36,.50,.30); r=random.Random(8)
        for k in range(60): X=(r.uniform(0,1300)-900*t)%1300-100; y=1720+r.uniform(0,200); poly(c,[(X-18,y+30),(X-6,y-30),(X,y+20),(X+12,y-40),(X+24,y+30)])
        rect(c,0,1860,W,100,(.36,.50,.30))
    elif i==4:
        put(c,q.bg); [tower(c,x,1500,34,70) for x in()] ; c.set_source_rgb(.55,.68,.66); c.move_to(0,1520); [c.line_to(x,1465+14*sin(x/130)) for x in range(0,W+20,20)]; c.line_to(W,1520); c.fill(); meer(c,1500,t,(.16,.40,.46),(.45,.66,.68),30)
        X=-620+58*t+30*t*ease(t/3); 
        for k in range(3): smoke(c,X+20+1600*(.435+k*.125)-50,1000,t+k*3+5,(.28,.28,.31),.42,12,.7,-90,k)
        put(c,q.a,X,3*sin(t*1.2)); c.set_source_rgba(.95,.98,.97,.7); c.set_line_width(9); c.move_to(X+60,1575); [c.line_to(X+60+k*40,1577+5*sin(k+t*6)) for k in range(39)]; c.stroke()
        rect(c,0,1740,W,220,(.55,.47,.39)); rect(c,0,1740,W,16,(.74,.66,.55)); [figur(c,40+k*125,1775,235,k*3+1,None,'wink' if k%3 else 'ab',t*5+k*1.3,.06) for k in range(9)]; [figur(c,95+k*180,1900,310,k*2+(k>2),None,'wink' if k%2==0 else 'ab',t*5+k*2,.12) for k in range(6)]; birds(c,t,8,1010,(1,1,1),80)
    elif i==5:
        put(c,q.bg); meer(c,1335,t,(.32,.24,.38),(.90,.60,.42),40); c.set_source_rgba(1,.88,.6,.5); [rect(c,300-60-6*k+14*sin(t*2+k),1345+k*16,120+12*k,5) for k in range(14)]
        c.save(); c.translate(560,1250); c.rotate(.012*sin(t*1.4)); boot(c,0,40,760,WHITE,.12); c.restore()
        for d in(-1,1): davit(c,560+d*400,1640,730,-d,.15); c.set_source_rgb(.55,.45,.32); c.set_line_width(5); [(c.move_to(560+d*400-d*180+e,965),c.line_to(560+d*330+e,1090),c.stroke()) for e in(-7,7)]
        c.set_source_rgb(.90,.86,.78); [rect(c,0,y,W,10) for y in(1470,1520,1570)]; [rect(c,k*120+20,1470,12,170) for k in range(9)]; rect(c,0,1452,W,20,(.52,.33,.20)); rect(c,0,1630,W,330,(.55,.38,.27)); c.set_source_rgba(.36,.23,.16,.7); [rect(c,0,1650+k*k*7,W,4) for k in range(7)]
        for k in range(9): figur(c,(k*160+(45 if k%2 else -38)*t+60)%1340-120,1700+(k%3)*18,300,k,None,'ab',t*4+k,.10,1 if k%2 else -1,True)
        for k in range(5): figur(c,(k*270-(40 if k%2 else -50)*t+130)%1400-130,1860+(k%2)*20,390,k*2+3,None,'ab',t*4+k,.22,-1 if k%2 else 1,True)
    elif i==6:
        hit=max(0,t-4.2); c.translate(9*sin(hit*40)*math.exp(-hit*4) if hit>0 else 0,0); put(c,q.bg); sterne(c,t,1330); meer(c,1330,t,(.03,.07,.14),(.09,.18,.29),10,18,.25)
        z=min(1,t/4.4); s=70+560*z**2.2; b=1336+150*z**2.2; glow(c,640+60*z,b-s*.4,s*1.3,(.55,.75,.95),.22); eisberg(c,640+80*z,b,s,.42-.18*z); c.set_source_rgba(.6,.8,.95,.18); poly(c,[(640+80*z-s*.6,b),(640+80*z+s*.62,b),(640+80*z+s*.3,b+s*.3),(640+80*z-s*.3,b+s*.3)])
        c.set_source_rgb(.10,.12,.18); c.move_to(560,1500); c.curve_to(660,1610,900,1760,1010,H); c.line_to(70,H); c.curve_to(200,1760,470,1610,560,1500); c.fill(); c.set_source_rgb(.30,.24,.20); c.move_to(560,1530); c.curve_to(640,1620,840,1770,930,H); c.line_to(150,H); c.curve_to(270,1770,490,1620,560,1530); c.fill()
        c.set_source_rgb(.62,.64,.68); c.set_line_width(5); c.move_to(1010,H); c.curve_to(900,1740,660,1590,560,1478); c.curve_to(470,1590,200,1740,70,H); c.stroke(); rect(c,470,1720,170,70,(.20,.17,.16)); rect(c,470,1712,170,12,(.45,.36,.28))
        c.set_source_rgb(.36,.28,.20); poly(c,[(196,H),(210,840),(240,840),(262,H)]); figur(c,170,1440,250,1,'matrose',ph=t*3,dark=.25); u=ease((t-2.4)/.4); figur(c,290,1445,250,2,'matrose','wink' if u>.5 else 'ab',ph=t*8,dark=.25)
        hgrad(c,85,370,(.52,.40,.27),.1,.5); c.move_to(85,1290); c.line_to(370,1290); c.line_to(350,1470); c.line_to(105,1470); c.fill(); rect(c,75,1278,305,18,(.66,.52,.36)); c.save(); c.translate(228,1130); c.rotate(.5*sin(t*16)*(1 if 2.4<t<4.2 else .05)); c.set_source_rgb(.90,.70,.30); c.move_to(-34,60); c.curve_to(-24,40,-26,0,0,0); c.curve_to(26,0,24,40,34,60); c.fill(); c.arc(0,64,9,0,2*pi); c.fill(); c.restore()
    elif i==7:
        put(c,q.bg); dn=sin(t*17)*sin(t*5.3)>0; 
        if dn: 
            r=random.Random(int(t*30)); c.set_source_rgb(.75,.9,1); c.set_line_width(6); c.move_to(700,1250); [c.line_to(700+k*24,1250+r.uniform(-26,26)) for k in range(1,10)]; c.line_to(940,1250); c.stroke(); glow(c,820,1250,300,(.55,.78,1),.7)
        c.set_source_rgb(.82,.64,.30); [(c.arc(x,1250,20,0,2*pi),c.fill(),c.rectangle(x-5,1250,10,45),c.fill()) for x in(690,950)]
        for k in range(4): u=(t*.6+k/4)%1; c.set_source_rgba(.65,.85,1,.45*(1-u)); c.set_line_width(6); c.arc(820,1250,60+430*u,-pi*.95,-pi*.05); c.stroke()
        # Funker von der Seite
        c.set_source_rgb(*NAVY); c.move_to(60,1720); c.curve_to(70,1420,120,1290,260,1270); c.curve_to(390,1270,420,1380,430,1720); c.fill(); c.set_source_rgb(*mix(NAVY,(1,1,1),.12)); c.set_line_width(86); c.set_line_cap(C.LINE_CAP_ROUND); y=8*dn; c.move_to(290,1370); c.line_to(350,1555); c.line_to(520,1560+y*.5); c.stroke(); c.set_source_rgb(.88,.74,.38); c.set_line_width(7); [(c.move_to(500+e,1520+y*.5),c.line_to(500+e,1600+y*.5),c.stroke()) for e in(0,14)]
        c.set_source_rgb(*SKIN); rect(c,235,1215,80,80); rr(c,545,1530+y,95,56,26); c.save(); c.translate(292,1140); c.scale(88,108); c.arc(0,0,1,0,2*pi); c.restore(); c.fill(); poly(c,[(370,1115),(402,1160),(368,1172)]); c.set_source_rgb(.26,.16,.10); c.move_to(372,1085); c.curve_to(330,1010,190,1010,196,1140); c.curve_to(200,1200,225,1215,236,1210); c.curve_to(250,1150,270,1100,372,1085); c.fill()
        c.set_source_rgb(.12,.10,.10); c.arc(350,1128,7,0,2*pi); c.fill(); c.set_line_width(5); c.move_to(345,1198); c.line_to(372,1194); c.stroke(); c.set_line_width(13); c.arc(275,1120,104,-pi*.85,-pi*.22); c.stroke() if 0 else c.new_path(); c.set_source_rgb(.70,.55,.28); c.set_line_width(12); c.move_to(268,1140); c.curve_to(262,1070,272,1040,284,1018); c.stroke(); c.set_source_rgb(.10,.09,.10); c.save(); c.translate(268,1145); c.scale(30,38); c.arc(0,0,1,0,2*pi); c.restore(); c.fill(); c.set_source_rgb(*WHITE); poly(c,[(290,1280),(345,1290),(318,1330)])
        rect(c,540,1628,220,20,(.24,.14,.09)); rect(c,560,1600+y,190,12,(.86,.68,.32)); rect(c,640,1600,16,34,(.7,.54,.25)); c.set_source_rgb(.1,.1,.1); c.arc(590,1594+y,20,0,2*pi); c.fill()
        rect(c,820,1625,190,16,WHITE); c.set_source_rgb(.94,.92,.85); poly(c,[(810,1660),(1000,1645),(1030,1730),(830,1745)]); c.set_source_rgb(.3,.3,.4); c.set_line_width(4); [(c.move_to(835+k*3,1678+k*17),c.line_to(985+k*4-40*(k==3),1666+k*17),c.stroke()) for k in range(4)]
    elif i==8:
        put(c,q.bg); sterne(c,t,1330,190); k=ease((t-3.0)/.5); sink=max(0,t-2.6); a=max(0,1-max(0,t-4.4)/1.3)
        meer(c,1330,t,(.025,.06,.13),(.08,.16,.27),8,20,.22)
        c.save(); c.rectangle(0,0,W,1352); c.clip(); c.translate(560,1395+30*p+14*sink*sink); c.rotate(.17+.10*p); 
        for s,al in((q.a,(1-k)*a),(q.b,k*a)): put(c,s,-500,-560,al) if al>0 else None
        c.restore(); 
        if k<1: glow(c,430,1310,420,LAMP,.22*(1-k)); c.set_source_rgba(*LAMP,.35*(1-k)); [rect(c,250+40*(j%3)+12*sin(t*2+j),1362+j*15,190-14*j,4) for j in range(9)]
        for x,y,s,n,sd in((860,1560,250,6,3),(230,1650,330,7,4),(720,1790,460,8,5)): yy=y+5*sin(t*1.3+x); boot(c,x-14*t,yy,s,WHITE,.5,n,True,t,sd); glow(c,x-14*t+s*.42,yy-s*.32,s*.5,LAMP,.55); c.set_source_rgb(1,.9,.6); c.arc(x-14*t+s*.42,yy-s*.30,s*.025,0,2*pi); c.fill()
    elif i==9:
        put(c,q.bg); meer(c,1340,t,(.28,.36,.50),(.88,.70,.68),20,26,.45); [eisberg(c,x,b,s,.08) for x,b,s in((90,1345,90),(960,1348,130))]
        s=.72+.40*p; X=300-20*p; smoke(c,X+400*s-20,1360-370*s,t+4,(.35,.33,.38),.4,12,.6,-70,2); c.save(); c.translate(X,1372+30*p); c.scale(s,s); put(c,q.a,0,-500); c.restore(); c.set_source_rgba(1,.95,.9,.6); c.set_line_width(6); c.move_to(X+60*s,1374+30*p); [c.line_to(X+60*s+k*17*s,1376+30*p+3*sin(k+t*6)) for k in range(39)]; c.stroke()
        boot(c,250+16*t,1580+5*sin(t*1.2),330,WHITE,.12,7,True,t,7); y=1790+7*sin(t*1.4); u=ease((t-1)/.4)
        boot(c,600+12*t,y,760,WHITE,.05,0); c.save(); c.rectangle(0,0,W,y-120); c.clip()
        for k in range(8): figur(c,345+k*76+12*t,y+105-(k%2)*12,300,k*3+2,None,'wink' if u>.5 and k in(1,4,6) else 'ab',t*5+k,.10)
        c.restore(); boot(c,600+12*t,y,760,WHITE,.05,0,True,t)
