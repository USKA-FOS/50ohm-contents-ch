% Dipendenza dalla frequenza della distanza di sicurezza per le persone:

L'[Ufficio federale dell'ambiente (UFAM)](https://www.bafu.admin.ch/de/elektrosmog-grenzwerte) informa sulla sua pagina sui valori limite per la protezione dalle radiazioni non ionizzanti. Per l'effetto biologico dei campi ad alta frequenza sul corpo umano vale:

* I campi elettromagnetici ad alta frequenza vengono assorbiti dal corpo.
* L'intensità dell'assorbimento di energia dipende dall'intensità e dalla frequenza dei campi elettromagnetici.
* Sono chiaramente dimostrati effetti di forza e un effetto termico dei campi ad alta frequenza.
* L'effetto termico è decisivo per i possibili effetti sulla salute nell'uomo.

% Fonte tedesca remota: [Ufficio federale per la protezione dalle radiazioni](https://50ohm.de/bfs)

Importante per rispondere alla domanda è qui il punto 2, l'assorbimento di energia del corpo umano dipende dalla frequenza.

[question:EK101]

% Dipendenza dal tempo della distanza di sicurezza per le persone:

Nell'[Ordinanza sulla protezione dalle radiazioni non ionizzanti (ORNI)](https://www.fedlex.admin.ch/eli/cc/2000/38/de) nell'allegato 2 sono stabiliti i valori limite di immissione. In questo caso vale:

* Determinante è il valore efficace dell'intensità di campo, mediato su 6 minuti (in $\unit{\volt\per\meter}$ in funzione della frequenza in $\unit{\mega\hertz}$, cfr. figura [ref:e_grenzwerte_avg]).
* Per i segnali impulsati vale inoltre un valore limite per il valore efficace mediato durante la durata dell'impulso, ad es. $\qty{900}{\volt\per\meter}$ nell'intervallo $\qtyrange{10}{400}{\mega\hertz}$.

% Fonte tedesca remota: [Ordinanza sui campi elettromagnetici (26. BImSchV)](https://50ohm.de/BImSchV) con le figure 980 (Valore di picco istantaneo) e 981 (Campi impulsati)

<margin>
[picture:979:e_grenzwerte_avg:Valori limite di immissione dell'intensità di campo elettrico secondo ORNI, allegato 2 (Valore efficace, mediato su 6 minuti)]
</margin>

---

Poiché non si trasmette costantemente, utilizziamo di solito il valore quadratico medio dell'intensità di campo ($\unit{\volt\per\meter}$), mediato su un periodo di 6 minuti. Un valore importante qui è $\qty{28}{\volt\per\meter}$, valido per l'intervallo $\qtyrange{10}{400}{\mega\hertz}$, quindi per una moltitudine di bande radioamatoriali, e che compare in alcune successive domande d'esame sulla protezione delle persone.

<tip>
I valori limite non devono essere memorizzati per l'esame e vengono sempre menzionati nella domanda d'esame.
</tip>

[question:EK109]

---

Quando un radioamatore deve dimostrare il rispetto dell'ORNI mediante calcolo? Determinante è la potenza irradiata effettiva: se un'antenna trasmette con più di $\qty{6}{\watt}$ ERP, è necessario un calcolo delle immissioni di radiazioni non ionizzanti. Ciò vale anche per un'antenna installata solo temporaneamente. Già una stazione con $\qty{100}{\watt}$ su un dipolo si trova nettamente sopra questo limite.

Oltre ai valori limite di immissione, nei luoghi con utilizzo sensibile deve essere rispettato un valore limite d'impianto, se un impianto con più di $\qty{6}{\watt}$ ERP trasmette per più di 800 ore all'anno. Nel servizio radioamatoriale questo accade raramente (vedi sezione [sec:effektive_strahlungsleistung_erp_1]).

[question:VT001]
[question:VT002]
[question:VT004]
[question:VT005]
