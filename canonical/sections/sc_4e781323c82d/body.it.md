Nella conversione A/D e D/A, l'elaborazione analogica e digitale del segnale vengono collegate. In questo processo, sono necessari filtri analogici sia prima del convertitore A/D che dopo il convertitore D/A. La figura [ref:a_adc_dac_filter] mostra l'intera catena del segnale. Sul lato di ingresso, prima del convertitore A/D, si trova un *filtro anti-aliasing*. Esso limita la banda di frequenza del segnale analogico di ingresso prima che questo venga campionato. Dopo l'elaborazione digitale del segnale, il convertitore D/A genera nuovamente un segnale analogico. Un *filtro di ricostruzione* a valle rimuove le componenti di segnale ad alta frequenza indesiderate. Perché entrambi i filtri siano necessari, lo esamineremo nella sezione seguente.

<margin>
[picture:1131:a_adc_dac_filter:Conversione A/D e D/A con filtro anti-aliasing e filtro di ricostruzione]
</margin>

---

Dalla lezione sul teorema di campionamento nella sezione [sec:abtasttheorem], sappiamo che un segnale deve essere campionato con una frequenza di campionamento sufficientemente alta. Per un segnale con la frequenza massima da acquisire $f_\mathrm{max}$, la frequenza di campionamento deve essere maggiore di $2\cdot f_\mathrm{max}$.

Tuttavia, tramite un'antenna riceviamo generalmente molti segnali diversi – anche quelli con frequenze al di sopra della banda di frequenza che vogliamo effettivamente elaborare. Se queste componenti di segnale raggiungono il convertitore A/D, anche se la sua frequenza di campionamento non è sufficiente per queste frequenze, possono apparire nel segnale digitale come altre frequenze, in realtà non presenti. Queste sono chiamate *alias*.

Per evitare ciò, prima dell'ingresso del convertitore A/D viene utilizzato un *filtro anti-aliasing*. A seconda dell'applicazione, si tratta ad esempio di un filtro passa-basso o passa-banda. Un filtro passa-banda potrebbe essere utilizzato, ad esempio, per la voce. Il filtro deve sopprimere sufficientemente le componenti di segnale indesiderate che potrebbero causare aliasing durante il campionamento. In particolare, le componenti di frequenza al di sopra della metà della frequenza di campionamento non devono raggiungere indisturbate il convertitore A/D.

[question:AF622]
[question:AF623]

<indepth>
Un esempio illustrativo di *aliasing* lo incontriamo anche nella vita quotidiana con le immagini digitali. Se si fotografa con una fotocamera strutture molto fini e regolarmente ripetute, ad esempio una griglia a maglie strette, un tessuto con strisce sottili o una zanzariera, nell'immagine possono apparire improvvisamente motivi più grandi, che nell'originale non sono affatto presenti. Questi sono chiamati *motivi moiré*.

La causa è simile al campionamento di un segnale elettrico. Un sensore di fotocamera non può acquisire un'immagine in un numero arbitrario di punti, ma ha solo un numero finito di pixel. Se una struttura è più fine della risoluzione spaziale del sensore, non viene più campionata in modo univoco. Dalla struttura fine effettivamente presente può così apparentemente emergere un'altra struttura, più grossolana.

Nel convertitore A/D, lo stesso principio agisce sull'asse del tempo: se una frequenza del segnale troppo alta viene campionata con una frequenza di campionamento troppo bassa, nel segnale digitalizzato appare un'altra frequenza, più bassa, che originariamente non era affatto presente.

Un motivo moiré (vedi figura [ref:a_moire]) può quindi essere considerato un esempio visibile di come, attraverso un campionamento insufficiente, possano emergere nuove strutture apparenti.

[photo:1012:a_moire:Motivo moiré come esempio di aliasing spaziale, in alto l'originale, in basso acquisito con troppi pochi pixel]
</indepth>

---

Il convertitore A/D necessita inoltre di un generatore di clock, chiamato anche generatore di frequenza di campionamento. Questo determina in quali istanti il segnale di ingresso viene campionato e definisce così la frequenza di campionamento. La frequenza di campionamento può essere fissata o, ad esempio, controllata da un microcontrollore.

<margin>
[picture:1132:a_anit_alias:Filtro anti-aliasing, convertitore A/D e generatore di clock]
</margin>

[question:AF620]

---

Dall'altro lato dell'elaborazione digitale del segnale, il convertitore D/A svolge il processo inverso. Esso converte i campioni digitali nuovamente in valori di tensione analogici. Poiché i singoli valori vengono emessi solo a intervalli di tempo fissi, all'uscita del convertitore D/A inizialmente non si forma un andamento del segnale idealmente liscio.

A causa dell'emissione a tempo discreto, oltre al segnale utile desiderato, si generano anche componenti di segnale ad alta frequenza indesiderate (ad esempio nella figura [ref:a_adc_4bit], le rapide transizioni tra i valori discreti del segnale di uscita contengono le componenti ad alta frequenza). Per sopprimerle, dopo il convertitore D/A viene utilizzato un *filtro di ricostruzione*. Anche qui, a seconda dell'applicazione, può essere utilizzato ad esempio un filtro passa-basso o passa-banda.

Il filtro di ricostruzione lascia passare la banda di frequenza utile desiderata e sopprime le componenti di segnale ad alta frequenza indesiderate del convertitore D/A. In questo modo, all'uscita si forma nuovamente un segnale analogico il più pulito possibile (cfr. figura [ref:a_adc_12bit], il filtro di ricostruzione leviga il segnale).

[question:AF624]
[question:AF625]

<margin>
[picture:300:a_adc_4bit:Segnale prima del filtro di ricostruzione]
[picture:299:a_adc_12bit:Segnale dopo il filtro di ricostruzione]
</margin>
