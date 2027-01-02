Nous avons déjà découvert plusieurs formes d’antennes. Nous allons maintenant examiner plus en détail les propriétés des différentes antennes. Les dipôles alimentés au centre sont des *antennes symétriques*. Par antenne symétrique, nous entendons une antenne qui, idéalement, présente en fonctionnement la même tension par rapport à la terre aux deux pôles (par exemple aux points d’alimentation de chaque brin d’un dipôle), à un signe près. C’est le cas des dipôles, y compris le dipôle replié et les antennes Yagi-Uda qui en dérivent. En revanche, une antenne groundplane présente idéalement au point de connexion des radiales un potentiel de terre (c’est-à-dire une tension nulle par rapport à la terre) et ne fait donc pas partie des antennes symétriques.

<indepth>
Pour les câbles de transmission de signal, par exemple la ligne d’alimentation d’une antenne, on distingue également entre *câbles symétriques et asymétriques*. Ici aussi, la symétrie se réfère aux tensions électriques idéalement présentes par rapport à la terre. Dans un câble coaxial, les courants devraient être symétriques, mais seul le conducteur intérieur devrait porter une tension par rapport à la terre. Les câbles coaxiaux appartiennent donc aux lignes d’alimentation asymétriques. Comme nous l’apprendrons plus tard, ces lignes d’alimentation asymétriques ne doivent être connectées à une antenne symétrique qu’à l’aide d’un dispositif de symétrisation (balun).
</indepth>

[question:EG213]

---

Une forme de construction d’antenne populaire est un fil d’une longueur totale d’environ une longueur d’onde, formant un cercle, un carré, un triangle ou une forme similaire. On parle alors d’*antennes cadre* (ou boucles) entière-onde. En raison de sa structure simple, l’antenne dite Delta-Loop est très appréciée ; elle a, comme le grand delta (Δ) de l’alphabet grec, la forme d’un triangle.

<margin>
[picture:311:e_delta_loop:Exemple d’une antenne Delta-Loop]
</margin>

[question:EG101]

<indepth>
La *forme* exacte n’est pas cruciale pour les antennes cadre entière-onde, pour autant que la longueur du fil corresponde à peu près à une longueur d’onde. Cependant, selon la forme, des impédances d’alimentation différentes ou des gains d’antenne légèrement meilleurs ou moins bons peuvent en résulter.
</indepth>

---

Il faut distinguer les antennes cadre entière-onde des *antennes à boucle magnétique* (Magnetic-Loops), qui ont des dimensions beaucoup plus petites par rapport à la longueur d’onde et génèrent un champ magnétique proche (voir figure [ref:e_mag_loop]).

<margin>
[picture:977:e_mag_loop:Exemple d’une antenne Magnetic-Loop]
</margin>

[question:EG105]

<indepth>
Bien que ces antennes à boucle magnétique soient fondamentalement adaptées également au fonctionnement en émission, il est difficile d’obtenir un *rendement* élevé. Des rendements entre $\qty{1}{\percent}$ et $\qty{10}{\percent}$ sont courants pour les antennes magnétiques en émission. Néanmoins, ces Magnetic-Loops peuvent présenter des avantages par rapport à d’autres antennes : outre leur structure compacte, elles sont souvent moins perturbées par des objets conducteurs ou atténuants situés dans le champ proche, par exemple des murs ou des tuiles lors d’une installation en intérieur ou sous un toit.
</indepth>

---

Les *antennes alimentées à l’extrémité* sont alimentées par une extrémité. Leur longueur est généralement une demi-longueur d’onde. On parle alors aussi de dipôle demi-onde alimenté à l’extrémité (en anglais : end fed half wave, EFHW). Une telle antenne nécessite une tension nettement plus élevée par rapport au courant, qui peut être générée par un circuit d’adaptation approprié, par exemple un circuit Fuchs. Les dipôles demi-onde alimentés à l’extrémité qui sont adaptés avec un circuit Fuchs sont appelés en conséquence antenne Fuchs.

