## Partie 1 de la solution
Le recueil de formules de l'OFCOM indique dans le tableau « Niveau » qu'une atténuation de $\qty{-6}{\dB}$ correspond au facteur 0,25 dans le rapport de puissance.

Exprimé en formules :

$P_{\qty{40}{\degree}} = 0{,}25 \cdot P_\mathrm{EIRP}$

## Partie 2 de la solution
Dans le recueil de formules de l'OFCOM, la formule suivante peut être extraite de la section « Intensité de champ dans le champ lointain d'une antenne » :

$E = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{d}$

Puisqu'il s'agit de déterminer une distance de sécurité, la formule doit être réarrangée pour $d$ :

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$

## Substitution

$\begin{split}d_{\qty{40}{\degree}} &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_{\qty{40}{\degree}}}}{E} = \frac{\sqrt{\qty{30}{\ohm} \cdot 0,25 \cdot P_\mathrm{EIRP}}}{E}\\ &= \frac{\sqrt{0,25} \cdot \sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E} = \sqrt{0,25} \cdot \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}\\ &= 0,5 \cdot \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E} = 0,5 \cdot d\end{split}$

## Interprétation de la formule

La distance de sécurité à $\qty{40}{\degree}$ est réduite de moitié par rapport à la distance de sécurité dans la direction du faisceau principal. 
Elle diminue ainsi de la valeur donnée de $\qty{20}{\meter}$ à la valeur recherchée de $\qty{10}{\meter}$.
