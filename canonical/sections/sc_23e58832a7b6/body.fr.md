Lors de la numérisation d'un signal analogique, deux propriétés doivent être examinées : à quels instants le signal est-il mesuré et avec quelle précision les valeurs mesurées peuvent-elles être représentées ? Les deux étapes correspondantes sont appelées *échantillonnage* et *quantification*.

Les termes *à temps continu*, *à temps discret*, *à valeurs continues* et *à valeurs discrètes* décrivent deux propriétés indépendantes d'un signal. D'une part, on peut considérer si le signal est défini à tout instant. D'autre part, on peut considérer s'il peut prendre des valeurs arbitraires.

Un signal analogique idéal est à la fois *à temps continu* et *à valeurs continues*. Il est défini à tout instant et peut prendre, dans son intervalle de valeurs, n'importe quelle valeur intermédiaire. Un tel signal est illustré dans la figure [ref:a_wertkont_zeitkont].

---

Les signaux analogiques ne possèdent pas de plus petite résolution temporelle et sont continus dans le temps. Ils sont donc qualifiés d'*à temps continu*. Lors de l'échantillonnage, un tel signal n'est mesuré qu'à des instants précis, c'est-à-dire échantillonné. Les valeurs d'échantillonnage individuelles sont appelées *échantillons*.

Les échantillons ne représentent chacun que l'état instantané du signal au moment de l'échantillonnage. Entre deux instants d'échantillonnage, le signal analogique peut continuer à évoluer. Comme après l'échantillonnage, seules des valeurs individuelles, séparées dans le temps, sont présentes, le signal échantillonné est qualifié d'*à temps discret*.

La figure [ref:a_wertkont_zeitdisk] montre un tel signal idéalement échantillonné. Il est *à temps discret*, car des valeurs n'existent qu'à des instants d'échantillonnage précis. Cependant, les échantillons individuels peuvent initialement encore prendre des valeurs arbitraires et sont donc *à valeurs continues*.

<margin>
[picture:408:a_wertkont_zeitkont:Signal à valeurs continues et à temps continu]
[picture:409:a_wertkont_zeitdisk:Signal à valeurs continues et à temps discret]
</margin>

[question:AF601]
[question:AF603]

Le processus par lequel un signal à temps continu est échantillonné à des instants précis et ainsi transformé en un signal à temps discret est appelé *échantillonnage*.

[question:AF606]

La vitesse à laquelle l'échantillonnage d'un signal analogique est effectué est appelée *fréquence d'échantillonnage* ou *taux d'échantillonnage*. Elle indique combien d'échantillons sont prélevés par unité de temps, par exemple par seconde.

Les signaux audio analogiques sur des supports numériques comme les CD sont par exemple échantillonnés à une fréquence d'échantillonnage de $\num{44100}$ échantillons par seconde (unité $\unit{\sps}$), ou en abrégé $\qty{44,1}{\kilo\sps}$.

[question:AF615]

---

Outre la résolution temporelle, la résolution des valeurs mesurées joue également un rôle dans la numérisation. Les signaux analogiques peuvent prendre des valeurs de tension arbitraires et varier entre elles sans paliers fixes. On les qualifie donc d'*à valeurs continues*.

Lors de la numérisation, en revanche, seul un nombre limité de valeurs numériques possibles est disponible. Une valeur de tension mesurée doit donc être attribuée à l'un de ces paliers fixes. Le signal est alors *à valeurs discrètes*.

Si une valeur de signal analogique se situe entre deux paliers possibles, il faut décider à quel palier la valeur mesurée est attribuée. Ce processus est appelé *quantification*. Le signal précédemment à valeurs continues est ainsi mappé sur un nombre fini de valeurs possibles.

[question:AF605]

La figure [ref:a_wertdisk_zeitkont] illustre un *signal à valeurs discrètes, mais à temps continu*. Le signal est toujours défini à tout instant, mais ne peut prendre que certaines valeurs prédéfinies. Les valeurs possibles sont donc déjà quantifiées, tandis que le temps n'est pas encore discrétisé.

Lorsque l'échantillonnage et la quantification sont combinés, un *signal à valeurs et à temps discrets* est créé, comme illustré dans la figure [ref:a_wertdisk_zeitdisk]. Des échantillons ne sont présents qu'à des instants précis, et leurs valeurs possibles sont également limitées à des paliers fixes. Cela correspond à la représentation numérique d'un signal auparavant analogique.

<tip>
Pour illustrer, on peut comparer un variateur analogique à un commutateur à gradins. Avec un variateur analogique, on peut régler la luminosité d'une lampe de manière arbitrairement fine. Avec un commutateur à gradins comportant par exemple $\num{5}$ positions, seules $\num{5}$ valeurs de luminosité différentes sont disponibles. Les valeurs intermédiaires ne sont pas possibles.

Si l'on souhaite reproduire une luminosité réglée avec le variateur analogique à l'aide du commutateur à gradins, il faut choisir le palier le plus approprié. C'est exactement le principe de la quantification : une valeur continue est attribuée à l'une de plusieurs valeurs prédéfinies.
</tip>

<margin>
[picture:410:a_wertdisk_zeitkont:Signal à valeurs discrètes et à temps continu]
[picture:411:a_wertdisk_zeitdisk:Signal à valeurs et à temps discrets]
</margin>

[question:AF602]
[question:AF604]

<indepth>
Ici, il est possible d'essayer à nouveau l'ensemble. Un signal sinusoïdal à temps continu est numérisé par un convertisseur A/N, puis reconverti par un convertisseur N/A en un signal analogique à temps continu, mais toujours à valeurs discrètes. Sur les curseurs, on peut régler la quantification temporelle et la quantification des valeurs des convertisseurs A/N et N/A.

[include:quantisierung_und_sampling]
</indepth>