## Explication

### Source pour le calcul de la distance de sécurité

Le document « Explication des procédures d'évaluation selon BEMFV » de l'Agence fédérale des réseaux allemande d'août 2013 donne des éclaircissements. Le recueil de formules de l'OFCOM mentionne également comme condition $d > \frac{\lambda}{2\pi}$.

La section 1.2.2 (Réalisation du calcul du champ lointain) contient la formule (5) pour le calcul de la distance de sécurité – ici désignée par $r$ :

$r = \sqrt{\frac{Z_0}{4 \cdot \pi}} \cdot \frac{\sqrt{P \cdot G_i}}{E_g} \cdot C$

Avec $Z_0 = \qty{120\pi}{\Ohm}$, le premier facteur peut être simplifié en $\sqrt{\qty{30}{\Ohm}}$. En négligeant le facteur de perte $C$, on obtient la formule donnée dans l'énoncé et dans le recueil de formules de l'OFCOM pour le calcul de la distance de sécurité :

$d = \frac{\sqrt{\qty{30}{\Ohm} \cdot P_\mathrm{EIRP}}}{E}$

La section 1.2.1 précise que la formule ci-dessus pour le calcul de la distance de sécurité n'est valable que dans le champ lointain d'une source de rayonnement.

Elle distingue en outre le *champ proche réactif* et le *champ proche rayonnant*.

### Champ proche réactif

On se trouve dans le champ proche réactif d'une antenne lorsque la distance par rapport à l'antenne 

$d < \frac{\lambda}{2\pi}$ 

est vérifiée. Ici, il est dit :

« Dans le champ proche réactif, des surintensités locales importantes du champ électrique et du champ magnétique peuvent survenir, qui ne peuvent être déterminées par le calcul du champ lointain. Par conséquent, un calcul du champ lointain n'est pas autorisé dans cette zone. »

### Champ proche rayonnant

On se trouve dans le champ proche rayonnant d'une antenne lorsque 

* on se trouve en dehors du champ proche réactif et
* la distance par rapport à l'antenne est inférieure à $4 \lambda$.

Ici, il est dit :

« Si la formule du champ lointain est appliquée dans la zone du champ proche rayonnant, on obtient pour la plupart des formes d'antenne des estimations conservatrices, c'est-à-dire que les intensités de champ réelles sont inférieures à celles calculées. Ceci ne vaut cependant pas pour tous les types d'antenne ; par exemple, une antenne magnétique produit dans le champ proche des intensités de champ plus élevées que celles prédites par la formule du champ lointain. En particulier, les antennes qui sont géométriquement petites par rapport à la longueur d’onde présentent un tel comportement. »

### Calculs en champ proche

La section 1.3 aborde la possibilité de calcul en champ proche par simulation :

« En utilisant des méthodes numériques, telles qu'elles sont appliquées dans les programmes dits de calcul en champ proche, il est possible de calculer les champs électriques et magnétiques exactement en valeur absolue et en phase pour des points spatiaux quelconques autour d'une antenne. »

### Interprétation

À partir des explications sur le champ proche réactif et rayonnant ainsi que sur les calculs en champ proche, la réponse mentionnée ci-dessus peut être justifiée.

