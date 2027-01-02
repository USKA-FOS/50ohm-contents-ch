Nella sezione precedente abbiamo conosciuto il [sec:kollektorschaltung] di un transistor bipolare. In questa sezione consideriamo la *configurazione a emettitore comune*.

<margin>
[picture:1118:a_emitter_collector:Configurazioni a emettitore comune e a collettore comune con denominazioni base (B), collettore (C) ed emettitore (E)]

Riassumiamo brevemente le proprietà delle configurazioni a collettore comune e a emettitore comune nella seguente tabella:

| l: Proprietà | X: Configurazione a emettitore comune | X: Configurazione a collettore comune |
| Sfasamento | $\qty{180}{\degree}$ | $\qty{0}{\degree}$ |
| Guadagno di tensione | $\num{100}\dots\num{300}$ | $\num{0,9}\dots\num{0,98}$ |
| Impedenza di ingresso | media | alta |
| Impedenza di uscita | media a alta | bassa |
</margin>

Come abbiamo imparato nella sezione precedente, la denominazione dei circuiti fondamentali di un transistor bipolare dipende dal terminale che non serve né come ingresso né come uscita del circuito e che quindi costituisce il punto di riferimento comune per il circuito di ingresso e di uscita. Nella configurazione a emettitore comune questo è l'emettitore.

---

[question:AD409]

<tip>
I circuiti amplificatori dei transistor bipolari prendono il nome dal terminale a cui non sono collegati direttamente né l'ingresso né l'uscita (cfr. figura [ref:a_emitter_collector]).
</tip>

---

La figura [ref:a_emitterschaltung] mostra un semplice circuito a emettitore comune con alimentazione elettrica, resistenza di collettore e condensatori di accoppiamento.

Per funzionare come amplificatore lineare di tensione, il transistor nella configurazione a emettitore comune richiede un punto di funzionamento definito (in inglese bias, polarizzazione), che normalmente è stabilito da un partitore di tensione alla base.

<margin>
[picture:136:a_emitterschaltung:Configurazione a emettitore comune]
</margin>

[question:AD411]

La resistenza di collettore converte la corrente che scorre attraverso il percorso collettore-emettitore in una caduta di tensione, che viene prelevata al collettore. La corrente di collettore del transistor scorre (insieme alla componente di corrente di base, normalmente trascurabile) attraverso l'emettitore e la resistenza di emettitore verso massa. La corrente attraverso la resistenza di emettitore, a causa della caduta di tensione che si genera su di essa, provoca un aumento del potenziale dell'emettitore (tensione di emettitore) e agisce quindi come controreazione per la tensione di base. Ciò stabilizza ulteriormente il punto di funzionamento del transistor, perché le variazioni termiche della corrente di collettore vengono così compensate.

L'accoppiamento in ingresso e in uscita dei segnali alla base e al collettore avviene tramite i cosiddetti condensatori di accoppiamento. Il loro compito è tenere lontane dallo stadio amplificatore le componenti di tensione continua, che porterebbero a una modifica del punto di funzionamento.

[question:AD412]

Il condensatore di disaccoppiamento nella tensione di servizio (+) serve a scaricare segnali HF e BF indesiderati, in modo da evitare effetti di retroazione sullo stadio e sulla tensione di alimentazione.

Lo sfasamento tra il segnale di ingresso e quello di uscita nella configurazione a emettitore comune è di $\qty{180}{\degree}$, poiché durante una semionda positiva nella tensione di ingresso alla base, la corrente di collettore aumenta e quindi aumenta la caduta di tensione sulla resistenza di collettore. Di conseguenza, la tensione sul condensatore di uscita diminuisce. Si verifica una semionda negativa all'uscita dello stadio amplificatore.

[question:AD407]
[question:AD408]

Il guadagno di tensione della configurazione a emettitore comune, con un dimensionamento appropriato, si colloca nell'intervallo di $100\dots 300$ ed è quindi molto alto rispetto alla configurazione a collettore comune.

[question:AD410]

Il condensatore all'emettitore cortocircuita la resistenza di emettitore per le tensioni alternate, riducendo così la controreazione e aumentando il guadagno in tensione alternata, mentre il punto di funzionamento in corrente continua rimane invariato.

[question:AD413]

Tuttavia, se il condensatore di emettitore viene rimosso, il fattore di guadagno del circuito diminuisce notevolmente (ad esempio da $\num{100}$ a $\num{10}$). Alla fine è definito solo dal rapporto tra la resistenza di collettore e la resistenza di emettitore.

[question:AD414]
[question:AD415]

Se una configurazione a emettitore comune, come nella domanda seguente, viene pilotata senza una predisposizione del punto di funzionamento tramite un partitore di tensione, il transistor viene pilotato unicamente dal segnale di ingresso applicato. Solo quando questo supera il valore di circa $\qty{0,6}{\volt}$, il percorso base-emettitore del transistor diventa conduttivo. Di conseguenza, una corrente di collettore scorre solo durante i picchi di tensione, causando una caduta di tensione all'uscita. Come segnale di uscita appare la tensione di alimentazione, che diminuisce nei momenti in cui il transistor entra nella regione di conduzione. Questo spiega il corrispondente segnale di uscita.

[question:AD406]
