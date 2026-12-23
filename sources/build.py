import re,os,json,shutil
from PIL import Image
S='site/'; DOM='https://lesvinsdemano.fr'
def size(n): 
    with Image.open(S+f'img/{n}.webp') as i: return i.size
def img(n,alt,sizes='100vw',cls='',eager=False):
    w,h=size(n); sw,_=size(n+'-s')
    return f'<img src="img/{n}.webp" srcset="img/{n}-s.webp {sw}w, img/{n}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"'+(f' class="{cls}"' if cls else '')+(' fetchpriority="high"' if eager else ' loading="lazy"')+'>'
def label(k):
    n=k=='nouveau'
    return f'''<div class="etiquette {k}" role="img" aria-label="Étiquette {'Beaujolais Nouveau 2026' if n else 'Beaujolais 2025, élevé en fût de chêne'}">
<img class="e-logo" src="img/logo-sans-fleur.svg" alt="" width="182" height="78"><img class="e-fleur" src="img/aquarelle-{k}.webp" alt="" width="{size('aquarelle-'+k)[0]}" height="{size('aquarelle-'+k)[1]}">
<b>{'2026' if n else '2025'}</b><i>{'Beaujolais Nouveau' if n else 'Beaujolais'}</i><small>Appellation d'origine protégée</small></div>'''
def todo(t): return f'<span class="todo">{t}</span>'
MAPS='https://www.google.com/maps/search/?api=1&amp;query=342+chemin+des+Bonnetieres+69480+Pommiers'

P={}
def fig(n,alt,sizes='50vw',cls='',leg=''): return f'<figure class="{cls}">{img(n,alt,sizes)}'+(f'<figcaption>{leg}</figcaption>' if leg else '')+'</figure>'
MENU=[("La bière","Gabriel Charrin","Il a créé Les Brassés à Nantes, en 2016 : des bières bio brassées sur place, et un restaurant autour.",'<a href="https://www.lesbrasses.fr" target="_blank" rel="noopener">lesbrasses.fr</a><br><a href="https://www.instagram.com/les_brasses/" target="_blank" rel="noopener">@les_brasses</a>'),
("Le pain","Maxime","Dans le Lot. Il sème son blé, le récolte, et le suit jusqu'au four. Du pain traditionnel, de A à Z.",todo("Le nom de la ferme, et le lien")),
("Les fleurs","Mathilde Thollet","Elle les cultive dans le Beaujolais, dans sa ferme de fleurs. La table est faite.",todo("Le nom de la ferme, et le lien")),
("L'autre vin","Charly Roualt","Le mari de Mathilde. Ouvrier de vigne, et maintenant vigneron : il a ses vignes et son vin, La Charrette Versée, à Cogny. On goûte les deux, on ne compare pas.",'<a href="https://www.instagram.com/domainedelacharretteversee/" target="_blank" rel="noopener">@domainedelacharretteversee</a>'),
("La musique","Mathieu Thollet","Pour après le fromage. Et plutôt fort : son groupe, Dead Acid People, joue du stoner rock.",'<a href="https://deadacidpeople.bandcamp.com/" target="_blank" rel="noopener">Écouter Dead Acid People</a> '+todo("Son instrument")),
("La peinture","Bernadette Depondt et Michèle Thollet","Toutes les deux peignent. Leurs toiles sont régulièrement accrochées au cuvage, entre les cuves et les tonneaux.",todo("Une photo de leurs toiles ?")),
("La cuisine","Les cousines et les tantes","Toutes excellentes. On ne fera pas de classement.",todo("Une recette de chacune ?"))]
def menu(full): return '<ul class="carte">'+''.join(f'<li><span>{a}</span><h3>{b}</h3>'+(f'<p>{c}</p><p class="plus">{d}</p>' if full else '')+'</li>' for a,b,c,d in MENU)+'</ul>'
FILM=f"""<section class="film" id="film"><div class="large"><div><h2>Septembre 2015, le film.</h2><p>Le tracteur, les seaux, la cuve, les étiquettes. Tout y est, en trois minutes et demie. Restez jusqu'au bout : c'est Mano qui goûte.</p></div></div>
<video controls preload="none" playsinline poster="img/film-affiche.webp" width="854" height="480" aria-label="Film des vendanges 2015, sans le son"><source src="video/vendanges-2015.mp4" type="video/mp4"></video></section>"""
exec(open('carte.py').read()); exec(open('carte_beaujolais.py').read())

FL='<p class="fleches"><button type="button" data-dir="-1" aria-label="Précédent"><svg viewBox="0 0 24 24" width="22" height="22"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><button type="button" data-dir="1" aria-label="Suivant"><svg viewBox="0 0 24 24" width="22" height="22"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></p>'
JOUR=[('septembre', 'Le matin', 'Un seau, un sécateur, et chacun son rang. Les uns coupent, les autres portent.', 'Des vendangeurs dans les rangs, vus du ciel'), ('pause', 'La pause', 'La remorque devient une table. On mange debout, face à la vallée.', 'Les vendangeurs rassemblés autour de la remorque, face à la vallée'), ('caisses-cuvage', 'Le retour au cuvage', 'Les caisses rentrent, pleines à ras bord. Il faut les trier avant qu’elles ne s’échauffent.', 'Des caisses rouges pleines de raisin au cuvage, sous les fanions'), ('lavage', 'La vaisselle', 'Des piles de caisses et de seaux à passer au jet. Les bottes jaunes sont pour celui qui s’y colle.', 'Le lavage des caisses devant le cuvage, bottes jaunes et tuyau'), ('saucisson', 'Le saucisson', 'Au gène, bien sûr : il cuit dans ce qui reste du raisin une fois pressé. C’est la recette du pays, et la vraie raison de venir.', 'Un saucisson posé sur un lit de marc de raisin, dans une marmite')]
P['index']=('Les Vins de Mano, beaujolais de famille à Pommiers','Mano, c’est notre grand-mère. Ses vignes, son vin et toute la famille autour, à Pommiers, dans le Beaujolais.',f"""
<section class="une"><div class="une-texte"><h1>Les vins de Mano</h1><p class="chapo">Mano, c'est notre grand-mère. Ses vignes donnent environ 2 000 bouteilles par an, et il faut toute la famille pour y arriver.</p>
<p class="actions"><a class="bouton clair" href="la-famille.html">Rencontrer la famille</a></p></div>
{img('domaine','Les vignes, la maison en pierre derrière les arbres, et la remorque rouge des vendangeurs qui passe en dessous','(max-width:900px) 100vw, 60vw',eager=True)}</section>

<section class="mosaique" aria-label="La famille en photos">
{fig('septembre','Les vendangeurs dispersés dans les rangs, entre les seaux et les caisses rouges','(max-width:760px) 100vw, 66vw','m1')}
<div class="m2"><h2>La famille au complet, ou presque.</h2><p>Charrin, Thollet, Depondt. Trois noms, les mêmes rangs.</p></div>
{fig('sourire','Un visage à l’envers au-dessus d’une caisse de raisin','(max-width:760px) 100vw, 33vw','m3')}
{fig('cuve-tous','Le tri à plusieurs au cuvage','(max-width:760px) 50vw, 42vw','m4')}
{fig('cave-famille','Dégustation à la cave autour d’un tonneau','(max-width:760px) 50vw, 33vw','m5')}
{fig('rires','Un rire entre deux grappes','(max-width:760px) 50vw, 25vw','m6')}
{fig('vendange-rang','Des vendangeurs accroupis dans un rang de vigne','(max-width:760px) 50vw, 25vw','m7')}
{fig('table','Le casse-croûte des vendangeurs sous les arbres','(max-width:760px) 100vw, 50vw','m8')}
</section>

<section class="large recit"><h2>Le nom vient d'un anniversaire.</h2>
<div class="recit-texte"><p class="chapo">Le vin, la famille le fait depuis bien plus longtemps. Mais en 2005, Mano a 70 ans, et il fallait marquer le coup.</p>
<p>Pour elle, on garde le jus de presse, le plus concentré, juste assez pour une barrique. Il y dort six mois : c'est notre premier vin élevé en fût de chêne. Sur l'étiquette, quatre grandes fleurs et, en petit, deux mots : « cuvée mano ».</p>
<p>Les deux mots ont pris toute la place. En 2007, on parle déjà des Vins de Mano, avec deux cuvées : le Nouveau et le fût de chêne. Vingt ans plus tard, c'est le nom du vin, et celui de ce site.</p><p><a class="lien" href="la-famille.html#histoire">Toute l'histoire</a></p></div>
<div class="recit-photos">{fig('mano','Mano, notre grand-mère, un verre à la main dans la cave, devant les tonneaux','(max-width:760px) 100vw, 45vw','recit-mano')}
{fig('etiquette-2005','Étiquette de 2005 : Fleur du beaujolais, cuvée mano, avec quatre anthuriums','(max-width:760px) 70vw, 28vw','archive','L’étiquette de 2005. Cherchez bien, à droite.')}</div></section>

<section class="large rouge">
<h2>Sa fleur préférée pousse toute seule.</h2>
<figure class="r1">{img('coquelicots-p','Des coquelicots rouges dans l’herbe','(max-width:760px) 100vw, 45vw')}
<figcaption><b>En mai, les coquelicots.</b> C'est la fleur préférée de Mano. Personne ne les a plantés, personne ne les arrache. Elle est devenue la nôtre. {todo('Photo provisoire. La vraie, dans nos rangs, en mai')}</figcaption></figure>
<figure class="r2">{img('rang-saone','Un rang de vigne semé de caisses rouges, et la Saône qui brille au fond','(max-width:760px) 100vw, 45vw')}
<figcaption><b>En septembre, les caisses.</b> Même rouge, mêmes rangs. Celles-là, il faut les porter.</figcaption></figure>
</section>

{FILM}

<section class="large tablee"><div><h2>À nous tous, on fait un repas complet.</h2><p class="chapo">Le vin, c'est Mano. Pour le reste, la famille s'est bien organisée.</p><p><a class="lien" href="la-famille.html#table">Passer à table</a></p></div>{menu(False)}</section>

<section class="champ" id="champ">
<div class="large champ-tete"><h2>Deux mille bouteilles. Les voilà toutes.</h2>
<p>On n'en fait pas plus, parce qu'on n'a pas plus de vignes. Ici, chaque coquelicot en est une. Passez dessus pour l'ouvrir : il y a du monde derrière.</p></div>
<div class="geante"><picture><source media="(max-width:760px)" srcset="img/geante-s.webp"><img src="img/geante.webp" width="2000" height="1425" loading="lazy" alt="La famille en t-shirts à coquelicots, sous les ballons, en septembre 2024"></picture><canvas id="deuxmille" role="img" aria-label="Deux mille boutons de coquelicot en rangs, un par bouteille. Chaque fleur ouverte découvre un morceau de la photo de famille."></canvas></div>
<div class="large champ-pied"><p id="compte" aria-live="polite">2 000 bouteilles</p>
<p class="actions"><button type="button" id="six">Ouvrir un carton de six</button><button type="button" id="tout">Tout ouvrir</button></p></div>
</section>

<section class="large prochain"><h2>Les moments à ne pas rater.</h2>
<ol><li><b>Mai</b><p>Les coquelicots, dans les rangs.</p></li><li><b>Fin août, début septembre</b><p>Les vendanges. La date, c'est le raisin qui décide.</p></li><li class="fort"><b data-date="jeudi">Le 3<sup>e</sup> jeudi de novembre</b><p>Le Beaujolais Nouveau.</p></li><li class="fort"><b data-date="weekend">Le 3<sup>e</sup> week-end de novembre</b><p>Les portes ouvertes au cuvage.</p></li></ol>
<p><a class="bouton" href="agenda.html">Voir toute l'année</a></p></section>

<section class="aucuvage"><a href="le-vin.html#nouveau">{img('bouteille-nouveau','La bouteille de Beaujolais Nouveau 2026 et un verre, posés sur un tonneau dans la cave','(max-width:760px) 100vw, 50vw')}<h3>Le Nouveau</h3></a><a href="le-vin.html#fut">{img('bouteille-fut','La bouteille de beaujolais élevé en fût 2025, posée sur un tonneau dans la cave','(max-width:760px) 100vw, 50vw')}<h3>Le fût de chêne</h3></a></section>

<section class="large venir"><div><h2>Vous passez dans le coin ?</h2><p class="chapo">Le cuvage est à Pommiers, au-dessus d'Anse, à une trentaine de kilomètres de Lyon.</p><p><a class="bouton" href="nous-trouver.html">Nous trouver</a></p></div>{CARTE.replace('loupe','loupe1')}</section>
""")

