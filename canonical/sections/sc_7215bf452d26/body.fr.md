Dans la section [sec:dipol], nous avons étudié le dipôle comme forme de base de toutes les antennes. Le dipôle demi-onde rayonne les ondes radio perpendiculairement à la direction du fil. D'autres formes d'antennes peuvent, selon leur construction, rayonner leurs ondes radio de manière préférentielle dans une ou plusieurs directions et moins dans d'autres :
* Une antenne Groundplane rayonne de manière presque uniforme dans toutes les directions horizontales, mais pas vers le haut ou le bas.
* Avec une antenne Yagi-Uda, les ondes radio sont concentrées comme avec une lampe de poche en un faisceau vers l'avant et réduites dans toutes les autres directions.

---

<law>
Les valeurs limites qu'une installation d'émission doit respecter sont fixées dans l'ordonnance sur la protection contre le rayonnement non ionisant
([ORNI](https://www.fedlex.admin.ch/eli/cc/2000/38/de)). L'*ORNI* est assez volumineuse et concerne également les services de radiocommunication commerciaux. C'est pourquoi voici un résumé de ce qui est pertinent pour les installations de radioamateurisme :

*Valeurs limites pour les installations d'antennes de radioamateurisme* 

Les installations d'antennes de radioamateurisme doivent respecter les *valeurs limites d’immission* de l'ORNI. Selon la fréquence, celles-ci se situent entre $\qty{28}{\volt\per\meter}$ et $\qty{87}{\volt\per\meter}$.
Pour le calcul des distances à respecter, il existe dans l'espace membres de l'USKA des programmes ou des tableaux Excel appropriés :

[Outils pour le calcul ORNI](https://uska.ch/de/mitglieder/antennen/emissions-berechnung/)

[Devenez membre de l'USKA maintenant !](https://uska.ch/de/uska-beitreten/)

De plus, *aucune valeur limite d'installation* ne doit être respectée tant que la durée de fonctionnement est *inférieure à 800 heures par an*. C'est pratiquement toujours le cas pour les applications de radioamateurisme. Si une installation d'antennes émet exceptionnellement plus, elle doit respecter une valeur limite d'installation dans les lieux à usage sensible (LUS). Celle-ci est de $\qty{8,5}{\volt\per\meter}$ pour les émetteurs ondes longues et ondes moyennes et de $\qty{3,0}{\volt\per\meter}$ pour toutes les autres bandes de fréquence.
[Source](https://www.bafu.admin.ch/de/amateurfunk-als-elektrosmog-quelle)

Sont considérés comme *lieux à usage sensible* (LUS) les lieux où des personnes séjournent régulièrement pendant une durée prolongée.
</law>

---

Les valeurs limites de l'ORNI doivent être respectées par une installation d'émission dans toutes les directions. Si, à une certaine distance de l'antenne, les valeurs limites sont respectées dans la direction où elle rayonne le plus fortement, alors elles le seront également à la même distance dans toutes les autres directions. Par conséquent, nous nous intéressons particulièrement à la direction du rayonnement le plus fort. Celle-ci est appelée *direction du lobe principal*.

---

L'intensité avec laquelle une antenne rayonne dans sa direction du lobe principal est exprimée par le *facteur de gain* par rapport au dipôle demi-onde. Celui-ci indique à quel point une antenne rayonne mieux dans sa direction du lobe principal par rapport à un dipôle demi-onde. Un facteur de gain de $\num{2}$ par rapport au dipôle demi-onde signifie par exemple qu'une antenne rayonne deux fois plus fort dans la direction du lobe principal qu'un dipôle demi-onde dans sa direction du lobe principal.

<indepth>
Au lieu du facteur de gain des antennes, on indique souvent le « gain en décibels ($\unit{\dB}$) ». L'unité décibel est traitée dans la section [sec:dezibel_1].
</indepth>

---

Pour indiquer maintenant combien une antenne concrète rayonne dans la direction du lobe principal lorsqu'on injecte une certaine puissance d'émission, on multiplie la puissance d'émission par le facteur de gain relatif au dipôle demi-onde. On obtient alors la *puissance rayonnée effective*, généralement abrégée en ERP (de l'anglais « effective radiated power »). Si nous injectons par exemple une puissance d'émission de $\qty{5}{\watt}$ dans une antenne avec un facteur de gain de $\num{2}$ par rapport au dipôle demi-onde, cela donne une puissance rayonnée de $\qty{10}{\watt}$ ERP.

<margin>
On peut aussi se représenter la puissance rayonnée effective (ERP) ainsi : c'est la puissance qu'il faudrait injecter dans un dipôle demi-onde pour que celui-ci rayonne aussi fort dans sa direction du lobe principal que l'antenne considérée.
</margin>

Les antennes directionnelles peuvent avoir des facteurs de gain bien plus grands. Une antenne Yagi-Uda à 9 éléments peut par exemple facilement atteindre un facteur de gain de $\num{10}$ ou plus par rapport au dipôle demi-onde. Si on injecte par exemple $\qty{100}{\watt}$ dans une telle antenne, la puissance rayonnée atteint déjà $\qty{1000}{\watt}$ ERP ou plus !

[question:NG401]
