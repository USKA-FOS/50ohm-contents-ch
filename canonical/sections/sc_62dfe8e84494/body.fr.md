Le troisième composant passif en technique radio – après la *résistance* et le *condensateur* – est la *bobine*. Différents types de bobines et leurs symboles de circuit sont représentés dans les figures [ref:e_spulen] et [ref:e_schaltsymbole_spulen]. Comme nous l'avons déjà appris dans le chapitre sur le champ magnétique, un champ magnétique est généré dans une bobine dès qu'un courant électrique la traverse. La forme de construction la plus simple d'une bobine est la *bobine cylindrique* droite, comme illustrée dans la figure [ref:e_spule_Aufbau].

<margin>
[photo:207:e_spulen:Différentes formes de construction de bobines]
[picture:942:e_schaltsymbole_spulen:Symboles de circuit pour différents types de bobines]
[picture:948:e_spule_Aufbau:Structure d'une bobine]
</margin>

---

Une bobine cylindrique possède une *inductance* $L$, qui se calcule selon la formule suivante :

$L = \frac{\mu_0 \cdot \mu_r \cdot N^2 \cdot A_S}{l}$

En examinant la structure d'une bobine, on trouve donc les grandeurs suivantes :
1. $\mu_0$ est la *perméabilité du vide*, une constante fondamentale de valeur $\qty{1,2566e-6}{\henry\per\meter}$. On peut toujours consulter cette valeur dans le recueil de formules.
2. $\mu_r$ est une constante de *matériau*, car le noyau de la bobine peut être constitué d'un matériau spécifique capable d'amplifier les champs magnétiques.
3. Le nombre $N$ de *spires de bobine* en fil de cuivre émaillé ou en fil de cuivre argenté.
4. $A_S$ représente la section transversale du noyau de la bobine.
5. Longueur de la bobine $l$

[question:EA102]

<indepth>
La lettre $L$ a été choisie en l'honneur du professeur Emil Lenz (1804–1864) de Saint-Pétersbourg, qui a formulé la règle de Lenz qui porte son nom.
</indepth>

<unit>
Une bobine possède l'*inductance* $L$ avec l'unité $\qty{1}{\volt\second\per\ampere}$, généralement exprimée en *henry* ($\unit{\henry}$). L'unité est nommée d'après le physicien américain *Joseph Henry* (1797–1878). Une inductance de $\qty{1}{\henry}$ est présente lorsqu'un changement de *courant* de $\qty{1}{\ampere}$ en une *seconde* induit une *tension* d'auto-induction de $\qty{1}{\volt}$. En pratique, les valeurs des *inductances* sont généralement bien inférieures et sont typiquement exprimées en $\unit{\milli\henry}$, $\unit{\micro\henry}$ ou $\unit{\nano\henry}$.
</unit>

---

À l'aide de la formule et des relations qualitatives suivantes, on peut déjà résoudre une série de questions d'examen :

1. L'*inductance* augmente de manière quadratique avec le *nombre de spires*. Si le *nombre de spires* est doublé, l'*inductance* quadruple.
2. Si la bobine est comprimée, l'*inductance* $L$ augmente.
3. Si la section transversale est agrandie, l'*inductance* $L$ augmente.
4. Si le champ magnétique dans la bobine est amplifié par un matériau approprié, magnétiquement conducteur (par exemple du fer), l'*inductance* $L$ augmente.

[question:EC305]

Si l'on comprime la bobine, $l$ diminue. Ainsi, l'*inductance* $L$ augmente.

[question:EC306]

Si l'on double la longueur de la bobine $l$, l'*inductance* $L$ doit être divisée par deux.

[question:EC307]

Si le nombre de spires $N$ est doublé, l'*inductance* $L$ est quadruplée.

Si le *nombre de spires* est réduit, l'*inductance* diminue, mais même avec une demi-spire ou un quart de spire, et même avec un simple morceau de *fil*, une faible inductance parasite est encore présente.

[question:EC304]

---

Nous qualifions de *ferromagnétiques* une classe spécifique de matériaux qui contiennent, au niveau atomique, de petits aimants élémentaires qui s'alignent sous l'influence d'un champ magnétique externe, augmentant ainsi fortement la *densité de flux magnétique* (avec laquelle nous ne nous préoccuperons pas pour l'instant). Parmi les éléments chimiques purs, seuls le fer, le cobalt et le nickel sont ferromagnétiques.

