Nella digitalizzazione di un segnale analogico devono essere considerate due proprietà: a quali istanti di tempo viene misurato il segnale e con quale precisione possono essere rappresentati i valori misurati? I due passaggi corrispondenti sono denominati *campionamento* e *quantizzazione*.

I termini *a tempo continuo*, *a tempo discreto*, *a valori continui* e *a valori discreti* descrivono due proprietà indipendenti di un segnale. Da un lato si può considerare se il segnale è definito in ogni istante di tempo arbitrario. Dall'altro si può considerare se può assumere valori arbitrari.

Un segnale analogico ideale è sia *a tempo continuo* che *a valori continui*. È definito in ogni istante di tempo arbitrario e può assumere qualsiasi valore intermedio all'interno del suo intervallo di valori. Un tale segnale è mostrato nella figura [ref:a_wertkont_zeitkont].

---

I segnali analogici non possiedono una risoluzione temporale minima e sono continui nel tempo. Per questo sono definiti *a tempo continuo*. Nel campionamento, invece, un tale segnale viene misurato solo in determinati istanti di tempo, cioè viene campionato. I singoli valori campionati sono chiamati *campioni*.

I campioni rappresentano ciascuno solo lo stato istantaneo del segnale al momento del campionamento. Tra due istanti di campionamento, il segnale analogico può continuare a cambiare. Poiché dopo il campionamento sono presenti solo singoli valori, temporalmente separati tra loro, il segnale campionato è definito *a tempo discreto*.

La figura [ref:a_wertkont_zeitdisk] mostra un tale segnale idealmente campionato. È *a tempo discreto*, poiché i valori sono presenti solo in determinati istanti di campionamento. I singoli campioni, tuttavia, possono inizialmente assumere ancora valori arbitrari e sono quindi *a valori continui*.

<margin>
[picture:408:a_wertkont_zeitkont:Segnale a valori continui e a tempo continuo]
[picture:409:a_wertkont_zeitdisk:Segnale a valori continui e a tempo discreto]
</margin>

[question:AF601]
[question:AF603]

Il processo in cui un segnale a tempo continuo viene campionato in determinati istanti di tempo e quindi trasformato in un segnale a tempo discreto è chiamato *campionamento*.

[question:AF606]

La velocità con cui viene effettuato il campionamento di un segnale analogico è chiamata *frequenza di campionamento* o *frequenza di campionamento*. Indica quanti campioni per unità di tempo, ad esempio al secondo, vengono acquisiti.

I segnali audio analogici su supporti digitali come i CD, ad esempio, vengono campionati con una frequenza di campionamento di $\num{44100}$ campioni al secondo (unità $\unit{\sps}$), o brevemente $\qty{44,1}{\kilo\sps}$.

[question:AF615]

---

Oltre alla risoluzione temporale, nella digitalizzazione gioca un ruolo anche la risoluzione dei valori misurati. I segnali analogici possono assumere valori di tensione arbitrari e variare tra questi senza gradini fissi intermedi. Per questo sono definiti *a valori continui*.

Nella digitalizzazione, invece, è disponibile solo un numero limitato di possibili valori numerici. Un valore di tensione misurato deve quindi essere assegnato a uno di questi gradini fissi. Dopo questa operazione, il segnale è *a valori discreti*.

Se un valore di segnale analogico si trova tra due possibili gradini, deve essere deciso a quale gradino assegnare il valore misurato. Questo processo è chiamato *quantizzazione*. Il segnale precedentemente a valori continui viene così mappato su un numero finito di valori possibili.

[question:AF605]

La figura [ref:a_wertdisk_zeitkont] mostra, a titolo esemplificativo, un *segnale a valori discreti, ma a tempo continuo*. Il segnale è ancora definito in ogni istante di tempo, ma può assumere solo determinati valori prefissati. I valori possibili sono quindi già quantizzati, mentre il tempo non è ancora stato discretizzato.

Combinando campionamento e quantizzazione, si ottiene un *segnale a valori e a tempo discreti*, come mostrato nella figura [ref:a_wertdisk_zeitdisk]. Sono presenti campioni solo in determinati istanti di tempo, e anche i loro possibili valori sono limitati a gradini fissi. Ciò corrisponde alla rappresentazione digitale di un segnale precedentemente analogico.

<tip>
Per illustrare, si può confrontare un dimmer analogico con un interruttore a gradini. Con un dimmer analogico è possibile regolare la luminosità di una lampada in modo arbitrariamente fine. Con un interruttore a gradini con, ad esempio, $\num{5}$ posizioni, sono invece disponibili solo $\num{5}$ diversi valori di luminosità. Valori intermedi non sono possibili.

Se si vuole riprodurre una luminosità impostata con il dimmer analogico utilizzando l'interruttore a gradini, deve essere scelto il gradino che meglio si adatta. Questo corrisponde esattamente al principio della quantizzazione: un valore continuo viene assegnato a uno tra diversi valori prefissati.
</tip>

<margin>
[picture:410:a_wertdisk_zeitkont:Segnale a valori discreti e a tempo continuo]
[picture:411:a_wertdisk_zeitdisk:Segnale a valori e a tempo discreti]
</margin>

[question:AF602]
[question:AF604]

<indepth>
Qui c'è la possibilità di provare di nuovo l'intero processo. Un segnale sinusoidale a tempo continuo viene digitalizzato da un convertitore A/D e successivamente riconvertito da un convertitore D/A in un segnale analogico a tempo continuo, ma ancora a valori discreti. Ai regolatori è possibile impostare la quantizzazione temporale e la quantizzazione dei valori dei convertitori A/D e D/A.

[include:quantisierung_und_sampling]
</indepth>