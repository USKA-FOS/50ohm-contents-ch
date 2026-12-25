## Formules nécessaires

Formules à utiliser du recueil de formules de l'OFCOM pour calculer la distance de sécurité dans le champ lointain :

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$

et pour la relation entre la puissance de l'émetteur $P_\mathrm{S}$ et la PIRE :

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_i - a}{10}}$


## Données de l'énoncé

1. Comme il s'agit d'un dipôle demi-onde : $g_i = \qty{2,15}{\dBi}$ 
2. L'atténuation du câble est négligeable : $a = \qty{0,0}{\dB}$
3. La puissance de l'émetteur est de 100 watts : $P_\mathrm{S} = \qty{100}{\watt}$
4. La limite pour la distance de protection des personnes est : $E = \qty{28}{\volt\per\meter}$
5. La bande des $\qty{10}{\meter}$ est considérée : $\lambda = \qty{10}{\meter}$


## Étapes de résolution

1. Calcul de $P_\mathrm{EIRP}$ :

$P_\mathrm{EIRP} = \qty{100}{\watt} \cdot 10^{\frac{2{,}15 - 0{,}0}{10}} = \qty{100}{\watt} \cdot 10^{0{,}215} \approx \qty{164,1}{\watt}$

2. Calcul de la distance de sécurité $d$ :

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{164,1}{\watt}}}{\qty{28}{\volt\per\meter}} = \frac{\qty{70,2}{\volt}}{\qty{28}{\volt\per\meter}} \approx \qty{2,50}{\meter}$

3. Vérification de la condition de champ lointain :

$d > \frac{\lambda}{2\pi} = \frac{\qty{10}{\meter}}{2\pi} \approx \qty{1,59}{\meter}$


## Interprétation

La condition de champ lointain est remplie pour la bande des $\qty{10}{\meter}$. La distance de sécurité est de $\qty{2,50}{\meter}$.