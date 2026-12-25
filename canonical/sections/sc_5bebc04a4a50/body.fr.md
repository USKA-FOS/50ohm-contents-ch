Afin de ne pas avoir à construire et régler des oscillateurs séparés pour chaque bande de fréquences dans les émetteurs multibandes de radioamateurisme, on utilisait autrefois le principe de la multiplication de fréquence. Un oscillateur stable fonctionnait sur la fréquence de la bande la plus basse (par exemple $\qty{3,5}{\mega\hertz}$), dont le signal de sortie était ensuite converti sur les bandes de radioamateurisme souhaitées à l’aide de multiplicateurs de fréquence. Il est avantageux que les bandes de fréquences individuelles soient dans des rapports fixes les unes par rapport aux autres (par exemple $\qty{3,5}{\mega\hertz}$, $\qty{7}{\mega\hertz}$, $\qty{14}{\mega\hertz}$, etc.) et soient généralement des multiples entiers de la bande la plus basse. Ainsi, les harmoniques retombent également dans une bande de radioamateurisme, ce que les autorités de régulation souhaitent tout à fait pour éviter les interférences avec d’autres services par les harmoniques. En général, les oscillateurs à basse fréquence peuvent être conçus et construits plus facilement avec une stabilité plus élevée qu’à haute fréquence.

---

La figure [ref:n_f_vervielfacher] montre le schéma bloc d’un multiplicateur de fréquence avec le facteur $2$, où la fréquence d’entrée de $\qty{3,5}{\mega\hertz}$ est élevée à $\qty{7}{\mega\hertz}$. Un multiplicateur de fréquence est typiquement réalisé par une non-linéarité (par exemple une diode) qui génère délibérément des harmoniques du signal d’entrée, à partir desquelles la fréquence multiple souhaitée est ensuite sélectionnée avec un filtre passe-bande.

<margin>
[picture:1042:n_f_vervielfacher:Schéma bloc d’un multiplicateur de fréquence]
</margin>

On utilise souvent une chaîne de multiplicateurs de fréquence pour atteindre les facteurs de multiplication souhaités. Lorsque les multiplicateurs sont connectés en série, les facteurs individuels sont multipliés entre eux.
Inversement, un tel circuit peut bien sûr être calculé à rebours. Dans ce cas, il faut diviser par les facteurs partiels correspondants.

[question:EF303]
[question:EF302]
[question:EF301]