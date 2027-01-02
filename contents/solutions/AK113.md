## Formules nécessaires

Formules à utiliser, tirées du recueil de formules de l'OFCOM, pour calculer la distance de sécurité en champ lointain :

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$ 

ou réarrangée

$E = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{d}$ 

et pour la relation entre la puissance de l'émetteur $P_\mathrm{S}$ et l'EIRP :

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_d + 2,15 - a}{10}}$

ainsi que :

$g_i = g_d + 2,15$

donc :

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_i - a}{10}}$


## Données de l'énoncé

1. Puisqu'il s'agit d'une antenne Yagi-Uda : $g_i = \qty{12,15}{\dBi}$ 
2. La puissance de l'émetteur est : $P_\mathrm{S} = \qty{250}{\watt}$
3. L'atténuation du câble est : $a = \qty{0}{\dB}$
4. La distance est : $d = \qty{30}{\meter}$

## Étapes de résolution

1. Calcul de $P_\mathrm{EIRP}$ :

$P_\mathrm{EIRP} = \qty{250}{\watt} \cdot 10^{\frac{12,15 - 0}{10}} = \qty{4101,47}{\watt}$

2. Calcul de $E$ :

$E = \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{4101,47}{\watt}}}{\qty{30}{\meter}} = \qty{11,7}{\volt\per\meter}$


## Interprétation

L'intensité du champ électrique déterminée est de $\qty{11,7}{\volt\per\meter}$.