frise=[('Avant',"Les vignes de la famille",('mano','Mano dans la cave, la main sur un tonneau'),f"Les vignes sont dans la famille depuis longtemps : celles du père de Mano, puis celles de Mano. Un vigneron du coin les travaille, et il fait aussi notre vin. Au cuvage, Jean, le mari de Mano, réceptionne la vendange et mesure le degré avec l'ébulliomètre de son père. {todo('À demander à Noël : les années, les anecdotes')}"),
('1950',"La Gonthière est plantée",('rangs-hiver','Les rangs de vigne en hiver, sous un ciel bleu'),"À Pommiers, on plante du gamay sur la parcelle. Une bonne partie de ces ceps donne encore notre vin."),
('Puis',"Les trois gendres s'y mettent",('etiquette-2007','Étiquette Beaujolais 2007, trois tonneaux gravés, mis en bouteille à la propriété Charrin','archive'),f"Le vigneron part à la retraite. La famille ne garde qu'une vigne, La Gonthière, et décide de la travailler elle-même. Ce sont les trois gendres, Jean-Michel, Éric et Robert, qui s'y mettent. Les premières cuvées n'ont pas encore de nom : c'est le beaujolais de la famille, mis en bouteille à la propriété, aux Bonnetières, sous une étiquette à trois tonneaux. {todo('L’année de la retraite du vigneron ? À demander à Noël')}"),
('2005',"Le nom de Mano sur l'étiquette",('etiquette-2005','Étiquette Fleur du beaujolais 2005, cuvée mano','archive'),"Les 70 ans de Mano. Pour l'occasion, la famille remplit sa première barrique : le fût de chêne est né. Sur l'étiquette, en petit : « cuvée mano ». C'est la première fois que son nom apparaît sur une bouteille. Les 30 avril et 1er mai, on ouvre le cuvage pour le faire goûter."),
('2006',"Le cuvage ouvre ses portes",('invitation-2006','Invitation du 8 mai 2006 à déguster le beaujolais, avec les quatre fleurs','archive'),"Le 8 mai, l'invitation promet « une cuvée spéciale ». En novembre, on accroche aussi des œuvres au cuvage : les sculptures de Martine Wasner et les peintures d'Amélie Depondt."),
('2007',"Les Vins de Mano",('deux-cuvees','Les deux bouteilles des Vins de Mano, le Nouveau et le fût de chêne, avec leurs étiquettes à fleurs'),"Le nom est resté : ce sont désormais Les Vins de Mano, en deux cuvées. Le Nouveau pour le plaisir immédiat, le fût de chêne pour ceux qui savent attendre. La même année, un premier site raconte tout ça."),
('2014',"Une médaille d'or",('medaille-2014','Diplôme de la médaille d’or de l’International du Gamay 2014','archive'),"Médaille d'or à l'International du Gamay, pour le rouge 2011. Le diplôme est bien au nom des Vins de Mano."),
('2015',"Les vendanges en film",('pause','La pause du casse-croûte, debout autour de la remorque, au bout des rangs'),"""On filme les vendanges du premier seau au dernier carton. <a href="index.html#film">Voir le film</a>"""),
('2019',"La grêle",('caisse-pleine','Une caisse pleine de raisin'),"Le 15 août, la grêle. On ne vendange que la moitié. Le Nouveau sera pourtant l'un des meilleurs."),
('2024',"En t-shirt assorti",('tshirts','La famille en t-shirts à coquelicots, sous les ballons'),"En septembre, la famille pose en t-shirt assorti, avec les coquelicots de l'étiquette dessus."),
('2026',"Le coquelicot",('coquelicots','Des coquelicots dans l’herbe haute'),"Mano a fêté ses 91 ans cette année. Le coquelicot, sa fleur, devient celle de la maison.")]
P['la-famille']=('La famille','Mano, ses vignes, Jean-Michel à la cave, et toute la famille autour : l’histoire des Vins de Mano.',f"""
<section class="large tete"><h1>La famille au complet.</h1><p class="chapo">Les Charrin, les Thollet, les Depondt. Une grand-mère, ses enfants, ses gendres, ses petits-enfants, et les amis qui savent tenir un sécateur.</p></section>
<figure class="pleine">{img('vendange-ciel','Les vendangeurs au milieu des vignes, vus du ciel, avec une maison en pierre au bord')}</figure>

<section class="large portrait">{img('mano-verre','Mano goûte le vin dans la cave, en 2015','(max-width:760px) 100vw, 40vw')}
<div><h2>Mano</h2><p class="chapo">Marie-Noëlle Charrin, pour l'état civil. Mano, pour tout le monde.</p><p>C'est notre grand-mère. Les vignes sont les siennes, et avant elle, celles de son père. Elle aime les coquelicots, et elle aime son vin. C'était déjà écrit en 2007 sur notre premier site : elle l'affectionne « tout particulièrement ».</p><p>En 2020, sur la fiche du Nouveau, on a écrit que la famille était une ruche et que Mano en était la reine. Sous sa photo, il y avait juste : « Mémé la reine ».</p><p>Aux vendanges, personne ne se souvient de l'avoir vue dans les rangs. Au casse-croûte, en revanche, elle est toujours là. Ses petits-enfants l'appellent la reine du beaujolais.</p><p>Ici, en 2015, elle goûte dans la cave, à la toute fin de notre film des vendanges. C'est elle qui a le dernier mot.</p><p>{todo('Ses souvenirs, avec ses mots à elle. À recueillir à Noël')}</p></div></section>

<section class="jm"><div class="large"><div><h2>Jean-Michel, douze mois sur douze.</h2><p class="chapo">Jean-Michel Thollet s'occupe de la vigne et de la vinification.</p><p>La taille en hiver, les parcelles toute l'année, les cuves à l'automne : c'est lui.</p><p>Quand on était ados, l'hiver, on montait l'aider. On taillait, on tirait les bois, on attachait les baguettes, et on remontait des fagots de sarments sur l'épaule. Aujourd'hui, tout ça, il le fait seul, rang après rang, un peu dans l'ombre.</p><p>Quand la famille débarque aux vendanges, le plus long est déjà fait. Sur la fiche de 2020, sous sa photo, un seul mot : « l'artisan ». On n'a pas trouvé mieux.</p><p>{todo('Son histoire, à voir avec lui ou avec ses filles')}</p></div>{img('jean-michel','Jean-Michel sert le vin dans la cave, au-dessus d’un tonneau','(max-width:760px) 100vw, 45vw')}</div><div class="large fiche gestes"><h3>L'hiver, quand personne ne regarde</h3><dl><div><dt>Tailler</dt><dd>Choisir, sur chaque cep, le bois qui portera les raisins de l'année. Le reste tombe.</dd></div><div><dt>Tirer les bois</dt><dd>Dégager des fils les sarments coupés, qui s'y accrochent. Ça résiste, ça griffe, et ça réchauffe.</dd></div><div><dt>Attacher les baguettes</dt><dd>Plier le bois qu'on a gardé et le lier au fil, pour guider la vigne au printemps.</dd></div><div><dt>Ramasser les sarments</dt><dd>Les lier en fagots et les remonter de la vigne. Ça fait de belles flambées.</dd></div></dl></div></section>

<section class="large eric">{img('eric','Éric Depondt au volant du tracteur vert, avec la famille dans la remorque','(max-width:760px) 100vw, 40vw')}<div><h2>Éric, au volant.</h2><p class="chapo">Éric Depondt est l'un des trois gendres qui ont repris la vigne, avec Jean-Michel et Robert. Il aide un peu à tout. Et quand il faut sortir le tracteur, c'est lui qui conduit.</p><p>Là, il a l'air sérieux. C'est qu'il y a du monde derrière.</p></div></section>

<section class="large vendanges"><h2>Aux vendanges, tout le monde s'y met.</h2><p class="chapo">Fin août ou début septembre, on distribue les seaux et les sécateurs. Les uns coupent, les autres portent. Puis tout le monde trie au cuvage, et quelqu'un doit laver les caisses.</p></section>
<section class="bande">{img('rires','Une vendangeuse rit, une grappe à la main','33vw')}{img('couper','Une vendangeuse coupe une grappe au-dessus de son seau','50vw')}{img('cuve-tous','Le tri à plusieurs au cuvage','33vw')}{img('vendange-rang','Des vendangeurs accroupis dans un rang de vigne','50vw')}{img('septembre','Les vendangeurs dispersés dans les rangs, entre les seaux et les caisses rouges','50vw')}{img('caisse-matin','Une caisse rouge pleine de raisin, au soleil du matin','33vw')}</section>

<section class="etapes journee"><div class="large etapes-tete"><div><h2>Une journée de vendanges.</h2><p class="chapo">Sur notre premier site, on écrivait : « du panier à la hotte, de la hotte à la benne ». Aujourd'hui, ce sont des seaux et des caisses rouges. Le reste n'a pas bougé.</p></div>{FL}</div>
<ol class="rail" tabindex="0" aria-label="Une journée de vendanges, du matin au soir">{''.join(f'<li>{img(a,d,"(max-width:760px) 78vw, 360px")}<h3>{b}</h3><p>{c}</p></li>' for a,b,c,d in JOUR)}</ol></section>
<section class="anecdotes"><div class="large"><div class="anecdotes-tete"><h2>Ce qu'on se raconte, de la vigne au cuvage.</h2><p class="chapo">On a posé des questions à toute la famille. Voilà ce qui revient, d'une année sur l'autre.</p></div><ul>
<li><h3>« Tête dans le cep ! »</h3><p>La consigne du matin. Il y a une variante, plus directe : « Je ne veux voir que des culs ! » Ça veut dire la même chose : on se baisse et on coupe.</p></li>
<li><h3>Le casse-croûte de 10 heures</h3><p>En haut du premier rang. Saucisson, fromage, un verre de rouge, et du chocolat. Certaines années, une compote de pêches de vigne.</p></li>
<li><h3>La salade de patates de Mano</h3><p>Tout le monde la cite. La recette est un secret. On sait seulement qu'il y a des pommes de terre, des œufs durs, du cervelas et de la mayonnaise. Le reste, demandez à Mano.</p></li>
<li><h3>Celle qui ne vendange pas</h3><p>Steph, elle, reste en cuisine : viande en sauce, couscous, gratins, et toujours la salade. Elle dit que sa main sent l'oignon pendant plusieurs jours.</p></li>
<li><h3>Une maison ouverte</h3><p>Pendant les vendanges, la maison devient une auberge espagnole. On entre sans frapper, et il y a toujours un nouvel invité qui arrive par le cuvage.</p></li>
<li><h3>La grange</h3><p>Le flipper, et le jeu de la grenouille avec ses palets en fer. Les enfants y passaient des après-midis entiers.</p></li>
<li><h3>Le canapé du cuvage</h3><p>En haut, les enfants regardaient les dessins animés. En bas, Maurice chantait, et tout le monde reprenait. Chaque année, la chanson des sulfateurs.</p></li>
<li><h3>Les grappes qui volent</h3><p>Petits, on se jetait des grappes dessus. Aujourd'hui, c'est interdit. Officiellement.</p></li>
<li><h3>Un rang, c'était trop</h3><p>« Un rang et ça nous soûlait. Aujourd'hui c'est trop court, on en voudrait plus. » Mathilde a fait ses premières vendanges à neuf mois. Elle n'en a pas raté beaucoup depuis.</p></li>
<li><h3>Le paradis</h3><p>Le jus qui coule du pressoir, encore doux. On le goûte, et on recommence.</p></li>
</ul></div></section>


<section class="hfilm" id="histoire" style="height:{len(frise)*70+100}vh"><div class="h-colle">
<div class="h-photos">{''.join(f'<figure class="h-ph {(b[2] if len(b)>2 else "")}" data-i="{k}">{img(b[0],b[1],"(max-width:760px) 100vw, 55vw")}</figure>' for k,(a,t,b,c) in enumerate(frise))}</div>
<div class="large h-cadre"><div class="h-texte"><h2>Depuis le début.</h2><p class="frise-annee h-annee" aria-hidden="true"><span>{frise[0][0]}</span></p>
<ol class="h-chap">{''.join(f'<li data-i="{k}"><h3><span class="h-an">{a}. </span>{t}</h3><p>{c}</p></li>' for k,(a,t,b,c) in enumerate(frise))}</ol></div></div>
<nav class="large h-nav" aria-label="Les dates de l’histoire"><div class="h-barre"><span></span></div><ol>{''.join(f'<li><button type="button" data-i="{k}">{a}</button></li>' for k,(a,t,b,c) in enumerate(frise))}</ol></nav>
</div></section>

<figure class="pleine four">{img('four-pains','Le four à bois allumé : des saucissons briochés bien dorés devant, une pizza, une grande marmite et des plats au fond')}</figure>
<section class="table" id="table"><div class="large"><h2>À nous tous, on fait un repas complet.</h2><p class="chapo">Chacun a pris sa part. Il ne manque qu'une grande table.</p>{menu(True)}</div></section>
""")

