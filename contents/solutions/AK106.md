## Formule necessarie

Formule da utilizzare dalla raccolta di formule dell'UFCOM per il calcolo della distanza di sicurezza nel campo lontano:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$

e per la relazione tra potenza del trasmettitore $P_\mathrm{S}$ ed EIRP:

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\frac{g_i - a}{10}}$


## Dati dalla traccia del problema

1. Poiché si tratta di un dipolo a semionda, vale: $g_i = \qty{2,15}{\dBi}$ 
2. L'attenuazione del cavo è trascurabile: $a = \qty{0,0}{\dB}$
3. La potenza del trasmettitore è di 100 watt: $P_\mathrm{S} = \qty{100}{\watt}$
4. Il limite per la distanza di protezione delle persone è: $E = \qty{28}{\volt\per\meter}$
5. Viene considerata la banda dei $\qty{10}{\meter}$: $\lambda = \qty{10}{\meter}$


## Passaggi della soluzione

1. Calcolo di $P_\mathrm{EIRP}$:

$P_\mathrm{EIRP} = \qty{100}{\watt} \cdot 10^{\frac{2{,}15 - 0{,}0}{10}} = \qty{100}{\watt} \cdot 10^{0{,}215} \approx \qty{164,1}{\watt}$

2. Calcolo della distanza di sicurezza $d$:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{164,1}{\watt}}}{\qty{28}{\volt\per\meter}} = \frac{\qty{70,2}{\volt}}{\qty{28}{\volt\per\meter}} \approx \qty{2,50}{\meter}$

3. Verifica della condizione di campo lontano:

$d > \frac{\lambda}{2\pi} = \frac{\qty{10}{\meter}}{2\pi} \approx \qty{1,59}{\meter}$


## Interpretazione

La condizione di campo lontano è soddisfatta per la banda dei $\qty{10}{\meter}$. La distanza di sicurezza è di $\qty{2,50}{\meter}$.