## Formule necessarie

Formule da utilizzare dalla raccolta di formule dell'UFCOM per il calcolo della distanza di sicurezza nel campo lontano:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$ 

e per la relazione tra potenza del trasmettitore $P_\mathrm{S}$ ed EIRP:

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_d + 2{,}15 - a}{10}}$

## Dati dalla traccia del problema

1. Poiché si tratta di un'antenna Yagi-Uda, vale: $g_d = \qty{10,5}{\dBd}$ 
2. L'attenuazione del cavo è: $a = \qty{1,5}{\dB}$
3. La potenza del trasmettitore è: $P_\mathrm{S} = \qty{100}{\watt}$
4. Il limite per la distanza di protezione delle persone è: $E = \qty{28}{\volt\per\meter}$

## Passaggi della soluzione

1. Calcolo di $P_\mathrm{EIRP}$:

$P_\mathrm{EIRP} = \qty{100}{\watt} \cdot 10^{\frac{10,5 + 2,15 - 1,5}{10}} = \qty{1303,17}{\watt}$

2. Calcolo della distanza di sicurezza $d$:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{1303,17}{\watt}}}{\qty{28}{\volt\per\meter}} = \frac{\qty{197,72}{\volt}}{\qty{28}{\volt\per\meter}} = \qty{7,06}{\meter}$


## Interpretazione

La distanza di sicurezza determinata è $\qty{7,06}{\meter}$.