saisons=[('hiver','L’hiver','La taille, le froid, les rangs nus.','Les vignes nues sous un ciel bleu d’hiver'),('coquelicots','Le printemps','Les coquelicots reviennent, Mano est contente.','Des coquelicots rouges dans l’herbe'),('ete','L’été','Les grains sont verts. On attend.','Une grappe encore verte tenue dans la main'),('grappe','Septembre','Elles sont mûres. Tout le monde arrive.','Une belle grappe mûre sur son cep'),('automne-bouteille','L’automne','Les feuilles virent, le Nouveau est en bouteille.','Une bouteille de Nouveau posée sur un piquet, au milieu des vignes rousses')]
import math as _m
_rows=[5,6,6,5,5,4,3,2,1]; _B=[]; _y=112
for _k,_n in enumerate(_rows):
    _x0=150-(_n-1)*13+(5 if _k%2 else -3)
    for _i in range(_n): _B.append((round(_x0+_i*26+_m.sin(_k*1.7+_i)*2,1),round(_y+_m.cos(_i*2.1+_k)*2,1)))
    _y+=23
_leaf="M0 0C-20 -10 -48 -6 -60 -28C-44 -30 -40 -44 -52 -62C-30 -58 -22 -70 -20 -90C-8 -74 8 -74 20 -90C22 -70 30 -58 52 -62C40 -44 44 -30 60 -28C48 -6 20 -10 0 0Z"
GRAPPE=('<svg class="g-svg" viewBox="0 0 300 330" aria-hidden="true">'
 '<path class="g-vrille" d="M150 52c30-8 52 6 50 24s-22 18-24 6 12-14 18-4" fill="none" stroke-width="3.5" stroke-linecap="round"/>'
 f'<g class="g-feuille" transform="translate(146 64) rotate(-38)"><g class="g-f"><path d="{_leaf}"/><path class="g-nerv" d="M0 0L0 -78M0 0L-48 -24M0 0L48 -24M0 -20L-34 -52M0 -20L34 -52" fill="none" stroke-width="2"/></g></g>'
 '<path class="g-tige" d="M152 8C146 30 156 50 150 104" fill="none" stroke-width="7" stroke-linecap="round"/>'
 '<defs><radialGradient id="g-ombre" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".38"/></radialGradient></defs><g class="g-grains">'+''.join(f'<g transform="translate({x} {y})"><g class="g-b"><circle r="14"/><circle r="14" fill="url(#g-ombre)"/></g></g>' for x,y in _B)+'</g></svg>')
