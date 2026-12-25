Anche la visualizzazione della frequenza di un ricevitore può essere verificata. Tuttavia, a differenza di un trasmettitore, la frequenza di ricezione impostata normalmente non può essere semplicemente misurata con un frequenzimetro a un'uscita dell'apparecchio radio. Il segnale RF ricevuto viene elaborato nel ricevitore già in una fase precoce e, ad esempio, convertito in una frequenza intermedia.

Per verificare la visualizzazione della frequenza si utilizza quindi un segnale di riferimento il più preciso possibile. A tal fine, un generatore di frequenza o un oscillatore di riferimento preciso con frequenza nota viene collegato all'ingresso dell'antenna del ricevitore. Successivamente, il ricevitore viene sintonizzato su questo segnale e la sua visualizzazione della frequenza viene confrontata con la frequenza nota del segnale di riferimento.

Più preciso è il riferimento utilizzato, più accuratamente può essere verificata o calibrata la visualizzazione della frequenza del ricevitore. Oscillatori sincronizzati GPS o oscillatori al quarzo di alta qualità stabilizzati termicamente (OCXO) sono particolarmente adatti, ad esempio.

<attention>
Un generatore di frequenza collegato direttamente può facilmente danneggiare l'ingresso di un ricevitore. In caso di dubbio, la misurazione dovrebbe essere iniziata con la tensione più bassa del generatore e un attenuatore.
</attention>

[question:AI511]
[question:AI504]

---

Per i trasmettitori, la misurazione della frequenza è più semplice. Un frequenzimetro viene collegato tramite un attenuatore alla presa dell'antenna. Naturalmente, questa misurazione ha senso solo con una portante non modulata, cioè un'onda sinusoidale quanto più pura possibile.

<indepth>
I trasmettitori SSB senza modulazione non generano alcun segnale. Per misurare la loro frequenza di trasmissione, è possibile immettere un segnale audio di frequenza nota nella presa del microfono. Dal valore misurato del frequenzimetro all'uscita del trasmettitore, nel caso di USB si sottrae la frequenza audio per ottenere la frequenza della portante non emessa. Nel caso di LSB viene aggiunta.
</indepth>

[question:AI502]
[question:AI501]

Una frequenza può anche essere determinata con un oscilloscopio. Tuttavia, per misurazioni di frequenza precise, un oscilloscopio è generalmente meno adatto di un frequenzimetro dedicato, poiché la sua base dei tempi e il metodo di misurazione sono specificamente progettati per un'elevata precisione e risoluzione di frequenza.

[question:AI503]

---

Semplici frequenzimetri spesso funzionano con un cosiddetto *tempo di porta*. Durante questo tempo, l'apparecchio conta i periodi o i fronti o gli attraversamenti dello zero del segnale di ingresso. Dal numero di oscillazioni contate e dal tempo di porta noto viene quindi calcolata la frequenza. Con un tempo di porta di un secondo, la determinazione della frequenza è particolarmente semplice: se ad esempio vengono contati $\num{1000}$ periodi, la frequenza misurata è $\qty{1000}{\hertz}$.

<margin>
[picture:1126:a_frequenzmessung_torzeit:Conteggio di un segnale con una frequenza di $\qty{1,1}{\kilo\hertz}$ con tempi di porta molto brevi]
</margin>

La *risoluzione di frequenza* $\Delta f$ indica quanto piccola può essere la differenza di frequenza tra due valori misurati che il frequenzimetro può ancora distinguere o visualizzare. In un semplice frequenzimetro che conta direttamente, la risoluzione di frequenza è determinata dal tempo di porta $T_\mathrm{G}$:

$\Delta f = \frac{1}{T_\mathrm{G}}$

L'effetto del tempo di porta, o della risoluzione di frequenza, sul risultato della misurazione è mostrato nella figura [ref:a_frequenzmessung_torzeit]. In entrambi i casi viene misurato lo stesso segnale con una frequenza effettiva di $\qty{1,1}{\kilo\hertz}$.

Con un tempo di porta di soli $\qty{1}{\milli\second}$ viene contato solo un periodo. Il frequenzimetro determina da ciò un valore misurato di $\qty{1}{\kilo\hertz}$. Il breve tempo di porta qui consente quindi solo una risoluzione di frequenza di $\qty{1}{\kilo\hertz}$.

Se il tempo di porta viene prolungato a $\qty{10}{\milli\second}$, possono già essere contati $\num{11}$ periodi. Da ciò risulta un valore misurato di $\qty{1,1}{\kilo\hertz}$. La risoluzione di frequenza è ora di $\qty{100}{\hertz}$, in modo che possa essere visualizzata anche la cifra aggiuntiva della frequenza.

Più lungo è il tempo di porta, più periodi vengono contati e più fine diventa la risoluzione di frequenza. Un tempo di porta breve, invece, ha il vantaggio che la visualizzazione può essere aggiornata più frequentemente. Nella scelta del tempo di porta esiste quindi un compromesso tra aggiornamento rapido e alta risoluzione di frequenza. La precisione della misurazione della frequenza deve essere distinta dalla risoluzione. Dipende in particolare dalla precisione della base dei tempi del frequenzimetro.

[question:AI505]