Un semplice multimetro non è adatto per misurare resistenze dipendenti dalla frequenza. Invece, si può utilizzare un analizzatore di rete vettoriale (VNA). Si tratta di uno strumento di misura attivo che, per una gamma di frequenze (una banda di frequenza regolabile), determina come si comportano corrente e tensione l'una rispetto all'altra (il rapporto delle ampiezze e lo sfasamento tra tensione e corrente).

<margin>
[photo:201:e_vna_tiefpassmessung:Misura di un filtro passa-basso da $\qty{0}{\mega\hertz}$ a $\qty{100}{\mega\hertz}$ con frequenza di taglio a $\qty{30}{\mega\hertz}$]
</margin>

---

Ad esempio, si può determinare a quale frequenza un circuito oscillante o un filtro presenta una resistenza (o un'impedenza) particolarmente alta o bassa (cfr. figura [ref:e_vna_tiefpassmessung]). Allo stesso modo, si può determinare a quale frequenza un'antenna è in risonanza, osservando l'SWR su una banda di frequenza, come mostrato in figura [ref:e_vna_swr].

<margin>
[photo:323:e_vna_swr:Misura dell'SWR di un'antenna filare alimentata all'estremità. L'SWR è quasi $\num{1}$ a $\qty{14}{\mega\hertz}$]
</margin>

[question:EI201]
[question:EI202]
[question:EI203]
[question:EI204]

Molti VNA dovrebbero essere calibrati prima dell'uso per ottenere un risultato di misura il più accurato possibile.

[question:EI205]

---

Sia per la calibrazione che per il test di funzionamento, si misurano spesso gli stati «aperto» (resistenza infinita), «cortocircuito» (resistenza vicina a zero) e «adattato» (resistenza di carico corrispondente alla resistenza d’uscita dello strumento di misura).

<margin>
[photo:327:e_vna_solt:Kit di calibrazione SOL(T). Da sinistra a destra - Load, Open, Short]
</margin>

Con un terminatore di linea collegato (ad esempio una resistenza di terminazione di $\qty{50}{\ohm}$), il VNA dovrebbe mostrare un SWR vicino a $\num{1}$, poiché non viene riflessa potenza. Se non è collegato nulla alla porta di misura o se questa viene cortocircuitata, si ottiene un SWR vicino all'infinito (riflessione completa).

[question:EI206]