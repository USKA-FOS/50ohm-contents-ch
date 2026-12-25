## Spiegazione

### Fonte per il calcolo della distanza di sicurezza

Il documento «Erläuterung der Bewertungsverfahren nach BEMFV» dell'Agenzia federale tedesca per le reti dell'agosto 2013 fornisce chiarimenti. Anche la raccolta di formule dell'UFCOM indica come condizione $d > \frac{\lambda}{2\pi}$.

Il paragrafo 1.2.2 (Esecuzione del calcolo del campo lontano) contiene la formula (5) per il calcolo della distanza di sicurezza – qui indicata con $r$:

$r = \sqrt{\frac{Z_0}{4 \cdot \pi}} \cdot \frac{\sqrt{P \cdot G_i}}{E_g} \cdot C$

Con $Z_0 = \qty{120\pi}{\Ohm}$ il primo fattore può essere semplificato in $\sqrt{\qty{30}{\Ohm}}$. Trascurando il fattore di perdita $C$, si ottiene la formula fornita nel testo del problema e nella raccolta di formule dell'UFCOM per il calcolo della distanza di sicurezza:

$d = \frac{\sqrt{\qty{30}{\Ohm} \cdot P_\mathrm{EIRP}}}{E}$

Il paragrafo 1.2.1 afferma che la formula sopra indicata per il calcolo della distanza di sicurezza è valida solo nel campo lontano di una sorgente di radiazione.

Inoltre, viene distinto tra *campo vicino reattivo* e *campo vicino radiativo*.

### Campo vicino reattivo

Ci si trova nel campo vicino reattivo di un'antenna quando la distanza dall’antenna

$d < \frac{\lambda}{2\pi}$

In questo caso vale:

«All'interno del campo vicino reattivo possono verificarsi localmente forti picchi del campo elettrico e magnetico, che non possono essere determinati con il calcolo del campo lontano. Pertanto, un calcolo del campo lontano in quest'area non è ammissibile.»

### Campo vicino radiativo

Ci si trova nel campo vicino radiativo di un'antenna quando

* ci si trova al di fuori del campo vicino reattivo e
* la distanza dall’antenna è inferiore a $4 \lambda$.

In questo caso vale:

«Se la formula del campo lontano viene applicata nell'area del campo vicino radiativo, per la maggior parte delle forme di antenna si ottengono stime conservative, cioè le intensità di campo effettive sono inferiori a quelle calcolate. Ciò tuttavia non vale per tutti i tipi di antenna; ad esempio, un'antenna magnetica nel campo vicino produce intensità di campo più elevate di quelle previste dalla formula del campo lontano. In particolare, le antenne che sono geometricamente piccole rispetto alla lunghezza d’onda mostrano un tale comportamento.»

### Calcoli del campo vicino

Il paragrafo 1.3 affronta la possibilità del calcolo del campo vicino mediante simulazione:

«Utilizzando metodi numerici, come quelli applicati nei cosiddetti programmi di calcolo del campo vicino, è possibile calcolare i campi elettrici e magnetici esattamente in valore assoluto e fase per punti arbitrari nello spazio attorno a un'antenna.»

### Interpretazione

Dalle spiegazioni sul campo vicino reattivo e radiativo e sui calcoli del campo vicino è possibile giustificare la risposta sopra indicata.

