from art import *
# Farbwelt: Silber, Stahlblau und Rauchviolett; am Abend Gluehorange
MORGEN=[(0,(.15,.22,.38)),(.36,(.42,.46,.60)),(.56,(.92,.66,.56)),(.70,(1,.84,.62)),(1,(.95,.80,.66))]
TAG=[(0,(.22,.36,.50)),(.42,(.50,.66,.76)),(.68,(.84,.89,.88)),(1,(.90,.90,.84))]
STURM=[(0,(.06,.07,.14)),(.45,(.15,.17,.27)),(.72,(.28,.29,.39)),(1,(.22,.22,.30))]
ABEND=[(0,(.11,.12,.24)),(.40,(.30,.26,.42)),(.60,(.72,.42,.44)),(.74,(.98,.66,.44)),(1,(.9,.6,.45))]
SILBER=(.74,.77,.81); STAHL=(.30,.40,.50); ROT=(.72,.17,.16); LAMP=(1,.84,.50); SKIN=(.89,.70,.56); NAVY=(.12,.17,.30); WEISS=(.95,.94,.90); HOLZ=(.45,.29,.19); GRAS=(.33,.38,.28); MESS=(.86,.66,.34)
spin=lambda a,b:(lambda t:a+(b-a)*ease(t/1.6))
FEUER=2.9   # Sekunde, in der in Szene 6 das Heck zu brennen beginnt
SCENES=[
dict(say=[("Heute Abend brennt dieses Luftschiff.",2),("Und du bist an Bord.",1)],txt=["Heute Abend brennt","dieses Luftschiff.","Und du bist an Bord."],hl=2,min=4,sfx=['wind']),
dict(say=[("Du wachst im Zeppelin auf. Es ist acht Uhr früh, im Jahr neunzehnhundertsiebenunddreißig.",3,"Du wachst im Zeppelin auf. Es ist 8 Uhr früh im Jahr 1937.")],txt=["Du wachst im Zeppelin auf.","Es ist 8 Uhr früh,","im Jahr 1937."],hl=2,min=4.5,sfx=['rumble']),
dict(say=[("Wegen Gegenwind landet ihr erst zwölf Stunden später.",3,"Wegen Gegenwind landet ihr erst 12 Stunden später.")],txt=["Wegen Gegenwind","landet ihr erst","12 Stunden später."],hl=2,min=4,sfx=['wind']),
dict(say=[("Am Nachmittag schwebt ihr über New York.",2)],txt=["Am Nachmittag schwebt","ihr über New York."],hl=1,hours=spin(8,15),min=3.8,sfx=['wind']),
dict(say=[("Ein Gewitter zieht auf.",1),("Über dir: zweihunderttausend Kubikmeter Wasserstoff.",2,"Über dir 200.000 Kubikmeter Wasserstoff.")],txt=["Ein Gewitter zieht auf.","Über dir: 200.000","Kubikmeter Wasserstoff."],hl=2,hours=spin(15,16.25),min=5.5,booms=[.5,3.1],sfx=['rain']),
dict(say=[("Am Abend fallen die Landeseile.",2),("Vier Minuten später brennt das Heck.",1,"4 Minuten später brennt das Heck.")],txt=["Am Abend fallen","die Landeseile.","4 Minuten später: Feuer."],hl=2,hours=lambda t:(16.25+(19.35-16.25)*ease(t/1.2)) if t<1.5 else 19.35+(19.4167-19.35)*ease((t-1.5)/1.2),min=5,booms=[FEUER],sfx=['wind']),
dict(say=[("Nach gut dreißig Sekunden ist alles vorbei.",2,"Nach gut 30 Sekunden ist alles vorbei."),("Sechsunddreißig Menschen sterben, zweiundsechzig überleben.",1,"36 Menschen sterben, 62 überleben.")],txt=["Nach gut 30 Sekunden","ist alles vorbei.","36 sterben, 62 überleben."],hl=2,hours=19.43,min=5.5,sfx=['steps']),
dict(say=[("Danach ist die Zeit der großen Luftschiffe vorbei.",3)],txt=["Danach ist die Zeit","der großen Luftschiffe","vorbei."],hl=1,hours=8,min=4,sfx=['wind']),
]
def rect(c,x,y,w,h,col=None,a=1):
    if col: c.set_source_rgba(*col,a)
    c.rectangle(x,y,w,h); c.fill()
def rr(c,x,y,w,h,r,col=None,a=1):
    if col: c.set_source_rgba(*col,a)
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path(); c.fill()
def kreis(c,x,y,r,col=None,a=1,sy=1):
    if col: c.set_source_rgba(*col,a)
    c.save(); c.translate(x,y); c.scale(1,sy); c.arc(0,0,r,0,2*pi); c.restore(); c.fill()
def linie(c,x0,y0,x1,y1,w,col=None,a=1):
    if col: c.set_source_rgba(*col,a)
    c.set_line_width(w); c.move_to(x0,y0); c.line_to(x1,y1); c.stroke()
def wolke(c,x,y,s,col,a=1,lo=None):
    "Haufenwolke mit flacher Unterseite"
    B=((-150,-20,44),(-95,-52,62),(-20,-78,80),(60,-58,68),(125,-30,50),(165,-14,30))
    c.save(); c.rectangle(x-320*s,y-240*s,640*s,240*s); c.clip()
    c.push_group()
    for d,e,r in B: kreis(c,x+d*s,y+e*s,r*s,col)
    rect(c,x-180*s,y-34*s,360*s,34*s,col)
    if lo:
        for d,e,r in B: kreis(c,x+d*s+5*s,y+(e+34)*s,r*s*.92,lo)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
def meer(c,y,t,col,hi,sp=30,a=.5):
    g=C.LinearGradient(0,y,0,H); g.add_color_stop_rgb(0,*hi); g.add_color_stop_rgb(.4,*col); g.add_color_stop_rgb(1,*mix(col,(0,0,0),.3)); c.set_source(g); c.rectangle(-90,y,W+180,H-y+60); c.fill(); r=random.Random(9); c.set_line_cap(C.LINE_CAP_ROUND)
    for k in range(70):
        v=r.random()**1.7; Y=y+8+v*(H-y); w=(14+100*v)*r.uniform(.6,1.4); X=(r.uniform(0,1300)-t*sp*(.3+v))%1300-110; c.set_source_rgba(*mix(hi,(1,1,1),.35),a*(.35+.65*abs(sin(t*1.1+k)))); c.set_line_width(1.5+4*v); c.move_to(X,Y); c.curve_to(X+w*.3,Y-4-6*v,X+w*.6,Y+4+5*v,X+w,Y); c.stroke()
