def _carte():
    V,Cq,P='#6C3579','#E8403F','#F3D5DC'
    def rangs(x,y,w,h,a,n=7):
        st=w/(n-1); return f'<g transform="translate({x} {y}) rotate({a})" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-dasharray=".1 7" opacity=".5">'+''.join(f'<path d="M{i*st:.1f} {(i%2)*3.5}V{h}"/>' for i in range(n))+'</g>'
    def ville(x,y,t,c='pt',a='start',dx=12,dy=6): return f'<circle cx="{x}" cy="{y}" r="{6 if c=="gr" else 4.5}" fill="#fff"/><text x="{x+dx}" y="{y+dy}" text-anchor="{a}" class="{c}">{t}</text>'
    L=open('/home/claude/w/flower.txt').read().split('\n')
    fl=f'<path d="M172.3 216C173 234 170 247 172.3 262" fill="none" stroke="#7A7A45" stroke-width="3" stroke-linecap="round"/><path fill="#7A7A45" d="{L[0]}"/><path fill="#C42A3A" d="{L[1]}{L[2]}"/><path fill="{Cq}" d="{L[3]}{L[4]}"/><path fill="{V}" d="{L[5]}"/>'
    vignes=[(300,330,62,46,14),(352,468,66,46,-10),(425,262,58,44,20),(540,452,54,44,8),(226,330,44,36,-6),(300,250,44,36,10),(570,610,50,40,-8)]
    A6="M652 0C690 90 720 180 690 280S624 420 636 500 680 640 688 760"; S="M760 0C795 70 788 150 790 235 788 320 720 372 708 440 732 500 820 478 900 520S960 590 1000 640"
    tract=f'<g transform="translate(418 664) rotate(-3)"><path d="M0 8H62V30H0Z" fill="{Cq}"/><path d="M0 15H62M20 8V30M41 8V30" stroke="#C42A3A" stroke-width="2"/><path d="M62 26H76" stroke="#fff" stroke-width="3"/><path d="M76 2H92V14H118V30H76Z" fill="#4f8f5b"/><path d="M78 2V-14H98" fill="none" stroke="#fff" stroke-width="3"/><circle cx="86" cy="31" r="12" fill="#231A28" stroke="#fff" stroke-width="3"/><circle cx="112" cy="35" r="7.5" fill="#231A28" stroke="#fff" stroke-width="2.5"/><circle cx="16" cy="34" r="7" fill="#231A28" stroke="#fff" stroke-width="2.5"/><circle cx="46" cy="34" r="7" fill="#231A28" stroke="#fff" stroke-width="2.5"/></g>'
    return f"""<svg class="carte-dessin" viewBox="0 0 1000 760" role="img" aria-label="Carte dessinée : le cuvage aux Bonnetières, à Pommiers, entre Villefranche-sur-Saône, Anse et Lachassagne, près de l’autoroute A6 et de la Saône">
<rect width="1000" height="760" fill="{V}"/>
<path d="M0 0H520C480 70 400 60 350 120S200 160 160 250 60 340 0 350Z" fill="#5E2C6B"/><path d="M0 0H330C300 50 230 50 200 100S90 160 0 200Z" fill="#4D2259"/>
<path d="{S}" fill="none" stroke="#D9BDE2" stroke-width="30" stroke-linecap="round"/><path d="M768 60q10 8 20 0M776 190q10 8 20 0M716 420q10 8 20 0M830 492q10 8 20 0" fill="none" stroke="#fff" stroke-width="2.5"/>
{''.join(rangs(*v) for v in vignes)}
<path d="{A6}" fill="none" stroke="#fff" stroke-width="10"/><path d="{A6}" fill="none" stroke="{V}" stroke-width="2.5" stroke-dasharray="14 10"/>
<g fill="none" stroke="{P}" stroke-width="4.5" stroke-linecap="round"><path d="M630 512C580 500 560 440 518 380C510 450 492 510 496 590 480 640 440 690 400 730"/><path d="M518 380C540 320 600 290 630 215"/><path d="M496 590C560 600 600 560 630 512"/><path d="M508 462C480 452 464 462 440 452" stroke="{Cq}" stroke-width="7"/></g>
{ville(630,206,'Villefranche-sur-Saône','gr','end',-16,-10)}{ville(630,512,'Anse','gr','start',38,12)}{ville(518,380,'Pommiers','gr','end',-8,-22)}{ville(496,592,'Lachassagne','pt','end',-14,8)}{ville(930,478,'Trévoux','pt','middle',0,-14)}{ville(150,210,'Cogny','pt','start',14,0)}
<text x="164" y="232" class="mini">chez Charly</text><text x="815" y="150" class="eau" transform="rotate(87 815 150)">la Saône</text><text x="702" y="660" class="rt">A6</text>
<text x="735" y="728" class="pt">Lyon, 30 km</text><path d="M718 706V740M709 730L718 741 727 730" fill="none" stroke="#fff" stroke-width="3"/><text x="40" y="62" class="eau">les monts du Beaujolais</text>{tract}
<path d="M352 478L262 540M372 500L316 640" stroke="{Cq}" stroke-width="3" stroke-dasharray="3 8" stroke-linecap="round"/>
<circle cx="400" cy="424" r="58" fill="#fff" stroke="{Cq}" stroke-width="7"/><g transform="translate(400 426) scale(1.02) translate(-172.3 -217)">{fl}</g>
<g transform="translate(176 590)"><clipPath id="loupe"><circle r="134"/></clipPath><circle r="140" fill="#fff" stroke="{Cq}" stroke-width="6"/><g clip-path="url(#loupe)"><rect x="-140" y="-140" width="280" height="280" fill="#F2ECF4"/>
<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M118 -140C96 -70 70 20 44 150" stroke="#B79AC4" stroke-width="15"/><path d="M-120 -96C-90 -70 -76 -72 -70 -52 -30 -44 0 -60 20 -96 26 -118 40 -130 50 -150" stroke="#fff" stroke-width="9"/><path d="M-70 -52C-76 -20 -84 0 -80 14 -110 50 -130 80 -150 110" stroke="#fff" stroke-width="9"/><path d="M-80 14C-92 46 -66 44 -46 40 -10 40 -14 62 8 66L64 76" stroke="{Cq}" stroke-width="8"/></g>
<g transform="translate(-52 18) scale(.78) translate(-172.3 -240)">{fl}</g><text x="-28" y="12" class="ici">Le cuvage</text><text x="-84" y="92" class="rue">ch. des Bonnetières</text><text x="97" y="-42" class="rue">D70</text></g></g></svg>"""
CARTE=_carte()