saisons2=[('hiver','L’hiver','La taille, le froid, les rangs nus.','Le bourgeon dort sous l’écorce.','Les vignes nues sous un ciel bleu d’hiver'),
('coquelicots','Le printemps','Les coquelicots reviennent, Mano est contente.','La fleur de vigne, minuscule, presque invisible.','Des coquelicots rouges dans l’herbe'),
('ete','L’été','Les grains sont verts. On attend.','Les grains grossissent, verts et durs.','Une grappe encore verte tenue dans la main'),
('vendange-ciel','Septembre','Elles sont mûres. Tout le monde arrive.','Ils virent au violet, un par un. On coupe.','La parcelle vue du ciel, avec les vendangeurs dans les rangs'),
('automne','L’automne','Les feuilles virent, le Nouveau est en bouteille.','La feuille rougit à son tour. La boucle est bouclée.','Les vignes dorées et rousses en automne')]
SAISONS=('<section class="saisons" aria-label="Une année dans les vignes"><div class="s-colle">'
 '<div class="s-photos">'+''.join(f'<div class="s-photo">{img(a,e,"100vw")}</div>' for a,b,c,d,e in saisons2)+'</div><div class="s-voile"></div>'
 '<div class="large s-cadre"><h2>Une année dans les vignes.</h2><ol class="s-textes">'+''.join(f'<li><h3>{b}</h3><p class="s-phrase">{c}</p><p class="s-grain">{d}</p></li>' for a,b,c,d,e in saisons2)+'</ol></div>'
 '<div class="g-place">'+GRAPPE+'</div>'
 '<nav class="s-nav large" aria-label="Saisons"><div class="s-barre"><span></span></div><ol>'+''.join(f'<li><button type="button" data-i="{k}">{b}</button></li>' for k,(a,b,c,d,e) in enumerate(saisons2))+'</ol></nav>'
 '</div></section>')

P['le-lieu']=('Le lieu','Nos parcelles de gamay autour de Pommiers, dans le Beaujolais, et le cuvage Charrin aux Bonnetières.',f"""
<section class="large tete"><h1>Quelques parcelles autour de Pommiers.</h1><p class="chapo">Entre la vallée d'Anse et le village. D'un côté la Saône, de l'autre les monts du Beaujolais.</p></section>
<figure class="pleine">{img('plateau','Les vignes vues du ciel, une petite route, un tracteur rouge, le village et les monts au fond')}<figcaption class="large">Le point rouge sur la route, c'est la vendange qui rentre.</figcaption></figure>

<section class="situer"><div class="large">{SITUER}<div><h2>On est tout en bas.</h2><p class="chapo">Le Beaujolais s'étire sur une cinquantaine de kilomètres, de Mâcon jusqu'aux portes de Lyon.</p>
<p>En haut, le granit et les crus : Fleurie, Morgon, Juliénas et les autres. En bas, le calcaire couleur de miel, celui des maisons du coin. C'est lui qui a donné leur nom aux Pierres Dorées.</p><p>Pommiers est là, au-dessus de la Saône, entre Villefranche et Anse. Sur l'étiquette, l'appellation dit « Beaujolais », tout court. Ça nous va très bien.</p>
<p><a class="lien" href="nous-trouver.html">Voir la carte de près</a></p><p class="credit">Dessinée d'après la carte des Terroirs du Beaujolais, Sigales, 2017.</p></div></div></section>

<section class="large vignes"><div><h2>Pas une vigne, des vignes.</h2>{img('parcelle','Le bout d’une parcelle vu du ciel, avec des caisses rouges pleines posées au bord du chemin','(max-width:760px) 100vw, 45vw')}</div><div><p>Ce serait plus simple à raconter avec un seul grand champ. En vrai, ce sont plusieurs parcelles. Entre deux, on remonte sur la remorque.</p><p>Celle qu'on connaît le mieux s'appelle La Gonthière, à quelques minutes de la maison. Elle est plantée depuis 1950. Au fil des ans, la moitié des ceps ont laissé la place à des jeunes, et les deux âges poussent côte à côte.</p><p>Les jeunes donnent des grains juteux et fruités. Les vieux, des grains plus petits, plus sucrés, avec plus de tanins. Que du gamay, des deux côtés.</p><dl><div><dt>Sol</dt><dd>Léger : silice, limon, argile</dd></div><div><dt>Pente</dt><dd>3 %, tournée vers l'est</dd></div></dl><p style="margin-top:26px">{todo('Le nom des autres parcelles, et leur petite histoire')}</p></div></section>
<figure class="pleine large-vue">{img('rangs-large','Vue panoramique des rangs de vigne, avec les vendangeurs au milieu')}</figure>

<section class="galerie">{img('panorama','Les parcelles et le hameau vus de haut','60vw','g1')}{img('remorque-caisses','Les caisses pleines alignées sur la remorque, vues du ciel','33vw','g2')}{img('caisses-rang','Des caisses de vendange rouges posées au milieu d’un rang de vigne','33vw','g3')}{img('soir','Les vignes rousses au coucher du soleil','33vw','g4')}{img('portail','La vallée vue à travers un portail en fer','33vw','g5')}</section>

{SAISONS}

<section class="lieux" id="cuvage"><div class="large"><div class="lieux-tete"><h2>Le cuvage, la cave et le four à pain.</h2><p class="chapo">Trois endroits, trois ambiances. Le premier fait du bruit, le deuxième n'en fait pas, et le troisième sent bon.</p><p>Tous les trois sont aux Bonnetières, le hameau de la maison familiale. Les vignes sont un peu plus loin : c'est pour ça qu'on charge la remorque.</p></div>
<article>{img('cuvage','Le tri de la vendange au cuvage, sous les guirlandes de fanions','(max-width:900px) 100vw, 33vw')}<h3>Le cuvage, là où le vin se fait.</h3>
<p>En septembre, les caisses rouges descendent de la remorque et s'empilent à l'entrée. On trie à plusieurs, les mains dans le raisin, sous les guirlandes de fanions. Puis tout part dans les cuves en inox, et quelques jours plus tard, on presse.</p><p>Ça colle, ça tache, ça parle fort. Et à la fin, il faut tout laver au jet.</p>
<dl><div><dt>Sa saison</dt><dd>Septembre, et vite</dd></div><div><dt>À éviter</dt><dd>La chemise blanche</dd></div></dl></article>
<article>{img('futs','La cave voûtée, avec ses tonneaux et ses petites cuves','(max-width:900px) 100vw, 33vw')}<h3>La cave, là où il attend.</h3>
<p>Une voûte en pierre, du gravier au sol, de gros tonneaux aux bords rouges. Il y fait frais et sombre, et le vin n'en demande pas plus. C'est là qu'il est élevé six mois en barrique, sans que personne ne le dérange. Enfin, presque.</p><p>Parce que c'est aussi là qu'on goûte, autour d'un tonneau debout qui sert de table. Et c'est là que Mano lève son verre, à la fin de notre film.</p>
<dl><div><dt>Sa saison</dt><dd>L'hiver, sans bouger</dd></div><div><dt>À éviter</dt><dd>Être pressé</dd></div></dl></article>
<article>{img('four-arche','Le four à pain en pierre, son arche noircie et un grand feu de bois','(max-width:900px) 100vw, 33vw')}<h3>Le four à pain, là où on se retrouve.</h3>
<p>Une arche en pierre, noircie par tous les feux d'avant. On charge le bois, on attend que ça chauffe, et tout y passe : le pain, les pizzas, les saucissons briochés, la grande marmite, les plats que chacun a apportés.</p><p>C'est là que commencent toutes les discussions. On se serre devant le feu, un verre de vin à la main, et on regarde le pain grandir à la lueur des braises. Il sera prêt quand il sera prêt. Personne n'est pressé.</p>
<dl><div><dt>Sa saison</dt><dd>Dès qu'on est nombreux</dd></div><div><dt>À éviter</dt><dd>Avoir déjà mangé</dd></div></dl></article></div></section>

<section class="reunis" id="beaujolais-nouveau">{img('four-pains','Le four à bois allumé : des saucissons briochés bien dorés devant, une pizza, une grande marmite et des plats au fond','(max-width:900px) 100vw, 50vw')}<div class="reunis-texte"><h2>Et pour le Beaujolais Nouveau, les trois se réunissent.</h2>
<p class="chapo">Le vin sort du cuvage, on le goûte à la cave, et le four chauffe à vingt secondes de là.</p><p>Il y a les familles, les amis, les amateurs de vin, et ceux qui sont venus avec quelqu'un. On déguste, on discute, on surveille la cuisson. À la fin, tout le monde se connaît.</p>
<ul><li><span>Le Nouveau</span><b data-date="jeudi">Le 3<sup>e</sup> jeudi de novembre</b></li><li><span>Les portes ouvertes</span><b data-date="weekend">Le 3<sup>e</sup> week-end de novembre</b></li></ul>
<p class="actions"><a class="bouton clair" href="nous-trouver.html">Venir ce jour-là</a><a class="lien" href="agenda.html">Voir toute l'année</a></p></div></section>
""")