def umriss(c):
    c.move_to(-.5,0); c.curve_to(-.44,-.040,-.30,-.084,-.05,-.084); c.curve_to(.25,-.084,.485,-.074,.5,0); c.curve_to(.485,.074,.25,.084,-.05,.084); c.curve_to(-.30,.084,-.44,.040,-.5,0); c.close_path()
def radius(u):
    "halbe Hoehe des Rumpfs an der Stelle u (-.5..+.5), aus derselben Kurve"
    P=((-.5,0),(-.44,.040),(-.30,.084),(-.05,.084)) if u<-.05 else ((-.05,.084),(.25,.084),(.485,.074),(.5,0)); a,b=0,1
    f=lambda s,j:(1-s)**3*P[0][j]+3*s*(1-s)**2*P[1][j]+3*s*s*(1-s)*P[2][j]+s**3*P[3][j]
    for _ in range(22):
        m=(a+b)/2
        if f(m,0)<u: a=m
        else: b=m
    return f(a,1)
def zep(c,x,y,s,t=0,rot=0,top=(.93,.94,.95),mid=SILBER,bot=(.38,.42,.50),licht=0,offen=False,name=True):
    "LZ 129 von der Seite, Bug rechts, s=Laenge. offen=True: aufgeschnitten mit Gaszellen. Leitwerk bewusst ohne Zeichen"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND); dk=mix(bot,(0,0,0),.25)
    def flosse(v,col): c.set_source_rgb(*col); c.move_to(-.285,v*.070); c.curve_to(-.33,v*.10,-.36,v*.135,-.395,v*.142); c.line_to(-.455,v*.142); c.curve_to(-.475,v*.14,-.472,v*.08,-.478,v*.012); c.line_to(-.3,v*.01); c.fill(); linie(c,-.428,v*.139,-.436,v*.045,.0022,mix(col,(0,0,0),.35))
    flosse(-1,mix(mid,top,.3)); flosse(1,mix(mid,bot,.6))
    # Gondeln
    for gx in(-.17,.03): linie(c,gx-.012,.070,gx-.012,.096,.004,dk); linie(c,gx+.012,.070,gx+.012,.096,.004,dk); rr(c,gx-.028,.090,.056,.019,.009,mix(bot,mid,.4)); w=.022*abs(sin(t*23+gx*9)); rect(c,gx-.033,.0995-w,.004,2*w+.004,dk)
    rr(c,.305,.076,.075,.026,.008,mix(bot,mid,.5)); [rect(c,.312+.0125*k,.083,.009,.009,LAMP if licht else mix(NAVY,(1,1,1),.25)) for k in range(5)]
    g=C.LinearGradient(0,-.084,0,.084); g.add_color_stop_rgb(0,*mid); g.add_color_stop_rgb(.22,*top); g.add_color_stop_rgb(.55,*mid); g.add_color_stop_rgb(1,*bot); umriss(c); c.set_source(g); c.fill()
    c.save(); umriss(c); c.clip()
    for k in range(-6,7):
        v=k/7; c.set_source_rgba(*mix(bot,(0,0,0),.2),.30); c.set_line_width(.0013); us=[-.5+j/50 for j in range(51)]; c.move_to(-.5,0); [c.line_to(u,radius(u)*v) for u in us[1:]]; c.stroke()
    for k in range(17): u=-.44+k*.055; q=radius(u); c.set_source_rgba(*mix(bot,(0,0,0),.2),.25); c.set_line_width(.0013); c.move_to(u,-q); c.curve_to(u+.008,-q*.4,u+.008,q*.4,u,q); c.stroke()
    if offen:
        c.set_source_rgb(.13,.14,.21); c.move_to(-.40,-.045)
        us=[-.42+j*.02 for j in range(45)]; c.move_to(us[0],0); [c.line_to(u,-radius(u)*.86) for u in us]; [c.line_to(u,radius(u)*.62) for u in reversed(us)]; c.close_path(); c.fill()
        n=16
        for k in range(n):
            u=-.385+k*.0535; h0=radius(u)*.80; h1=radius(u)*.55; pu=.5+.5*sin(t*2.4+k*.7); cy=(h1-h0)/2; rh=(h0+h1)/2
            c.save(); c.translate(u,cy); c.scale(.0240,rh); g=C.RadialGradient(-.2,-.4,.05,0,0,1); g.add_color_stop_rgb(0,1,.93,.72); g.add_color_stop_rgb(.6,*mix((.95,.68,.34),(1,.8,.5),pu*.6)); g.add_color_stop_rgb(1,.78,.40,.22); c.set_source(g); c.arc(0,0,1,0,2*pi); c.fill(); c.restore()
            if k<n-1: linie(c,u+.0268,-radius(u+.027)*.86,u+.0268,radius(u+.027)*.62,.003,(.60,.64,.70))
    c.restore()
    # Promenadenfenster der Passagiere
    for k in range(9): rect(c,.135+k*.0135,.046,.010,.0065,LAMP if licht else mix(NAVY,(1,1,1),.15)); rect(c,.135+k*.0135,.058,.010,.0065,LAMP if licht else mix(NAVY,(1,1,1),.15))
    if name:
        font(c,.029); c.set_source_rgb(*ROT); c.move_to(.265,-.012); c.show_text('Hindenburg')
    c.restore()
