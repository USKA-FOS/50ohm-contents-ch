Une boucle à verrouillage de phase (PLL) peut par exemple synchroniser un VCO variable et potentiellement instable avec un oscillateur de référence stable (G). Pour cela, elle compare les phases des deux signaux et ajuste le VCO de manière à obtenir une fréquence de sortie stable. En radioamateurisme, les PLL sont principalement utilisées pour la préparation stable et précise de la fréquence dans les émetteurs et récepteurs, par exemple pour la sélection de canal, la génération de fréquences de mélange et la synchronisation d'oscillateurs.

Une PLL se compose essentiellement des composants suivants :

* *Comparateur de phase* : compare les phases des signaux du VCO et de l'oscillateur de référence.
* *Filtre passe-bas* : convertit les impulsions générées par le comparateur de phase en une tension continue.
* *VCO* : génère le signal de sortie, dont la fréquence est commandée par la tension continue fournie par le filtre passe-bas.

[question:AD701]

La PLL peut être complétée par un *diviseur de fréquence* pour synchroniser la fréquence du VCO sur des multiples de la fréquence de référence.

<margin>
[picture:45:a_oszillator_pll:Représentation d'une boucle à verrouillage de phase (PLL)]  
</margin>

---

Le comparateur de phase mesure la différence de phase entre les signaux du VCO ($f_\mathrm{out}$) et de l'oscillateur de référence ($f_\mathrm{ref}$). En cas d'écart de phase, il émet des impulsions correspondant à l'erreur. Ces impulsions sont lissées par le filtre passe-bas et converties en une tension continue proportionnelle. La tension continue générée sert de signal de commande pour le VCO, qui ajuste sa fréquence, réduisant ainsi progressivement la différence de phase à zéro. Lorsque cet état est atteint, on dit que la PLL est « verrouillée » (locked), c'est-à-dire dans un *état stable*. À l'état stable, la fréquence et la phase des deux signaux au comparateur de phase sont identiques. On a :

$f_\mathrm{ref}=\frac{f_\mathrm{out}}{n}$

La fréquence de sortie est stable et correspond essentiellement à la fréquence de référence ou à un multiple de celle-ci (selon le rapport de division choisi du diviseur de fréquence).

Le principe de fonctionnement est illustré par un exemple simple à l'aide de la figure [ref:a_oszillator_pll] : l'oscillateur de référence fournit au point A une fréquence de $f_\mathrm{ref}=\qty{10}{\mega\hertz}$. La fréquence de sortie du VCO est divisée au point C par le diviseur de fréquence avec un rapport de division $n=100$. Si la PLL est verrouillée, c'est-à-dire dans un *état stable*, les fréquences aux points A et B sont égales. Il en résulte pour la fréquence de sortie :

$f_\mathrm{out}=n\cdot f_\mathrm{ref}=100\cdot\qty{10}{\mega\hertz}=\qty{1}{\giga\hertz}$

Le VCO génère ainsi une fréquence de $\qty{1}{\giga\hertz}$, qui est divisée par le diviseur de fréquence à $\qty{10}{\mega\hertz}$ et comparée à la fréquence de référence.

<indepth>
Une PLL peut être construite de manière analogique, numérique ou sous forme hybride combinant les deux techniques. Dans les appareils radio, on combine souvent des comparateurs de phase et des diviseurs de fréquence numériques avec un filtre de boucle et un VCO analogiques.
</indepth>

[question:AD702]

La précision et la stabilité de la fréquence de sortie de la PLL dépendent principalement de la qualité de l'oscillateur de référence, qui est généralement un oscillateur à quartz.

[question:AD705]

Une PLL peut être réglée sur différentes fréquences via le diviseur de fréquence. Cela permet de générer la fréquence de sortie comme un multiple entier de la fréquence de référence. Le plus petit intervalle de fréquence sélectionnable correspond à la fréquence de l'oscillateur de référence, car la division ne peut se faire que par pas entiers. Pour un appareil radio FM avec un pas de canal de $\qty{12,5}{\kilo\hertz}$, on peut donc utiliser une fréquence de comparaison de $\qty{12,5}{\kilo\hertz}$. Si le rapport de division $n$ est augmenté ou diminué de un, la fréquence de sortie change en conséquence de $\qty{12,5}{\kilo\hertz}$. Ainsi, la PLL peut être réglée sur les différents canaux radio.

[question:AD703]

Pour atteindre une fréquence de sortie spécifique avec une fréquence de référence donnée, le rapport de division $n$ est choisi de sorte que la même fréquence soit présente aux entrées du comparateur de phase. Cela permet de calculer le rapport de division nécessaire pour la fréquence de sortie souhaitée.

[question:AD704]