etapes=[('couper','On coupe','À la main, grappe par grappe, avec la famille et les amis.','Une vendangeuse accroupie coupe une grappe au-dessus de son seau'),
('vider','On vide les seaux','Du seau à la caisse, de la caisse à la remorque.','Un seau de raisin renversé dans une caisse rouge'),
('remorque-caisses','On charge la remorque','Neuf caisses pleines, cette fois-là. Le tracteur les ramène au cuvage.','La remorque vue du ciel, avec neuf caisses rouges pleines de raisin'),
('trier','On trie','Au cuvage, les mains dans les caisses, tous autour.','Deux personnes trient les grappes au cuvage'),
('cuver','On met en cuve','Des grappes entières, et très peu de jus.','Le raisin versé dans la cuve en inox'),
('densimetre','On mesure','Un densimètre dans le jus. Plus il flotte haut, plus il y a de sucre.','Un densimètre flotte dans une éprouvette de jus de raisin rose'),
('bouteilles','On met en bouteille','Environ deux mille fois.','Des bouteilles sur la chaîne de mise en bouteille'),
('stockage','On les couche','Capsulées, mais encore sans étiquette. Elles attendent leur tour.','Des rangées de bouteilles couchées, capsule jaune et sans étiquette'),
('etiquettes','On colle les étiquettes','Sur une petite machine, au cuvage. Toutes passent entre nos mains.','Le rouleau d’étiquettes à fleurs sur l’étiqueteuse'),
('cartons','On les met en carton',"Des piles de cartons « Fragile », marqués Beaujolais, Les Vins de Mano. Toute l'année tient dans une pièce.",'Des piles de cartons blancs marqués Fragile, Beaujolais, Les Vins de Mano'),
('table','On les ouvre ensemble',"On vide la bouteille, cette fois dans les verres. Et l'année d'après, on recommence.",'Famille et amis autour d’une table dehors, verres et bouteilles, les vignes derrière')]
_crows=[5,6,5,4,3,2,1]; _CB=[]; _cy=58
for _k,_n in enumerate(_crows):
    _cx0=150-(_n-1)*11+(4 if _k%2 else -2)
    for _i in range(_n): _CB.append((round(_cx0+_i*22,1),_cy))
    _cy+=19
_bout="M138 232h24v52c0 18 33 30 33 62v58q0 8-8 8h-74q-8 0-8-8v-58c0-32 33-44 33-62z"
CHEMIN_SVG=('<svg class="c-svg" viewBox="0 0 300 430" aria-hidden="true"><defs><clipPath id="c-clip"><path d="'+_bout+'"/></clipPath>'
 '<radialGradient id="c-ombre" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".38"/></radialGradient></defs>'
 '<g class="c-tige"><path d="M152 10C146 26 156 40 150 60" fill="none" stroke="#7A5A3C" stroke-width="6" stroke-linecap="round"/></g>'
 '<g class="c-grains">'+''.join(f'<g class="c-b" data-x="{x}" data-y="{y}" transform="translate({x} {y})"><circle r="11" fill="#4a1f52"/><circle r="11" fill="url(#c-ombre)"/></g>' for x,y in _CB)+'</g>'
 '<g class="c-bouteille"><path d="'+_bout+'" fill="rgba(255,255,255,.1)"/>'
 '<g clip-path="url(#c-clip)"><rect class="c-vin" x="90" y="412" width="120" height="200" fill="#5a1a5e"/>'
 '<g class="c-densi"><rect x="146" y="300" width="8" height="70" rx="4" fill="#f4eee6"/><ellipse cx="150" cy="378" rx="9" ry="14" fill="#f4eee6"/></g></g>'
 '<path d="'+_bout+'" fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="3"/>'
 '<path d="M118 352v44" stroke="#fff" stroke-opacity=".35" stroke-width="5" stroke-linecap="round"/>'
 '<rect class="c-capsule" x="136" y="224" width="28" height="34" rx="3" fill="#6C3579"/>'
 '<g class="c-etiq"><rect x="114" y="340" width="72" height="56" rx="3" fill="#FBF8F2"/><circle cx="150" cy="358" r="8" fill="#E8403F"/><circle cx="146" cy="355" r="5" fill="#ef5a55"/><circle cx="150" cy="358" r="2.6" fill="#2a1430"/>'
 '<text x="150" y="386" text-anchor="middle" font-family="Lora,serif" font-style="italic" font-weight="600" font-size="13" fill="#6C3579">Mano</text></g></g>''<g class="c-carton"><rect x="96" y="292" width="108" height="124" rx="3" fill="#f4f1ec" stroke="#cfc8bf" stroke-width="2"/><path d="M96 292l12-14h84l12 14" fill="#e7e2da" stroke="#cfc8bf" stroke-width="2"/><text x="150" y="340" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="17" fill="#231A28">FRAGILE</text><rect x="122" y="352" width="56" height="30" fill="#fff" stroke="#ddd"/><text x="150" y="364" text-anchor="middle" font-family="Arial,sans-serif" font-size="6.5" fill="#444">BEAUJOLAIS</text><text x="150" y="374" text-anchor="middle" font-family="Arial,sans-serif" font-size="6.5" fill="#444">Les Vins de Mano</text></g>''<g class="c-verre"><defs><clipPath id="c-bol"><path d="M226 360q0 34 20 38q20-4 20-38z"/></clipPath></defs><rect class="c-vin2" x="220" y="400" width="52" height="50" fill="#5a1a5e" clip-path="url(#c-bol)"/><path d="M226 360q0 34 20 38q20-4 20-38z" fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="2.5"/><path d="M246 398v24M232 424h28" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/></g></svg>')
_courts=['Couper','Vider','Charger','Trier','Cuver','Mesurer','Embouteiller','Coucher','Étiqueter','Emballer','Déguster']
CHEMIN=('<section class="saisons chemin" aria-label="De la grappe à l’étiquette"><div class="s-colle">'
 '<div class="s-photos">'+''.join(f'<div class="s-photo">{img(a,d,"100vw")}</div>' for a,b,c,d in etapes)+'</div><div class="s-voile"></div>'
 '<div class="large s-cadre"><h2>De la grappe à l\'étiquette.</h2><ol class="s-textes">'+''.join(f'<li><h3>{b}</h3><p class="s-phrase">{c}</p></li>' for a,b,c,d in etapes)+'</ol></div>'
 '<div class="g-place c-place">'+CHEMIN_SVG+'</div>'
 '<nav class="s-nav large" aria-label="Étapes"><div class="s-barre"><span></span></div><ol>'+''.join(f'<li><button type="button" data-i="{k}">{n}</button></li>' for k,n in enumerate(_courts))+'</ol></nav>'
 '</div></section>')

