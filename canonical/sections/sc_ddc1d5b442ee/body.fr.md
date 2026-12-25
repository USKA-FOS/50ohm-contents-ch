La *précision en fréquence* indique l'écart maximal possible entre une fréquence générée, réglée ou mesurée et sa valeur réelle. Elle est souvent exprimée en pourcentage ($\unit{\percent}$), en *parts per million* ($\unit{\ppm}$) ou directement comme écart relatif.

On a :

$\qty{1}{\percent} = 1 \cdot 10^{-2}$

et

$\qty{1}{\ppm} = 1 \cdot 10^{-6}$

Pour un fréquencemètre, la précision atteignable dépend essentiellement de sa *base de temps*. Le fréquencemètre détermine la fréquence du signal d'entrée à l'aide d'une fréquence de référence interne. Si cette référence s'écarte de sa valeur nominale, cet écart affecte le résultat de la mesure de manière proportionnelle.

C'est pourquoi des oscillateurs aussi stables que possible sont utilisés comme base de temps. Les fréquencemètres de haute qualité utilisent par exemple un TCXO ou un OCXO. Pour des mesures particulièrement précises, il est souvent possible de connecter une référence de fréquence externe, par exemple un oscillateur synchronisé par GPS (GPSDO).

Si la précision relative en fréquence est connue, l'écart de fréquence maximal attendu peut être calculé :

$\Delta f = f \cdot a$

Où $f$ est la fréquence considérée et $a$ la précision relative en fréquence.

<indepth>
  Note concernant la conversion/représentation des puissances de 10 :
  
  $1 \cdot {\num{10^{-2}}} = \frac{1}{\num{10^2}}$

  $1 \cdot {\num{10^{-6}}} = \frac{1}{\num{10^6}}$
  
  etc.
</indepth>
  
[question:AA115]

[question:AA116]

[question:AI508]

[question:AI509]

[question:AI510]

[question:AI506]

[question:AI507]
