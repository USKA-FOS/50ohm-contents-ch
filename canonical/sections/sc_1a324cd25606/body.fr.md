% Halbleiter II
% DF2DR 2024-08-19

La matière première de notre monde moderne est constituée de matériaux semi-conducteurs. Raison suffisante pour s'y intéresser un peu plus en détail. Les semi-conducteurs ont une structure de réseau cristallin, c'est-à-dire que leurs atomes sont arrangés de manière périodique.

<margin>
[picture:854:a_silizium_halbleiter:Cristal semi-conducteur au silicium]
</margin>

Tous les matériaux semi-conducteurs ont deux propriétés en commun :

---

Il existe un *intervalle de bande d'énergie*, qui est une conséquence de la structure périodique. Cela signifie que les électrons dans le cristal ne peuvent pas occuper certaines énergies. L'énergie la plus élevée que peuvent avoir les électrons liés aux atomes s'appelle l'*énergie de la bande de valence*. Comme les électrons sont tous liés aux atomes du réseau, ils ne peuvent pas contribuer au flux de courant. Il existe d'autres états d'énergie que les électrons peuvent atteindre – ils se situent dans la *bande de conduction*, qui se trouve au-dessus du bord de la bande de valence d'une valeur égale à l'intervalle de bande. Les électrons dans la bande de conduction peuvent contribuer au flux de courant si nous appliquons une tension à l'échantillon de semi-conducteur. Pour cela, ils ont besoin d'une énergie supérieure à l'intervalle de bande. Ils peuvent acquérir cette énergie sous forme d'énergie thermique, c'est pourquoi les semi-conducteurs de haute pureté sont de très bons isolants à basse température.

[question:AB104]

<margin>
L'énergie de l'intervalle de bande est déterminée par la composition chimique du semi-conducteur. Comparé au Si, le Ge a une énergie d'intervalle nettement plus petite, le GaAs et l'InP une légèrement plus grande et le GaN une énergie d'intervalle beaucoup plus grande.
</margin>

Le silicium (Si) et le germanium (Ge) sont des *semi-conducteurs élémentaires* (comme d'ailleurs le diamant, qui est du carbone cristallin). Il existe aussi des composés chimiques qui sont des semi-conducteurs (*semi-conducteurs composés*), comme l'arséniure de gallium (GaAs), le phosphure d'indium (InP) ou encore le nitrure de gallium (GaN).

---

Les matériaux avec un intervalle de bande d'énergie ne sont qualifiés de semi-conducteurs que s'ils sont en plus *dopables*. Leur conductivité peut être modifiée dans de larges limites par une contamination intentionnelle du matériau semi-conducteur de haute pureté. Ainsi, l'arsenic (As), comparé aux semi-conducteurs élémentaires, possède un électron de plus dans sa couche électronique externe. Cet électron peut très facilement et avec peu d'énergie devenir un électron libre dans la bande de conduction. Un tel dopage s'appelle un *dopage de type N*.

<margin>
[picture:855:a_n_dotierung:Dopage de type N]
</margin>

---

Mais que se passe-t-il si nous contaminons le semi-conducteur avec un matériau qui a un électron de moins dans sa couche électronique externe ? Une telle lacune électronique s'appelle un *trou*. Comme l'atome était neutre auparavant, la lacune électronique possède une charge positive. Les trous peuvent également se déplacer dans le cristal et contribuer à un flux de courant. Un tel dopage s'appelle un *dopage de type P*.

<margin>
[picture:856:a_p_dotierung:Dopage de type P]
</margin>

En résumé, nous pouvons constater :
* Le dopage de type N crée un excès d'électrons dans le semi-conducteur.
* Le dopage de type P crée un excès de trous dans le semi-conducteur.

[question:AB105]
[question:AB106]
[question:AB107]

---

Si l'on combine, dans un cristal mais spatialement séparées, des zones dopées de type P et des zones dopées de type N, un échange de porteurs de charge a lieu au niveau du plan de contact : les électrons se déplacent de la zone dopée de type N vers la zone dopée de type P, les trous se déplacent de la zone dopée de type P vers la zone dopée de type N. Ce mouvement de porteurs de charge, provoqué par les différences de densité d'électrons et de trous, s'appelle le courant de diffusion.

Cette séparation de charges crée d'autre part un champ électrique d'effet opposé, qui conduit à un courant de champ. À l'équilibre (sans tension appliquée de l'extérieur), les effets de la diffusion et du champ électrique se compensent exactement. Entre les zones P et N apparaît une région sans porteurs de charge libres, que l'on appelle *zone de déplétion* ou *couche de blocage*. Une telle structure constitue une *diode PN*.

[question:AB108]

<margin>
[picture:857:a_pn_uebergang:Jonction PN]
</margin>

---

Maintenant, nous appliquons de l'extérieur une tension qui est plus positive sur la zone P (*anode*) que sur la zone N (*cathode*). L'électrode positive attire les électrons à travers la zone de déplétion et l'électrode négative attire les trous. La zone de déplétion est réduite, un courant s'établit. Cela représente le fonctionnement en *sens direct*.

<margin>
[picture:956:a_pn_uebergang_mit_spannung:Jonction PN avec tension externe]
</margin>

[question:AC402]

---

Si nous inversons maintenant la tension, la zone de déplétion s'élargit, le flux de courant s'arrête. C'est le *fonctionnement en blocage* de la diode.

<margin>
[picture:957:a_pn_uebergang_mit_spannung:Jonction PN avec tension externe]
</margin>


[question:AB109]