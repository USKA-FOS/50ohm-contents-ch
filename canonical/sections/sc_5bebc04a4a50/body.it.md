Per non dover costruire e sintonizzare oscillatori separati per ogni banda di frequenza nei trasmettitori multibanda per radioamatori di un tempo, si utilizzava il principio della moltiplicazione di frequenza. Qui, un oscillatore stabile veniva fatto funzionare alla frequenza della banda più bassa (ad esempio $\qty{3,5}{\mega\hertz}$), il cui segnale di uscita veniva poi convertito sulle rispettive bande radioamatoriali desiderate mediante moltiplicatori di frequenza. È vantaggioso che le singole bande di frequenza stiano tra loro in rapporti fissi (ad esempio $\qty{3,5}{\mega\hertz}$, $\qty{7}{\mega\hertz}$, $\qty{14}{\mega\hertz}$ ecc.) e siano spesso multipli interi della banda più bassa. In questo modo, anche le armoniche ricadono in una banda radioamatoriale, il che da parte delle autorità di regolamentazione è certamente desiderato per evitare interferenze ad altri servizi da parte delle armoniche. In generale, gli oscillatori a basse frequenze possono essere progettati e costruiti con maggiore stabilità più facilmente che ad alte frequenze.

---

La figura [ref:n_f_vervielfacher] mostra lo schema a blocchi di un moltiplicatore di frequenza con fattore $2$, in cui la frequenza di ingresso di $\qty{3,5}{\mega\hertz}$ viene elevata a $\qty{7}{\mega\hertz}$. Un moltiplicatore di frequenza viene tipicamente realizzato mediante una non linearità (ad esempio un diodo), che genera intenzionalmente armoniche del segnale di ingresso, dalle quali successivamente con un filtro passa-banda viene selezionata la frequenza multipla desiderata.

<margin>
[picture:1042:n_f_vervielfacher:Schema a blocchi di un moltiplicatore di frequenza]
</margin>

Spesso si utilizza una catena di moltiplicatori di frequenza per raggiungere i fattori di moltiplicazione desiderati. Qui, con la connessione in serie dei moltiplicatori, i singoli fattori vengono moltiplicati tra loro.
Viceversa, un tale circuito può naturalmente anche essere calcolato a ritroso. In questo caso, bisogna dividere per i corrispondenti fattori parziali.

[question:EF303]
[question:EF302]
[question:EF301]