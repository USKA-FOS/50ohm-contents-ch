%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen

* Le antenne hanno una resistenza di alimentazione o una resistenza al punto di alimentazione, dipendente dalla disposizione esatta degli elementi dell’antenna
* Se questa non corrisponde all’impedenza caratteristica della linea di alimentazione, si verifica una *riflessione*
* La potenza di trasmissione viene riflessa verso l’apparecchio radio $\rightarrow$ non può essere irradiata dall’antenna
* Se la resistenza di alimentazione dell’antenna e l’impedenza caratteristica della linea di alimentazione coincidono, si ha *adattamento*

---

## Rapporto d’onda stazionaria (ROS)

* Valore di misura per la qualità dell’adattamento dell’antenna
* Indica in modo semplificato quanta potenza di trasmissione viene riflessa dall’antenna
* Abbreviazione ROS dall’inglese «standing wave ratio»
* Misurato con un *misuratore di ROS*, in breve *rosmetro*

<note>
Calcolo esatto: $\text{SWR} = \frac {\sqrt{P_\text{V}}+\sqrt{P_\text{R}}} { \sqrt{P_\text{V}}-\sqrt{P_\text{R}}}$ con $P_\text{V}$ potenza incidente e $P_\text{R}$ potenza riflessa -- non richiesto per l’esame di classe N
</note>

---

## Rosmetro

Misura simultaneamente la potenza di trasmissione verso l’antenna e la potenza riflessa

<left>
[photo:144:swr_meter:Un semplice rosmetro per determinare il rapporto d’onda stazionaria]
</left>
<right>
[photo:143:swr_meter_kreuzzeiger:Rosmetro con doppio indice, indice sinistro per la potenza incidente e indice destro per la potenza riflessa; per leggere il ROS si segue la linea verde in basso nel punto di intersezione dei due indici]
</right>
---
Viene inserito in serie tra il trasmettitore-ricevitore e l’antenna o è già integrato nel trasmettitore-ricevitore

<left>
[picture:670:n_trx_kabel_swr_antenne:Schema di principio del rosmetro tra trasmettitore-ricevitore e antenna]
</left>
<right>
[photo:67:n_swr_display:Display di un trasmettitore-ricevitore]
</right>
<note>
Rosmetro e S-metro suonano simili, ma sono diversi: il rosmetro misura il rapporto d’onda stazionaria in trasmissione, l’S-metro l’intensità del segnale in ricezione
</note>

---
[question:NI201]

---

[question:NF101]

---
[question:NI202]

---
## Buon adattamento

* Con adattamento perfetto viene visualizzato il valore $\num{1}$
* Il valore migliore raggiungibile
* Tutta la potenza viene assorbita dall’antenna
* Nessuna potenza viene riflessa nel trasmettitore

---
[question:NG301]

---
[question:NI203]

---
## Cattivo adattamento

* Con cattivo adattamento viene visualizzato un valore vicino all’infinito ($\infty$)
* Nessuna antenna collegata, linea di trasmissione interrotta o in cortocircuito
* Cattivo adattamento dell’antenna o linea di trasmissione danneggiata
* Nel caso peggiore può distruggere il trasmettitore

---

* Con ROS $\num{2}$ viene riflesso l’$\qty{11}{\percent}$ della potenza di trasmissione
* Con ROS $\num{3}$ viene riflesso il $\qty{25}{\percent}$ della potenza di trasmissione
* I moderni trasmettitori-ricevitori riducono automaticamente la potenza di trasmissione per proteggere il trasmettitore

---
[question:NG302]

---

[question:NG303]

---
## Elevata attenuazione del cavo

* Riduce il segnale riflesso
* Porta a un’alterazione della misurazione
* Ad esempio con cavo lungo
* Il segnale viene attenuato sia in andata che in ritorno

---
[question:NG208]

<note>
* Il ROS sembra migliorare, ma viene attenuata solo la potenza riflessa
</note>
