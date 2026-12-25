% Dipendenza dalla frequenza della distanza di sicurezza per le persone:

L'[Ufficio federale dell'ambiente (UFAM)](https://www.bafu.admin.ch/de/elektrosmog-grenzwerte) informa sul suo sito web sui valori limite per la protezione dalle radiazioni non ionizzanti. Per quanto riguarda l'effetto biologico dei campi ad alta frequenza sul corpo umano, vale quanto segue:

* I campi elettromagnetici ad alta frequenza vengono assorbiti dal corpo.
* L'intensità dell'assorbimento di energia dipende dall'intensità e dalla frequenza dei campi elettromagnetici.
* Sono chiaramente dimostrati effetti di forza e un effetto termico dei campi ad alta frequenza.
* L'effetto termico è determinante per i possibili effetti sulla salute umana.

% Fonte tedesca remota: [Ufficio federale per la protezione dalle radiazioni](https://50ohm.de/bfs)

Importante per rispondere alla domanda è il punto 2: *l'assorbimento di energia del corpo umano dipende dalla frequenza*.

[question:EK101]

% Dipendenza dal tempo della distanza di sicurezza per le persone:

---

<tip>
I valori limite non devono essere memorizzati per l'esame e vengono sempre menzionati nella domanda d'esame.
</tip>

Nell'[Ordinanza sulla protezione dalle radiazioni non ionizzanti (ORNI)](https://www.fedlex.admin.ch/eli/cc/2000/38/de), i valori limite di immissione sono definiti nell'allegato 2. In questo contesto vale quanto segue:

* È determinante il valore efficace dell'intensità di campo, mediato quadraticamente sul *periodo di media* stabilito (cfr. figura [ref:e_grenzwerte_avg]). Questo periodo è di *6 minuti* da $\qty{100}{\kilo\hertz}$ a $\qty{10}{\giga\hertz}$, a frequenze più elevate è più breve.
* Per i segnali impulsati si applica inoltre un valore limite per il valore efficace mediato durante la durata dell'impulso, ad esempio $\qty{900}{\volt\per\meter}$ nell'intervallo $\qtyrange{10}{400}{\mega\hertz}$.

% Fonte tedesca remota: [Ordinanza sui campi elettromagnetici (26. BImSchV)](https://50ohm.de/BImSchV) con le figure 980 (Valore di picco istantaneo) e 981 (Campi impulsati)

<margin>
[picture:979:e_grenzwerte_avg:Valori limite di immissione dell'intensità di campo elettrico secondo l'ORNI, allegato 2 (Valore efficace, mediato sul periodo di media)]
</margin>

Nel radioamatorismo non si trasmette solitamente in modo continuo. La media tiene conto delle pause di trasmissione. Un valore limite importante è $\qty{28}{\volt\per\meter}$, valido per l'intervallo da $\qtyrange{10}{400}{\mega\hertz}$, quindi per una moltitudine di bande radioamatoriali, e che compare in alcune successive domande d'esame sulla protezione delle persone.

[question:EK109]

---

Quando un radioamatore deve dimostrare il rispetto dell'ORNI con un calcolo? È determinante la potenza irradiata effettiva: se un'antenna trasmette con più di $\qty{6}{\watt}$ ERP, è necessario un calcolo delle immissioni di radiazioni non ionizzanti. Questo vale anche per un'antenna installata solo temporaneamente. Già una stazione con $\qty{100}{\watt}$ su un dipolo si trova nettamente al di sopra di questo limite.

Oltre ai valori limite di immissione, in luoghi con utilizzo sensibile deve essere rispettato un valore limite di impianto se un impianto con più di $\qty{6}{\watt}$ ERP trasmette per più di 800 ore all'anno. Nel radioamatorismo questo si verifica raramente (vedi sezione [sec:effektive_strahlungsleistung_erp_1]).

[question:VT001]
[question:VT002]
[question:VT004]
[question:VT005]