def figur(c,x,y,s,k=0,art=None,arm='ab',ph=0,dark=0,dir=1,geh=False,tint=(.08,.06,.14),decke=False):
    "Menschen von 1937; art: dame, herr, matrose (weisse Muetze)"
    D=lambda q:mix(q,tint,dark); art=art or('herr','dame','herr','dame')[k%4]
    CO=[(.46,.40,.33),(.68,.24,.26),(.30,.36,.44),(.25,.48,.48),(.56,.48,.36),(.80,.62,.40),(.36,.30,.42)]; co=D(NAVY if art=='matrose' else CO[k%7]); hs=D(SKIN)
    c.save(); c.translate(x,y-(abs(sin(ph))*s*.025 if geh else 0)); c.scale(s*dir,s); c.set_line_cap(C.LINE_CAP_ROUND); u=sin(ph)*.15 if geh else .04
    for q in(-1,1):
        if art=='dame': linie(c,q*.045,-.45,q*(.045+u*.9),-.05,.055,hs); rr(c,q*(.045+u*.9)-.045,-.05,.11,.05,.02,D((.25,.15,.14)))
        else: linie(c,q*.055,-.5,q*(.055+u*.9),-.06,.10,D(NAVY if art=='matrose' else (.20,.20,.25))); rr(c,q*(.055+u*.9)-.055,-.06,.135,.06,.02,D((.10,.09,.11)))
    c.set_source_rgb(*co)
    if art=='dame': c.move_to(-.13,-.94); c.line_to(.13,-.94); c.curve_to(.12,-.8,.085,-.72,.09,-.64); c.curve_to(.13,-.5,.17,-.4,.19,-.27); c.line_to(-.19,-.27); c.curve_to(-.17,-.4,-.13,-.5,-.09,-.64); c.curve_to(-.085,-.72,-.12,-.8,-.13,-.94); c.fill(); rect(c,-.092,-.67,.184,.035,D((.95,.90,.80)))
    else:
        c.move_to(-.06,-.97); c.line_to(.06,-.97); c.curve_to(.20,-.95,.17,-.7,.165,-.42); c.line_to(-.165,-.42); c.curve_to(-.17,-.7,-.20,-.95,-.06,-.97); c.fill(); c.set_source_rgb(*D(WEISS)); poly(c,[(-.05,-.97),(.05,-.97),(0,-.78)]); c.set_source_rgb(*D(ROT if k%2 else (.15,.15,.2))); poly(c,[(-.018,-.95),(.018,-.95),(.012,-.80),(0,-.78),(-.012,-.80)])
    w=.05*sin(ph*1.4+k)
    for q in(-1,1):
        c.set_source_rgb(*mix(co,(0,0,0),.20)); c.set_line_width(.078); c.move_to(q*.135,-.89)
        if arm=='wink' and q>0: h1=(.24+w,-1.34); c.line_to(.25,-1.08); c.line_to(*h1)
        elif arm=='seil': h1=(.20+q*.05,-1.28+q*.07); c.line_to(.16+q*.08,-1.05); c.line_to(*h1)
        elif arm=='stuetz' and q>0: h1=(.40,-.84); c.line_to(.27,-.80); c.line_to(*h1)
        else: h1=(q*.175+(u*.5 if geh else 0),-.50); c.line_to(q*.20,-.70); c.line_to(*h1)
        c.stroke(); kreis(c,*h1,.037,hs)
    if decke: c.set_source_rgb(*D((.78,.72,.62))); c.move_to(-.07,-.99); c.line_to(.07,-.99); c.curve_to(.24,-.95,.22,-.7,.24,-.42); c.line_to(-.24,-.42); c.curve_to(-.22,-.7,-.24,-.95,-.07,-.99); c.fill(); rect(c,-.235,-.49,.47,.025,D(ROT)); linie(c,0,-.97,0,-.42,.01,D((.55,.48,.40)))
    rect(c,-.033,-1.02,.066,.07,hs); haar=D([(.28,.17,.11),(.55,.38,.20),(.14,.10,.09)][k%3])
    if art=='dame': kreis(c,0,-1.09,.108,haar); kreis(c,-.075,-1.03,.045,haar); kreis(c,.075,-1.03,.045,haar)
    else: kreis(c,0,-1.10,.093,haar)
    kreis(c,0,-1.075,.082,hs,1,1.12); [kreis(c,q*.030,-1.075,.010,D((.14,.09,.08))) for q in(-1,1)]; c.set_source_rgb(*D((.55,.25,.22))); c.set_line_width(.010); c.move_to(-.022,-1.03); c.line_to(.022,-1.03); c.stroke()
    if art=='matrose': rr(c,-.10,-1.215,.20,.062,.02,D(WEISS)); kreis(c,0,-1.21,.085,D(mix(WEISS,(0,0,0),.1)),1,.35)
    elif art=='herr' and not decke: hc=D([(.34,.29,.25),(.24,.25,.30),(.50,.42,.32)][k%3]); kreis(c,0,-1.155,.155,hc,1,.17); rr(c,-.09,-1.265,.18,.115,.035,hc); rect(c,-.09,-1.185,.18,.028,mix(hc,(0,0,0),.45))
    elif art=='dame' and not decke: c.set_source_rgb(*mix(co,(1,1,1),.2)); c.save(); c.translate(.02,-1.17); c.rotate(-.18); c.scale(.12,.045); c.arc(0,0,1,0,2*pi); c.restore(); c.fill()
    c.restore()
def ruecken(c,x,y,s,wobble=0):
    "Offizier von hinten"
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(wobble); c.set_source_rgb(*mix(NAVY,(0,0,0),.15)); c.move_to(-.11,-.60); c.curve_to(-.34,-.57,-.38,-.42,-.40,.3); c.line_to(.40,.3); c.curve_to(.38,-.42,.34,-.57,.11,-.60); c.fill()
    linie(c,0,-.55,0,.3,.008,(.06,.09,.17)); [linie(c,q*.27,-.48,q*.30,.3,.008,(.06,.09,.17)) for q in(-1,1)]; rect(c,-.075,-.70,.15,.13,SKIN); rect(c,-.085,-.605,.17,.03,WEISS)
    kreis(c,0,-.80,.145,(.30,.20,.14),1,1.1); kreis(c,-.145,-.79,.03,SKIN); kreis(c,.145,-.79,.03,SKIN); rr(c,-.155,-.925,.31,.07,.02,(.05,.07,.13)); kreis(c,0,-.935,.205,mix(NAVY,(1,1,1),.10),1,.34); rect(c,-.155,-.905,.31,.012,MESS); c.restore()
def regen(c,t,n=90,y0=760,a=.28,wind=-.18):
    r=random.Random(4); c.set_source_rgba(.85,.90,1,a); c.set_line_width(3)
    for k in range(n): v=r.uniform(.8,1.3); y=y0+(r.uniform(0,1300)+t*1500*v)%1250; x=(r.uniform(0,1300)+y*wind)%1200-60; c.move_to(x,y); c.line_to(x+wind*60,y+60); c.stroke()
def blitz(c,x,y0,y1,seed,a):
    r=random.Random(seed); P=[(x,y0)]; n=9
    for k in range(1,n+1): P.append((P[-1][0]+r.uniform(-46,46),y0+(y1-y0)*k/n))
    for w,al in((20,.18),(8,.95)):
        c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(1,.97,.85,a*al); c.set_line_width(w); c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.stroke()
        for j in(3,5): X,Y=P[j]; d=1 if j==3 else -1; c.set_line_width(w*.55); c.move_to(X,Y); c.line_to(X+d*50,Y+55); c.line_to(X+d*72,Y+120); c.stroke()
