Idéalement, les courants dans l’âme et la gaine d’un câble coaxial sont exactement égaux en amplitude et de direction opposée. Leur somme est donc nulle et on parle alors d’un *signal en mode différentiel* pur. C’est précisément dans ce cas qu’il n’y a pas de courants de gaine.

Si la somme du signal est non nulle, alors un *signal en mode commun* est présent. La composante de mode commun d’un courant dans le câble coaxial circule toujours à l’extérieur de la gaine et constitue ainsi un courant de gaine avec une onde de gaine associée autour du câble coaxial.

[question:AG425]

Nous avons déjà appris qu’un câble coaxial enroulé autour d’un noyau en ferrite convient pour supprimer les courants de gaine. C’est une forme de *self de mode commun* dite *stromkompensierte Drossel*.

Une bobine d’arrêt est une bobine destinée à bloquer les courants haute fréquence. La self de mode commun est une construction de bobine d’arrêt où deux enroulements séparés sont bobinés sur le même noyau magnétique. Ici, la self de mode commun est câblée de telle sorte que les signaux en mode différentiel, c’est-à-dire les signaux où le courant dans un enroulement est exactement opposé à celui dans l’autre enroulement et par ailleurs de même amplitude, n’induisent pas de champ magnétique dans le noyau. La self de mode commun laisse donc passer les signaux en mode différentiel sans entrave. En revanche, les composantes de mode commun, par exemple les courants qui ne circulent que sur la gaine et donc dans un seul enroulement, sont bloqués par l’inductance.

[question:AG426]

<margin>
[picture:633:e_mantelwellen:Ondes de gaine]
</margin>

---

Une alternative à la self de mode commun est un transformateur d’isolement HF. Comme les enroulements primaire et secondaire ne sont pas connectés entre eux, un courant qui entre dans le transformateur d’isolement par une borne doit (au moins approximativement) ressortir par l’autre borne avec la même amplitude. Une composante de mode commun est ainsi exclue.

<indepth>
Comme une capacité apparaît entre les spires de la bobine d’un transformateur d’isolement et que la bobine forme également une capacité par rapport à l’autre bobine, un transformateur d’isolement ne supprime pas non plus complètement la composante de mode commun d’un signal.
</indepth>

[question:AJ115]

Si un câble coaxial est exempt de signaux HF en mode commun, alors la gaine ne présente pas de tension haute fréquence par rapport à la terre. Cela est dû au fait que pour un signal en mode différentiel, c’est-à-dire des courants opposés dans l’âme et la gaine, un champ électrique se forme exclusivement entre l’âme et la gaine. Vu de l’extérieur, les effets des deux courants s’annulent, car leur somme est nulle. La présence de courants de gaine est donc directement liée à la présence de tensions HF sur la gaine.

De telles tensions sur la gaine apparaissent par exemple lorsque nous connectons une antenne symétrique au câble, car au point d’alimentation chaque brin du dipôle présente une tension par rapport à la terre. Si nous connectons les brins chacun à un conducteur du câble coaxial, la gaine présentera également une tension par rapport à la terre.

En revanche, les antennes bien mises à la terre, par exemple une antenne Groundplane avec de nombreux radiaux bien accordés ou enterrés, présentent au point d’alimentation des radiaux une tension proche de zéro par rapport à la terre. Les antennes Groundplane mal mises à la terre peuvent en revanche être sensibles aux courants de gaine.

Une autre possibilité d’apparition de courants de gaine est le couplage sans contact dans la gaine coaxiale. Par exemple, si l’on fait passer un câble d’alimentation parallèlement à un brin de dipôle, un couplage se produit via le champ électromagnétique proche de l’antenne.

[question:AG427]

Pour les antennes parfaitement symétriques, un *balun de tension* peut être utilisé pour symétriser les courants dans le câble coaxial. Une construction populaire est un autotransformateur, où le câble coaxial est connecté au milieu et à une extrémité d’une bobine et l’antenne est connectée aux deux extrémités de la bobine.

<margin>
[picture:447:a_mantelwellen_spannungsbalun:Structure d’un balun de tension]
</margin>

Dans cette construction, outre la symétrisation souhaitée, on obtient également un doublement de la tension ($r = 2$) et une division par deux correspondante du courant, ce qui correspond à une transformation d’impédance 1:4, c’est-à-dire qu’un câble coaxial de $\qty{50}{\ohm}$ doit être connecté à une antenne avec une impédance d’alimentation idéalement de $\qty{200}{\ohm}$.

[question:AG421]
[question:AG422]

Cette construction n’est cependant adaptée à la suppression des courants de gaine que si l’antenne connectée se comporte effectivement de manière symétrique et n’est pas chargée de manière asymétrique en raison d’influences environnementales.

Tous les composants destinés à supprimer les courants de gaine ont en commun qu’un couplage « sans contact » via les champs électromagnétiques proches des antennes directement sur la gaine coaxiale, c’est-à-dire après la self de mode commun, peut néanmoins se produire. Ici, par exemple, une self de mode commun supplémentaire, placée à quelque distance de l’antenne, peut aider.

[question:AG428]
[question:AG429]
