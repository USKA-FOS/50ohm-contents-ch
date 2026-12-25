Dans la modulation de phase, la phase d'une onde porteuse est modifiée en fonction du signal de modulation. Cela signifie que le déphasage de l'onde porteuse varie directement proportionnellement à l'amplitude du signal de modulation. Cette modification de la phase persiste au cours du signal et varie par rapport à l'onde porteuse d'origine selon un certain motif. Le résultat est un signal sinusoïdal dont le « décalage » (phase) s'ajuste continuellement, sans que l'amplitude du signal ne change.

On peut se représenter la modulation de phase comme le déplacement de la courbe sinusoïdale le long de l'axe du temps, chaque changement de phase étant commandé par le signal de modulation. Plus l'amplitude du signal de modulation est forte, plus la phase du signal porteur se décale.

La modulation de phase et la modulation de fréquence appartiennent toutes deux au groupe des techniques de modulation angulaire, car elles influencent toutes deux l'angle de l'onde porteuse. La différence réside dans le fait que dans la modulation de fréquence, c'est la fréquence qui est directement influencée, tandis que dans la modulation de phase, c'est la phase.

Cela apparaît particulièrement clairement avec un signal carré comme signal utile : en modulation de phase, chaque front du signal carré provoque un saut de phase instantané du signal porteur, tandis qu'en modulation de fréquence, le front du signal déclenche seulement un changement de fréquence – la variation de phase qui en résulte se produit indirectement, en s'accumulant continuellement dans le temps.

<margin>
[picture:907:a_phasenmodulation:Modulation de phase avec inversion de la phase]
</margin>

<webonly>
<margin>
[include:applet_pm]
</margin>
</webonly>

<indepth>
Pour les intéressés en mathématiques : en modulation de phase, le signal utile $m(t)$ a une influence directe sur la phase, par exemple :

$\varphi(t) = m(t)$

Le signal modulé a la forme

$s(t) = A_c \cos(2\pi f_c t + \varphi(t))$

où $A_c$ est l'amplitude, $f_c$ la fréquence porteuse et $\varphi(t)$ la phase modulée.

Les deux types de modulation FM et PM sont étroitement liés : la modulation de phase d'un signal entraîne indirectement une modification de la fréquence, et inversement, la modulation de fréquence génère un changement de phase. Mathématiquement, on peut exprimer la relation entre fréquence et phase par la relation suivante :

$f_i(t) = f_c + \frac{1}{2\pi} \cdot \frac{d\varphi(t)}{dt}$

Cela signifie que l'écart de fréquence par rapport à la porteuse est proportionnel à la dérivée temporelle de la phase. La *dérivée* indique à quelle vitesse une grandeur change avec le temps, c'est-à-dire la pente de sa courbe à chaque instant. Si la phase change rapidement, la fréquence s'écarte fortement de la fréquence porteuse ; si la phase reste constante, la dérivée est nulle et le signal oscille exactement à $f_c$.

Il est donc possible de réaliser la modulation de fréquence par modulation de phase, en intégrant le signal utile $m(t)$. L'*intégrale* est l'inverse de la dérivée : elle somme les valeurs de $m(t)$ au cours du temps.

$\varphi(t) = 2\pi \int m(t) \, dt$

Le résultat est ensuite inséré comme $\varphi(t)$ dans la fonction porteuse.
</indepth>

[question:AE313]