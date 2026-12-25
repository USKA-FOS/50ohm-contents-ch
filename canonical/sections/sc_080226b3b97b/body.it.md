Nella sezione [sec:swr_meter_1] abbiamo già conosciuto il rosmetro e il suo utilizzo. Nel corso HB9 vogliamo ora capire come funziona internamente un misuratore di ROS. Un rosmetro è generalmente costituito da due accoppiatori direzionali. Inizialmente vogliamo familiarizzare con il loro funzionamento.

Un *accoppiatore direzionale* serve a disaccoppiare una piccola parte di un segnale RF da una linea di alimentazione. La sua particolarità consiste nel poter distinguere in quale direzione si propaga l'onda sulla linea. A tal fine, il segnale viene rilevato in due modi diversi. Attraverso un accoppiamento capacitivo si ottiene una tensione $U_C$ che dipende dalla tensione sulla linea di alimentazione. Contemporaneamente, l'accoppiamento induttivo genera una tensione $U_I$ che dipende dalla corrente sulla linea di alimentazione. L'accoppiatore direzionale viene dimensionato in modo che le parti di segnale ottenute in modo capacitivo e induttivo alle sue uscite siano della stessa ampiezza. Tuttavia, alle due uscite, queste parti vengono combinate con segno diverso.

Per un'onda che si propaga in una determinata direzione sulla linea, ad esempio da sinistra a destra come mostrato nella figura [ref:a_richtkoppler_links_rechts], le tensioni ottenute in modo capacitivo e induttivo si sommano a un'uscita. All'altra uscita sono di segno opposto e, idealmente, si annullano a vicenda. Il segnale appare quindi principalmente solo a una delle due uscite.

<margin>
[picture:1109:a_richtkoppler_links_rechts:Accoppiatore direzionale, l'onda viaggia da sinistra a destra]
</margin>

---

Se la direzione di propagazione dell'onda si inverte, come ad esempio da destra a sinistra, vedi figura [ref:a_richtkoppler_rechts_links], anche la direzione della corrente rispetto alla tensione si inverte. Di conseguenza, la tensione accoppiata induttivamente $U_I$ cambia segno, mentre la tensione accoppiata capacitivamente $U_C$ si ottiene in base alla tensione della linea.

<margin>
[picture:1110:a_richtkoppler_rechts_links:Accoppiatore direzionale, l'onda viaggia da destra a sinistra]
</margin>

Pertanto, anche le due uscite dell'accoppiatore direzionale si scambiano: l'uscita in cui le due parti si sommavano precedentemente viene ora in gran parte cancellata, mentre si sommano all'altra uscita.

In questo modo, un accoppiatore direzionale può distinguere tra un'onda *in anticipo di fase* verso l'antenna e un'onda *riflessa* verso il trasmettitore.

---

Questa proprietà degli accoppiatori direzionali viene utilizzata in un *misuratore di ROS* o *rosmetro*: a tal fine si misurano le tensioni di uscita di due accoppiatori direzionali inseriti nella linea, operanti in direzioni opposte. Le tensioni RF alle uscite degli accoppiatori direzionali vengono raddrizzate e livellate con diodi. Ciò produce tensioni continue che possono essere visualizzate con uno strumento di misura.

[question:AI401]

La figura [ref:a_rswr_meter] mostra la struttura di principio di un misuratore di ROS con due accoppiatori direzionali. In questo caso, assumiamo che il trasmettitore si trovi sul lato sinistro e l'antenna sul lato destro.

[question:AI402]

Il conduttore superiore fa parte della linea di alimentazione tra trasmettitore e antenna. Su di esso vengono rilevate due grandezze: attraverso l'accoppiamento capacitivo viene disaccoppiata una piccola parte della tensione RF. Attraverso l'accoppiamento induttivo viene contemporaneamente ottenuta una parte che dipende dalla corrente sulla linea di alimentazione.

Il lato della linea di accoppiamento non utilizzato per la misurazione viene terminato con una *resistenza di terminazione*. Questa resistenza corrisponde approssimativamente all'impedenza caratteristica $Z_0$ della linea di accoppiamento. In questo modo, la potenza RF che arriva viene assorbita e non riflessa nuovamente nella linea di accoppiamento. Tali riflessioni peggiorerebbero la separazione tra l'onda in anticipo di fase e quella riflessa.

Queste due parti del segnale vengono combinate nell'accoppiatore direzionale. Per un'onda che viaggia dal trasmettitore all'antenna, si sommano in uno dei due accoppiatori, mentre nell'altro si annullano in gran parte a vicenda. Per un'onda nella direzione opposta, è esattamente il contrario.

Le due parti del circuito costruite quasi specularmente possono quindi rilevare diverse direzioni di propagazione:

* Un accoppiatore direzionale fornisce un segnale proporzionale all'onda *in anticipo di fase* dal trasmettitore all'antenna.
* L'altro accoppiatore direzionale fornisce un segnale proporzionale all'onda *riflessa* dall'antenna al trasmettitore.

I segnali disaccoppiati sono inizialmente tensioni alternate RF. I diodi raddrizzano queste tensioni e i condensatori le livellano. Ciò produce tensioni continue che possono essere visualizzate con i due meccanismi di misura di uno strumento a indicatore incrociato o misurate da un microcontrollore con convertitore A/D. Le resistenze regolabili servono per la taratura o la calibrazione della visualizzazione. Devono essere distinte dalle resistenze di terminazione delle linee di accoppiamento, che assicurano una terminazione a bassa riflessione con $Z_0$.

<margin>
[picture:499:a_rswr_meter:Rosmetro con due accoppiatori direzionali]
</margin>
