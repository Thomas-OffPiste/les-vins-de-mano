def _situer():
    import re
    L=open('/home/claude/w/flower.txt').read().split('\n')
    fl=f'<path d="M172.3 216C173 234 170 247 172.3 262" fill="none" stroke="#7A7A45" stroke-width="3" stroke-linecap="round"/><path fill="#7A7A45" d="{L[0]}"/><path fill="#C42A3A" d="{L[1]}{L[2]}"/><path fill="#E8403F" d="{L[3]}{L[4]}"/><path fill="#6C3579" d="{L[5]}"/>'
    def lisse(p,ferme=True):
        n=len(p); g=lambda i:p[i%n] if ferme else p[max(0,min(n-1,i))]
        d=f'M{p[0][0]} {p[0][1]}'
        for i in range(n if ferme else n-1):
            a,b,c,e=g(i-1),g(i),g(i+1),g(i+2)
            d+=f'C{b[0]+(c[0]-a[0])/6:.0f} {b[1]+(c[1]-a[1])/6:.0f} {c[0]-(e[0]-b[0])/6:.0f} {c[1]-(e[1]-b[1])/6:.0f} {c[0]} {c[1]}'
        return d+('Z' if ferme else '')
    nord=[(890,70),(1010,150),(1080,250),(1070,370),(1000,440),(975,560),(965,780),(925,890),(915,1000),(830,1080),(820,1180),(850,1250),(760,1320),(650,1290),(560,1350),(500,1300),(465,1190),(390,1130),(405,1030),(530,965),(515,880),(375,915),(355,835),(500,780),(475,700),(600,570),(625,480),(655,400),(745,335),(775,240),(850,150)]
    sud=[(570,1385),(660,1325),(770,1355),(860,1285),(885,1400),(815,1470),(905,1520),(915,1700),(895,1850),(890,1990),(795,2045),(700,2110),(560,2120),(420,2095),(310,2105),(145,1915),(215,1730),(400,1610),(425,1505),(505,1430)]
    saone=[(1275,-20),(1245,100),(1195,190),(1185,290),(1160,400),(1112,480),(1120,570),(1190,645),(1175,730),(1085,840),(1040,920),(1022,980),(1065,1060),(1000,1150),(1030,1270),(1012,1370),(1048,1460),(985,1560),(1012,1655),(1120,1660),(1165,1720),(1240,1765),(1250,1860),(1328,1940),(1335,2090),(1390,2240)]
    def ville(x,y,t,dx=26,a='start',c='v'): return f'<circle cx="{x}" cy="{y}" r="11" fill="#231A28"/><text x="{x+dx}" y="{y+15}" text-anchor="{a}" class="{c}">{t}</text>'
    def cru(x,y,t): return f'<circle cx="{x}" cy="{y}" r="8" fill="#6C3579"/><text x="{x}" y="{y-20}" text-anchor="middle" class="cr">{t}</text>'
    def loin(x,y,t,X,Y): return f'<path d="M{x} {y}L{X-14} {Y}" stroke="#231A28" stroke-width="4"/><circle cx="{x}" cy="{y}" r="11" fill="#231A28"/><text x="{X}" y="{Y+15}" class="v">{t}</text>'
    monts=''.join(f'<path d="M{x} {y}q{s*.5} {-s*.7} {s} 0"/>' for x,y,s in[(250,470,130),(350,520,110),(170,620,120),(300,690,110),(120,820,130),(230,980,120),(100,1110,130),(260,1190,120),(150,1330,120),(320,1400,100),(110,1520,130)])
    return f'''<svg class="situer-carte" viewBox="60 -10 1360 2260" role="img" aria-label="Carte du Beaujolais, de Mâcon à Lyon : les crus sur le granit au nord, les Pierres Dorées au sud, et Pommiers marqué d’un coquelicot, près de la Saône">
<defs><pattern id="ceps" width="26" height="30" patternUnits="userSpaceOnUse" patternTransform="rotate(14)"><circle cx="6" cy="8" r="3.6" fill="#fff" opacity=".42"/><circle cx="19" cy="23" r="3.6" fill="#fff" opacity=".42"/></pattern></defs>
<g fill="none" stroke="#C9B4D2" stroke-width="7" stroke-linecap="round">{monts}</g>
<path d="{lisse(saone,False)}" fill="none" stroke="#9DB8DE" stroke-width="32" stroke-linecap="round"/>
<path d="{lisse(nord)}" fill="#C6A9D0"/><path d="{lisse(nord)}" fill="url(#ceps)"/><path d="{lisse(sud)}" fill="#6C3579"/><path d="{lisse(sud)}" fill="url(#ceps)" opacity=".8"/>
{cru(884,290,'Juliénas')}{cru(845,480,'Fleurie')}{cru(790,625,'Morgon')}{cru(640,880,'Brouilly')}
<text x="670" y="1120" text-anchor="middle" class="zone">Les crus</text><text x="670" y="1172" text-anchor="middle" class="sz">sur le granit</text>
<text x="500" y="1850" text-anchor="middle" class="zone b">Les Pierres Dorées</text><text x="500" y="1905" text-anchor="middle" class="sz b">sur le calcaire</text>
{ville(1215,45,'Mâcon',-28,'end')}{loin(1000,850,'Belleville',1135,850)}{loin(950,1410,'Villefranche',1090,1410)}{loin(952,1668,'Anse',1062,1585)}
<text x="1230" y="1010" text-anchor="middle" class="eau">la Saône</text><text x="330" y="395" text-anchor="middle" class="eau">les monts</text>
<path d="M1150 2080V2190M1120 2160L1150 2194 1180 2160" fill="none" stroke="#231A28" stroke-width="8"/><text x="1112" y="2150" text-anchor="end" class="v">Lyon</text>
<circle cx="853" cy="1588" r="82" fill="#fff" stroke="#E8403F" stroke-width="10"/><g transform="translate(853 1590) scale(1.45) translate(-172.3 -217)">{fl}</g>
<text x="756" y="1612" text-anchor="end" class="ici">Pommiers</text></svg>'''
SITUER=_situer()