def flamme(c,x,b,h,t,seed=0,wind=.25,a=1):
    r=random.Random(seed); Z=[(r.uniform(-.34,.34),r.uniform(.55,1),r.uniform(.17,.27),r.uniform(0,6)) for _ in range(5)]
    for col,k in(((.86,.26,.12),1),((.98,.52,.14),.74),((1,.86,.42),.45)):
        c.set_source_rgba(*col,a)
        for dx,hh,w,f in Z:
            H1=h*hh*k*(1+.13*sin(t*8+f)+.07*sin(t*15+f*2)); X=x+dx*h*.85; W1=w*h*(.55+.45*k); s=h*k*(wind+.10*sin(t*6+f))
            c.move_to(X-W1*.7,b); c.curve_to(X-W1*1.3,b-H1*.35,X-W1*.1+s*.2,b-H1*.55,X+s,b-H1); c.curve_to(X+W1*.35+s*.6,b-H1*.6,X+W1*1.35,b-H1*.4,X+W1*.7,b); c.curve_to(X+W1*.45,b+h*.15*k,X-W1*.45,b+h*.15*k,X-W1*.7,b); c.close_path(); c.fill()
def qualm(c,x,y,t,s=1,n=16,wind=1,dark=(.17,.15,.22),warm=(.80,.40,.25),seed=0,a=.85):
    r=random.Random(seed); P=sorted(((t*.06+i/n)%1,r.uniform(-1,1),r.uniform(.8,1.25)) for i in range(n))
    for p,q,m in P:
        R0=(38+130*p)*s*m; X=x+wind*s*430*p*p+q*60*s*p; Y=y-p*620*s; f=a*min(1,p*8)*min(1,(1-p)*2.5); kreis(c,X,Y,R0,mix(warm,dark,min(1,p*2.2)),f); kreis(c,X-R0*.22,Y+R0*.25,R0*.66,mix(warm,dark,min(1,p*1.6)),f*.45)
def mast(c,x,b,h,col):
    "Ankermast: Gitterturm mit Kegelspitze"
    w=h*.17; L0=lambda v:w*(1-.72*v); c.set_line_cap(C.LINE_CAP_ROUND)
    for q in(-1,1): linie(c,x+q*w,b,x+q*L0(1),b-h,h*.018,col)
    for k in range(6): a,d=k/6,(k+1)/6; linie(c,x-L0(a),b-h*a,x+L0(d),b-h*d,h*.010,col); linie(c,x+L0(a),b-h*a,x-L0(d),b-h*d,h*.010,col); linie(c,x-L0(d),b-h*d,x+L0(d),b-h*d,h*.012,col)
    c.set_source_rgb(*col); rect(c,x-w*.5,b-h*1.02,w,h*.03); poly(c,[(x-w*.22,b-h*1.02),(x+w*.22,b-h*1.02),(x+w*.06,b-h*1.13),(x-w*.06,b-h*1.13)])
def halle(c,x,b,w,h,col,licht=0):
    "Luftschiffhalle mit gewoelbtem Dach"
    c.set_source_rgb(*col); c.move_to(x,b); c.line_to(x,b-h*.45); c.curve_to(x+w*.04,b-h*.9,x+w*.12,b-h,x+w*.22,b-h); c.line_to(x+w*.78,b-h); c.curve_to(x+w*.88,b-h,x+w*.96,b-h*.9,x+w,b-h*.45); c.line_to(x+w,b); c.fill()
    q=mix(col,(0,0,0),.35); [linie(c,x+w*(.22+.07*k),b-h*.99,x+w*(.22+.07*k),b,w*.006,q) for k in range(9)]; [rect(c,x+w*(.235+.07*k),b-h*.42,w*.04,h*.13,mix(col,LAMP,licht)) for k in range(8)]
def wiese(c,y,col,seed=2):
    c.set_source_rgb(*col); c.move_to(-90,H+60); [c.line_to(x,y+8*sin(x/210)) for x in range(-90,W+110,20)]; c.line_to(W+90,H+60); c.fill(); r=random.Random(seed)
    for k in range(110): v=r.random(); X=r.uniform(-60,W+60); Y=y+16+v*(H-y); h=6+20*v; c.set_source_rgba(*mix(col,(0,0,0) if k%2 else (1,.9,.6),.22),.8); c.set_line_width(2+2*v); c.move_to(X-h*.3,Y-h); c.line_to(X,Y); c.line_to(X+h*.3,Y-h); c.stroke()
def hochhaus(c,x,b,w,h,col,seed,stufen=2,spitze=0):
    r=random.Random(seed); y=b; W0=w
    for j in range(stufen+1):
        hh=h*(.62 if j==0 else .38/stufen) if stufen else h
        g=C.LinearGradient(x-w/2,0,x+w/2,0); g.add_color_stop_rgb(0,*mix(col,(1,.95,.85),.22)); g.add_color_stop_rgb(.6,*col); g.add_color_stop_rgb(1,*mix(col,(.1,.12,.22),.35)); c.set_source(g); c.rectangle(x-w/2,y-hh,w,hh+2); c.fill(); rect(c,x-w/2-3,y-hh-6,w+6,8,mix(col,(1,.95,.85),.35))
        n=max(2,int(w/22)); dx=w/n
        for a in range(n):
            for e in range(int(hh/26)): rect(c,x-w/2+dx*(a+.28),y-hh+12+e*26,dx*.44,15,mix(col,(.14,.20,.32),.62) if r.random()>.16 else (.98,.90,.68))
        y-=hh; w*=.70
    if spitze: linie(c,x,y,x,y-spitze,7,mix(col,(.2,.2,.3),.3))
def empire(c,x,b,h,col):
    for w,a,d in((.34,0,.14),(.26,.14,.26),(.185,.26,.72),(.14,.72,.80),(.095,.80,.845)):
        W1=w*h; g=C.LinearGradient(x-W1/2,0,x+W1/2,0); g.add_color_stop_rgb(0,*mix(col,(1,1,1),.35)); g.add_color_stop_rgb(.55,*col); g.add_color_stop_rgb(1,*mix(col,(.1,.12,.25),.35)); c.set_source(g); c.rectangle(x-W1/2,b-h*d,W1,h*(d-a)+2); c.fill(); n=max(3,int(W1/17))
        for k in range(n):
            X=x-W1/2+W1*(k+.3)/n; rect(c,X,b-h*d+8,W1/n*.42,h*(d-a)-8,mix(col,(.16,.20,.32),.55)); [rect(c,X,b-h*d+8+j*20,W1/n*.42,4,col) for j in range(int(h*(d-a)/20))]
    q=mix(col,(1,1,1),.25); c.set_source_rgb(*q); rr(c,x-h*.026,b-h*.925,h*.052,h*.085,h*.01); [rect(c,x-h*.014+j*h*.011,b-h*.91,h*.005,h*.065,mix(col,(.16,.2,.32),.6)) for j in range(3)]; c.set_source_rgb(*q); poly(c,[(x-h*.02,b-h*.922),(x+h*.02,b-h*.922),(x+h*.008,b-h*.95),(x-h*.008,b-h*.95)]); linie(c,x,b-h*.95,x,b-h*.99,5,q)
