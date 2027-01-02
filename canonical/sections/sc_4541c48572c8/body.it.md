Nella modulazione di ampiezza (AM), un segnale di modulazione, ad esempio un segnale vocale, viene modulato sulla portante variandone l'ampiezza. La frequenza della portante non viene influenzata dalla AM, ma rimane invariata.

Il caso più semplice e allo stesso tempo più estremo lo abbiamo già conosciuto con la trasmissione di caratteri Morse tramite Continuous Wave (CW). L'accensione e lo spegnimento della portante in sincronia con la pressione del tasto Morse può essere descritto anche come un'alternanza tra ampiezza minima e massima.

Per modulare un segnale vocale tramite AM, viene utilizzato anche l'intervallo tra l'ampiezza minima e massima. Nel diagramma a cascata nella figura [ref:n_Wasserfall0] vediamo un segnale vocale modulato in ampiezza. Al centro si può chiaramente riconoscere la portante come una linea stretta a frequenza costante. A sinistra e a destra della portante si vede però qualcosa, sebbene la frequenza della portante non sia stata affatto influenzata!

<margin>
[picture:716:n_Wasserfall0:Segnale di una stazione radio AM (voce / musica)]
</margin>

Questo effetto inaspettato si verifica perché la variazione dell'ampiezza cambia la forma della portante, che non corrisponde più a una pura oscillazione sinusoidale. Le frequenze aggiuntive le chiamiamo *bande laterali*. In queste risiede l'informazione trasmessa, ad esempio la voce. Nella figura [ref:n_seitenband] vediamo una consueta rappresentazione simbolica della AM con la portante al centro e le due bande laterali a sinistra e a destra.

<margin>
[picture:476:n_seitenband:Rappresentazione simbolica di un segnale modulato in ampiezza con portante e bande laterali]
</margin>

<webindepth>
*Perché nella AM si generano frequenze aggiuntive oltre alla portante?* Questo può essere spiegato comprendendo cosa viene rappresentato esattamente in uno spettro di ampiezza o in un diagramma a cascata: mostra per ogni frequenza quanto è grande l'ampiezza. Più precisamente dobbiamo dire: mostra per tutte le possibili oscillazioni sinusoidali con diverse frequenze quanto è forte la loro ampiezza. Se quindi l'indicazione, ad esempio, devia a $\qty{144,3}{\mega\hertz}$, allora viene misurata una pura oscillazione sinusoidale con una frequenza di $\qty{144,3}{\mega\hertz}$. Se però l'indicazione devia contemporaneamente, ad esempio, a $\qty{144,300}{\mega\hertz}$ e a $\qty{144,301}{\mega\hertz}$, allora sono state misurate due oscillazioni sinusoidali.

Consideriamo con questa conoscenza nuovamente la trasmissione AM nel diagramma a cascata. Possiamo ora riconoscere che molte frequenze diverse tra $\qty{144,250}{\mega\hertz}$ e $\qty{144,350}{\mega\hertz}$ compaiono con ampiezza diversa. Sono quindi misurabili contemporaneamente molte diverse oscillazioni sinusoidali.

[picture:738:n_seitenband_frequenzen_einzeln:Diverse oscillazioni sinusoidali di frequenza differente]

Rimane la domanda del perché da una singola oscillazione sinusoidale, che viene deformata dalla modulazione, diventino improvvisamente diverse oscillazioni sinusoidali. Per rispondere, osserviamo il percorso al contrario. Se si hanno diverse oscillazioni sinusoidali di frequenza diversa e le si sommano, si ottiene un'oscillazione «deformata»!

[picture:739:n_seitenband_frequenzen_addiert:Somma di diverse oscillazioni sinusoidali di frequenza differente]

Sono semplicemente due diverse prospettive. Si può interpretare come un'oscillazione deformata o appunto come la somma di diverse oscillazioni sinusoidali. E questa è la ragione per cui la variazione dell'ampiezza di una portante porta a vedere ulteriori frequenze oltre alla portante nel diagramma a cascata.
</webindepth>

[question:NE202]
[question:NE206]

A proposito, la larghezza di banda occupata dalla AM è il doppio della frequenza più alta del segnale di modulazione. Nel nostro esempio del paragrafo precedente, la frequenza più alta era $\qty{2700}{\hertz}$. Di conseguenza, questo segnale come trasmissione AM occuperebbe una larghezza di banda di $\qty{5400}{\hertz}$.