P['le-vin']=('Le vin','Un Beaujolais Nouveau et un beaujolais élevé en fût : comment la famille de Mano fait son vin, de la grappe à l’étiquette.',f"""
<section class="large tete avec-photo"><div><h1>Et le vin, dans tout ça.</h1><p class="chapo">Du gamay et rien d'autre, coupé à la main. Une vendange, et deux façons de s'en servir : en boire une partie tout de suite, faire patienter l'autre.</p></div>{img('grappe','Une grappe de gamay mûre sous ses feuilles','(max-width:760px) 100vw, 45vw',eager=True)}</section>
<section class="vin" id="nouveau"><div class="large">{img('bouteille-nouveau','La bouteille de Beaujolais Nouveau 2026 et un verre, sur un tonneau de la cave','(max-width:760px) 100vw, 50vw')}
<div class="vin-texte"><h2>Le Nouveau</h2>
<p class="chapo">Vendangé à la fin de l'été, ouvert au troisième jeudi de novembre. C'est le premier verre de l'année.</p><p>Il ne cherche pas à impressionner. Il raconte l'été qu'on vient de passer, avec du fruit et de la fraîcheur. En 2020, sur sa fiche, on l'a appelé « le vin des copains ». On n'a pas trouvé mieux depuis.</p>
</div></div><div class="large fiche"><h3>Sa carte d'identité</h3><dl><div><dt>La vigne</dt><dd>Du gamay, au lieu-dit La Gonthière, à Pommiers, à 342 mètres d'altitude. Plantée en 1950, replantée pour moitié depuis : vieux et jeunes ceps s'équilibrent. Sol silico-limono-argileux, exposé à l'est.</dd></div><div><dt>La vendange</dt><dd>À la main, en famille et entre amis, fin août ou début septembre.</dd></div><div><dt>La vinification</dt><dd>En primeur : grappes entières, macération semi-carbonique courte, six jours au plus. Jus de tire et jus de presse sont assemblés, puis mis en bouteille dès l'automne.</dd></div><div><dt>La dégustation</dt><dd>Robe soutenue aux reflets violets. Nez de cerise, de cassis et de framboise. Bouche ronde et souple, toute en fruit.</dd></div><div><dt>Le service</dt><dd>Légèrement rafraîchi, autour de 12 °C. À boire jeune, sur son fruit. Certains millésimes, comme 2020, peuvent attendre un peu.</dd></div><div><dt>Le degré</dt><dd>Il change avec les années : autour de 13 % vol., précisé sur l'étiquette.</dd></div></dl></div></section>

<section class="vin fut" id="fut"><div class="large">{img('bouteille-fut','La bouteille de beaujolais élevé en fût 2025, sur un tonneau de la cave','(max-width:760px) 100vw, 50vw')}
<div class="vin-texte"><h2>Le fût de chêne</h2>
<p class="chapo">C'est le vin de l'anniversaire, celui des 70 ans de Mano, en 2005.</p><p>On ne garde que le jus de presse, le cœur de la vendange, et on le confie au chêne pendant que Jean-Michel taille la vigne. Au printemps, ce n'est plus le même vin. Il attend quelques mois à la cave avant d'être vendu. Ensuite, oubliez-le quelques années : il y gagne.</p>
</div></div><div class="large fiche"><h3>Sa carte d'identité</h3><dl><div><dt>La vigne</dt><dd>La même vendange que le Nouveau : du gamay de Pommiers, coupé à la main.</dd></div><div><dt>La vinification</dt><dd>Le jus de presse seul, le plus coloré et le plus concentré. Il termine sa fermentation en barrique.</dd></div><div><dt>L'élevage</dt><dd>Six mois en barrique de chêne, chauffe moyenne, à la cave.</dd></div><div><dt>La dégustation</dt><dd>Robe profonde. Nez vanillé, délicatement boisé. Bouche ronde et structurée, sur les fruits rouges et le sous-bois.</dd></div><div><dt>Le service</dt><dd>Autour de 14 °C, la température de la cave. Ouvrez-le un peu avant de passer à table. Il se garde plusieurs années, et c'est même conseillé : dans la famille, on a ouvert un 2009 en 2023.</dd></div><div><dt>Le degré</dt><dd>Il change avec les années : autour de 13 % vol., précisé sur l'étiquette.</dd></div></dl></div></section>

{CHEMIN}

<figure class="pleine">{img('caisse-pleine','Une caisse rouge pleine de raisin, au bout d’un rang')}</figure>
<section class="barrique"><div class="large"><div><h2>L'élevage en fût de chêne.</h2><p class="chapo">Six mois en barrique, dans la fraîcheur de la cave. C'est ce temps-là qui change tout.</p>
<p>Le chêne est un bois légèrement poreux. Il laisse passer très peu d'oxygène, juste assez pour assouplir les tanins et arrondir la bouche. Il apporte aussi ses propres arômes : un boisé discret, des notes de vanille.</p>
<p>Tout est une question d'équilibre. Le bois doit accompagner le fruit du gamay, jamais le couvrir.</p>
<dl><div><dt>Contenant</dt><dd>Barrique de chêne</dd></div><div><dt>Chauffe</dt><dd>Moyenne : l'intérieur du fût est toasté à la flamme, ce qui développe les notes vanillées</dd></div><div><dt>Élevage</dt><dd>Six mois, de l'automne au printemps</dd></div></dl></div>
<figure>{img('barrique','Une barrique de chêne marquée Darnajou, moyenne, 2013, devant un mur de pierre','(max-width:760px) 100vw, 50vw')}<figcaption>Une de nos barriques, signée par la tonnellerie Darnajou, chauffe moyenne, 2013.</figcaption></figure></div></section>

<section class="large atable" id="a-table"><div class="atable-tete"><h2>À table.</h2><p class="chapo">Chacun a son moment. Le premier ouvre l'appétit, le second attend le plat.</p></div>
<article><h3>Avec le Nouveau</h3><p>Pensez mâchon : une rosette, une terrine, un saucisson brioché qui sort du four, un chèvre pas trop sec. Sa fraîcheur allège la charcuterie, et son fruit fait le reste.</p><p>Il est parfait à l'apéritif. Une heure dans le bas du réfrigérateur suffit, pas plus : trop froid, il se tait.</p></article>
<article><h3>Avec le fût de chêne</h3><p>Il aime ce qui a pris son temps : une volaille rôtie, une joue de bœuf, un coq au vin, une poêlée de champignons. Ses tanins fondus tiennent tête à la sauce, et ses notes boisées répondent au rôti.</p><p>Au fromage, un comté ou une tomme un peu affinée.</p></article>
<article><h3>Avec les deux</h3><p>Le saucisson au gène. Il cuit longuement dans le raisin pressé, il prend le goût du vin, et il met tout le monde d'accord.</p><p>Des pommes de terre à côté, et c'est tout.</p></article></section>

<section class="lexique"><div class="large"><h2>Pour parler comme au cuvage.</h2><dl><div><dt>Le gamay</dt><dd>Le cépage du Beaujolais. Peau noire, jus blanc : c'est la macération qui donne la couleur.</dd></div><div><dt>Le primeur</dt><dd>Un vin mis en vente l'année même de sa récolte. Le Beaujolais Nouveau en est un.</dd></div><div><dt>La macération semi-carbonique</dt><dd>Les grappes entrent entières en cuve. Celles du fond s'écrasent, celles du dessus commencent à fermenter de l'intérieur. C'est de là que vient ce fruit si franc.</dd></div><div><dt>Le paradis</dt><dd>Le jus qui coule du pressoir, encore doux. On le goûte, évidemment.</dd></div><div><dt>Le gène</dt><dd>Ce qui reste du raisin une fois pressé. Ici, on y cuit le saucisson.</dd></div><div><dt>Les tanins</dt><dd>Ce qui accroche un peu la langue. Le bois et le temps les assouplissent.</dd></div><div><dt>La robe, le nez, la bouche</dt><dd>La couleur, les odeurs, le goût. Toujours dans cet ordre.</dd></div><div><dt>Le mâchon</dt><dd>Le casse-croûte lyonnais : de la charcuterie et un verre de beaujolais. Servi le matin, oui.</dd></div></dl></div></section>

<section class="large noms"><h2>Ils ont eu d'autres noms.</h2><div><p class="chapo">Au début, le Nouveau s'appelait le Fruit du beaujolais, et la cuvée en fût de chêne, la Fleur du beaujolais.</p><p>Le Fruit se boit tout de suite. La Fleur, on l'a faite pour les 70 ans de Mano. Les noms ont disparu des étiquettes. Les fleurs, elles, sont restées.</p></div></section>
<section class="large etiquettes"><h2>Vingt ans d'étiquettes.</h2><p class="chapo">Des tonneaux, puis des fleurs.</p><ul>
<li><img src="img/etiquette-2007.webp" width="729" height="900" loading="lazy" alt="Étiquette Beaujolais 2007, trois tonneaux gravés sous une voûte, mis en bouteille à la propriété Charrin, Les Bonnetières, Pommiers"><h3>Longtemps</h3><p>L'étiquette classique : trois tonneaux, un filet doré, et l'adresse de la famille, Les Bonnetières, à Pommiers. Elle a habillé les bouteilles pendant des années, celle-ci date de 2007.</p></li>
<li><img src="img/etiquette-2005.webp" width="1024" height="768" loading="lazy" alt="Étiquette 2005 avec quatre anthuriums"><h3>2005</h3><p>Quatre anthuriums, et « cuvée mano » écrit en petit.</p></li>
<li><img src="img/etiquette-actuelle.webp" width="695" height="876" loading="lazy" alt="Étiquette actuelle, échinacées à l’aquarelle et lettres manuscrites"><h3>Aujourd'hui</h3><p>Les aquarelles arrivent : échinacées pour le Nouveau, coquelicots pour le fût de chêne. {todo('Qui les a peintes ?')}</p></li>
<li><img src="img/etiquette-demain.webp" width="695" height="885" loading="lazy" alt="Nouvelle étiquette, coquelicots à l’aquarelle et nouveau logo"><h3>Demain</h3><p>Les mêmes aquarelles. Seules les lettres changent.</p></li></ul></section>

<section class="large medaille"><p>Pour en avoir, le plus simple est de passer au cuvage, ou de nous écrire.</p><p><a class="bouton" href="nous-trouver.html">Demander des bouteilles</a></p></section>
""")

