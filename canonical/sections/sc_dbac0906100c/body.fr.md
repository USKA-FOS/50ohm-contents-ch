Comme nous l’avons appris dans la section [sec:antennenformen_2], un dipôle demi-onde peut également être alimenté à une extrémité. L’impédance d’alimentation pour une longueur de fil de $\lambda / 2$ ou d’un multiple de celle-ci est élevée (environ $\qtyrange{2000}{2500}{\ohm}$).

Pour l’adaptation d’une telle antenne alimentée à l’extrémité, il existe différentes possibilités. Nous examinons ci-dessous trois variantes typiques :

* Circuit Fuchs
* Transformateur pour l’adaptation d’impédance
* Antenne Zeppelin

Une possibilité d’adaptation est le circuit Fuchs déjà évoqué (cf. figure [ref:a_fuchskreis]). Il s’agit d’un circuit résonnant parallèle accordé sur la fréquence de fonctionnement. Il transforme la faible impédance de la ligne d’alimentation en l’impédance d’alimentation élevée de l’antenne demi-onde alimentée à l’extrémité et compense simultanément les composantes réactives présentes.

<margin>
[picture:310:a_fuchskreis:Circuit Fuchs pour l’adaptation d’une antenne demi-onde alimentée à l’extrémité]
</margin>

[question:AG419]

---

Une autre possibilité est un transformateur (cf. figure [ref:a_unun_1_49]) avec un rapport de transformation de $r = 1:7$. Puisque la tension et le courant sont multipliés ou divisés par le facteur $\num{7}$, la transformation de la résistance est de $1:7^2 = 1:49$, correspondant à $(1 \cdot \qty{50}{\ohm}) : (49 \cdot \qty{50}{\ohm}) = \qty{50}{\ohm} : \qty{2450}{\ohm}$.

<margin>
[photo:332:a_unun_1_49:Un-Un 1 à 49 pour l’adaptation d’une antenne demi-onde alimentée à l’extrémité]
[picture:315:a_endspeisung_1:Dipôle demi-onde alimenté à l’extrémité avec pigtail]
[picture:260:a_endspeisung_2:Dipôle demi-onde alimenté à l’extrémité avec câble coaxial comme contrepoids]
</margin>

<attention>
Concernant la *transformation d’impédance* (transformation de la résistance), le rapport de spires d’un transformateur intervient au carré, c’est-à-dire qu’un transformateur avec un rapport de spires de 1:7 réalise une transformation d’impédance de 1:49. Pour les baluns et un-uns, il n’est souvent pas précisé s’il s’agit du rapport de spires ou du rapport d’impédance. Il y a donc un risque de confusion. L’usage est de donner le rapport d’impédance. Pour un transformateur avec un rapport de spires ($r$) de 1:7, on parle par exemple d’un un-un 1:49.
</attention>

Comme contrepoids, on utilise souvent un court bout de fil (au moins un vingtième de la longueur d’onde), cf. figure [ref:a_endspeisung_1], ou une partie de la ligne d’alimentation coaxiale (au moins $\qty{0.05}{\lambda}$), cf. figure [ref:a_endspeisung_2]. Une self de mode commun (abréviation MWS) empêche que le câble d’alimentation supplémentaire ne fasse partie de l’antenne.

[question:AG123]
[question:AG124]

---

Au lieu d’un circuit Fuchs ou d’un transformateur, on peut aussi utiliser une ligne bifilaire de longueur $\lambda / 4$. On parle alors d’*antenne Zeppelin* (cf. figure [ref:a_zeppelinantenne]). Comment une ligne transforme une impédance, nous l’examinerons plus en détail dans une section ultérieure.

La désignation remonte à l’utilisation de ces antennes sur les dirigeables. Grâce à la ligne bifilaire de longueur $\lambda / 4$, la haute tension n’apparaît qu’à son extrémité et donc loin du dirigeable rempli de gaz (cf. figure [ref:a_zeppelinantenne_foto]).

<margin>
[picture:314:a_zeppelinantenne:Structure d’une antenne Zeppelin]
[photo:336:a_zeppelinantenne_foto:Antenne Zeppelin (image symbolique)]
</margin>

