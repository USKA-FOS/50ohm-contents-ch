En raison de sa faible complexité, le redresseur en pont est un circuit redresseur fréquemment utilisé. Pour cela, on a besoin d'un transformateur et de 4 diodes.

<latexonly>
La figure [ref:a_brueckenlgeichrichter] montre un tel redresseur en pont.

<margin>
[picture:965:a_brueckenlgeichrichter:Redresseur en pont]
</margin>
</latexonly>

<webonly>
L'applet ci-contre montre un tel redresseur en pont. On peut suivre le courant de charge dans son évolution pour la polarité indiquée de la tension du transformateur $U_e$ ou $U_s$ et constater qu'il circule toujours dans la même direction à travers la résistance de charge $R$.

<margin>
[include:applet_gleichrichter_2]
</margin>
</webonly>

<tip>
[picture:67:a_brueckenlgeichrichter_2:Agencement des diodes dans le redresseur en pont]
Dans le redresseur en pont, les diodes pointent avec leurs cathodes vers le pôle positif et les anodes vers le pôle négatif. On peut donc retenir : les « traits » des diodes se rencontrent à la sortie positive. Cet agencement ne doit pas être confondu avec un mélangeur à diodes en anneau, que nous découvrirons plus tard.
</tip>

[question:AD305]

---

Si l'on ajoute après le redresseur en pont un condensateur de lissage $C_L$ et un filtre passe-bas LC (voir figure [ref:a_netzteil_Ucs]), on obtient ainsi une amplitude plus faible dans la tension continue de sortie pulsée. Nous avons ainsi une alimentation conventionnelle.

<margin>
[picture:66:a_netzteil_Ucs:Circuit redresseur avec filtrage]
</margin>

Avec le redresseur en pont également, le condensateur se charge jusqu'à la tension crête $\hat{U}$ de la tension secondaire $U_{\mathrm{sek}}$ du transformateur.

$\hat{U}=U_{\mathrm{eff}}\cdot\sqrt{2}$

De plus, nous devons tenir compte du fait que le transformateur présente ou non un rapport de transformation $r$. Avec ces connaissances, nous pouvons résoudre l'exercice suivant.

[question:AD306]

<indepth>
[photo:296: Brückengleichrichter Bauformen: Formes de construction de redresseurs en pont]
Il faut prêter attention au marquage des bornes.

1. Redresseur en pont haute intensité 26 MB 20 A ($\qty{200}{\volt}$, $\qty{25}{\ampere}$) en boîtier métallique pour montage direct sur un dissipateur thermique
2. B80 C 5000/3300 signifie : tension de service maximale $\qty{80}{\volt}$, charge capacitive max. $\qty{2500}{\micro\farad}$ avec résistance de protection $R = \qty{1}{\ohm}$, courant de charge continu maximal : $\qty{5000}{\milli\ampere}$ avec dissipateur thermique, $\qty{3300}{\milli\ampere}$ sans dissipateur thermique
3. Redresseur en pont BY 225 - boîtier spécial
4. Forme ronde d'un redresseur en pont B 80 C 1000
5. B40 C 1500 - il faut noter la séquence de connexion modifiée
6. FPU 4M ($\qty{1000}{\volt}$, $\qty{4}{\ampere}$)
7. Séquence de connexion moulée dans le plastique
</indepth>