[question:EG104]
[question:EG103]

<margin>
[picture:310:e_fuchsantenne:Exemple d’une antenne Fuchs]
</margin>

<person>
Le circuit Fuchs, ou antenne Fuchs, porte le nom du *Dr Josef Fuchs* (indicatif d’appel de radioamateur OE1JF, UO1JF et EAAA), qui l’a également fait breveter en 1927.
</person>

<indepth>
Une antenne alimentée à l’extrémité nécessite également une *masse* (ou contrepoids), par exemple sous la forme d’un fil de $\lambda / 4$ ou d’une autre forme de mise à la terre HF. Cependant, les courants présents au point d’alimentation des EFHW sont nettement plus faibles, ce qui peut rendre suffisante une mise à la terre moins bonne, par exemple un court bout de fil d’un dixième ou même d’un vingtième de la longueur d’onde. Parfois, seule la tresse de la ligne d’alimentation ou d’autres éléments métalliques (destinés à d’autres usages) servent de mise à la terre.
  
Il ne faut pas confondre les dipôles demi-onde alimentés à l’extrémité avec les *antennes long-fil* alimentées à l’extrémité, dont la longueur dépasse nettement une longueur d’onde. La confusion vient du fait que les dipôles demi-onde alimentés à l’extrémité sont souvent utilisés sur des fréquences plus élevées, ce qui en fait de facto une antenne long-fil pour ces fréquences.
</indepth>

---

La directivité d’une antenne peut être représentée dans un diagramme de rayonnement. Pour un plan, on trace dans chaque direction le gain, l’intensité de champ ou la puissance rayonnée. Plus la courbe est éloignée du centre, plus le gain est élevé, ou plus l’intensité de champ et la puissance rayonnée dans le champ lointain sont importantes. Si aucune échelle avec des angles n’est utilisée, on représente souvent la disposition mécanique de l’antenne dans le même diagramme pour indiquer quelle direction du diagramme correspond à quelle direction par rapport à la disposition de l’antenne.

Un dipôle ne rayonne pas, comme on pourrait le penser à tort, dans la direction du fil, mais perpendiculairement à celui-ci. Considéré dans un plan et représenté sous forme de diagramme de rayonnement, cela donne des lobes correspondants (par exemple à gauche et à droite) à côté du dipôle (voir figure [ref:e_dipol_strahlungsdiagramm]). Un dipôle suspendu verticalement rayonne donc par exemple vers la gauche et la droite ainsi que vers l’avant et l’arrière. Comme le diagramme de rayonnement ne considère qu’un plan, on ne voit par exemple qu’un lobe pour le rayonnement vers la gauche et un lobe pour le rayonnement vers la droite. Selon l’échelle, ces lobes peuvent apparaître circulaires.

<margin>
[picture:1045:e_dipol_strahlungsdiagramm:Exemple du rayonnement du dipôle]
</margin>

<indepth>
Un *lobe circulaire* en coupe transversale se produit avec une échelle linéaire par rapport à l’intensité de champ lorsqu’on considère un dipôle fortement raccourci (dipôle hertzien). Un dipôle demi-onde a en réalité un gain légèrement plus élevé correspondant à un lobe légèrement plus étroit. Néanmoins, nous trouvons dans les questions d’examen une représentation circulaire qui n’est qu’approximativement correcte. Avec une échelle linéaire par rapport à la puissance rayonnée dans chaque direction, le lobe serait même encore plus étroit.
</indepth>

[question:EG215]
[question:EG214]

---

En raison de la caractéristique de rayonnement perpendiculaire au dipôle, un dipôle demi-onde monté verticalement peut permettre un rayonnement à faible angle, ce qui peut être souhaitable par exemple en DX ou pour les contacts par onde directe ou onde de sol.

[question:EG219]

