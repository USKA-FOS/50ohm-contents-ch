% Dépendance en fréquence de la distance de protection des personnes :

L'[Office fédéral de l'environnement (OFEV)](https://www.bafu.admin.ch/de/elektrosmog-grenzwerte) informe sur son site des valeurs limites pour la protection contre les rayonnements non ionisants. Concernant l'effet biologique des champs haute fréquence sur le corps humain, il est établi que :
  
* Les champs électromagnétiques haute fréquence sont absorbés par le corps.
* L'intensité de l'absorption d'énergie dépend de l'intensité et de la fréquence des champs électromagnétiques.
* Les effets de force et un effet thermique des champs haute fréquence sont clairement démontrés.
* L'effet thermique est déterminant pour les effets sanitaires potentiels chez l'humain.

% Source allemande distante : [Bundesamt für Strahlenschutz](https://50ohm.de/bfs)

Le point 2 est important pour répondre à la question : *l'absorption d'énergie par le corps humain dépend de la fréquence*.

[question:EK101]

% Dépendance temporelle de la distance de protection des personnes :

---

<tip>
Les valeurs limites n'ont pas besoin d'être apprises par cœur pour l'examen et sont toujours mentionnées dans la question lors de l'examen.
</tip>

Dans l'[Ordonnance sur la protection contre le rayonnement non ionisant (ORNI)](https://www.fedlex.admin.ch/eli/cc/2000/38/de), les valeurs limites d’immission sont fixées dans l'annexe 2. Les règles suivantes s'appliquent :

* La valeur efficace de l'intensité de champ est déterminante, moyennée quadratiquement sur la *durée de moyennage* définie (cf. figure [ref:e_grenzwerte_avg]). Elle est de *6 minutes* entre $\qty{100}{\kilo\hertz}$ et $\qty{10}{\giga\hertz}$, et elle est plus courte pour les fréquences plus élevées.
* Pour les signaux pulsés, une valeur limite supplémentaire s'applique pour la valeur efficace moyennée sur la durée de l'impulsion, par exemple $\qty{900}{\volt\per\meter}$ dans la plage $\qtyrange{10}{400}{\mega\hertz}$.

% Source allemande distante : [Verordnung über elektromagnetische Felder (26. BImSchV)](https://50ohm.de/BImSchV) avec les figures 980 (Valeur de crête instantanée) et 981 (Champs pulsés)

<margin>
[picture:979:e_grenzwerte_avg:Valeurs limites d’immission de l'intensité de champ électrique selon l'ORNI, annexe 2 (Valeur efficace, moyennée sur la durée de moyennage)]
</margin>


En radioamateurisme, on n'émet généralement pas en permanence. La moyenne tient compte des pauses d'émission. Une valeur limite importante est $\qty{28}{\volt\per\meter}$, valable pour la plage de $\qtyrange{10}{400}{\mega\hertz}$, donc pour de nombreuses bandes radioamateur, et qui apparaît dans plusieurs questions d'examen suivantes sur la protection des personnes.



[question:EK109]

---

Quand faut-il un calcul des immissions de rayonnement non ionisant ? Les valeurs limites d’immission ne connaissent pas de seuil de puissance. Elles doivent être respectées partout où des personnes peuvent se trouver (ORNI art. 13). La construction d'une antenne implique donc toujours un calcul des immissions, même pour une station de $\qty{100}{\watt}$ sur un dipôle. Pour une antenne montée seulement quelques heures, il est également pertinent, car des personnes peuvent aussi se trouver à proximité.

Le seuil de $\qty{6}{\watt}$ ERP ne joue un rôle que pour la *valeur limite d'installation* plus stricte. Elle doit être respectée en plus dans les lieux à usage sensible, lorsqu'une installation émettant plus de $\qty{6}{\watt}$ ERP fonctionne au moins 800 heures par an (ORNI annexe 1, chiffre 71). C'est rarement le cas en radioamateurisme (voir section [sec:effektive_strahlungsleistung_erp_1]).

[question:VT001]
[question:VT002]
[question:VT004]
[question:VT005]