[question:AG120]

---

Tout comme pour un dipôle demi-onde alimenté à l’extrémité, une ligne d’alimentation avec une impédance caractéristique différente peut également être utilisée pour l’adaptation avec d’autres formes d’antennes. Dans la section [sec:antennenformen_2], nous avons déjà fait connaissance avec les antennes boucle entière ; parmi elles, la delta-loop et l’antenne quad. Une antenne delta-loop (cf. figure [ref:a_delta_loop]) a, avec des branches de même longueur, une impédance d’alimentation d’environ $\qty{100}{\ohm}$. En insérant une ligne de $\lambda / 4$ avec une impédance caractéristique de $\qty{75}{\ohm}$, on obtient une transformation vers les $\qty{50}{\ohm}$ habituels en radioamateurisme.

<margin>
[picture:311:a_delta_loop:Antenne delta-loop]
</margin>

[question:AG117]

<indepth>
La valeur optimale pour l’impédance caractéristique d’une ligne d’alimentation de $\lambda / 4$ utilisée pour l’adaptation se calcule à partir de la *moyenne géométrique* des deux impédances, par exemple $\qty{50}{\ohm}$ et $\qty{100}{\ohm}$ correspondant à $\sqrt{\qty{50}{\ohm} \cdot \qty{100}{\ohm}} \approx \qty{70,7}{\ohm}$.
</indepth>

Si l’on réalise la boucle entière sous forme de carré, alors la longueur de chaque côté doit correspondre à un quart de la longueur d’onde.

[question:AG119]

<attention>
Comme pour le dipôle, la longueur mécanique d’une antenne boucle entière diffère de la longueur électrique. Contrairement au facteur de vélocité pour les dipôles, il existe étonnamment pour les boucles entières un *facteur d’allongement*, c’est-à-dire que l’antenne doit être quelques pour cent plus longue qu’une longueur d’onde dans l’espace libre.
</attention>

---

Puisque les bandes de fréquences présentent des conditions de propagation différentes selon les moments de la journée, de l’année et du cycle solaire, les radioamateurs souhaitent pouvoir opérer sur le plus grand nombre possible de bandes de fréquences. Deux exemples d’antennes multibandes sont l’*antenne G5RV avec deux branches de même longueur* (cf. figure [ref:a_g5rv]) et une ligne bifilaire, ainsi que l’*antenne Windom excitée asymétriquement* (cf. figure [ref:a_windom]), où des dimensions astucieuses produisent de nombreuses résonances et donc une utilisation sur le plus grand nombre possible de bandes de radioamateurisme.

<margin>
[picture:313:a_g5rv:Antenne G5RV]
[picture:309:a_windom:Antenne Windom]
</margin>

[question:AG121]
[question:AG122]

---

Le fait qu’une antenne soit résonnante ne signifie pas encore qu’elle présente une bonne caractéristique de rayonnement. Souvent, on souhaite obtenir un rayonnement aussi plat que possible. Pour les antennes verticales excitées par rapport à la terre, une longueur d’environ $5/8 \lambda$ constitue l’optimum.

<indepth>
Un simple fil avec la terre comme contre-pôle n’est pas résonnant à une longueur de $5/8 \lambda$. Les résonances n’apparaissent qu’à $1/4$, $3/4$, $5/4$, etc. Une adaptation est donc nécessaire. Celle-ci est généralement réalisée en insérant une bobine qui allonge la longueur électrique de $5/8$ à $6/8$ (soit $3/4$). De telles bobines sont souvent visibles sur les antennes pour véhicules automobiles (cf. figure [ref:a_fahrzeugantennen]).

[photo:1013:a_fahrzeugantennen:Antennes de véhicule avec bobines]
</indepth>

<attention>
L’optimum de $5/8 \lambda$ ne vaut que pour les antennes excitées par rapport à la terre. Si l’on considère par exemple des dipôles alimentés au centre, situés soit dans l’espace libre, soit verticalement, juste au-dessus du sol, alors l’optimum se situe à $5/4 \lambda$. Dans la question suivante, il s’agit d’une antenne verticale excitée par rapport à la terre.
</attention>

[question:AG223]