<margin>
[photo:316:e_vertikaldipol:Dipôle $\frac{\lambda}{2}$ vertical]
</margin>

---

Un cas particulier d’antenne verticale est l’antenne $\frac{5}{8}\lambda$ excitée contre la terre (ou une carrosserie de véhicule) (voir figure [ref:e_fuenf_achtel]). Ici, la longueur de $\qty{0.625}{\lambda}$ est choisie pour une raison spécifique. Le radiateur est ainsi mécaniquement environ 2,5 fois plus long que celui d’une groundplane normale de $\frac{\lambda}{4}$ ($\qty{0.25}{\lambda}$). La plus grande longueur du radiateur modifie avantageusement le diagramme de rayonnement vertical, comme illustré à la figure [ref:a_5_8_lambda_strahlung] : davantage de la puissance rayonnée est concentrée vers l’horizon, moins est rayonnée vers le haut ou le bas. Cela donne généralement une portée plus grande pour les liaisons terrestres à puissance égale. Une longueur de radiateur d’environ $\frac{5}{8} \lambda$ est optimale pour cet effet : si le radiateur est encore allongé, davantage de puissance est à nouveau perdue vers le haut et le bas.

[question:EG108]

<margin>
[picture:1134:a_5_8_lambda_strahlung:Diagramme de rayonnement et distribution de courant d’antennes verticales sur terre idéale]
[picture:650:e_fuenf_achtel:Antenne $5/8 \lambda$]
</margin>

---

Une antenne groundplane rayonne également perpendiculairement au radiateur (pas aux radiales). Comme le diagramme de rayonnement représente souvent l’antenne groundplane vue du dessus, on obtient pratiquement une antenne omnidirectionnelle, qui présente un gain presque identique dans toutes les directions cardinales (voir figure [ref:e_ground_plane_abstrahlung]). Les radiales n’ont qu’une influence faible et peuvent légèrement « déformer » le diagramme de rayonnement, ce qui correspond à un gain légèrement différent dans certaines directions.

<margin>
[picture:1046:e_ground_plane_abstrahlung:Rayonnement d’une antenne groundplane]
</margin>

[question:EG216]

<indepth>
Même si le diagramme de rayonnement d’une antenne groundplane avec radiales est légèrement *« déformé »*, cet écart est en théorie beaucoup plus faible que souvent représenté. Par conséquent, une antenne groundplane est effectivement une antenne omnidirectionnelle presque idéale dans le plan.
</indepth>

---

Les antennes directionnelles (par exemple l’antenne Yagi-Uda) se caractérisent par un gain nettement plus élevé dans une direction que dans les autres, comme illustré à la figure [ref:e_richtantenne_abstrahlung].

[question:EG217]

<margin>
[picture:1047:e_richtantenne_abstrahlung:Rayonnement d’une antenne directionnelle]
</margin>

---

Aux fréquences plus élevées, par exemple en UHF et au-delà, on utilise également des antennes cornet ou des antennes paraboliques (voir [ref:e_parabolantenne]). De même, on trouve des antennes patch sur les circuits imprimés de petits appareils. Toutes ces formes de construction d’antennes sont inhabituelles pour les ondes courtes, car elles atteindraient des tailles peu maniables. Par conséquent, pour les questions suivantes, il ne reste que l’antenne long-fil, l’antenne Yagi-Uda, l’antenne dipôle, l’antenne Windom et l’antenne Delta-Loop.

[question:EG106]

<margin>
[picture:850:e_parabolantenne:Antenne parabolique]
</margin>

L’antenne à manchon est constituée d’un manchon de longueur $\lambda / 4$ qui agit comme un dispositif de symétrisation ou self de mode commun. Avec cette connaissance, on peut répondre à la question suivante, car un manchon de symétrisation ainsi qu’une Yagi-Uda croisée seraient, tout comme des réflecteurs paraboliques, peu maniables dans la bande des $\qty{80}{\meter}$.

[question:EG107]
