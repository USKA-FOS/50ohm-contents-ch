## Formule necessarie

Formule da utilizzare, tratte dalla raccolta di formule dell'UFCOM, per il calcolo della distanza di sicurezza nel campo lontano:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_{EIRP}}}{E}$

e per la relazione tra potenza del trasmettitore $P_\mathrm{S}$ ed EIRP:

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_d + 2,15 - a}{10}}$

## Dati dalla traccia del problema

1. Poiché si tratta di un riflettore parabolico, vale: $g_d = \qty{18}{\dBd}$
2. L'attenuazione del cavo è: $a = \qty{2}{\dB}$
3. La potenza del trasmettitore è: $P_\mathrm{S} = \qty{40}{\watt}$
4. Il valore limite per la distanza di protezione delle persone è: $E = \qty{61}{\volt\per\meter}$

## Passaggi della soluzione

1. Calcolo di $P_{EIRP}$:

$P_{EIRP} = \qty{40}{\watt} \cdot 10^{\frac{18 + 2,15 - 2}{10}} = \qty{2612,52}{\watt}$

2. Calcolo della distanza di sicurezza $d$:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{2612,52}{\watt}}}{\qty{61}{\volt\per\meter}} = \frac{\qty{279,96}{\volt}}{\qty{61}{\volt\per\meter}} \approx \qty{4,6}{\meter}$


## Interpretazione

La distanza di sicurezza è di $\qty{4,6}{\meter}$.

