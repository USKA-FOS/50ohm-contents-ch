## Formule necessarie

Formule da utilizzare, tratte dalla raccolta di formule dell'UFCOM, per il calcolo della distanza di sicurezza nel campo lontano:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$ 

o, risolta diversamente

$E = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{d}$ 

e per la relazione tra potenza del trasmettitore $P_\mathrm{S}$ ed EIRP:

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_d + 2,15 - a}{10}}$

nonché:

$g_i = g_d + 2,15$

quindi:

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_i - a}{10}}$


## Dati dalla traccia del problema

1. Poiché si tratta di un'antenna Yagi-Uda, vale: $g_i = \qty{12,15}{\dBi}$ 
2. La potenza del trasmettitore è: $P_\mathrm{S} = \qty{250}{\watt}$
3. L'attenuazione del cavo è: $a = \qty{0}{\dB}$
4. La distanza è: $d = \qty{30}{\meter}$

## Passaggi della soluzione

1. Calcolo di $P_\mathrm{EIRP}$:

$P_\mathrm{EIRP} = \qty{250}{\watt} \cdot 10^{\frac{12,15 - 0}{10}} = \qty{4101,47}{\watt}$

2. Calcolo di $E$:

$E = \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{4101,47}{\watt}}}{\qty{30}{\meter}} = \qty{11,7}{\volt\per\meter}$


## Interpretazione

L'intensità del campo elettrico determinata è $\qty{11,7}{\volt\per\meter}$.

