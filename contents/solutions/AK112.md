## Formules nécessaires

Formules à utiliser, issues du recueil de formules de l'OFCOM, pour le calcul de la distance de sécurité en champ lointain :

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$

et pour la relation entre la puissance de l'émetteur $P_\mathrm{S}$ et l'EIRP :

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_d + 2,15 - a}{10}}$

## Données de l'énoncé

1. Comme il s'agit d'un réflecteur parabolique : $g_d = \qty{18}{\dBd}$
2. L'atténuation du câble est : $a = \qty{2}{\dB}$
3. La puissance de l'émetteur est : $P_\mathrm{S} = \qty{40}{\watt}$
4. La limite pour la distance de protection des personnes est : $E = \qty{61}{\volt\per\meter}$

## Étapes de résolution

1. Calcul de $P_\mathrm{EIRP}$ :

$P_\mathrm{EIRP} = \qty{40}{\watt} \cdot 10^{\frac{18 + 2,15 - 2}{10}} = \qty{2612,52}{\watt}$

2. Calcul de la distance de sécurité $d$ :

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{2612,52}{\watt}}}{\qty{61}{\volt\per\meter}} = \frac{\qty{279,96}{\volt}}{\qty{61}{\volt\per\meter}} \approx \qty{4,6}{\meter}$


## Interprétation

La distance de sécurité est de $\qty{4,6}{\meter}$.

