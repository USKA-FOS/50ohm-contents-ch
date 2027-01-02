Le circuit en pont est un agencement de quatre résistances, utilisé entre autres pour la mesure précise de résistance. Un exemple pratique connu est le pont de mesure de Wheatstone. Le circuit est constitué de deux diviseurs de tension montés en parallèle. Entre les points centraux des deux diviseurs de tension se trouve la branche dite du pont, où la tension de pont $U_\mathrm{AB}$ peut être mesurée.

<margin>
[picture:343:a_Brückenschaltung:Circuit en pont typique avec 4 résistances]
</margin>

Le cas du pont équilibré est particulièrement intéressant. Il se produit lorsque les rapports des diviseurs de tension sont égaux des deux côtés. Alors, les deux points centraux ont le même potentiel électrique et aucun courant ne circule dans la branche du pont ou dans l’instrument de mesure connecté.

Les résistances individuelles n’ont pas besoin d’avoir la même valeur. Seul le rapport des résistances des deux côtés doit correspondre.

Pour l’état équilibré, on a donc :

$ U_\mathrm{AB} = \qty{0}{\volt} $

et ainsi :

$ \frac{R_1}{R_2} = \frac{R_3}{R_4} $

Le pont de Wheatstone convient donc particulièrement bien pour déterminer des résistances inconnues ou de petites variations de résistance. Le fonctionnement exact est décrit dans l’approfondissement suivant.

<indepth>
Le cas particulier où les rapports des diviseurs de tension dans le circuit en pont sont égaux à gauche et à droite est utilisé pour mesurer des résistances inconnues. Charles Wheatstone (physicien britannique) a rendu célèbre le circuit en pont en 1843 pour la mesure de résistances inconnues.

Lors de la mesure, une résistance de précision ajustable est modifiée jusqu’à ce que l’instrument de mesure sensible dans la branche du pont n’indique plus de courant. Alors le pont est équilibré, et on peut déterminer la valeur de la résistance inconnue à l’aide de l’échelle et du multiplicateur de gamme de mesure.

Un exemple est visible dans la figure [ref:a_pontavi]. Il y a un multiplicateur pouvant prendre les valeurs 0,1/1/10/100. Pour le réglage fin, il y a le gros bouton rotatif.
[photo:286:a_pontavi:Pont de mesure de résistance selon Wheatstone (Pontavi)]

La figure [ref:a_pontavi_schaltung] montre le schéma électrique simplifié de cet instrument de mesure. À l’emplacement $X$, la résistance inconnue est connectée. D’abord, on règle avec le multiplicateur l’ordre de grandeur estimé de la résistance inconnue. Ensuite, on modifie avec le gros bouton rotatif la résistance de précision jusqu’à ce que le pont soit équilibré. L’instrument de mesure indique alors qu’aucun courant ne circule plus dans la branche du pont.

[picture:1076:a_pontavi_schaltung:Schéma électrique du pont de mesure de résistance (Pontavi)]
</indepth>

[question:AD111]

Comme dans l’exercice suivant toutes les résistances sont égales, les rapports des diviseurs de tension doivent aussi être égaux. Cela correspond au cas particulier décrit.

[question:AD112]

Dans la question suivante, le cas particulier ne s’applique pas, car les rapports des diviseurs de tension sont inégaux. Il y a bien des résistances similaires, mais inversées de haut en bas. L’exercice peut être résolu avec les connaissances sur le diviseur de tension non chargé.

[question:AD113]

Du côté gauche, on trouve le rapport $\qty{1}{\kilo\ohm}$ sur $\qty{10}{\kilo\ohm} = 1/10$.
En supposant que l’instrument de mesure est à très haute impédance ou déconnecté, on mesure avec une tension de service de $\qty{11}{\volt}$ du côté gauche sur la résistance supérieure ($R_1$) exactement $\qty{1}{\volt}$ et sur la résistance inférieure ($R_2$) $\qty{10}{\volt}$. Le potentiel au point de mesure A est donc de $\qty{10}{\volt}$ mesuré par rapport à la masse.

Du côté droit, on trouve le rapport $\qty{10}{\kilo\ohm}$ sur $\qty{1}{\kilo\ohm} = 10/1$ et on mesure donc $\qty{10}{\volt}$ sur la résistance supérieure ($R_3$) et $\qty{1}{\volt}$ sur la résistance inférieure ($R_4$). Le potentiel au point de mesure B est donc de $\qty{1}{\volt}$ mesuré par rapport à la masse.

La différence de potentiel entre A et B est donc de $\qty{9}{\volt}$, le point de mesure A étant $\qty{9}{\volt}$ plus positif que le point de mesure B.
