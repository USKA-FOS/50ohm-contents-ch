Come abbiamo imparato in precedenza, gli apparecchi radioamatoriali e le linee di trasmissione comunemente utilizzate nella radioamatoriale hanno solitamente un'*impedenza caratteristica* di $\qty{50}{\ohm}$. Abbiamo anche imparato che nei punti di connessione delle linee di trasmissione si verificano *riflessioni* indesiderate quando le impedenze caratteristiche non corrispondono.

Anche le antenne hanno una proprietà simile all'impedenza caratteristica, che dipende dalla disposizione precisa degli elementi dell'antenna. Questa proprietà è chiamata impedenza di alimentazione o impedenza al punto di alimentazione. Come per la connessione di due linee di trasmissione con diversa impedenza caratteristica, vale anche qui: se l'impedenza di alimentazione dell'antenna non corrisponde all'impedenza caratteristica della linea di alimentazione, si verificano riflessioni indesiderate. Una parte della *potenza di trasmissione* viene *riflessa* verso l'*apparecchio radio* e non può essere irradiata dall'antenna.

Se invece l'impedenza di alimentazione dell'antenna e l'impedenza caratteristica della *linea di alimentazione* corrispondono, garantendo così una trasmissione ottimale della potenza di trasmissione verso l'antenna, si dice che c'è *adattamento*.

<margin>
[photo:144:swr_meter:Un semplice rosmetro per determinare il rapporto d’onda stazionaria]
</margin>

Quanto buono sia l'adattamento dell'antenna può essere misurato. In termini semplici, si determina quanta potenza di trasmissione viene riflessa dall'antenna. Il valore misurato visualizzato dallo strumento di misura è chiamato *rapporto d’onda stazionaria*. Di solito viene utilizzata l'abbreviazione SWR, derivata dal termine inglese «standing wave ratio». Per determinare l'SWR si utilizza un *misuratore di ROS*, chiamato brevemente *rosmetro*.

<indepth>
Un rosmetro misura contemporaneamente la potenza di trasmissione *incidente* che il *trasmettitore* invia all'antenna e la *potenza riflessa* che è stata riflessa. Questo può essere visto chiaramente nel rosmetro nella figura [ref:swr_meter_kreuzzeiger], che visualizza separatamente la potenza incidente e quella riflessa. Tuttavia, l'SWR non indica direttamente il *rapporto* di questi due valori di misura, ma viene calcolato in modo un po' più complicato come $\text{SWR} = \frac {\sqrt{P_\text{V}}+\sqrt{P_\text{R}}} { \sqrt{P_\text{V}}-\sqrt{P_\text{R}}}$, dove $P_\text{V}$ è la potenza incidente e $P_\text{R}$ è la potenza riflessa.
</indepth>

<margin>
[photo:143:swr_meter_kreuzzeiger:Rosmetro con indicatore a croce, indicatore sinistro per la potenza incidente e indicatore destro per la potenza riflessa; per leggere l'SWR, si segue la linea verde verso il basso dal punto di intersezione dei due indicatori]
</margin>

[question:NI201]

---

<margin>
[photo:1011:n_swr_display:Display di un trasmettitore-ricevitore, scala SWR incorniciata in arancione]
</margin>

I moderni trasmettitori-ricevitori hanno già un rosmetro integrato. La *visualizzazione* si trova solitamente nel display, vedi figura [ref:n_swr_display]. Lì, sotto la *frequenza*, ci sono due scale su una barra comune: sopra quella dell'*S-metro* (S), sotto quella del rosmetro (SWR). La scala SWR si riconosce perché inizia a $\num{1}$ e termina a $\infty$.

<attention>
Rosmetro e S-metro suonano simili, ma sono diversi: il rosmetro misura il rapporto d’onda stazionaria durante la *trasmissione* e l'S-metro misura l'*intensità del segnale* durante la *ricezione*.
</attention>

[question:NF101]

---

Se nel trasmettitore-ricevitore non è integrato un rosmetro, si può anche utilizzare un rosmetro esterno. Viene collegato come nella figura [ref:n_trx_kabel_swr_antenne] tra l'apparecchio radio e l'antenna. Si dice anche: «Il rosmetro viene inserito tra il trasmettitore-ricevitore e l'antenna».

[question:NI202]

Se un'antenna è perfettamente adattata alla linea di alimentazione (ad esempio il *cavo coassiale*), il rosmetro mostra un valore di $\num{1}$. Questo è il valore migliore raggiungibile. Quindi tutta la *potenza* viene assorbita dall'antenna. Nessuna potenza viene riflessa indietro verso il trasmettitore.

<margin>
[picture:670:n_trx_kabel_swr_antenne:Schema di principio del rosmetro tra trasmettitore-ricevitore e antenna]
</margin>

[question:NG301]
[question:NI203]

---

Se al trasmettitore-ricevitore non è collegata alcuna antenna o se la linea di trasmissione è interrotta o in cortocircuito, il valore SWR è quasi infinito ($\infty$). Un cavo aperto o in cortocircuito infatti riflette completamente la potenza di trasmissione. Nel peggiore dei casi, questo può persino distruggere il trasmettitore nell'apparecchio radio.

<indepth>
Oltre ai due valori *SWR* $\num{1}$ e infinito ($\infty$), anche i valori $\num{2}$ e $\num{3}$ sono piuttosto significativi. Con un valore SWR di $\num{2}$, viene riflesso l'$\qty{11}{\percent}$, con un valore SWR di $\num{3}$ viene riflesso il $\qty{25}{\percent}$ della potenza di trasmissione verso il trasmettitore. Nei trasmettitori-ricevitori moderni, si previene il danneggiamento del trasmettitore riducendo automaticamente la potenza di trasmissione nell'apparecchio radio.
</indepth>

Si può ottenere un SWR molto cattivo, ad esempio vicino all'infinito, anche se c'è un adattamento dell'antenna molto scarso o se la linea di trasmissione è danneggiata.

[question:NG302]
[question:NG303]

Se a un apparecchio radio con rosmetro è collegata un'antenna con scarso adattamento tramite un lungo cavo coassiale, il valore SWR visualizzato può essere significativamente migliore di quanto ci si aspetterebbe a causa del cattivo adattamento. La causa è un'elevata attenuazione del cavo, che riduce non solo il *segnale* che va verso l'antenna, ma anche il segnale riflesso.

[question:NG208]
