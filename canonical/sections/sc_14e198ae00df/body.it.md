Se il ricevitore rileva un errore di trasmissione, ad esempio tramite bit di controllo, può chiedere al trasmettitore di ritrasmettere i dati. Nella *correzione d’errori in avanti*, invece, spesso non è necessaria una ritrasmissione. A questo scopo, ai dati utente vengono aggiunte informazioni supplementari, ad esempio più bit di controllo. In questo modo, il ricevitore può, in determinate condizioni, non solo riconoscere che si è verificato un errore, ma anche determinare quale bit è errato e correggerlo. In inglese questa procedura è chiamata *Forward Error Correction* (FEC).

Come questo possa funzionare nel dettaglio è mostrato nell'approfondimento accanto con l'esempio di un codice di Hamming. La procedura esatta non è rilevante per l'esame.

[question:AE413]
[question:AE414]

<indepth>
Il codice di Hamming è una procedura di correzione degli errori che utilizza più bit di parità. Supponiamo di voler trasmettere i seguenti $\num{11}$ bit di dati:

[picture:683:hamming1:I 11 bit di dati da trasmettere]

Affinché un singolo errore di bit non solo possa essere rilevato, ma anche corretto, dobbiamo essere in grado di determinare in quale posizione si è verificato l'errore. Per questo, consideriamo innanzitutto le posizioni dei singoli bit e le denominiamo alfabeticamente:

[picture:682:hamming2:Denominazione alfabetica delle posizioni dei bit]

Ora disponiamo i bit di dati in modo leggermente diverso e aggiungiamo quattro bit di parità supplementari da $p_1$ a $p_4$:

[picture:684:hamming3:Riorganizzazione con quattro bit di parità aggiuntivi]

I quattro bit di parità controllano diversi gruppi di bit sovrapposti:

[picture:685:hamming4:Quattro bit di parità nel codice di Hamming]

Ogni bit di parità controlla un gruppo specifico:

[picture:686:hamming5:I quattro gruppi di controllo]

Per ciascuno di questi gruppi calcoliamo ora il corrispondente bit di parità con *parità pari*:

[picture:687:hamming6:Bit di parità calcolati (parità pari)]

Se durante la trasmissione si verifica un singolo errore di bit, alcuni controlli di parità falliscono. Dalla combinazione dei controlli falliti è possibile determinare in quale posizione si è verificato l'errore. Il bit errato può quindi essere invertito e così corretto.

Ad esempio, se il bit $k$ diventa uno $\num{0}$ durante la trasmissione, falliscono tutti e quattro i controlli di parità da $p_1$ a $p_4$. Solo il bit $k$ appartiene a tutti e quattro i gruppi controllati. L'errore deve quindi trovarsi nel bit $k$.

Se invece si verifica un errore nel bit $a$, falliscono solo i controlli di parità di $p_1$ e $p_2$, mentre i controlli di $p_3$ e $p_4$ hanno successo. Da questo schema il ricevitore può riconoscere che il bit $a$ è errato.

Anche un errore in un bit di parità stesso può essere rilevato e corretto. Ad esempio, se $p_1$ è errato, fallisce solo il controllo di parità associato a $p_1$, mentre i controlli di $p_2$, $p_3$ e $p_4$ hanno successo. L'errore deve quindi trovarsi in $p_1$.

Il codice di Hamming mostrato qui è progettato per correggere un singolo errore di bit. Se si verificano più errori di bit contemporaneamente, dalle verifiche di parità non è più possibile dedurre in modo affidabile la posizione effettiva dell'errore. Codici di Hamming estesi possono, ad esempio, rilevare in modo sicuro due errori di bit che si verificano contemporaneamente.
</indepth>