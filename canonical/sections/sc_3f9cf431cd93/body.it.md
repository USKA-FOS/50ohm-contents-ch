Gli oscillatori sono uno degli elementi circuitali più importanti nell'attività radioamatoriale. Sono, per così dire, il cuore di ogni apparecchio radio. Gli oscillatori servono alla generazione di oscillazioni ad alta frequenza nei trasmettitori e nei ricevitori.

Il cuore di un oscillatore è un elemento amplificatore, il cui *segnale di uscita viene reimmesso in retroazione sul suo ingresso*.

Affinché un oscillatore possa generare oscillazioni non smorzate, devono essere soddisfatte *due condizioni fondamentali*.
Da un lato, il *segnale di uscita deve essere reimmesso in retroazione, in fase, sul punto di ingresso del circuito*.
Inoltre, l'*ampiezza del segnale reimmesso in retroazione deve essere almeno della stessa grandezza* di quella del segnale di ingresso. Si dice anche che il cosiddetto *guadagno d’anello deve essere maggiore di 1* affinché sia possibile un'auto-eccitazione che mantenga l'oscillazione.

[question:AD613]

<margin>
[picture:760:a_oszillator_schaltungen_oszillator:Circuito di un oscillatore a retroazione capacitiva]  
</margin>

%TODO: Evtl. Bild 760 ableiten und noch um die 3 Punkte der Dreipunktschaltung ergänzen (am kapazitiven Spannungsteiler - oben, in der Mitte und unten)

Il circuito mostrato nella figura [ref:a_oszillator_schaltungen_oszillator] rappresenta un oscillatore a tre punti a retroazione capacitiva. Il segnale di uscita viene reimmesso in retroazione dall'emettitore del circuito, tramite un partitore di tensione capacitivo, sulla base del transistor. La frequenza dell'oscillatore è determinata principalmente dal circuito oscillante nella base (costituito da bobina e condensatore di regolazione) e dal partitore di tensione capacitivo collegato in parallelo al circuito oscillante.
Il circuito è un oscillatore in configurazione a collettore comune, poiché il collettore è a massa per quanto riguarda la tensione alternata.

[question:AD614]
[question:AD616]

Per aumentare la stabilità in frequenza di un oscillatore, il suo componente determinante la frequenza (circuito oscillante) può essere sostituito da un quarzo. I quarzi possono essere eccitati a oscillare sia alla loro frequenza fondamentale che alle loro frequenze armoniche (armoniche/suoni armonici). Tuttavia, affinché un quarzo possa funzionare su un'armonica, l'amplificatore deve essere progettato in modo selettivo in frequenza (ad esempio utilizzando un circuito oscillante). Se questo non è presente, si può dedurre che il quarzo funziona alla sua frequenza fondamentale (vedi figura [ref:a_oszillator_schaltungen_quarzoszillator]).

<margin>
[picture:497:a_oszillator_schaltungen_quarzoszillator:Circuito di un oscillatore a quarzo in configurazione a collettore comune con funzionamento del quarzo alla frequenza fondamentale]  
</margin>

[question:AD617]

Il segnale dell'oscillatore dovrebbe sempre essere disaccoppiato dal punto a più bassa impedenza di un oscillatore, per caricarlo il meno possibile. In una configurazione a collettore comune, questo è l'emettitore del transistor.

[question:AD610]

A un oscillatore dovrebbe sempre essere collegato in cascata uno cosiddetto stadio buffer, che si assicura che l'oscillatore sia disaccoppiato da ulteriori parti del circuito e che la sua frequenza non sia influenzata dal carico dell'uscita. Uno stadio buffer è solitamente progettato come circuito a collettore comune (inseguitore di emettitore) e ha un'alta impedenza di ingresso, che carica l'oscillatore solo minimamente. Alla sua uscita, il segnale dell'oscillatore può quindi essere ulteriormente elaborato a bassa impedenza.

Le misurazioni sugli oscillatori dovrebbero sempre essere effettuate dopo lo stadio buffer, altrimenti l'oscillatore viene caricato da capacità parassite e la sua frequenza ne viene influenzata.

[question:AD615]
[question:AD619]
[question:AD618]