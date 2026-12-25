Pour les antennes, nous devons distinguer la *longueur mécanique* de la *longueur électrique*. La longueur mécanique est simplement la longueur réellement mesurable du fil ou du radiateur de l'antenne. La longueur électrique décrit quant à elle la longueur électrique effective de l'antenne à la fréquence considérée. Elle peut être modifiée, entre autres, par des bobines et des condensateurs, sans qu'il soit nécessaire de changer la longueur mécanique du radiateur.

Considérons d'abord les antennes proches de leur résonance fondamentale. Un dipôle demi-onde est résonant approximativement à une longueur totale de $\lambda/2$, un plan de masse avec un seul radiateur vertical approximativement à une longueur de radiateur de $\lambda/4$. Si une telle antenne est trop courte pour la fréquence souhaitée, son impédance d'alimentation présente une composante réactive *capacitive*. Une bobine peut compenser cette composante réactive capacitive. On parle alors d'un *allongement électrique* de l'antenne. Si, au contraire, l'antenne est trop longue pour la fréquence souhaitée, son impédance d'alimentation présente une composante réactive *inductive*. Celle-ci peut être compensée par un condensateur. On parle alors d'un *raccourcissement électrique*. Une bobine allonge donc électriquement une antenne, un condensateur la raccourcit électriquement. La longueur mécanique du radiateur reste inchangée.

<margin>
[picture:1134:a_5_8_lambda_strahlung:Diagramme de rayonnement et distribution de courant d'antennes verticales sur une terre idéale]
</margin>

---

Un exemple intéressant est l'antenne verticale $\frac{5}{8}\lambda$ d'une longueur équivalente de $\qty{0,625}{\lambda}$ (cf. figure [ref:a_5_8_lambda]). Le radiateur est ainsi mécaniquement environ 2,5 fois plus long que celui d'un plan de masse $\frac{\lambda}{4}$ normal ($\qty{0,25}{\lambda}$). La plus grande longueur du radiateur modifie avantageusement le diagramme de rayonnement vertical, comme illustré dans la figure [ref:a_5_8_lambda_strahlung] : une plus grande partie de la puissance rayonnée est concentrée vers l'horizon, moins est rayonnée vers le haut ou le bas. Cela donne généralement, pour des liaisons terrestres et à puissance égale, une portée plus grande. Une longueur de radiateur d'environ $\frac{5}{8} \lambda$ est optimale pour cet effet : si le radiateur est encore allongé, davantage de puissance est à nouveau perdue vers le haut et le bas.

Cependant, cette antenne n'est pas résonante à la longueur de radiateur de $\frac{5}{8}\lambda=\qty{0,625}{\lambda}$. Pour la résonance, la longueur du radiateur devrait être raccourcie à $\frac{\lambda}{2}=\qty{0,5}{\lambda}$ ou allongée à $\frac{3}{4}\lambda=\qty{0,75}{\lambda}$. Les deux conduiraient à moins de puissance à l'horizon. Il est recommandé, en raison de la meilleure directivité, de conserver la longueur du radiateur à $\frac{5}{8}\lambda$ et d'établir la résonance électriquement, c'est-à-dire d'allonger électriquement l'antenne. Une des plusieurs possibilités pour cela est une bobine au point d'alimentation. La bobine fournit une composante réactive inductive qui compense la composante réactive capacitive du radiateur $\frac{5}{8}\lambda$. L'impédance ainsi obtenue est très similaire à l'impédance d'une antenne avec une longueur de radiateur de $\frac{3}{4}\lambda=\qty{0,75}{\lambda}$.

<margin>
[picture:650:a_5_8_lambda:Antenne verticale $\frac{5}{8}\lambda$]
</margin>

[question:AG106]

---

Inversement, une antenne qui est mécaniquement un peu trop longue près de sa résonance fondamentale peut être électriquement raccourcie par un condensateur (cf. figure [ref:a_verkuerzung]). Le condensateur fournit une composante réactive capacitive et compense ainsi la composante réactive inductive du radiateur trop long.

[question:AG107]

<margin>
[picture:563:a_verkuerzung:Antenne verticale avec condensateur de raccourcissement]
</margin>

---

Pour un dipôle, on peut également estimer d'abord, à partir de sa longueur mécanique, si un allongement ou un raccourcissement électrique est nécessaire pour la résonance fondamentale souhaitée.

[question:AG108]