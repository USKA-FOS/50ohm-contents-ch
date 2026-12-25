Dans la section [sec:stoerungen_elektronischer_geraete_1], nous avons déjà abordé les *perturbations* typiques des appareils et installations électroniques – par exemple, par rayonnement direct dans le boîtier ou par couplage dans les câbles d’alimentation – ainsi que les contre-mesures et comportements appropriés. Dans cette section, nous approfondissons encore un peu ces aspects.

[question:AJ105]

Si des interférences de réception surviennent sur des récepteurs numériques auto-construits, une cause possible peut être un blindage insuffisant du *récepteur*. Il est alors judicieux de monter la carte de circuit imprimé du récepteur dans un boîtier métallique mis à la terre. Une bonne protection contre les rayonnements est particulièrement indispensable pour éviter les *courants entrants*, notamment avec les récepteurs SDR ou les solutions auto-construites en technologie SDR. Inversement, cela réduit également les rayonnements indésirables émis par ces appareils.

[question:AJ103]

---

Dans la section [sec:stoerungen_elektronischer_geraete_1], nous avons déjà traité des couplages dans les câbles d’alimentation. Il existe cependant une autre contre-mesure que nous allons examiner plus en détail ci-après. Si des *perturbations* pénètrent via le câble d’alimentation, l’installation d’un *filtre secteur* sous forme de *filtre passe-bas* (cf. figure [ref:a_netzfilter] et figure [ref:a_netzfilter_draw]) est recommandée. Ces filtres sont disponibles en tant qu’appareils finis, en respectant les prescriptions VDE.

[question:AJ116]
[question:AJ117]
[question:AJ118]

<margin>
[photo:244:a_netzfilter:Filtre secteur]
[picture:367:a_netzfilter_draw:Circuit d’un filtre secteur]
</margin>

Différents modes de transmission ont, en raison de leurs caractéristiques de modulation, des effets différents sur les *perturbations* des appareils et câbles. En particulier, les modes de modulation CW et SSB (dont l’*amplitude* varie rapidement) entraînent souvent des *perturbations* dans les câbles de haut-parleurs et une rectification consécutive de la *haute fréquence* au niveau des jonctions base-émetteur dans la partie BF des amplificateurs. La jonction base-émetteur se comporte ici comme une *diode* et redresse la HF. La BF ainsi démodulée devient alors audible dans les haut-parleurs.

[question:AJ107]
[question:AJ106]

Pour protéger un récepteur DAB+ ($\qtyrange{174}{230}{\mega\hertz}$) du *signal* puissant d’un émetteur proche en $\qty{2}{\meter}$, un *filtre passe-haut* doit être installé sur le câble d’*antenne*. Cela n’est cependant efficace qu’avec des antennes de réception passives. Les préamplificateurs d’antenne non sélectifs, en particulier, sont rapidement *surmodulés* par les *signaux* d’émission voisins, car ils amplifient une large *bande de fréquences*.
Pour les antennes de réception actives, un *filtre passe-haut* doit être installé avant le préamplificateur d’antenne.
Lors de l’installation de *filtres*, il faut également tenir compte de l’affaiblissement d’insertion des *filtres* dans la bande passante, par exemple pour un *filtre passe-haut* sur un câble de télévision par satellite. Celui-ci doit être aussi faible que possible et ne pas dépasser $\qtyrange{2}{3}{\dB}$ pour laisser passer le *signal reçu* souhaité aussi librement que possible.

[question:AJ114]
[question:AJ108]

En principe, il est judicieux d’installer un *filtre passe-bas* avec une *fréquence de coupure* de $\qtyrange{30}{40}{\mega\hertz}$ derrière un émetteur ondes courtes puissant. L’utilisation d’un accordeur d’*antenne* en configuration passe-bas (filtre Pi ou LC) peut également produire un effet passe-bas qui supprime efficacement les *émissions d’harmoniques*.

[question:AJ112]
[question:AJ104]

Les *signaux* d’émission puissants d’une station de radioamateur peuvent provoquer des interférences de réception, des *bruits parasites* ou des coupures/artefacts/silence (notamment sur les récepteurs numériques comme DAB+) sur les récepteurs DAB+, TV et FM. Ces *perturbations* sont souvent causées par la *surmodulation* de l’entrée du *récepteur* due aux forts niveaux de *signal* sur le lieu de réception et entraînent une *réduction* de la *sensibilité* du *récepteur* ou la *surmodulation* de l’étage d’entrée du *récepteur*.

[question:AJ110]
[question:AJ111]
[question:AJ109]

Pour éviter les problèmes mentionnés ci-dessus, le radioamateur doit donc toujours travailler avec la *puissance d’émission* minimale nécessaire pour une communication satisfaisante.

[question:AJ101]

Pour *découpler* les perturbations HF dans les *circuits* et appareils, on utilise souvent des *condensateurs* de découplage. Ceux-ci doivent avoir la propriété de dériver la HF vers la *masse* aussi efficacement que possible. Les *condensateurs* céramiques conviennent particulièrement bien à cet effet. Les *condensateurs* électrolytiques et à film plastique sont inadaptés, car leur *structure* bobinée leur confère une *inductance* propre élevée. Pour les *condensateurs* au tantale, un *condensateur* céramique est souvent connecté en parallèle en raison de ses meilleures propriétés de dérivation HF, car seuls ils ne conviennent qu’aux fréquences HF moyennes jusqu’à environ $\qty{30}{\mega\hertz}$, tandis que les *condensateurs* céramiques peuvent *découpler* des fréquences bien plus élevées.
Pour dériver efficacement les perturbations HF, une mise à la terre efficace avec une faible *impédance* doit être présente.

[question:AJ119]
[question:AJ102]

Dans les câbles d’*alimentation électrique* des étages HF, on utilise souvent des selfs HF. Celles-ci représentent une impédance série pour la *haute fréquence* et bloquent efficacement les *courants entrants* haute fréquence dans les étages ainsi que les retours HF vers l’*alimentation électrique* des étages.
En raison de leur *structure* bobinée, ces selfs ont également des capacités propres, de sorte qu’avec leur *inductance*, elles forment des points de résonance indésirables (*circuits oscillants*). Cela peut entraîner dans les étages HF des *résonances parasites*, provoquées par les *résonances propres* des selfs HF. Les résonances parasites peuvent influencer négativement les caractéristiques des étages HF. Cela peut conduire à des effets de rétroaction indésirables, notamment sur les amplificateurs, ainsi qu’à des creux dans les caractéristiques de puissance des étages HF.

[question:AJ214]