P['agenda']=("L'agenda",'Taille, coquelicots, vendanges, Beaujolais Nouveau et portes ouvertes : l’année des Vins de Mano.',f"""
<section class="large tete"><h1>L'année de Mano.</h1><p class="chapo">Cinq moments. Deux se passent avec vous, un verre à la main.</p></section>
<section class="grand-jour"><div class="large"><div><h2>Le jeudi du Beaujolais Nouveau</h2><p class="date" data-date="jeudi">Le 3<sup>e</sup> jeudi de novembre</p><p>Partout, on débouche le Nouveau. Chez nous aussi. C'est le premier verre de l'année, et on ne le boit pas seul.</p></div>
<div><h2>Les portes ouvertes</h2><p class="date" data-date="weekend">Le 3<sup>e</sup> week-end de novembre</p><p>Le samedi et le dimanche, au cuvage Charrin, à partir de 14 h 30. On goûte, on discute, on reste un peu. Parents et amis bienvenus.</p><p><a class="bouton clair" href="nous-trouver.html">Venir au cuvage</a></p></div></div></section>
<section class="large four-agenda">{img('four-feu','Le four à pain en pierre, avec un grand feu de bois','(max-width:760px) 100vw, 55vw')}<div><h2>Et on allume le four.</h2><p class="chapo">Aux portes ouvertes, le four à pain chauffe au bois.</p><p>Il en sort du pain, des pizzas et des saucissons briochés. Chacun peut aussi apporter son plat à cuire. Le vin, on s'en occupe.</p><p>Parfois, il y a aussi de quoi regarder. En novembre 2006, on avait installé des sculptures et des peintures au cuvage.</p></div></section>
<ol class="large annee">
<li>{img('rangs-hiver','Les rangs taillés en hiver','(max-width:760px) 100vw, 50vw')}<div><b>L'hiver</b><h2>La taille</h2><p>Le travail le plus long et le moins photographié. Cep après cep, il faut choisir ce qu'on garde pour l'année d'après. Jean-Michel y passe une bonne partie de la saison, seul désormais.</p></div></li>
<li>{img('coquelicots','Des coquelicots rouges','(max-width:760px) 100vw, 50vw')}<div><b>Mai</b><h2>Les coquelicots</h2><p>Rien à faire, juste à regarder. C'est la fleur préférée de Mano, et elle revient sans qu'on lui demande.</p></div></li>
<li>{img('caisse-matin','Deux caisses pleines de raisin, le matin, avec la vallée au fond','(max-width:760px) 100vw, 50vw')}<div><b>Fin août, début septembre</b><h2>Les vendanges</h2><p>La date change chaque année : c'est le raisin qui décide. Toute la famille vient, les amis aussi. On coupe, on porte, on trie, et on mange bien.</p><p><a class="lien" href="nous-trouver.html">Donner un coup de main</a></p></div></li>
<li>{img('degustation','Des vendangeurs autour d’une table sous un arbre, face aux vignes','(max-width:760px) 100vw, 50vw')}<div><b>Novembre</b><h2>Le Nouveau</h2><p>Le jeudi, on goûte. Le week-end, on ouvre les portes. Le lundi, on range.</p></div></li></ol>
""")

P['nous-trouver']=('Nous trouver','Le cuvage Charrin, 342 chemin des Bonnetières à Pommiers. Carte, portes ouvertes et contact.',f"""
<section class="plongee" id="ou"><canvas id="plongee" data-cartes="img/terroirs img/chainon" role="img" aria-label="Plongée dans la carte du Beaujolais, de Mâcon à Lyon, puis Pommiers, puis le cuvage Charrin"></canvas>
<div class="plongee-texte"><h1>Où nous trouver ?</h1><ol>
<li><button type="button">Le Beaujolais</button><p>Entre Mâcon et Lyon, le long de la Saône.</p></li>
<li><button type="button">Les Pierres Dorées</button><p>Tout en bas, côté Lyon.</p></li>
<li><button type="button">Pommiers</button><p>Sur les hauteurs, entre Villefranche et Anse.</p></li>
<li><button type="button">Le cuvage Charrin</button><p>342 chemin des Bonnetières<br>69480 Pommiers</p></li></ol>
<p class="actions"><a class="bouton clair" href="{MAPS}" target="_blank" rel="noopener">Ouvrir dans Google Maps</a><button type="button" class="rejouer">Revoir le trajet</button></p></div></section>
<p class="large credit-carte">Cartes : Terroirs du Beaujolais, Sigales, 2017. Fond IGN. {todo("Demander l’autorisation avant la mise en ligne")}</p>
<section class="large plan">{CARTE}<div class="plan-texte"><h2>Par la route</h2><p>En venant de Lyon, prenez l'A6 vers le nord et sortez à Anse. Montez vers Pommiers, puis suivez la route de Lachassagne jusqu'au chemin des Bonnetières. Guettez le panneau « Cave Charrin ».</p></div></section>
<section class="large trouver"><div class="infos">
{img('panneau','Le panneau Cave Charrin au bord de la route, devant des caisses rouges','(max-width:900px) 100vw, 45vw')}
<h2>Les portes ouvertes</h2><p><strong data-date="weekend">Le 3<sup>e</sup> week-end de novembre</strong>, à partir de 14 h 30. Parents et amis bienvenus.</p>
<h2>Le reste de l'année</h2><p>Écrivez-nous avant de passer, on est peut-être dans les vignes.</p><p>{todo('Le téléphone et l’e-mail à afficher')}</p></div>
<form name="contact" method="POST" action="merci.html" data-netlify="true" netlify-honeypot="site-web"><h2>Un mot, et on vous répond</h2>
<input type="hidden" name="form-name" value="contact"><p class="cache"><label>Ne pas remplir <input name="site-web" tabindex="-1" autocomplete="off"></label></p>
<fieldset><legend>C'est pour</legend><label><input type="radio" name="sujet" id="s1" value="Des bouteilles" checked><span>Des bouteilles</span></label><label><input type="radio" name="sujet" id="s2" value="Venir goûter"><span>Venir goûter</span></label><label><input type="radio" name="sujet" id="s3" value="Aider aux vendanges"><span>Aider aux vendanges</span></label></fieldset>
<label for="nom">Votre nom</label><input id="nom" name="nom" autocomplete="name" required>
<label for="email">Votre e-mail</label><input id="email" name="email" type="email" autocomplete="email" required>
<label for="message">Votre message</label><textarea id="message" name="message" rows="5" required></textarea>
<button class="bouton">Envoyer le message</button><p class="retour" role="status"></p></form></section>
""")
EXTRA={'merci':('Message envoyé','', '<section class="large tete seul"><h1>C’est noté, merci.</h1><p class="chapo">On vous répond dès qu’on sort des vignes.</p><p><a class="bouton" href="index.html">Revenir à l’accueil</a></p></section>'),
'404':('Page introuvable','', '<section class="large tete seul"><h1>Il n’y a rien dans ce rang.</h1><p class="chapo">La page n’existe pas, ou plus.</p><p><a class="bouton" href="/index.html">Revenir à l’accueil</a></p></section>'),
'mentions-legales':('Mentions légales','',f'<section class="large tete seul"><h1>Mentions légales</h1><h2>Éditeur</h2><p>{todo("Nom ou raison sociale, SIRET, adresse, responsable de publication")}</p><h2>Hébergeur</h2><p>Netlify, Inc., San Francisco, États-Unis, netlify.com</p><h2>Vos données</h2><p>Le formulaire de contact sert uniquement à vous répondre. Le site ne dépose aucun cookie publicitaire et n’utilise aucun outil de mesure d’audience.</p><h2>Photos et aquarelles</h2><p>Photo des coquelicots : Mario Beducci, Unsplash. {todo("Nom de l’aquarelliste et accord d’utilisation")}</p></section>')}

