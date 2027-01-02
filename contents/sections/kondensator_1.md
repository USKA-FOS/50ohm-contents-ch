Un composant très important et fréquemment utilisé en technique radio et en électronique est le condensateur. Comme le montre la figure [ref:e_kondensator_aufbau], un condensateur est constitué en principe de deux surfaces conductrices (plaques, couches ou électrodes), séparées l'une de l'autre par un isolant – le diélectrique.


<margin>
[picture:922:e_kondensator_aufbau:Structure de principe d'un condensateur]
</margin>

Les dimensions géométriques déterminent une propriété importante d'un condensateur, c'est sa capacité à stocker des charges. Cette capacité est appelée capacité et la lettre de formule $C$ est utilisée pour celle-ci. Plus la capacité est grande, plus les charges électriques $Q$ stockées peuvent être importantes. Si la tension appliquée est augmentée, davantage de charges sont également stockées.

La formule suivante montre la relation.

$Q = C \cdot U $

Cette formule ne figure pas dans le recueil de formules et n'est pas nécessaire pour l'examen.

<unit>
L'unité de la charge $Q$ est $\unit{\ampere\second}$
</unit>

<unit>
L'unité de la capacité $C$ est $\unit{\ampere\second\per\volt}$ ou en abrégé *farad* $\unit{\farad}$ en l'honneur du naturaliste anglais Michael Faraday (1791 - 1867). $\qty{1}{\farad}$ est la capacité d'un condensateur dans lequel une charge de $\qty{1}{\ampere\second}$ est stockée sous une tension de $\qty{1}{\volt}$.
</unit>

[question:EA101]

Lorsqu'une tension est appliquée à un condensateur, un champ électrique $E$ apparaît entre les plaques conductrices. Nous avons déjà appris cette relation dans le chapitre sur le champ électrique : plus la tension appliquée est élevée et plus la distance entre les plaques est petite, plus le champ électrique est fort. Mathématiquement, cela peut s'exprimer par :

$E = \frac{U}{d}$

Pour calculer la capacité d'un condensateur à partir de ses dimensions, on utilise la formule suivante du recueil de formules :

---

$C = \frac{\varepsilon_0 \cdot \varepsilon_r \cdot A}{d}$

Les grandeurs individuelles de la formule sont détaillées ci-dessous :

- $A$ est la surface en regard des plaques conductrices
- $d$ est la distance entre les surfaces
- $\varepsilon_0 = \qty{0,885e-11}{\ampere\second\per\volt\meter}$ est la permittivité du vide, une constante universelle
- $\varepsilon_r$ (prononcer « epsilon R ») est une propriété spécifique de l'isolant (diélectrique) appelée permittivité relative, qui dépend du matériau utilisé. Le tableau [ref:e_Dielektrizitätszahl] avec les valeurs des matériaux se trouve également dans le recueil de formules.

<margin>
| Matériau | $\varepsilon_r$  |
| air (sec) | 1,00059 |
| PE plein (polyéthylène) | 2,29 |
| mousse de PE | 1,5 |
| PTFE (Teflon) | 2,0 |
[table:e_Dielektrizitätszahl:Permittivité relative $\varepsilon_r$ ]
</margin>

À l'aide de cette formule, on peut déjà résoudre une série de questions d'examen. On constate d'abord que la tension $U$ n'apparaît pas dans la formule.

[question:EC205]

La capacité d'un condensateur diminue lorsque la distance entre les plaques augmente.

[question:EC204]
[question:EC203]

---

Considérons d'abord le condensateur en régime continu. La figure [ref:e_stromkreis_kondensator] montre un circuit pour charger un condensateur. On suppose que le condensateur $C$ est initialement déchargé, c'est-à-dire qu'il ne stocke encore aucune charge électrique. Lorsque l'interrupteur est fermé, le condensateur $C$ est connecté à une source de tension continue (batterie) via une résistance $R$.

La tension appliquée crée un champ électrique entre les plaques du condensateur. Ce champ provoque un déplacement de charges : les électrons sont poussés du pôle négatif de la source de tension vers la plaque du condensateur connectée, formant ainsi un excès d'électrons à cet endroit. Simultanément, des électrons sont retirés de la plaque opposée vers le pôle positif de la source de tension, créant ainsi un déficit d'électrons à cet endroit. Bien qu'aucun courant ne traverse le diélectrique, cette séparation de charges conduit à la charge du condensateur.

<margin>
[picture:1015:e_stromkreis_kondensator:Circuit pour charger un condensateur]
</margin>

---

Cela signifie : au début, un courant élevé circule, limité uniquement par la résistance $R$. Avec le temps, de plus en plus de charges sont stockées dans le condensateur. Ainsi, le courant diminue continuellement, tandis que la tension $U_C$ aux bornes du condensateur augmente, jusqu'à ce que celui-ci soit complètement chargé. Dans cet état, finalement, aucun courant ne circule plus.

Ce processus ne se produit pas instantanément, mais avec un retard temporel. La tension aux bornes du condensateur augmente alors selon une fonction dite exponentielle, comme le montre la figure [ref:e_ladekurve_c]. La durée de ce processus de charge dépend de la résistance en série : plus la résistance est grande, plus il faut de temps pour que le condensateur soit « complètement » chargé. Avec un oscilloscope, comme le montre la figure [ref:e_lade_entladespannung_mit_oszilloskop], que nous avons déjà rencontré, on peut observer et étudier de manière illustrative cette évolution temporelle.

<margin>
[picture:185:e_ladekurve_c:Tension de charge d'un condensateur]
</margin>

<margin>
[photo:247:e_lade_entladespannung_mit_oszilloskop:Tension de charge et de décharge aux bornes d'un condensateur]
</margin>
 
Lors du processus de décharge, le courant circule dans le sens opposé au courant de charge et la tension aux bornes du condensateur diminue lentement.

[question:EC201]

Dans le cas du courant alternatif et des tensions alternatives, nous devons prendre en compte un autre aspect important : un condensateur se comporte comme une résistance dépendant de la fréquence. Celle-ci peut être décrite par la relation

$|X_C| = \frac{1}{\omega\cdot C} = \frac{1}{2\pi\cdot f \cdot C}$

et est appelée réactance capacitive $X_C$ (cf. recueil de formules).

Nous n'apprendrons les fondements physiques exacts que dans la section [sec:kondensator_2]. Cependant, il est déjà important de savoir que la résistance d'un condensateur est inversement proportionnelle à la fréquence : si l'on diminue la fréquence, la réactance capacitive $X_C$ augmente. Si l'on augmente la fréquence, la résistance diminue en conséquence.

[question:EC202]

---

Nous avons maintenant déjà appris quelques propriétés électriques fondamentales d'un condensateur, et dans la suite, nous allons nous intéresser aux différentes formes de construction. La figure [ref:e_kondensatorvarianten] montre différentes variantes de condensateurs.

<margin>
[photo:206:e_kondensatorvarianten:Variantes de condensateurs]
</margin>

Comme diélectrique, c'est-à-dire couche isolante, différents matériaux peuvent être utilisés :

1. L'air pour le condensateur variable à air ou le trimmer à air
2. La feuille plastique pour le condensateur à enroulement de film
3. La céramique pour les condensateurs HF à facteur de qualité élevé et pour les condensateurs CMS
4. L'oxyde métallique pour le condensateur électrolytique.

Selon la construction, on distingue également :

* Les condensateurs fixes sous forme de condensateurs céramiques, condensateurs à film et condensateurs électrolytiques
* Les condensateurs variables sous forme de condensateurs variables et de condensateurs ajustables (trimmers)

---

Les *condensateurs à air* et les *condensateurs céramiques*, comme le montre la figure [ref:e_aufbau_keramik_c], sont par exemple volontiers utilisés pour les filtres HF. Nous verrons pourquoi dans la section [sec:schwingkreis_1].

<margin>
[picture:923:e_aufbau_keramik_c: Condensateur céramique]
</margin>

Les *condensateurs électrolytiques* (en abrégé ELKO), comme le montre la figure [ref:e_spannungsfestigkeit_elkos], contiennent une fine feuille d'ALU rugueuse, plongée dans un électrolyte (par exemple du borax). L'électrolyte provoque une oxydation chimique de la surface de l'aluminium. La couche d'oxyde qui se forme est très fine et donc la capacité augmente très fortement pour une taille réduite. Cependant, la fine couche n'a qu'une tenue en tension limitée, indiquée sur l'ELKO.
Les condensateurs électrolytiques ne doivent être utilisés qu'en tension continue. La polarité doit donc être respectée, sinon la couche d'oxyde se dégrade et la tenue en tension diminue. Le condensateur est détruit. Tous les autres condensateurs peuvent également être connectés en tension alternative.
[question:EC207]

<margin>
[photo:198:e_spannungsfestigkeit_elkos:Condensateurs électrolytiques avec des tenues en tension de 16 volts et 25 volts]
</margin>

Pour les condensateurs à enroulement de film, les matières plastiques sont transformées en feuilles extrêmement minces par des procédés spéciaux, pourvues d'électrodes, puis soit enroulées en un enroulement, soit empilées à partir de couches individuelles et assemblées en un condensateur, comme le montre la figure [ref:e_aufbau_wickel_c]. Outre les condensateurs céramiques et les condensateurs électrolytiques, ils comptent parmi les types de construction de condensateurs les plus utilisés.

<margin>
[picture:49:e_aufbau_wickel_c:Condensateur à enroulement de film]
</margin>

Les condensateurs variables sont souvent utilisés dans les étages de puissance et les réseaux d'adaptation. Leur capacité peut être réglée en montant une partie des plaques du condensateur sur un axe isolé et en la faisant tourner entre des plaques fixes. Ainsi, la surface de chevauchement effective des plaques change, et donc la capacité, comme le montre la figure [ref:e_drehkondensator]. Les condensateurs ajustables fonctionnent selon un principe similaire, mais ne sont pas prévus pour un réglage régulier. Ils servent plutôt à l'équilibrage ponctuel ou occasionnel de circuits, par exemple lors de la mise en service ou de l'étalonnage.

[question:EC206]

<margin>
 [picture:840:e_drehkondensator:Structure d'un condensateur variable]
</margin>

Les symboles de circuit utilisés pour les différents condensateurs diffèrent également, comme le montre la figure [ref:e_kondensator_schaltzeichen].

<margin>
[picture:924:e_kondensator_schaltzeichen:Symboles de circuit de différents types de condensateurs]

Correspondance des symboles :
a) Condensateur fixe
b) Condensateur polarisé / condensateur électrolytique (Elko) / condensateur au tantale
c) Condensateur variable (Drehko)
d) Condensateur ajustable pour des fins d'équilibrage
</margin>