<indepth>
$\mu_r$, appelée aussi *perméabilité relative*, est très grande pour les matériaux ferromagnétiques (pour le fer, par exemple, dans la plage de $300\dots\num{10000}$).
</indepth>


[question:EB204]

Si l'on introduit un matériau ferromagnétique comme le fer dans la bobine, le champ magnétique est amplifié et l'*inductance* augmente.

Si nous introduisons dans une bobine cylindrique un noyau en *métal* bon conducteur (non ferromagnétique) comme l'*aluminium* ou le *cuivre*, l'*inductance* de la bobine diminue en revanche. Cela est dû au fait que le champ magnétique haute *fréquence* de la bobine induit des courants, appelés courants de Foucault, dans le noyau. Ces courants secondaires génèrent à leur tour des champs magnétiques qui s'opposent au champ magnétique de la bobine. Par conséquent, l'*inductance* diminue. Le champ magnétique à l'intérieur du noyau est ainsi réduit.

[question:EB205]

---

Commençons, comme pour le condensateur, par examiner le comportement en *courant continu* de la bobine : La bobine est connectée à une source de *tension continue* via une *résistance en série*, comme illustré dans la figure [ref:e_spule_einschalten]. Au moment de la mise sous tension, la montée du *courant* est d'abord retardée, de sorte que le *courant* n'augmente pas brusquement, mais progressivement jusqu'à sa valeur maximale.

La cause en est la règle de Lenz : lors de l'augmentation du *courant*, la bobine génère une *tension* d'auto-induction qui s'oppose au changement de *courant* – et donc à la cause. Cela limite la montée du *courant*. Comme aucun *courant* ne circule initialement, presque toute la *tension* appliquée chute aux bornes de la bobine. Avec l'augmentation du *courant*, cette *tension* d'induction diminue, tandis que le *courant* continue d'augmenter.

Une fois l'état stationnaire atteint, la bobine se comporte en *courant continu* approximativement comme un morceau de *fil*. La *tension* à ses bornes est alors pratiquement nulle. L'évolution temporelle de la *tension* aux bornes de la bobine est représentée dans la figure [ref:e_spule_einschalten_spannung].

<margin>
[picture:1016:e_spule_einschalten:Circuit pour étudier une bobine]
</margin>
<margin>
[picture:186:e_spule_einschalten_spannung:Évolution de la tension lors de la mise sous tension]
</margin>

[question:EC301]

---

Au moment de la coupure, la *tension* d'auto-induction cherche à maintenir l'écoulement du *courant*. La bobine agit alors comme un générateur, dont la *tension* d'induction est de polarité opposée à la précédente. Ainsi, la bobine se comporte exactement à l'opposé du condensateur. Ces phénomènes peuvent être bien observés à l'aide d'un oscilloscope comme dans la figure [ref:e_Spulenstrom].

<margin>
[photo:257:e_Spulenstrom:Comportement à l'enclenchement et au déclenchement de la tension de bobine et du courant de bobine]
</margin>

On peut donc aussi utiliser des bobines pour créer un *retard*. Dans la question suivante, le *courant* traversant la lampe 2 augmente plus lentement que celui traversant la lampe 1, car une bobine est placée en série, dont la *tension* d'auto-induction ne laisse le *courant* de mise sous tension augmenter que lentement.

[question:EC302]

Comme pour le condensateur, une bobine se comporte différemment selon qu'elle est connectée à une *tension continue* ou à une *tension alternative*. En technique radio, le comportement en *tension alternative* est particulièrement important. Nous allons donc maintenant examiner le comportement en courant alternatif.

La bobine présente, comme un condensateur, une *impédance* $X_{\textrm{L}}$, c'est-à-dire que, bien que le *fil* de la bobine n'ait qu'une très faible *résistance* ohmique (résistance du conducteur), un *courant* circule, mais qui diminue avec l'augmentation de la *fréquence* de la *tension alternative* :

$X_{L} = \omega \cdot L = 2\cdot\pi\cdot f \cdot L$

On peut voir à partir de la formule que l'*impédance* augmente avec la *fréquence* et diminue avec la baisse de la *fréquence*.

[question:EC303]
