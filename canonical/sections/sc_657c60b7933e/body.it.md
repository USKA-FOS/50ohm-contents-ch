Finora abbiamo considerato i campi elettrici e magnetici nel caso in cui non varino nel tempo. Nella tecnica radio, tuttavia, tali campi sono in realtà poco interessanti, poiché ci occupiamo di tensioni e correnti che variano nel tempo. Allo stesso modo, i campi elettrici e magnetici generati sono variabili nel tempo.

<margin>
[picture:885:e_vertikalantenne_em:Campo elettrico e magnetico su un'antenna]
</margin>

In questo contesto si verificano effetti aggiuntivi. Già nel 1831, Michael Faraday scoprì che un campo magnetico variabile nel tempo genera una tensione elettrica in un conduttore vicino. Questo effetto, chiamato *induzione*, viene utilizzato ad esempio nel trasformatore: una corrente variabile nel tempo (ad esempio sinusoidale) nell'avvolgimento primario genera un campo magnetico variabile nel tempo, che a sua volta induce una tensione nell'avvolgimento secondario.

Per riconoscere che, al contrario, la variazione di un campo elettrico porta a un campo magnetico, immaginiamo un condensatore a piastre le cui piastre formano un circuito con una sorgente di tensione esterna. Quando cambiamo il campo elettrico all'interno del condensatore, devono essere spostate cariche nel circuito esterno. Le cariche in movimento costituiscono una corrente elettrica. Questa a sua volta genera un campo magnetico attorno al conduttore.

Sebbene i modelli concettuali con conduttori elettrici siano intuitivi per noi, è molto importante che questi conduttori non siano necessari. I campi magnetici ed elettrici esistono anche al di fuori dei conduttori, persino nel vuoto. Anche qui vale che un campo magnetico variabile nel tempo genera un campo elettrico variabile nel tempo. Questo campo variabile nel tempo porta a sua volta a un campo magnetico variabile nel tempo. *I campi magnetici variabili nel tempo e i campi elettrici variabili nel tempo sono quindi sempre accoppiati.* Per questo motivo parliamo anche di *campo elettromagnetico*. In sintesi: un'onda elettromagnetica, che può propagarsi liberamente nello spazio, si basa sull'interazione tra campi magnetici ed elettrici variabili nel tempo.

[question:EB302]

Come descritto sopra, tensioni e correnti costanti nel tempo non possono generare un campo elettromagnetico. Per questo abbiamo bisogno di una corrente variabile nel tempo in un conduttore.

[question:EB301]

<indepth>
Il campo magnetico e il campo elettrico sono in realtà descritti da *vettori*, cioè grandezze che hanno una direzione nello spazio. Matematicamente si può dimostrare che nel *campo lontano*, cioè sufficientemente lontano dall'antenna, i vettori dei due campi devono essere perpendicolari tra loro. La direzione di propagazione dell'onda elettromagnetica (cioè del nostro segnale radio...) è a sua volta perpendicolare sia al campo elettrico che a quello magnetico.

[picture:886:e_emfeld_ausbreitung:Propagazione dell'onda elettromagnetica]

Le relazioni descritte sono matematicamente rappresentate dalle *equazioni di Maxwell*, dal nome di James Clerk Maxwell, che le sviluppò tra il 1861 e il 1864 sulla base di osservazioni di altri fisici. In questo processo giunse alla comprensione che i campi magnetici ed elettrici devono essere accoppiati:

1. $\vec{\nabla} \cdot \vec{E} =\frac{\rho}{\varepsilon_{0}}$
2. $\vec{\nabla} \cdot \vec{B} = 0$
3. $\vec{\nabla} \times \vec{E} = -\frac{\partial\vec{B}}{\partial t}$
4. $\vec{\nabla } \times \vec{B} =\mu_0 (\vec{j} +\varepsilon_0 \frac{\partial\vec{E}}{\partial t})$

L'equazione (3) mostra che un campo magnetico variabile nel tempo genera un campo elettrico. Questo campo elettrico variabile nel tempo contribuisce, secondo l'equazione (4) tramite la corrente di spostamento, alla generazione di un campo magnetico. Queste relazioni vanno ben oltre ciò che è necessario sapere nel radioamatoriale.

L'esistenza del campo elettromagnetico fu dimostrata sperimentalmente solo più di vent'anni dopo (1886) da Heinrich Hertz.
</indepth>

<indepth>
Poiché nella precedente approfondimento vengono mostrate le equazioni di Maxwell, qui si spiega la simbologia speciale:

L'*operatore nabla* ∇ è uno strumento matematico che descrive come un campo (ad esempio un campo elettrico o magnetico) cambia da posizione a posizione. A seconda di come viene utilizzato, indica dove le linee di campo nascono o terminano, o se ruotano attorno a un punto.

Il punto ⋅ significa *divergenza*. Descrive se in un punto le linee di campo nascono o scompaiono.

La croce × significa *rotore*. Descrive quanto un campo «vortica».

Va notato che la comprensione e l'applicazione delle equazioni di Maxwell vanno ben oltre la conoscenza richiesta per l'esame. Tuttavia, è qualcosa di così fondamentale nell'ingegneria elettrica che almeno per nome si dovrebbe averne sentito parlare.
</indepth>

Come mostrato nelle figure [ref:e_vertikalantenne_em] e [ref:e_emfeld_ausbreitung], la componente del campo magnetico nel campo lontano (lontano dall'antenna) è sempre perpendicolare alla componente del campo elettrico.

[question:EB303]

Le componenti del campo magnetico ed elettrico, perpendicolari tra loro nel campo lontano, determinano anche la direzione di propagazione $S$, come mostrato nella figura [ref:e_vertikalantenne_em]: essa è a sua volta perpendicolare a entrambe. Si può immaginare che il campo magnetico e quello elettrico definiscano un piano, su cui la direzione di propagazione è perpendicolare.

[question:EB304]
