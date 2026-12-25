## Parte 1 della soluzione
Dalla raccolta di formule dell'UFCOM si può ricavare dalla tabella «Livello» che un'attenuazione di $\qty{-6}{\dB}$ corrisponde nel rapporto di potenza al fattore 0,25.

Espresso in formule:

$P_{\qty{40}{\degree}} = 0{,}25 \cdot P_\mathrm{EIRP}$

## Parte 2 della soluzione
Dalla raccolta di formule dell'UFCOM si può ricavare nella sezione «Intensità di campo nel campo lontano di un'antenna» la seguente formula:

$E = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{d}$

Poiché si deve determinare una distanza di sicurezza, la formula deve essere risolta per $d$:

$d = \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}$

## Sostituzione

$\begin{split}d_{\qty{40}{\degree}} &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_{\qty{40}{\degree}}}}{E} = \frac{\sqrt{\qty{30}{\ohm} \cdot 0,25 \cdot P_\mathrm{EIRP}}}{E}\\ &= \frac{\sqrt{0,25} \cdot \sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E} = \sqrt{0,25} \cdot \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E}\\ &= 0,5 \cdot \frac{\sqrt{\qty{30}{\ohm} \cdot P_\mathrm{EIRP}}}{E} = 0,5 \cdot d\end{split}$

## Interpretazione della formula

La distanza di sicurezza a $\qty{40}{\degree}$ si dimezza rispetto alla distanza di sicurezza nella direzione del lobo principale. 
Si riduce quindi dal valore dato di $\qty{20}{\meter}$ al valore cercato di $\qty{10}{\meter}$.