def chrysler(c,x,b,h,col):
    hochhaus(c,x,b,h*.24,h*.70,col,8,1); w=h*.15; y=b-h*.70
    for k in range(6): u=1-k*.16; kreis(c,x,y-k*h*.026,w*.56*u,mix((.84,.87,.90),(.45,.52,.62),.5*(k%2)),1,1.25)
    [poly(c,[(x+w*.30*q-6,y-h*.02),(x+w*.30*q+6,y-h*.02),(x+w*.30*q,y-h*.055)]) or None for q in(-1,0,1)]; c.set_source_rgb(.82,.86,.90); poly(c,[(x-w*.12,y-h*.17),(x+w*.12,y-h*.17),(x,y-h*.34)])
def flieger(c,x,y,s,t):
    "zweimotoriges Verkehrsflugzeug der dreissiger Jahre, nach rechts"
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(-.05); S0=(.86,.88,.90); c.set_source_rgb(*mix(S0,(.2,.25,.4),.35)); poly(c,[(-.47,-.05),(-.40,-.05),(-.33,-.20),(-.43,-.235),(-.49,-.20)])
    g=C.LinearGradient(0,-.09,0,.09); g.add_color_stop_rgb(0,.98,.98,.98); g.add_color_stop_rgb(1,.48,.54,.64); c.set_source(g); c.move_to(-.5,-.06); c.curve_to(-.3,-.085,.1,-.10,.34,-.075); c.curve_to(.46,-.06,.5,-.02,.5,.01); c.curve_to(.48,.06,.38,.075,.25,.075); c.curve_to(0,.08,-.25,.05,-.5,-.03); c.fill()
    [rr(c,-.20+.07*k,-.045,.042,.034,.01,(.20,.28,.42)) for k in range(7)]; c.set_source_rgb(.20,.28,.42); poly(c,[(.345,-.066),(.42,-.052),(.44,-.012),(.35,-.016)])
    c.set_source_rgb(.60,.66,.74); poly(c,[(-.06,.03),(.17,.03),(.06,.15),(-.06,.15)]); rr(c,.02,.03,.20,.062,.03,(.72,.76,.82)); c.set_source_rgba(.9,.93,1,.55); w=.11*abs(sin(t*31)); rect(c,.222,.06-w,.008,2*w+.01); c.set_source_rgb(.60,.66,.74); poly(c,[(-.48,-.05),(-.36,-.05),(-.42,-.005),(-.50,-.005)]); c.restore()
