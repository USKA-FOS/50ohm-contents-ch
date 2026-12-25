Un amplificateur prélève une puissance en courant continu de son alimentation électrique et en convertit une partie en puissance de sortie haute fréquence (voir la figure [ref:a_wirkungsgrad_verstaerker]). Une autre partie est principalement dissipée sous forme de chaleur dans le transistor et dans d'autres composants. Le courant de repos y contribue particulièrement, qui circule même sans signal d'entrée et que nous examinerons de plus près dans la section suivante.

<margin>
[picture:1120:a_wirkungsgrad_verstaerker:Flux de puissance d'un amplificateur avec puissance en courant continu fournie, puissance de sortie HF et puissance dissipée]
</margin>

Le *rendement* $\eta$ indique quelle partie de la puissance en courant continu fournie est disponible sous forme de puissance HF utilisable à la sortie de l'amplificateur :

$\eta = \frac{P_\mathrm{HF}}{P_\mathrm{DC}}$

Ici, $P_\mathrm{HF}$ est la puissance de sortie haute fréquence et $P_\mathrm{DC}$ est la puissance en courant continu prélevée sur l'alimentation électrique. Celle-ci peut être calculée à partir de la tension d'alimentation et du courant consommé :

$P_\mathrm{DC} = U_\mathrm{B} \cdot I_\mathrm{B}$

Le rendement est un rapport sans unité et peut atteindre au maximum la valeur $\num{1}$. Il est cependant généralement exprimé en pourcentage :

$\eta_\mathrm{\%} = \eta \cdot \qty{100}{\percent}$

Le rendement d'un amplificateur de puissance HF est donc défini par le rapport entre la puissance de sortie HF délivrée par l'amplificateur de puissance et la puissance d'alimentation en courant continu fournie à l'amplificateur.

[question:AF401]

Un rendement élevé signifie qu'une petite partie seulement de la puissance absorbée est perdue sous forme de chaleur. En revanche, un rendement faible nécessite d'évacuer une puissance dissipée correspondamment plus importante par des radiateurs ou d'autres mesures.

<tip>
Dans les questions d'examen suivantes, le rendement est considéré comme le rapport entre la puissance de sortie HF et la puissance en courant continu absorbée. Une éventuelle puissance d'entrée HF supplémentaire indiquée n'est pas prise en compte dans ce calcul simplifié.
</tip>

[question:AD430]
[question:AD429]