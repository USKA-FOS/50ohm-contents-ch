Per ridurre la massima larghezza di banda di un segnale SSB irradiato e utilizzare in modo efficiente lo spettro di frequenza disponibile, la massima larghezza di banda di modulazione BF di un segnale SSB non dovrebbe superare i $\qty{2,7}{\kilo\hertz}$. Ciò consente una distanza minima tra segnali SSB di $\qty{3}{\kilo\hertz}$ per un funzionamento privo di interferenze.

[question:AE208]
[question:AE209]

Se un segnale SSB viene sovramodulato nel modulatore del trasmettitore, si generano distorsioni che portano a emissioni spurie. Queste emissioni spurie sono colloquialmente chiamate anche «splatter» e possono disturbare le emissioni vicine, poiché in questo caso la larghezza di banda del segnale trasmesso supera i $\qty{2,7}{\kilo\hertz}$ richiesti.
[question:AE205]

La voce di ogni persona ha uno spettro di frequenze individuale. Per la massima intelligibilità nelle emissioni SSB, le frequenze vocali nella gamma più alta dovrebbero essere enfatizzate e quelle nella gamma più bassa attenuate. A questo scopo serve un equalizzatore nell'amplificatore microfonico del trasmettitore, che consente una regolazione individuale della risposta in frequenza del segnale di modulazione. In questo modo la risposta in frequenza del microfono viene ottimizzata per l'operatore specifico.
[question:AE213]

---

Per valutare la forma dell'inviluppo di un trasmettitore SSB in termini di qualità e linearità, si può utilizzare un segnale a due toni per modulare il trasmettitore SSB. In questo caso il trasmettitore SSB viene modulato con un segnale BF costituito da due frequenze BF sovrapposte. Una frequenza BF non deve essere un multiplo intero dell'altra. Dalla sovrapposizione si generano massimi e minimi (passaggi per lo zero) del segnale HF nell'HF trasmessa. Per la modulazione si possono usare ad esempio un tono di $\qty{700}{\hertz}$ e uno di $\qty{1200}{\hertz}$. Da ciò risulta, misurando il segnale HF con un oscilloscopio (su una resistenza di carico), un battimento dell'HF di $\qty{500}{\hertz}$, che idealmente dovrebbe essere sinusoidale. Il segnale a due toni permette anche di misurare la potenza d’inviluppo (PEP) di un trasmettitore SSB visualizzando la forma d'onda sull'oscilloscopio.

[question:AI304]

<margin>
[picture:1092:a_ssb_zweiton:Segnale a due toni per la valutazione della forma dell'inviluppo di un trasmettitore SSB]
</margin>

La figura [ref:a_ssb_zweiton] mostra in 1. un segnale a tono singolo, cioè un semplice tono BF sinusoidale. In 2. e 3. è illustrato come questo segnale a tono singolo venga convertito in HF rispettivamente in AM e SSB. Il segnale SSB in 3. consiste di una singola componente HF con ampiezza costante e appare quindi come una portante HF non modulata su una frequenza spostata rispetto alla portante soppressa. Tuttavia, su un tale segnale a tono singolo la qualità e la linearità di un trasmettitore SSB possono essere valutate solo in modo limitato; in particolare, non si presentano prodotti di intermodulazione significativi tra più segnali utili.

In 4. si vede un segnale utile a due toni, costituito dalla sovrapposizione di due toni sinusoidali di $\qty{700}{\hertz}$ e $\qty{1200}{\hertz}$. In 5. e 6. viene mostrato come questo segnale a due toni venga convertito in HF rispettivamente in AM e SSB. Nel segnale SSB a due toni in 6. si generano due componenti HF distanziate di $\qty{500}{\hertz}$. Dalla loro sovrapposizione risulta un battimento periodico dell'inviluppo HF con la frequenza differenza di $\qty{500}{\hertz}$. Questo inviluppo permette di misurare la potenza di picco dell'inviluppo (PEP) e serve allo stesso tempo per valutare la linearità del trasmettitore, poiché le non linearità portano a prodotti di intermodulazione aggiuntivi nello spettro.

[question:AE207]

Per i seguenti esercizi la potenza di uscita del trasmettitore deve essere determinata come potenza di picco dell'inviluppo (PEP). La PEP descrive la potenza effettiva che il trasmettitore eroga durante il picco dell'inviluppo della modulazione. Si riferisce quindi non alla potenza media sull'intera modulazione, ma al valore di potenza nel massimo dell'inviluppo, come mostrato nella figura [ref:a_pep_hüllkurve]. La tensione di picco per il calcolo della potenza efficace può essere letta sull'oscillogramma. In questo caso bisogna prestare attenzione al rapporto della sonda.

<margin>
[picture:875:a_pep_hüllkurve:Inviluppo della modulazione per il calcolo della potenza]
</margin>

% Sonda 1:1 PEP
[question:AI305]

% Sonda 10:1 PEP
[question:AI306]