NAV=[('la-famille','La famille'),('le-lieu','Le lieu'),('le-vin','Le vin'),('agenda',"L'agenda"),('nous-trouver','Nous trouver')]
def head(cur): return f'''<a class="saut" href="#contenu">Aller au contenu</a>
<header class="entete"><div class="large"><a class="marque" href="index.html"><img src="img/logo.svg" width="247" height="92" alt="Les Vins de Mano, accueil"></a>
<button type="button" class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Navigation principale">{''.join(f'<a href="{a}.html"'+(' aria-current="page"' if a==cur else '')+f'>{b}</a>' for a,b in NAV)}<a class="langue" href="@LANGUE@" hreflang="en" lang="en">English</a></nav></div>
<nav class="ariane" aria-label="Fil d'Ariane" data-k="{cur}"><ol class="large"><li><a href="index.html">Accueil</a></li><li class="a-page" aria-current="page">@PAGE@</li><li class="a-sec" hidden></li></ol></nav></header>'''
FOOT=f'''<footer><div class="large"><img src="img/logo-complet-blanc.svg" width="247" height="96" alt="Les Vins de Mano, Pommiers, Beaujolais" loading="lazy">
<p>Familles Charrin, Thollet et Depondt<br>342 chemin des Bonnetières, 69480 Pommiers</p>
<nav aria-label="Pied de page">{''.join(f'<a href="{a}.html">{b}</a>' for a,b in NAV)}<a href="https://www.facebook.com/lesvinsdemano" target="_blank" rel="noopener">Facebook</a><a href="mentions-legales.html">Mentions légales</a></nav>
<p class="evin">L'abus d'alcool est dangereux pour la santé, à consommer avec modération.</p></div></footer>'''
N='\u00a0'
def typo(h):
    out=[]
    for part in re.split(r'(<[^>]+>)',h):
        if not part.startswith('<'):
            part=part.replace("'","’").replace('« ','«'+N).replace(' »',N+'»'); part=re.sub(r' ([:?!;%])',N+r'\1',part); part=part.replace('2 000','2'+N+'000').replace('14 h 30','14'+N+'h'+N+'30')
        out.append(part)
    return ''.join(out)
def page(k,t,d,b):
    title=t if k=='index' else f'{t} · Les Vins de Mano'; url=DOM+('/' if k=='index' else '/'+k)
    r='/' if k=='404' else ''
    h=f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>{f'<meta name="description" content="{d}">' if d else ''}
<meta name="robots" content="noindex"><!-- MAQUETTE : retirer cette ligne à la mise en ligne -->
<link rel="canonical" href="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{d}"><meta property="og:image" content="{DOM}/img/partage.jpg"><meta property="og:locale" content="fr_FR"><meta name="theme-color" content="#6C3579">
<link rel="icon" href="{r}img/favicon.svg" type="image/svg+xml"><link rel="preload" href="{r}fonts/lora-latin-wght-italic.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{r}style.css"></head>
<body>
{head(k)}
<main id="contenu">{b}</main>
{FOOT}
<script src="{r}site.js"></script></body></html>'''
    h=h.replace('@PAGE@',t)
    if k=='404': h=re.sub(r'(src|href)="(img/|[a-z-]+\.html)',r'\1="/\2',h)
    return typo(h)
EN={'index':'index','la-famille':'family','le-lieu':'place','le-vin':'wine','agenda':'year','nous-trouver':'find-us','merci':'thank-you','404':'404','mentions-legales':'legal'}
TR=json.load(open('traductions.json')); MANQUE=set()
def traduire(h):
    """Traduit une page déjà composée : textes, textes alternatifs, libellés. Les phrases sont dans traductions.json."""
    def t(x):
        k=re.sub(r'\s+',' ',x).strip()
        if not re.search('[A-Za-zÀ-ÿ]',k): return x
        if k not in TR: MANQUE.add(k); return x
        av=x[:len(x)-len(x.lstrip(' \n'))]; ap=x[len(x.rstrip(' \n')):]
        return av+TR[k]+ap
    out=[]
    for p in re.split(r'(<!--.*?-->|<[^>]+>)',h,flags=re.S):
        if p.startswith('<!--'): pass
        elif p.startswith('<'): p=re.sub(r'((?:alt|aria-label|name="description" content)=")([^"]+)"',lambda m:m.group(1)+t(m.group(2))+'"',p)
        else: p=t(p)
        out.append(p)
    return ''.join(out)
def adresse(k,en=False): return DOM+('/en' if en else '')+('/' if k=='index' else '/'+(EN[k] if en else k))
os.makedirs(S+'en',exist_ok=True)
for k,(t,d,b) in {**P,**EXTRA}.items():
    h=page(k,t,d,b); hl='' if k in('404','merci') else f'<link rel="alternate" hreflang="fr" href="{adresse(k)}"><link rel="alternate" hreflang="en" href="{adresse(k,True)}">'
    h=h.replace('<link rel="icon"',hl+'<link rel="icon"',1)
    open(S+k+'.html','w').write(h.replace('@LANGUE@',('/' if k=='404' else '')+'en/'+EN[k]+'.html'))
    g=traduire(h).replace('<html lang="fr">','<html lang="en">').replace('fr_FR','en_US').replace('hreflang="en" lang="en">English','hreflang="fr" lang="fr">Français')
    g=re.sub(r'(<title>|og:title" content=")([^"<]+)',lambda m:m.group(1)+TR.get(re.sub(r'\s+',' ',m.group(2)),m.group(2)),g)
    g=re.sub(r'(og:description" content=")([^"]+)',lambda m:m.group(1)+TR.get(re.sub(r'\s+',' ',m.group(2)),m.group(2)),g)
    g=g.replace(f'rel="canonical" href="{adresse(k)}"',f'rel="canonical" href="{adresse(k,True)}"')
    rac='/' if k=='404' else '../'
    g=re.sub(r'(?<=[" ])/?((?:img|fonts|video)/[\w.-]+)',rac+r'\1',g); g=re.sub(r'(href|src)="/?(style\.css|site\.js)"',r'\1="'+rac+r'\2"',g)
    g=re.sub(r'(href|action)="/?('+'|'.join(EN)+r')\.html',lambda m:m.group(1)+'="'+('/en/' if k=='404' else '')+EN[m.group(2)]+'.html',g)
    g=g.replace('<input type="hidden" name="form-name" value="contact">','<input type="hidden" name="form-name" value="contact"><input type="hidden" name="langue" value="anglais">').replace('@LANGUE@',rac+k+'.html')
    open(S+'en/'+EN[k]+'.html','w').write(g)
if not os.path.exists(S+'img/partage.jpg'): Image.open(S+'img/remorque.webp').convert('RGB').resize((1313,630)).crop((56,0,1256,630)).save(S+'img/partage.jpg',quality=82)
open(S+'robots.txt','w').write('User-agent: *\nDisallow: /\n')
open(S+'netlify.toml','w').write('''[build]
  publish = "."

# MAQUETTE : supprimer ce bloc à la mise en ligne (il cache le site à Google)
[[headers]]
  for = "/*"
  [headers.values]
    X-Robots-Tag = "noindex"

[[redirects]]
  from = "/en/*"
  to = "/en/404.html"
  status = 404

[[headers]]
  for = "/fonts/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
''')
# version artifact : une page, cinq vues
A='artifact/'; shutil.rmtree(A,ignore_errors=True); os.makedirs(A); 
for x in('img','fonts','video'): shutil.copytree(S+x,A+x)
for x in('style.css','site.js'): shutil.copy(S+x,A+x)
ids={'index':'accueil','le-vin':'vin','la-famille':'famille','le-lieu':'lieu','nous-trouver':'trouver','agenda':'agenda','mentions-legales':'mentions'}
allp={**P,'mentions-legales':EXTRA['mentions-legales']}
views=''.join(f'<div class="vue" id="v-{ids[k]}" data-titre="{t}"{"" if k=="index" else " hidden"}>{b}</div>' for k,(t,d,b) in allp.items())
body=head('').replace('@PAGE@','')+f'<main id="contenu">{views}</main>'+FOOT
for k,i in ids.items(): body=re.sub(rf'href="{k}\.html(#\w+)?"',lambda m:f'href="{m.group(1) or "#"+i}"',body)
body=body.replace('data-netlify="true" netlify-honeypot="site-web"','').replace('action="merci.html"','')
fr=typo(body.replace('@LANGUE@','#en')); en=traduire(fr).replace('hreflang="en" lang="en">English','hreflang="fr" lang="fr">Français')
open(A+'index.html','w').write(f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Les Vins de Mano, maquette du site</title><meta name="claude:search" content="Maquette du site des Vins de Mano, un beaujolais de famille à Pommiers. Six vues à parcourir : accueil, la famille, le lieu, le vin, l’agenda, nous trouver. Violet et rouge coquelicot, beaucoup de photos de famille, une carte dessinée, un film des vendanges et 2 000 coquelicots à ouvrir sur une photo géante. En français et en anglais.">
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="style.css"></head><body>
<div id="racine"></div><template id="page-fr">{fr}</template><template id="page-en">{en}</template>
<script src="site.js"></script></body></html>''')
print('ok', len(re.findall('class="todo"',views)))

if MANQUE: print('NON TRADUIT',len(MANQUE)); print('\n'.join(sorted(MANQUE)))
