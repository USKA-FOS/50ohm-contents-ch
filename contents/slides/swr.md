%ARK: Elvetizzazione di base effettuata, domande verificate

* Le antenne hanno un'impedenza di alimentazione o di punto di alimentazione, dipendente dalla disposizione precisa degli elementi dell'antenna
* Se questa non corrisponde all'impedenza caratteristica della linea di alimentazione, si verifica una *riflessione*
* La potenza di trasmissione viene riflessa verso l'apparecchio radio $\rightarrow$ non può essere irradiata dall'antenna
* Se l'impedenza di alimentazione dell'antenna e l'impedenza caratteristica della linea di alimentazione coincidono, si ha *adattamento*

---

## Rapporto d’onda stazionaria (ROS)

* Valore di misura per la qualità dell'adattamento dell'antenna
* Indica in modo semplificato quanta potenza di trasmissione viene riflessa dall'antenna
* Abbreviazione ROS dall'inglese «standing wave ratio»
* Misurato con un *misuratore di ROS*, in breve *rosmetro*

<note>
Calcolo preciso: $\text{SWR} = \frac {\sqrt{P_\text{V}}+\sqrt{P_\text{R}}} { \sqrt{P_\text{V}}-\sqrt{P_\text{R}}}$ con $P_\text{V}$ potenza incidente e $P_\text{R}$ potenza riflessa
</note>

---

## Rosmetro

Misura contemporaneamente la potenza di trasmissione verso l'antenna e la potenza riflessa di ritorno

<left>
[photo:144:swr_meter:Un semplice rosmetro per determinare il rapporto d’onda stazionaria]
</left>
<right>
[photo:143:swr_meter_kreuzzeiger:Rosmetro con doppio indice, indice sinistro per la potenza incidente e indice destro per la potenza riflessa; per leggere il ROS si segue la linea verde in basso nel punto di intersezione dei due indici]
</right>
---
Viene inserito tra il trasmettitore-ricevitore e l'antenna o è già integrato nel trasmettitore-ricevitore

<left>
[picture:670:n_trx_kabel_swr_antenne:Schema di principio di un rosmetro tra trasmettitore-ricevitore e antenna]
</left>
<right>
[photo:1011:n_swr_display:Display di un trasmettitore-ricevitore, scala ROS incorniciata in arancione]
</right>
<note>
Rosmetro e S-metro si assomigliano, ma sono diversi: il rosmetro misura il rapporto d’onda stazionaria durante la trasmissione, l'S-metro l'intensità del segnale durante la ricezione
</note>

---
[question:NI201]

---

[question:NF101]

---
[question:NI202]

---
## Buon adattamento

* Con adattamento perfetto viene indicato il valore $\num{1}$
* Il valore migliore raggiungibile
* Tutta la potenza viene assorbita dall'antenna
* Nessuna potenza viene riflessa verso il trasmettitore

---
[question:NG301]

---
[question:NI203]

---
## Cattivo adattamento

* Con cattivo adattamento viene indicato un valore prossimo all'infinito ($\infty$)
* Nessuna antenna collegata, linea di trasmissione interrotta o in cortocircuito
* Cattivo adattamento dell'antenna o linea di trasmissione danneggiata
* Nel peggiore dei casi può distruggere il trasmettitore

---

* Con ROS $\num{2}$ viene riflesso $\qty{11}{\percent}$ della potenza di trasmissione
* Con ROS $\num{3}$ viene riflesso $\qty{25}{\percent}$ della potenza di trasmissione
* I moderni trasmettitori-ricevitori riducono automaticamente la potenza di trasmissione per proteggere il trasmettitore

---
[question:NG302]

---

[question:NG303]

---
## Elevata attenuazione del cavo

* Riduce il segnale riflesso
* Porta a una misurazione falsata
* Ad esempio con cavo lungo
* Il segnale viene attenuato all'andata e al ritorno

---
[question:NG208]

<note>
* Il ROS sembra migliorare, ma solo la potenza riflessa viene attenuata
</note>
