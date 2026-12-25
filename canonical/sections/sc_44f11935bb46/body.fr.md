Comme aucun circuit ne fonctionne de manière idéale, la tension aux bornes de la résistance de charge $R_L$ d'un redresseur n'est pas une tension continue parfaitement constante, mais une tension pulsée. Elle résulte des demi-ondes sinusoïdales positives successives et de l'effet de lissage des condensateurs. Cette composante alternative résiduelle est appelée ondulation résiduelle.
Sa fréquence est de $f=\qty{100}{\hertz}$, car la demi-onde négative est également réfléchie dans la zone positive, doublant ainsi la fréquence du réseau de $\qty{50}{\hertz}$. Si cette tension continue pulsée était injectée via un diviseur de tension dans un amplificateur avec haut-parleur, on pourrait entendre un bourdonnement à $\qty{100}{\hertz}$.

<webonly>
<margin>
[include:applet_brumm]
</margin>
</webonly>

[question:AD310]

Cette tension peut être visualisée avec un oscilloscope en n'oscilloscopant que la composante alternative (voir la figure [ref:a_AC-Kopplung] : couplage AC de l'entrée).

<indepth>
[photo:306:a_AC-Kopplung:Couplage AC/DC de l'entrée de l'oscilloscope]
Avec la touche « GD », l'entrée de l'oscilloscope est mise à zéro volt.
Lorsque la touche AC/DC n'est pas enfoncée, un couplage capacitif de l'entrée de l'oscilloscope a lieu, et seule la composante alternative du signal d'entrée est affichée.
Lorsque la touche AC/DC est enfoncée, un couplage galvanique de l'entrée de l'oscilloscope a lieu, et la composante continue du signal d'entrée est également affichée.
</indepth>

Dans la question suivante, il faut déterminer à la fois la fréquence et l'amplitude de l'ondulation résiduelle (valeur crête à crête).

[question:AD309]