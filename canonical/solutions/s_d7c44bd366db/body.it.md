## Formule necessarie

Formule da utilizzare, tratte dalla raccolta di formule dell'UFCOM per il calcolo della distanza di sicurezza nel campo lontano:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$ 

e per la relazione tra potenza del trasmettitore $P_\mathrm{S}$ ed EIRP:

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_d + 2{,}15 - a}{10}}$

## Riformulazione della formula

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$ 
$d \cdot E = \sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}$
$(d \cdot E)^2 = \qty{30}{\ohm} \cdot P_\mathrm{EIRP}$
$\frac{(d \cdot E)^2}{\qty{30}{\ohm}} = P_\mathrm{EIRP}$
$P_\mathrm{EIRP} = \frac{(d \cdot E)^2}{\qty{30}{\ohm}}$

## Dati tratti dal testo del problema

1. Il guadagno d'antenna indicato rispetto al dipolo: $g_d = \qty{6}{\dBd}$ 
2. L'attenuazione del cavo è trascurabile: $a = \qty{0}{\dB}$
3. La distanza di sicurezza è: $d = \qty{5}{\meter}$
4. Il valore limite per la distanza di protezione delle persone è: $E = \qty{28}{\volt\per\meter}$


## Passaggi risolutivi

1. Calcolo di $P_\mathrm{EIRP}$:

$P_\mathrm{EIRP} = \frac{(\qty{5}{\meter} \cdot \qty{28}{\volt\per\meter})^2}{\qty{30}{\ohm}} = \qty{653,33}{\watt}$

2. Calcolo della potenza del trasmettitore $P_\mathrm{S}$:

$P_\mathrm{S} = \frac{P_\mathrm{EIRP}}{10^{\frac{g_d + 2{,}15 -a}{10}}} = \frac{\qty{653,33}{\watt}}{10^{\frac{6 + 2{,}15 -0}{10}}} = \frac{\qty{653,33}{\watt}}{6,531} \approx \qty{100}{\watt}$

## Interpretazione

La potenza d’uscita massima del trasmettitore non deve superare circa $\qty{100}{\watt}$.