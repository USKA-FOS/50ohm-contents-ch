% Dipendenza dalla frequenza della distanza di sicurezza per le persone:

L'[Ufficio federale dell'ambiente (UFAM)](https://www.bafu.admin.ch/de/elektrosmog-grenzwerte) informa sul suo sito web sui valori limite per la protezione dalle radiazioni non ionizzanti. Per quanto riguarda l'effetto biologico dei campi ad alta frequenza sul corpo umano, vale quanto segue:
  
* I campi elettromagnetici ad alta frequenza vengono assorbiti dal corpo.
* L'intensità dell'assorbimento di energia dipende dall'intensità e dalla frequenza dei campi elettromagnetici.
* Sono chiaramente dimostrati effetti di forza e un effetto termico dei campi ad alta frequenza.
* L'effetto termico è determinante per i possibili effetti sulla salute umana.

% Fonte tedesca remota: [Ufficio federale per la protezione dalle radiazioni](https://50ohm.de/bfs)

Importante per rispondere alla domanda è qui il punto 2, *l'assorbimento di energia del corpo umano dipende dalla frequenza*.

[question:EK101]

% Dipendenza dal tempo della distanza di sicurezza per le persone:

---

<tip>
I valori limite non devono essere memorizzati per l'esame e vengono sempre menzionati nella domanda d'esame.
</tip>

Nell'[Ordinanza sulla protezione dalle radiazioni non ionizzanti (ORNI)](https://www.fedlex.admin.ch/eli/cc/2000/38/de), nell'allegato 2 sono stabiliti i valori limite di immissione. In questo caso vale:

* È determinante il valore efficace dell'intensità di campo, mediato quadraticamente sulla *tempo di media* stabilita (cfr. figura [ref:e_grenzwerte_avg]). Essa è di *6 minuti* tra $\qty{100}{\kilo\hertz}$ e $\qty{10}{\giga\hertz}$, mentre a frequenze più elevate è più breve.
* Per i segnali impulsati vale inoltre un valore limite per il valore efficace mediato durante la durata dell'impulso, ad esempio $\qty{900}{\volt\per\meter}$ nell'intervallo $\qtyrange{10}{400}{\mega\hertz}$.

% Fonte tedesca remota: [Ordinanza sui campi elettromagnetici (26. BImSchV)](https://50ohm.de/BImSchV) con le figure 980 (Valore di picco istantaneo) e 981 (Campi impulsati)

<margin>
[picture:979:e_grenzwerte_avg:Valori limite di immissione dell'intensità di campo elettrico secondo ORNI, allegato 2 (Valore efficace, mediato sulla tempo di media)]
</margin>


Nel servizio radioamatoriale di solito non si trasmette continuamente. Attraverso la media vengono considerate le pause di trasmissione. Un valore limite importante è $\qty{28}{\volt\per\meter}$, valido per l'intervallo da $\qtyrange{10}{400}{\mega\hertz}$, quindi per una moltitudine di bande radioamatoriali, e che compare in alcune successive domande d'esame sulla protezione delle persone.



[question:EK109]

---

Quando è necessario un calcolo delle immissioni di radiazioni non ionizzanti? I valori limite di immissione non conoscono una soglia di potenza. Devono essere rispettati ovunque le persone possano sostare (ORNI art. 13). La costruzione di un'antenna include quindi sempre un calcolo delle immissioni, anche per una stazione con $\qty{100}{\watt}$ su un dipolo. È utile anche per un'antenna che viene installata solo per poche ore, poiché anche lì le persone possono trovarsi nelle vicinanze.

La soglia di $\qty{6}{\watt}$ ERP gioca un ruolo solo per il più severo *valore limite dell'impianto*. Esso deve essere rispettato ulteriormente in luoghi con utilizzo sensibile, se un impianto con più di $\qty{6}{\watt}$ ERP trasmette per almeno 800 ore all'anno (ORNI allegato 1, cifra 71). Nel servizio radioamatoriale questo accade raramente (vedi sezione [sec:effektive_strahlungsleistung_erp_1]).

[question:VT001]
[question:VT002]
[question:VT004]
[question:VT005]
