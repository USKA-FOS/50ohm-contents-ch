## Formule necessarie

Formule da utilizzare dalla raccolta di formule dell'UFCOM per il calcolo della distanza di sicurezza nel campo lontano:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$

e per la relazione tra potenza del trasmettitore $P_\mathrm{S}$ ed EIRP:

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_i - a}{10}}$

## Dati dalla traccia del problema

1. Poiché si tratta di un dipolo, vale: $g_i = \qty{2,15}{\dBi}$
2. L'attenuazione del cavo è: $a = \qty{0,5}{\dB}$
3. La potenza del trasmettitore è: $P_\mathrm{S} = \qty{700}{\watt}$
4. Il limite per la distanza di protezione delle persone è: $E = \qty{28}{\volt\per\meter}$

## Passaggi della soluzione

1. Calcolo di $P_\mathrm{EIRP}$:

$P_\mathrm{EIRP} = \qty{700}{\watt} \cdot 10^{\frac{2,15 - 0,5}{10}} = \qty{1023,5}{\watt}$

2. Calcolo di $d$:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{1023,5}{\watt}}}{\qty{28}{\volt\per\meter}} = \frac{\qty{175,23}{\volt}}{\qty{28}{\volt\per\meter}} \approx \qty{6,26}{\meter}$


## Interpretazione

La distanza di sicurezza cercata è $\qty{6,26}{\meter}$.