def setup(i):
    q=leer(); c=q.c
    if i==0: sky(c,W,H,MORGEN); glow(c,800,1400,620,(1,.72,.42),.85); kreis(c,800,1432,70,(1,.94,.76))
    if i==1:
        sky(c,W,H,MORGEN); glow(c,700,1330,480,(1,.9,.7),.9)
        def raum(c):
            c.set_source_rgb(.80,.74,.64); c.paint(); g=C.LinearGradient(0,0,0,900); g.add_color_stop_rgb(0,.34,.30,.30); g.add_color_stop_rgb(1,.72,.65,.56); c.set_source(g); c.rectangle(0,0,1300,900); c.fill()
            [rect(c,k*130,0,5,H,(.52,.46,.42)) for k in range(11)]; 
            for k in range(11): [kreis(c,k*130+16,40+j*60,3.5,(.50,.44,.40)) for j in range(30)]
            rect(c,90,872,1120,26,(.86,.87,.88)); c.set_operator(C.OPERATOR_CLEAR)
            for k in range(3): x0=130+k*352; rr(c,x0,920,336,500,26)
            c.set_operator(C.OPERATOR_OVER)
            for k in range(3): x0=130+k*352; c.set_source_rgb(.90,.91,.92); c.set_line_width(16); c.new_sub_path(); w,h,r=336,500,26; c.arc(x0+w-r,920+r,r,-pi/2,0); c.arc(x0+w-r,920+h-r,r,0,pi/2); c.arc(x0+r,920+h-r,r,pi/2,pi); c.arc(x0+r,920+r,r,pi,1.5*pi); c.close_path(); c.stroke()
            c.set_source_rgba(1,1,1,.13); [poly(c,[(200+k*352,930),(280+k*352,930),(200+k*352,1410),(140+k*352,1410),(140+k*352,1200)]) for k in range(3)]
            rect(c,0,1440,1300,22,(.90,.91,.92)); rect(c,0,1462,1300,200,(.62,.54,.47)); [rect(c,k*130,1462,5,200,(.48,.42,.38)) for k in range(11)]; rect(c,0,1650,1300,300,(.36,.27,.30)); rect(c,0,1650,1300,10,(.26,.19,.22))
            [kreis(c,(k%14)*96+(k//14%2)*48,1690+(k//14)*52,9,(.55,.38,.38),.8,.5) for k in range(84)]
        q.f=L(1300,H,raum)
    if i==2:
        sky(c,W,H,[(0,(.22,.28,.40)),(.5,(.50,.56,.66)),(.70,(.78,.78,.78)),(1,(.5,.55,.6))])
        def br(c):
            c.set_source_rgb(.24,.27,.33); c.paint(); rect(c,0,800,1300,30,(.52,.56,.62)); c.set_operator(C.OPERATOR_CLEAR)
            for P in([(120,880),(420,880),(420,1400),(60,1400)],[(450,880),(850,880),(850,1400),(450,1400)],[(880,880),(1180,880),(1240,1400),(880,1400)]): poly(c,P)
            c.set_operator(C.OPERATOR_OVER); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(20); c.set_source_rgb(.66,.70,.75)
            for P in([(120,880),(420,880),(420,1400),(60,1400)],[(450,880),(850,880),(850,1400),(450,1400)],[(880,880),(1180,880),(1240,1400),(880,1400)]): c.move_to(*P[0]); [c.line_to(*u) for u in P[1:]]; c.close_path(); c.stroke()
            rect(c,0,1430,1300,500,(.30,.34,.41)); rect(c,0,1424,1300,18,(.70,.74,.78)); [kreis(c,20+k*60,1466,5,(.55,.6,.66)) for k in range(22)]
        q.f=L(1300,H,br)
    if i==3:
        sky(c,W,H,TAG); glow(c,230,1100,520,(1,.96,.82),.7)
        def fern(c):
            for k in range(20): hochhaus(c,30+k*66,1750,70,[330,420,360,520,300,450,390,560,340,480][k%10],mix((.60,.66,.72),(.80,.86,.88),.45),k,1)
        def nah(c):
            chrysler(c,1000,1760,760,(.74,.66,.58))
            for x,w,h,col,z in((60,170,420,(.66,.46,.38),0),(300,150,520,(.78,.70,.60),60),(880,150,400,(.62,.50,.46),0),(1190,190,460,(.72,.56,.44),50)): hochhaus(c,x,1780,w,h,col,int(x),2,z)
            empire(c,600,1780,790,(.80,.76,.70)); hochhaus(c,430,1790,140,330,(.58,.42,.38),5,1); hochhaus(c,770,1790,150,300,(.70,.60,.50),6,1)
        q.a=L(1400,H,fern); q.b=L(1300,H,nah)
    if i==4: sky(c,W,H,STURM)
    if i==5: sky(c,W,H,ABEND); glow(c,760,1420,620,(1,.72,.46),.75); halle(c,-60,1585,470,190,(.30,.24,.34),.25); [kreis(c,520+k*38,1585-8*(k%3),26,(.27,.24,.32)) for k in range(18)]
    if i==6: sky(c,W,H,[(0,(.07,.07,.16)),(.45,(.20,.16,.28)),(.66,(.58,.30,.30)),(.78,(.95,.52,.32)),(1,(.6,.35,.3))]); halle(c,760,1408,420,170,(.20,.15,.23),.3)
    if i==7: sky(c,W,H,[(0,(.20,.36,.52)),(.45,(.52,.70,.80)),(.62,(.95,.84,.72)),(.76,(1,.88,.68)),(1,(.95,.85,.7))]); glow(c,300,1380,560,(1,.94,.75),.9); halle(c,620,1600,520,210,(.52,.56,.64),0); [kreis(c,-10+k*40,1600-8*(k%3),27,(.42,.50,.50)) for k in range(17)]
    return q
def draw(q,i,t,p,c,F):
    if i==0:
        meer(c,1480,t,(.17,.25,.40),(.86,.60,.52),26,.45); c.set_source_rgba(1,.9,.7,.55); [rect(c,800-80-7*k+14*sin(t*1.7+k),1494+k*17,160+14*k,5) for k in range(13)]
        for x,y,s,v in((90,1360,1.0,10),(560,1420,.75,7),(1010,1330,.9,12)): wolke(c,(x-t*v+300)%1700-300,y,s,(.96,.76,.68),.75,(.72,.54,.60))
        # kleiner Dampfer als Groessenvergleich
        X=250+12*t; c.set_source_rgb(.12,.13,.22); poly(c,[(X-62,1545),(X+66,1545),(X+50,1570),(X-50,1570)]); rect(c,X-32,1526,58,20,(.82,.74,.70)); rect(c,X-6,1500,14,28,(.62,.24,.22)); [kreis(c,X-4-k*17-3*t,1492-k*9,8+k*3.5,(.30,.28,.38),.5-.06*k) for k in range(7)]
        z=1+.07*p; c.translate(560,1120); c.scale(z,z); c.translate(-560,-1120); zep(c,500+9*t,1120+6*sin(t*1.1),950,t,-.07,(1,.90,.80),(.74,.70,.74),(.52,.36,.42),licht=1)
        for x,y,s,v in((330,1740,1.6,46),(1010,1830,1.9,58)): wolke(c,(x-t*v+420)%1900-420,y,s,(.98,.84,.74),.9,(.78,.58,.60))
    elif i==1:
        meer(c,1290,t,(.20,.30,.44),(.84,.66,.58),60,.5)
        for x,y,s,v in((200,1180,.8,30),(760,1230,.65,24),(1150,1110,.9,36)): wolke(c,(x-t*v+300)%1700-300,y,s,(1,.90,.82),.85,(.84,.68,.68))
        birds(c,t,3,1060,(.25,.24,.34),40)
        z=1+.07*p; c.translate(540,1250); c.scale(z,z); c.translate(-650+8*sin(t*.5),-1250); put(c,q.f)
        # Vorhaenge
        for x,d in((84,1),(1216,-1)):
            for k in range(5): a=5*sin(t*1.1+k); c.set_source_rgb(*mix((.66,.24,.24),(.3,.08,.12),.5*(k%2))); X=x+d*k*19; c.move_to(X-11,886); c.line_to(X+11,886); c.curve_to(X+12+a,1100,X+10-a,1300,X+11+a,1445); c.line_to(X-11+a,1445); c.curve_to(X-12-a,1300,X-10+a,1100,X-11,886); c.fill()
        # Tisch und Sessel aus leichtem Rohr
        for x,d in((330,1),(970,-1)):
            c.save(); c.translate(x,1830); c.scale(d,1); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(.90,.91,.92); c.set_line_width(15); c.move_to(-120,-370); c.line_to(-96,-130); c.line_to(-130,0); c.move_to(-96,-130); c.line_to(120,-130); c.line_to(134,0); c.move_to(-106,-230); c.line_to(104,-230); c.line_to(120,-130); c.stroke(); c.set_source_rgb(.80,.40,.26); rr(c,-96,-176,206,52,22); c.save(); c.translate(-106,-170); c.rotate(-.09); rr(c,-22,-214,52,210,22); c.restore(); c.restore()
        rect(c,642,1610,16,220,(.90,.91,.92)); kreis(c,650,1834,84,(.80,.81,.83),1,.16); kreis(c,650,1612,150,(.55,.34,.22),1,.16); kreis(c,650,1602,150,(.97,.95,.90),1,.16)
        rr(c,612,1548,60,48,14,(.99,.99,.97)); c.set_source_rgb(.99,.99,.97); c.set_line_width(7); c.arc(676,1568,14,-pi/2,pi/2); c.stroke(); rect(c,612,1566,60,6,ROT); kreis(c,642,1598,48,(.90,.89,.86),1,.14); kreis(c,642,1549,28,(.35,.20,.13),1,.2)
        for k in range(3): u=(t*.5+k/3)%1; kreis(c,636+12*sin(u*7+k),1536-90*u,8+9*u,(1,1,1),.30*(1-u))
        rr(c,560,1570,34,30,5,(.72,.22,.20)); [kreis(c,577+d,1560+e,12,(.98,.80,.35)) for d,e in((-12,0),(0,-12),(12,0))]
    elif i==2:
        for k,(x,y,s,v) in enumerate(((200,1120,1.1,120),(700,1230,1.3,160),(1100,1050,1.2,140),(420,1380,1.5,210),(950,1400,1.4,230))): wolke(c,(x-t*v+500)%1900-500,y,s,mix((.86,.87,.90),(.52,.56,.66),.2*(k%3)),.9,(.56,.59,.68))
        r=random.Random(7); c.set_line_cap(C.LINE_CAP_ROUND)
        for k in range(34): v=r.uniform(.8,1.4); w=r.uniform(90,260); x=(r.uniform(0,1700)-t*1300*v)%1700-300; y=r.uniform(880,1400); c.set_source_rgba(1,1,1,r.uniform(.25,.6)); c.set_line_width(r.uniform(3,6)); c.move_to(x,y); c.curve_to(x+w*.3,y-9,x+w*.6,y+9,x+w,y); c.stroke()
        sh=7*sin(t*5.1)*sin(t*1.3); c.translate(540,1300); c.rotate(.012*sin(t*1.9)); z=1+.05*p; c.scale(z,z); c.translate(-650,-1300+sh); put(c,q.f)
        # Steuerrad mit Steuermann
        a=.35*sin(t*1.5)+.1*sin(t*4); cx,cy=650,1560; rect(c,cx-20,cy,40,400,(.55,.60,.66)); c.save(); c.translate(cx,cy); c.rotate(a)
        for k in range(8): c.save(); c.rotate(k*pi/4); rect(c,-8,-205,16,205,HOLZ); rr(c,-12,-252,24,62,11,(.62,.42,.27)); c.restore()
        c.set_source_rgb(.56,.36,.23); c.set_line_width(30); c.arc(0,0,182,0,2*pi); c.stroke(); c.set_source_rgb(.72,.50,.32); c.set_line_width(7); c.arc(0,0,190,0,2*pi); c.stroke(); kreis(c,0,0,38,MESS); c.restore()
        ruecken(c,985,1900,620,.01*sin(t*1.7+1))
        ruecken(c,300,1930,600,.012*sin(t*1.5))
    elif i==3:
        for x,y,s,v in((160,1010,.9,9),(880,1120,1.0,12)): wolke(c,(x-t*v+300)%1700-300,y,s,(1,1,1),.85,(.84,.89,.93))
        put(c,q.a,-90-20*p); rect(c,0,1400,W,400,(.86,.89,.88),.25)
        zep(c,250+62*t,960+5*sin(t),760,t,-.02,(.99,.99,1),(.76,.80,.85),(.42,.48,.58))
        put(c,q.b,-70-60*p)
        rect(c,0,1745,W,200,(.42,.28,.26)); rect(c,0,1735,W,24,(.66,.48,.40)); [rect(c,(k%12)*100+(k//12%2)*50-50,1775+(k//12)*36,94,30,(.50,.33,.29)) for k in range(48)]
        for k in range(5): figur(c,110+k*215,1900+14*(k%2),(330,310,345,300,335)[k],k+1,arm='wink' if (k+int(t>.9))%2==0 or t>1.8 else 'ab',ph=t*5+k*1.3)
    elif i==4:
        bl=max([0]+[math.exp(-(t-b)*5) for b in(.5,3.1) if t>=b]); rect(c,0,0,W,H,(.75,.78,.95),.22*bl)
        for k,(x,y,s,v) in enumerate(((120,960,1.7,22),(650,930,2.0,16),(1080,980,1.8,25),(380,1010,1.5,30),(880,1040,1.4,34))): wolke(c,(x-t*v+500)%1900-500,y,s,mix((.34,.35,.46),(.95,.95,1),.35*bl),.96,(.20,.21,.31))
        if .5<=t<.95: blitz(c,190,1000,1560,3,1-(t-.5)/.45)
        if 3.1<=t<3.6: blitz(c,905,1000,1580,8,1-(t-3.1)/.5)
        # Kuestenwald tief unten
        c.set_source_rgb(.11,.12,.19); c.move_to(0,H); [c.line_to(x,1690+18*sin(x/130)+10*sin(x/37)) for x in range(0,W+20,12)]; c.line_to(W,H); c.fill(); r=random.Random(3)
        for k in range(46): X=k*25; h=r.uniform(50,105); c.set_source_rgb(*mix((.10,.13,.18),(.17,.20,.26),r.random())); poly(c,[(X-24,1735),(X,1705-h),(X+24,1735)])
        z=1+.06*p; c.translate(540,1310); c.scale(z,z); c.translate(-540,-1310); y=1310+10*sin(t*1.9); glow(c,540,y,560,(1,.72,.38),.20+.06*sin(t*3)); zep(c,540,y,1030,t,.012*sin(t*1.3),(.80,.83,.90),(.56,.60,.70),(.26,.28,.38),licht=1,offen=True,name=False)
        e=ease((t-2.2)/.5)
        if e>0: c.set_source_rgba(1,.90,.66,e); c.set_line_width(5); c.move_to(470,y+62); c.line_to(470,y+215); c.stroke(); rr(c,290,y+208,360,82,18,(1,.90,.66),e); text(c,'Wasserstoff',470,y+265,54,(.40,.16,.12),e)
        regen(c,t)
    elif i==5:
        for x,y,s,v in((240,1060,1.3,8),(900,1000,1.5,10)): wolke(c,(x-t*v+300)%1700-300,y,s,(.56,.38,.48),.7,(.36,.27,.42))
        wiese(c,1580,(.26,.25,.27)); f=ease((t-FEUER)/1.6) if t>FEUER else 0
        mast(c,1000,1640,330,(.16,.13,.20)); ZX,ZY=470+10*ease(t/4),1190+24*ease(t/4); S0=900
        if f>0:
            glow(c,ZX-330,ZY-60,300+330*f+14*sin(t*11),(1,.55,.20),.75*f+.25); qualm(c,ZX-350,ZY-110,t+4,.75*f,14,.55)
        # Seile fallen vom Bug
        d=ease((t-.5)/1.0); gy=1660
        if f>0:
            for j,(u,h) in enumerate(((-.40,150),(-.33,210),(-.26,190),(-.19,130))):
                e=ease((t-FEUER-.22*j)/.9)
                if e>0: flamme(c,ZX+u*S0,ZY,h*e*1.25+30,t,j+2,-.12)
        zep(c,ZX,ZY,S0,t,0,(1,.84,.74),(.70,.62,.68),(.36,.28,.38),licht=1)
        for j,(x0,x1) in enumerate(((ZX+340,ZX+235),(ZX+385,ZX+330))):
            u=max(0,min(1,(t-.5-.3*j)/.7)); u=u*u
            if u>0: c.set_source_rgb(.93,.84,.68); c.set_line_width(5); y0=ZY+48; yy=y0+(gy+50*j-130-y0)*u; c.move_to(x0,y0); c.curve_to(x0-10*sin(t*2),y0+(yy-y0)*.4,x1+(x0-x1)*(1-u)+16*sin(t*2.3+j),y0+(yy-y0)*.7,x1+(x0-x1)*(1-u),yy); c.stroke()
        if f>0:
            c.save(); c.translate(ZX,ZY); c.scale(S0,S0); umriss(c); c.restore(); c.save(); c.clip(); glow(c,ZX-310,ZY-50,330*f+40,(1,.45,.12),.95*f); c.restore()
            for j,(u,h) in enumerate(((-.37,70),(-.30,85),(-.23,62))):
                e=ease((t-FEUER-.25*j)/.9)
                if e>0: flamme(c,ZX+u*S0,ZY-radius(u)*S0*.45,h*e*1.3,t,j+12,-.12)
            r=random.Random(3)
            for k in range(36): v=(r.random()+t*r.uniform(.25,.5))%1; kreis(c,ZX-330+r.uniform(-130,150)+60*sin(t+k)*v,ZY-40-430*v,r.uniform(2.5,6),(1,.75,.35),f*(1-v))
        rf=f*.30; fl=max(0,t-FEUER-.5)
        for k in range(9): figur(c,60+k*46-95*fl,1668+6*(k%3),118,k,'matrose',ph=t*(12 if fl else 3)+k,dark=.45-rf,dir=-1 if fl else 1,geh=fl>0)
        for k in range(6):
            s=215; x=(560,640,725,800,880,965)[k]; y=1745+22*(k%2)+20; fern=t>FEUER+.5; figur(c,x+150*fl,y,s,k,'matrose' if k%3 else 'herr',arm='seil' if 1.0<t<FEUER+.4 else 'ab',ph=t*(12 if fl else 4)+k,dark=.30-rf,dir=1 if fl or k%2==0 else -1,geh=fl>0)
        rect(c,0,0,W,H,(1,.55,.25),.07*f)
    elif i==6:
        glow(c,330,1310,720+20*sin(t*7),(1,.50,.20),.55); qualm(c,330,1350,t+6,1.05,20,.45,(.15,.12,.20),(.70,.32,.22))
        # Gerippe liegt am Boden, fern und ausgebrannt
        c.save(); c.translate(330,1400); c.set_line_cap(C.LINE_CAP_ROUND)
        for k in range(17): u=-.46+k*.056; h=radius(u)*1150*(.95-.25*abs(sin(k*1.7))); c.set_source_rgb(.14,.10,.16); c.set_line_width(7); c.move_to(u*760-26,10); c.curve_to(u*760-30,-h*1.15,u*760+30,-h*1.15,u*760+26,10); c.stroke()
        for v in(.35,.72): c.set_line_width(5); c.move_to(-340,0); [c.line_to(u*760,-radius(u)*1150*v) for u in [-.44+.04*j for j in range(23)]]; c.stroke()
        c.restore(); [flamme(c,x,1408,h,t,s,.15,.95) for x,h,s in((120,64,1),(300,84,2),(470,70,3),(610,46,4))]
        mast(c,905,1418,210,(.13,.10,.16)); wiese(c,1400,(.19,.16,.19))
        g=C.LinearGradient(0,1400,0,1720); g.add_color_stop_rgba(0,1,.5,.2,.35); g.add_color_stop_rgba(1,1,.5,.2,0); c.set_source(g); c.rectangle(0,1400,W,310); c.fill()
        for k,(x,y,s,a) in enumerate(((60,1560,210,'matrose'),(500,1535,200,'herr'),(1010,1565,215,'matrose'),(690,1550,200,'dame'))): figur(c,x+14*t*(1 if k%2 else -1)*.5,y,s,k+1,a,ph=t*6+k,geh=True,dark=.35)
        z=1+.06*p; c.translate(540,1850); c.scale(z,z); c.translate(-540,-1850)
        figur(c,190,1870,400,2,'matrose',arm='stuetz',ph=t*4.5,geh=True,dark=.08); figur(c,345,1880,385,1,'dame',ph=t*4.5+1,geh=True,dark=.06,decke=True)
        figur(c,600,1900,420,4,'herr',ph=t*4.5+2,geh=True,dark=.04,decke=True); figur(c,760,1890,405,3,'matrose',arm='stuetz',dir=-1,ph=t*4.5+.5,geh=True,dark=.08); figur(c,955,1880,390,3,'dame',ph=t*4.5+3,geh=True,dark=.06,decke=True)
        for k in range(24): u=((k*.37)+t*(.07+.05*(k%3)))%1; kreis(c,80+(k*83)%700+40*sin(t+k),1390-560*u,3+2*(k%2),(1,.7,.35),(1-u)*.8)
    elif i==7:
        for x,y,s,v in((220,1180,1.1,14),(820,1250,1.3,18),(560,1040,.9,11)): wolke(c,(x-t*v+300)%1700-300,y,s,(1,.97,.92),.9,(.90,.84,.82))
        birds(c,t,7,1130,(.28,.34,.44),50); flieger(c,40+185*t,985-10*t,300,t); wiese(c,1596,(.48,.58,.38)); mast(c,350,1700,560,(.28,.32,.40))
        c.set_source_rgba(.2,.25,.2,.25); poly(c,[(255,1700),(445,1700),(930,1860),(820,1880)])
        k=2; figur(c,700,1850,330,0,'herr',ph=t,arm='ab'); figur(c,850,1862,230,1,'dame',ph=t*5,arm='wink')
        r=random.Random(8)
        for k in range(40): X=r.uniform(0,W); Y=r.uniform(1760,1910); w=5*sin(t*2+k); linie(c,X,Y,X+w,Y-26,3,(.34,.46,.28)); [kreis(c,X+w+6*cos(a*1.57),Y-28+6*sin(a*1.57),5,[(.98,.96,.90),(.96,.76,.34),(.86,.42,.38)][k%3]) for a in range(4)]
