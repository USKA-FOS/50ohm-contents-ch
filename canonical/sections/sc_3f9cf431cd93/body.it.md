Gli oscillatori sono uno degli elementi circuitali più importanti nella radioamatoriale. Sono, per così dire, il cuore di ogni apparato radio. Gli oscillatori servono alla generazione di oscillazioni ad alta frequenza nei trasmettitori e nei ricevitori.

Il cuore di un oscillatore è un elemento amplificatore, il cui *segnale di uscita viene reimmesso in fase sul suo ingresso*.

Affinché un oscillatore possa generare oscillazioni non smorzate, devono essere soddisfatte *due condizioni fondamentali*.
Da un lato, il *segnale di uscita deve essere reimmesso in fase sul punto di ingresso del circuito*.
Dall'altro, l'*ampiezza del segnale reimmesso deve essere almeno della stessa grandezza* di quella del segnale di ingresso. Si dice anche che il cosiddetto *guadagno d’anello deve essere maggiore di 1*, affinché sia possibile un'auto-eccitazione che mantenga l'oscillazione.

[question:AD613]

<margin>
[picture:760:a_oszillator_schaltungen_oszillator:Circuito di un oscillatore con reazione capacitiva]
</margin>

Il circuito mostrato nella figura [ref:a_oszillator_schaltungen_oszillator] rappresenta un oscillatore a tre punti con reazione capacitiva. Il segnale di uscita viene reimmesso dall'emettitore del circuito, tramite un partitore di tensione capacitivo, sulla base del transistor. La frequenza dell'oscillatore è determinata principalmente dal circuito oscillante nella base (costituito da bobina e condensatore di regolazione) e dal partitore di tensione capacitivo collegato in parallelo al circuito oscillante.
Questo circuito è un oscillatore in *circuito a collettore comune*, poiché il collettore è a massa per quanto riguarda la tensione alternata.

Il nome *oscillatore a tre punti* deriva dal fatto che il transistor è collegato al circuito oscillante in tre punti. In questo circuito, sono i tre punti del partitore di tensione capacitivo: in alto la base (tramite un condensatore di accoppiamento), al centro l'emettitore e in basso, attraverso la massa per la tensione alternata, il collettore.

[question:AD614]
[question:AD616]

Per aumentare la stabilità in frequenza di un oscillatore, il suo componente determinante la frequenza (circuito oscillante) può essere sostituito da un quarzo. I quarzi possono essere eccitati a oscillare sia alla loro frequenza fondamentale che alle loro frequenze armoniche (armoniche). Tuttavia, affinché un quarzo possa funzionare su un'armonica, l'amplificatore deve essere progettato in modo selettivo in frequenza (ad esempio utilizzando un circuito oscillante). Se questo non è presente, si può dedurre che il quarzo funziona alla sua frequenza fondamentale (vedi figura [ref:a_oszillator_schaltungen_quarzoszillator]).

<margin>
[picture:497:a_oszillator_schaltungen_quarzoszillator:Circuito di un oscillatore a quarzo in circuito a collettore comune con funzionamento del quarzo alla frequenza fondamentale]
</margin>

[question:AD617]

Il segnale dell'oscillatore dovrebbe sempre essere prelevato dal punto a più bassa impedenza di un oscillatore, per caricarlo il meno possibile. In un circuito a collettore comune, questo punto è l'emettitore del transistor.

[question:AD610]

A un oscillatore dovrebbe sempre essere collegato uno cosiddetto *stadio buffer*, che garantisce che l'oscillatore sia disaccoppiato da ulteriori parti del circuito e che la sua frequenza non sia influenzata dal carico dell'uscita. Uno stadio buffer è solitamente progettato come circuito a collettore comune (inseguitore di emettitore) e ha un'alta impedenza di ingresso, che carica l'oscillatore solo minimamente. Alla sua uscita, il segnale dell'oscillatore può poi essere ulteriormente elaborato a bassa impedenza.

Le misurazioni sugli oscillatori dovrebbero sempre essere effettuate dopo lo stadio buffer, poiché altrimenti l'oscillatore viene caricato da capacità parassite e la sua frequenza ne risulta influenzata.

[question:AD615]
[question:AD619]
[question:AD618]










