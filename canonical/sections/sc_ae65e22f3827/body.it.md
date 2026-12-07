[index:Nahfeld] [index:Fernfeld]

Il campo elettromagnetico di un'antenna può essere suddiviso, come mostrato nella figura [ref:a_nahfernfeld], nel *campo vicino* nell'immediata vicinanza dell'antenna e nel *campo lontano* più distante. Il campo vicino è ulteriormente suddiviso in *campo vicino reattivo* e *campo vicino radiante*.

%<tip>
%Nelle [spiegazioni delle procedure di valutazione secondo BEMFV](https://50ohm.de/bemfv), la BNetzA ha chiarito i termini e le procedure per la determinazione delle %distanze di sicurezza.
%[photo:80:n_Bewertungsverfahren:In questo documento sono descritte le procedure di valutazione.]
%</tip>

[picture:1113:a_nahfernfeld:Definizioni delle distanze per il campo vicino e il campo lontano secondo l'Agenzia federale delle reti (BNetzA).]

---

Secondo la raccolta di formule, il campo vicino reattivo si estende fino all'inizio del campo lontano, cioè a una distanza di

$d \le \dfrac{\lambda}{2 \cdot \pi}$

dall'antenna, dove $\lambda$ indica la lunghezza d’onda. A distanze maggiori inizia il campo vicino radiante. La distanza di questo confine dipende quindi dalla lunghezza d’onda. Per una lunghezza d’onda di, ad esempio, $\qty{20}{\meter}$, si ottiene:

$d = \frac{\qty{20}{\meter}}{2 \cdot \pi} \approx \qty{3,18}{\meter}$

In questo esempio, il campo vicino reattivo si estende quindi fino a una distanza di circa $\qty{3,18}{\meter}$ dall'antenna.

Nel campo vicino reattivo di un'antenna, l'intensità del campo elettrico e l'intensità del campo magnetico non hanno una relazione di fase costante tra loro. Cosa significhi esattamente ciò viene spiegato più dettagliatamente nell'approfondimento a fianco.

[question:AK101]

Osservando l'andamento del campo elettrico e magnetico per un'antenna dipolo su queste regioni nella figura [ref:a_dipol_feld_e_h], si nota che le due grandezze di campo non hanno la stessa ampiezza. Il campo elettrico è notevolmente più forte del campo magnetico. Per un'antenna loop magnetica nella figura [ref:a_loop_feld_e_h] è esattamente il contrario: il campo magnetico è notevolmente più forte del campo elettrico.

<margin>
[picture:1114:a_dipol_feld_e_h:Andamento dell'intensità del campo elettrico e magnetico di un'antenna dipolo attraverso le regioni di campo vicino e campo lontano (logaritmico).]
[picture:1115:a_loop_feld_e_h:Andamento dell'intensità del campo elettrico e magnetico di un'antenna loop attraverso le regioni di campo vicino e campo lontano (logaritmico).]
</margin>

<indepth>
Per gli interessati alla matematica, già familiari con i numeri complessi, qui viene spiegato in modo semplificato perché l'intensità del campo elettrico e quella del campo magnetico nel campo vicino reattivo non hanno una relazione di fase indipendente dalla posizione.
Per un dipolo elettricamente corto, i campi sono composti in modo semplificato da diverse componenti:

$ \underline{E}(r)~=~\left( \underbrace{\frac{A}{r^3}}_{\text{quasistatico}} + \underbrace{j\,\frac{B}{r^2}}_{\text{induttivo}} + \underbrace{\frac{C}{r}}_{\text{radiazione}} \right) e^{-jkr}$

$ \underline{H}(r)~=~\left( \underbrace{j\,\frac{D}{r^2}}_{\text{induttivo}} + \underbrace{\frac{F}{r}}_{\text{radiazione}} \right) e^{-jkr}. $

Le grandezze sottolineate sono complesse e descrivono, oltre all'ampiezza, anche la fase delle rispettive componenti del campo. Fattori come $j$ o $-j$ nelle equazioni complete del campo corrispondono a sfasamenti di $\qty{90}{\degree}$ rispettivamente $\qty{-90}{\degree}$.

Poiché le singole componenti diminuiscono con la distanza $r$ a velocità diverse, il loro rapporto reciproco cambia. Di conseguenza, anche la differenza di fase tra l'intensità del campo elettrico e quella del campo magnetico nel campo vicino dipende dalla distanza, dalla direzione e dalla forma dell'antenna.

Per una comprensione completa, è necessario considerare le singole componenti vettoriali delle equazioni di campo. Queste relazioni vanno ben oltre i contenuti di apprendimento per la concessione HB9 e non sono rilevanti per l'esame.
</indepth>

Specialmente nel campo vicino reattivo, a causa delle forti componenti di campo elettrico o magnetico, che diminuiscono rapidamente con l'aumentare della distanza, possono verificarsi elevate intensità di campo locali. Questa regione è chiamata *reattiva* perché una grande parte dell'energia del campo non viene irradiata, ma oscilla avanti e indietro tra l'antenna e il campo. Proprio come in un condensatore (campo elettrico) o in una bobina (campo magnetico), l'energia immagazzinata nel campo vicino reattivo non viene consumata, ma restituita all'antenna con uno sfasamento – questa oscillazione tra campo e antenna corrisponde alla componente reattiva dell'impedenza dell'antenna, mentre solo la componente attiva (resistenza di radiazione) descrive la potenza effettivamente irradiata.

Nel *campo vicino radiante*, nella regione

$\frac{\lambda}{2\pi} < d < 4\cdot\lambda$

le componenti di campo irradiate diventano sempre più predominanti. L'intensità del campo elettrico e quella del campo magnetico si avvicinano sempre di più nei loro rapporti a quelli del campo lontano. Tuttavia, l'antenna non inizia a irradiare solo in questa regione, ma in linea di principio già prima; è solo che le componenti di campo reattive perdono importanza con l'aumentare della distanza. Per molte considerazioni semplificate, il campo vicino radiante può già essere trattato in modo simile al campo lontano. Su questo torneremo più avanti in modo più dettagliato.

Il *campo lontano* inizia, secondo la definizione qui utilizzata, a una distanza di

$d \ge 4\cdot\lambda$

dall'antenna. In questa regione, l'intensità del campo elettrico e quella del campo magnetico diminuiscono ciascuna proporzionalmente a $\frac{1}{d}$. Inoltre, entrambe le componenti di campo stanno in un rapporto fisso tra loro e hanno una relazione di fase costante.

---

Il rapporto delle ampiezze dell'intensità del campo elettrico e di quella del campo magnetico è chiamato *impedenza d’onda*:

$Z_\mathrm{F}(d)=\left|\frac{E(d)}{H(d)}\right|$

La figura [ref:a_feldwellenwiderstand] mostra come l'impedenza d’onda cambi con l'aumentare della distanza dall'antenna. Nel campo vicino reattivo dipende fortemente dalla forma dell'antenna, dalla direzione considerata e dalla distanza. Lì può essere significativamente maggiore o minore dell'impedenza d’onda dello spazio libero.

Nel campo vicino radiante, il rapporto tra intensità del campo elettrico e magnetica si avvicina sempre più al valore dello spazio libero. Nel campo lontano è infine costante e vale approssimativamente:

$Z_0 = \sqrt{\dfrac{\mu_0}{\varepsilon_0}} \approx \qty{120\pi}{\ohm} \approx \qty{377}{\ohm}$

L'impedenza d’onda dello spazio libero collega tra loro le grandezze del campo elettrico e magnetico. È una misura di quanto è forte l'intensità del campo elettrico rispetto a quella del campo magnetico.

[question:AK102]

Dobbiamo ricordare il valore dell'impedenza d’onda dello spazio libero – approssimativamente $\qty{377}{\ohm}$ – poiché ne abbiamo bisogno per derivare una formula approssimata che metta in relazione l'intensità del campo elettrico e quella del campo magnetico nel campo lontano. Da ciò deriviamo la formula approssimata per il calcolo dell'intensità del campo elettrico. L'intensità del campo elettrico ci permette poi di stimare la distanza di sicurezza richiesta.

---

La potenza irradiata si distribuisce nel campo lontano sulla superficie di una sfera di raggio $d$. Poiché questa è $A=4\pi d^2$, la densità di flusso di potenza risulta

$S = \frac{P_\text{EIRP}}{4\pi d^2}$

Nel campo lontano vale per i valori efficaci dell'intensità del campo elettrico $E$ e dell'intensità del campo magnetico $H$:

$S=E\cdot H=\frac{E^2}{Z_0}$

Dove $Z_0\approx\qty{377}{\ohm}$ è l'impedenza d’onda dello spazio libero. Uguagliando e riordinando otteniamo:

$E=\frac{\sqrt{\dfrac{Z_0}{4\pi}\cdot P_\text{EIRP}}}{d}\approx\frac{\sqrt{\qty{30}{\ohm}\cdot P_\text{EIRP}}}{d}$

Riassumiamo:

* Il campo lontano di una sorgente di radiazione è la regione in cui i vettori dell'intensità del campo elettrico (E), dell'intensità del campo magnetico (H) e la direzione di propagazione sono perpendicolari tra loro e non presentano differenze di fase. Inoltre, l'impedenza d’onda deve corrispondere a quella dello spazio libero.
* Il confine tra campo lontano e campo vicino dipende principalmente dalla lunghezza d’onda. Tuttavia, il tipo di antenna utilizzata e il suo ambiente giocano un ruolo importante. Per le antenne a filo prevalentemente utilizzate nell'ambito radioamatoriale (ad esempio dipoli), il campo lontano si forma a una distanza di circa $4\cdot\lambda$.

<margin>
[picture:1116:a_feldwellenwiderstand:Andamento dell'impedenza d’onda attraverso le regioni di campo vicino e campo lontano (logaritmico).]
</margin>

<tip>
Il fattore $4\pi$ deriva dalla superficie sferica su cui si distribuisce la potenza irradiata nel campo lontano. La superficie di una sfera di raggio $d$ è $A=4\pi d^2$.
</tip>
