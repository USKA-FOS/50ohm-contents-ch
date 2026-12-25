% Dépendance en fréquence de la distance de protection des personnes :

L'[Office fédéral de l'environnement (OFEV)](https://www.bafu.admin.ch/de/elektrosmog-grenzwerte) informe sur son site des valeurs limites pour la protection contre les rayonnements non ionisants. Concernant l'effet biologique des champs haute fréquence sur le corps humain, il est établi que :
  
* Les champs électromagnétiques haute fréquence sont absorbés par le corps.
* L'intensité de l'absorption d'énergie dépend de l'intensité et de la fréquence des champs électromagnétiques.
* Les effets de force et un effet thermique des champs haute fréquence sont clairement démontrés.
* L'effet thermique est déterminant pour les effets sanitaires potentiels chez l'humain.

% Source allemande distante : [Bundesamt für Strahlenschutz](https://50ohm.de/bfs)

Le point 2 est important pour répondre à la question : l'absorption d'énergie du corps humain dépend de la fréquence.

[question:EK101]

% Dépendance temporelle de la distance de protection des personnes :

Dans l'[Ordonnance sur la protection contre le rayonnement non ionisant (ORNI)](https://www.fedlex.admin.ch/eli/cc/2000/38/de), les valeurs limites d’immission sont fixées dans l'annexe 2. La règle suivante s'applique :

* La valeur efficace de l'intensité de champ, moyennée sur 6 minutes, est déterminante (en $\unit{\volt\per\meter}$ en fonction de la fréquence en $\unit{\mega\hertz}$, cf. figure [ref:e_grenzwerte_avg]).
* Pour les signaux pulsés, une valeur limite supplémentaire s'applique pour la valeur efficace moyennée sur la durée de l'impulsion, par exemple $\qty{900}{\volt\per\meter}$ dans la plage $\qtyrange{10}{400}{\mega\hertz}$.

% Source allemande distante : [Verordnung über elektromagnetische Felder (26. BImSchV)](https://50ohm.de/BImSchV) avec les figures 980 (Valeur de crête instantanée) et 981 (Champs pulsés)

<margin>
[picture:979:e_grenzwerte_avg:Valeurs limites d’immission de l'intensité de champ électrique selon l'ORNI, annexe 2 (Valeur efficace, moyennée sur 6 minutes)]
</margin>

---

Comme l'émission n'est pas permanente, nous utilisons généralement la valeur quadratique moyenne de l'intensité de champ ($\unit{\volt\per\meter}$), moyennée sur une période de 6 minutes. Une valeur importante ici est $\qty{28}{\volt\per\meter}$, qui est valable pour la plage de $\qtyrange{10}{400}{\mega\hertz}$, donc pour de nombreuses bandes radioamateur, et apparaît dans certaines questions d'examen suivantes sur la protection des personnes.

<tip>
Les valeurs limites ne doivent pas être apprises par cœur pour l'examen et sont toujours mentionnées dans la question lors de l'examen.
</tip>

[question:EK109]

---

Quand un radioamateur doit-il prouver par calcul le respect de l'ORNI ? La puissance rayonnée effective est déterminante : si une antenne émet avec plus de $\qty{6}{\watt}$ ERP, un calcul des immissions de rayonnement non ionisant est nécessaire. Cela vaut aussi pour une antenne installée temporairement. Déjà une station avec $\qty{100}{\watt}$ sur un dipôle dépasse nettement cette limite.

En plus des valeurs limites d’immission, une valeur limite d'installation doit être respectée aux endroits à usage sensible, si une installation avec plus de $\qty{6}{\watt}$ ERP émet plus de 800 heures par an. C'est rarement le cas en radioamateurisme (voir section [sec:effektive_strahlungsleistung_erp_1]).

[question:VT001]
[question:VT002]
[question:VT004]
[question:VT005]
