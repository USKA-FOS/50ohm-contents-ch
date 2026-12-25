L’affichage de fréquence d’un récepteur peut également être vérifié. Contrairement à un émetteur, la fréquence de réception réglée ne peut généralement pas être mesurée simplement à l’aide d’un fréquencemètre sur une sortie de l’appareil radio. Le signal HF reçu est déjà traité tôt dans le récepteur et converti, par exemple, en une fréquence intermédiaire.

Pour vérifier l’affichage de fréquence, on utilise donc un signal de référence aussi précis que possible. Pour cela, un générateur de fréquence ou un oscillateur de référence précis de fréquence connue est connecté à l’entrée d’antenne du récepteur. Ensuite, le récepteur est accordé sur ce signal et son affichage de fréquence est comparé à la fréquence connue du signal de référence.

Plus la référence utilisée est précise, plus l’affichage de fréquence du récepteur peut être vérifié ou calibré avec précision. Les oscillateurs synchronisés par GPS ou les oscillateurs à quartz de haute qualité stabilisés en température (OCXO) sont particulièrement adaptés.

<attention>
Un générateur de fréquence connecté directement peut facilement endommager une entrée de récepteur. En cas de doute, la mesure doit être commencée avec la tension la plus basse du générateur et un atténuateur.
</attention>

[question:AI511]
[question:AI504]

---

Pour les émetteurs, la mesure de fréquence est plus simple. Un fréquencemètre est connecté via un atténuateur à la prise d’antenne. Cette mesure n’a de sens, bien sûr, qu’avec une porteuse non modulée, c’est-à-dire un sinus aussi pur que possible.

<indepth>
Les émetteurs SSB ne produisent aucun signal sans modulation. Pour mesurer leur fréquence d’émission, on peut injecter un signal audio de fréquence connue dans la prise microphone. À la valeur mesurée par le fréquencemètre à la sortie de l’émetteur, on soustrait, pour USB, la fréquence audio afin d’obtenir la fréquence de la porteuse non émise. Pour LSB, elle est ajoutée.
</indepth>

[question:AI502]
[question:AI501]

Une fréquence peut également être déterminée avec un oscilloscope. Cependant, pour des mesures de fréquence précises, un oscilloscope est généralement moins adapté qu’un fréquencemètre dédié, car sa base de temps et sa méthode de mesure sont spécifiquement conçues pour une haute précision et une haute résolution en fréquence.

[question:AI503]

---

Les fréquencemètres simples fonctionnent souvent avec un *temps de porte*. Pendant ce temps, l’appareil compte les périodes ou les fronts ou les passages par zéro du signal d’entrée. La fréquence est ensuite calculée à partir du nombre d’oscillations comptées et du temps de porte connu. Avec un temps de porte d’une seconde, la détermination de la fréquence est particulièrement simple : si, par exemple, $\num{1000}$ périodes sont comptées, la fréquence mesurée est de $\qty{1000}{\hertz}$.

<margin>
[picture:1126:a_frequenzmessung_torzeit:Comptage d’un signal d’une fréquence de $\qty{1,1}{\kilo\hertz}$ avec des temps de porte très courts]
</margin>

La *résolution en fréquence* $\Delta f$ indique la plus petite différence de fréquence entre deux valeurs mesurées que le fréquencemètre peut encore distinguer ou afficher. Pour un fréquencemètre simple à comptage direct, la résolution en fréquence est déterminée par le temps de porte $T_\mathrm{G}$ :

$\Delta f = \frac{1}{T_\mathrm{G}}$

L’effet du temps de porte, ou de la résolution en fréquence, sur le résultat de la mesure est illustré par la figure [ref:a_frequenzmessung_torzeit]. Dans les deux cas, le même signal d’une fréquence réelle de $\qty{1,1}{\kilo\hertz}$ est mesuré.

Avec un temps de porte de seulement $\qty{1}{\milli\second}$, une seule période est comptée. Le fréquencemètre en déduit une valeur mesurée de $\qty{1}{\kilo\hertz}$. Le temps de porte court ne permet donc ici qu’une résolution en fréquence de $\qty{1}{\kilo\hertz}$.

Si le temps de porte est prolongé à $\qty{10}{\milli\second}$, $\num{11}$ périodes peuvent déjà être comptées. Cela donne une valeur mesurée de $\qty{1,1}{\kilo\hertz}$. La résolution en fréquence est maintenant de $\qty{100}{\hertz}$, ce qui permet d’afficher également le chiffre supplémentaire de la fréquence.

Plus le temps de porte est long, plus le nombre de périodes comptées est élevé et plus la résolution en fréquence est fine. En revanche, un temps de porte court a l’avantage de permettre une mise à jour plus fréquente de l’affichage. Le choix du temps de porte implique donc un compromis entre une mise à jour rapide et une haute résolution en fréquence. La précision de la mesure de fréquence doit être distinguée de la résolution. Elle dépend notamment de la précision de la base de temps du fréquencemètre.

[question:AI505]