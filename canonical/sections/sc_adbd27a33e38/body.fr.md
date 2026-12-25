% Dépendance en fréquence de la distance de protection des personnes :

L'[Office fédéral de l'environnement (OFEV)](https://www.bafu.admin.ch/de/elektrosmog-grenzwerte) informe sur son site des valeurs limites pour la protection contre les rayonnements non ionisants. Concernant l'effet biologique des champs haute fréquence sur le corps humain, il est établi que :
  
* Les champs électromagnétiques haute fréquence sont absorbés par le corps.
* L'intensité de l'absorption d'énergie dépend de l'intensité et de la fréquence des champs électromagnétiques.
* Les effets de force et un effet thermique des champs haute fréquence sont clairement démontrés.
* L'effet thermique est déterminant pour les effets sanitaires potentiels chez l'humain.

% Source allemande distante : [Office fédéral de radioprotection](https://50ohm.de/bfs)

Le point 2 est important pour répondre à la question : *l'absorption d'énergie du corps humain dépend de la fréquence*.

[question:EK101]

% Dépendance temporelle de la distance de protection des personnes :

---

<tip>
Les valeurs limites n'ont pas besoin d'être mémorisées pour l'examen et sont toujours mentionnées dans la question lors de l'examen.
</tip>

Dans l'[Ordonnance sur la protection contre le rayonnement non ionisant (ORNI)](https://www.fedlex.admin.ch/eli/cc/2000/38/de), les valeurs limites d’immission sont fixées dans l'annexe 2. Les dispositions suivantes s'appliquent :

* La valeur efficace de l'intensité de champ, moyennée quadratiquement sur la *durée de moyenne* définie (cf. figure [ref:e_grenzwerte_avg]), est déterminante. Elle est de *6 minutes* de $\qty{100}{\kilo\hertz}$ à $\qty{10}{\giga\hertz}$, elle est plus courte à des fréquences plus élevées.
* Pour les signaux pulsés, une valeur limite supplémentaire s'applique pour la valeur efficace moyennée pendant la durée de l'impulsion, par exemple $\qty{900}{\volt\per\meter}$ dans la plage $\qtyrange{10}{400}{\mega\hertz}$.

% Source allemande distante : [Ordonnance sur les champs électromagnétiques (26. BImSchV)](https://50ohm.de/BImSchV) avec les figures 980 (Valeur de crête instantanée) et 981 (Champs pulsés)

<margin>
[picture:979:e_grenzwerte_avg:Valeurs limites d’immission de l'intensité de champ électrique selon l'ORNI, annexe 2 (Valeur efficace, moyennée sur la durée de moyenne)]
</margin>


En radioamateurisme, on n'émet généralement pas en permanence. La moyenne prend en compte les pauses d'émission. Une valeur limite importante est $\qty{28}{\volt\per\meter}$, qui est valable pour la plage de $\qtyrange{10}{400}{\mega\hertz}$, donc pour un grand nombre de bandes radioamateurs, et qui apparaît dans plusieurs questions d'examen suivantes sur la protection des personnes.



[question:EK109]

---

Quand un radioamateur doit-il prouver par calcul le respect de l'ORNI ? La puissance rayonnée effective est déterminante : si une antenne émet avec plus de $\qty{6}{\watt}$ ERP, un calcul des immissions de rayonnement non ionisant est nécessaire. Cela s'applique également à une antenne installée seulement temporairement. Déjà une station avec $\qty{100}{\watt}$ sur un dipôle dépasse nettement cette limite.

En plus des valeurs limites d’immission, une valeur limite d'installation doit être respectée dans les lieux à usage sensible, si une installation avec plus de $\qty{6}{\watt}$ ERP émet plus de 800 heures par an. Ce n'est que rarement le cas en radioamateurisme (voir section [sec:effektive_strahlungsleistung_erp_1]).

[question:VT001]
[question:VT002]
[question:VT004]
[question:VT005]
