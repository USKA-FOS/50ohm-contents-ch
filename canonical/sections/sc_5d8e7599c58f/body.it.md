Come abbiamo appreso in precedenza, gli apparecchi radioamatoriali e le linee di trasmissione comunemente utilizzate in radioamatoriale hanno solitamente un'impedenza caratteristica di $\qty{50}{\ohm}$. Abbiamo anche imparato che nei punti di connessione delle linee di trasmissione si verificano riflessioni indesiderate quando l'impedenza caratteristica non corrisponde.

Anche le antenne hanno una proprietà simile all'impedenza caratteristica, che dipende dalla disposizione precisa degli elementi dell'antenna. Questa proprietà è chiamata impedenza di alimentazione o impedenza al punto di alimentazione. Come per la connessione di due linee di trasmissione con diversa impedenza caratteristica, vale anche qui: se l'impedenza di alimentazione dell'antenna non corrisponde all'impedenza caratteristica della linea di alimentazione, si verificano riflessioni indesiderate. Una parte della potenza di trasmissione viene riflessa verso l'apparecchio radio e non può essere irradiata dall'antenna.

Se invece l'impedenza di alimentazione dell'antenna e l'impedenza caratteristica della linea di alimentazione corrispondono, garantendo così una trasmissione ottimale della potenza di trasmissione nell'antenna, si dice che esiste un *adattamento*.

<margin>
[photo:144:swr_meter:Un semplice rosmetro per determinare il rapporto d’onda stazionaria]
</margin>

La qualità dell'adattamento dell'antenna può essere misurata. In termini semplici, si determina quanta potenza di trasmissione viene riflessa dall'antenna. Il valore misurato visualizzato dallo strumento di misura è chiamato *rapporto d’onda stazionaria*. Di solito viene utilizzata l'abbreviazione SWR, derivata dal termine inglese «standing wave ratio». Per determinare il ROS si utilizza un *misuratore di ROS*, chiamato brevemente *rosmetro*.

% TODO: Rendere specifico per le edizioni
<indepth>
Un rosmetro misura simultaneamente la potenza di trasmissione incidente che il trasmettitore invia all'antenna e la potenza riflessa che è stata riflessa. Questo può essere ben visto nel rosmetro nella figura [ref:swr_meter_kreuzzeiger], che mostra separatamente la potenza incidente e quella riflessa. Tuttavia, il ROS non indica direttamente il rapporto tra questi due valori di misura, ma viene calcolato in modo un po' più complicato come $\text{SWR} = \frac {\sqrt{P_\text{V}}+\sqrt{P_\text{R}}} { \sqrt{P_\text{V}}-\sqrt{P_\text{R}}}$, dove $P_\text{V}$ è la potenza incidente e $P_\text{R}$ è la potenza riflessa.
</indepth>

<margin>
[photo:143:swr_meter_kreuzzeiger:Rosmetro con indicatore incrociato, indicatore sinistro per la potenza incidente e indicatore destro per la potenza riflessa; per leggere il ROS, si segue la linea verde verso il basso nel punto di intersezione dei due indicatori]
</margin>

[question:NI201]

---

<margin>
[photo:67:n_swr_display:Display di un trasmettitore-ricevitore]
</margin>

I moderni trasmettitori-ricevitori hanno già un rosmetro integrato. La visualizzazione si trova solitamente nel display, vedi figura [ref:n_swr_display].

<attention>
Rosmetro e S-metro suonano simili, ma sono diversi: il rosmetro misura il rapporto d’onda stazionaria durante la trasmissione e l'S-metro misura l'intensità del segnale durante la ricezione.
</attention>

% TODO Big Picture: Nel quadro Trx_Display contrassegnare "SWR"
[question:NF101]

---

Se nel trasmettitore-ricevitore non è integrato un rosmetro, si può anche utilizzare un rosmetro esterno. Viene collegato come nella figura [ref:n_trx_kabel_swr_antenne] tra l'apparecchio radio e l'antenna. Si dice anche: «Il rosmetro viene inserito tra il trasmettitore-ricevitore e l'antenna».

[question:NI202]

Se un'antenna è perfettamente adattata alla linea di alimentazione (ad esempio il cavo coassiale), il rosmetro mostra un valore di $\num{1}$. Questo è il valore migliore raggiungibile. In tal caso, tutta la potenza viene assorbita dall'antenna. Nessuna potenza viene riflessa verso il trasmettitore.

<margin>
[picture:670:n_trx_kabel_swr_antenne:Schema di principio del rosmetro tra trasmettitore-ricevitore e antenna]
</margin>

[question:NG301]
[question:NI203]

---

Se al trasmettitore-ricevitore non è collegata alcuna antenna o se la linea di trasmissione è interrotta o in cortocircuito, il valore ROS è quasi infinito ($\infty$). Un cavo aperto o in cortocircuito riflette infatti completamente la potenza di trasmissione. Nel peggiore dei casi, ciò può persino distruggere il trasmettitore nell'apparecchio radio.

<indepth>
Oltre ai due valori *ROS* $\num{1}$ e infinito ($\infty$), anche i valori $\num{2}$ e $\num{3}$ sono piuttosto significativi. Con un valore ROS di $\num{2}$, l'$\qty{11}{\percent}$ della potenza di trasmissione viene riflessa verso il trasmettitore; con un valore ROS di $\num{3}$, viene riflesso il $\qty{25}{\percent}$ della potenza di trasmissione. Nei moderni trasmettitori-ricevitori, si previene il danneggiamento del trasmettitore riducendo automaticamente la potenza di trasmissione nell'apparecchio radio.
</indepth>

Un ROS molto cattivo, ad esempio vicino all'infinito, può essere ottenuto anche se esiste un adattamento molto scarso dell'antenna o se la linea di trasmissione è danneggiata.

[question:NG302]
[question:NG303]

Se a un apparecchio radio con rosmetro è collegata un'antenna con scarso adattamento tramite un lungo cavo coassiale, il valore ROS visualizzato può essere significativamente migliore di quanto ci si aspetterebbe a causa del cattivo adattamento. La causa è un'elevata attenuazione del cavo, che riduce non solo il segnale diretto verso l'antenna, ma anche il segnale riflesso.

[question:NG208]
