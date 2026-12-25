La fréquence d'un oscillateur dépend toujours de la température ambiante, car les propriétés des composants utilisés changent avec la température. Pour les transistors et les diodes, cela concerne par exemple le facteur d'amplification, la tension de seuil et les capacités. Les composants passifs comme les condensateurs, les résistances et surtout les quartz piézoélectriques présentent également des propriétés électriques dépendant de la température.

Pour maintenir la fréquence d'un oscillateur aussi stable que possible, il doit être thermiquement isolé autant que possible des autres sources de chaleur et de froid dans l'appareil. Cela peut être réalisé, par exemple, en le plaçant à une distance aussi grande que possible des sources internes et externes de chaleur et de froid ainsi que des courants d'air. De plus, un oscillateur à quartz est préférable à un oscillateur RC, LC ou VCO, car il offre une stabilité de fréquence nettement plus élevée grâce au facteur de qualité élevé du quartz.

[question:AF215]

Il existe différents types d'oscillateurs à quartz, qui diffèrent par leur stabilité de fréquence :

* L'oscillateur à quartz le plus simple (voir figure [ref:a_xo]) est appelé *XO*, abréviation de Crystal Oscillator.
* Un *TCXO* (Temperature Compensated Crystal Oscillator) compense les influences de température grâce à des composants supplémentaires dans le circuit de l'oscillateur, de sorte que leurs effets dépendant de la température se compensent largement mutuellement dans la plage de température de fonctionnement habituelle.
* Un *OCXO* (Oven-Controlled Crystal Oscillator) stabilise la température de l'oscillateur à quartz à l'aide d'un chauffage régulé. Pour cela, l'oscillateur est placé dans un boîtier thermiquement isolé qui le protège largement des influences externes de chaleur et de froid. Parmi les types d'oscillateurs mentionnés, l'OCXO offre la plus haute stabilité de fréquence.

<margin>
[photo:333:a_xo:XO oscillateur à quartz à $\qty{433,75}{\mega\hertz}$]
[photo:337:a_ocxo:OCXO oscillateur à quartz à $\qty{10}{\mega\hertz}$]
</margin>

[question:AD602]
[question:AD603]
[question:AD605]

En particulier lors de l'utilisation de fréquences élevées, la stabilité de fréquence de l'oscillateur de référence des émetteurs-récepteurs, transvertisseurs et convertisseurs est très importante lorsqu'on utilise des modes de transmission sensibles aux écarts de fréquence. Pour atteindre les hautes fréquences d'émission ou de réception, une multiplication de fréquence de l'oscillateur de référence a lieu à l'intérieur de l'appareil. Ainsi, les écarts de fréquence de l'oscillateur de référence ont un effet multiplicatif sur les fréquences d'émission ou de réception, ce qui peut entraîner de grands écarts de fréquence et des instabilités de fréquence (par exemple, une dérive du signal d'émission ou de réception). Par conséquent, sur la bande des $\qty{3}{\centi\meter}$ ou $\qty{10}{\giga\hertz}$, par exemple, un TCXO doit être utilisé au minimum.

[question:AD604]