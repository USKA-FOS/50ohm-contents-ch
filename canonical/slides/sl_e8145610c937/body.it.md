<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificatore in circuito a collettore comune di un transistor bipolare]
</left>
<right>
* I circuiti amplificatori a transistor bipolare prendono il nome dal terminale attraversato sia dal segnale di ingresso che da quello di uscita
* O viceversa: Il terminale a cui non sono collegati direttamente né l'ingresso né l'uscita
</right>
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificatore in circuito a collettore comune di un transistor bipolare]
</left>
<right>
* Segnale di ingresso: Sorgente $\rightarrow$ base $\rightarrow$ collettore $\rightarrow$ tensione di alimentazione $\rightarrow$ sorgente
* Segnale di uscita: Collettore $\rightarrow$ carico $\rightarrow$ tensione di alimentazione $\rightarrow$ collettore
</right>
---
[question:AD401]
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificatore in circuito a collettore comune di un transistor bipolare]
</left>
<right>
* Il transistor necessita di un punto di funzionamento definito (BIAS)
* Viene stabilito dal partitore di tensione alla base
</right>
--- 
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificatore in circuito a collettore comune di un transistor bipolare]
</left>
<right>
* La resistenza di emettitore genera una tensione quando la corrente scorre attraverso il transistor.
* La corrente scorre dall'emettitore attraverso la resistenza verso massa.
* Più corrente scorre, maggiore è la tensione all'emettitore.
</right>
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificatore in circuito a collettore comune di un transistor bipolare]
</left>
<right>
* La tensione di emettitore frena il flusso di corrente e previene forti fluttuazioni.
* Le variazioni di temperatura influenzano meno il transistor.
* $\rightarrow$ Il transistor rimane affidabile e funziona in modo uniforme.
</right>
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificatore in circuito a collettore comune di un transistor bipolare]
</left>
<right>
* Accoppiamento di ingresso e di uscita dei segnali alla base e all'emettitore tramite *condensatori di accoppiamento*
* Tengono lontane le componenti di tensione continua dallo stadio amplificatore
* Il punto di funzionamento viene stabilizzato
</right>
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificatore in circuito a collettore comune di un transistor bipolare]
</left>
<right>
* Il condensatore di disaccoppiamento nella tensione di servizio devia verso massa i segnali RF e BF indesiderati
* Si evitano effetti di retroazione nello stadio e sulla tensione di alimentazione
* Il collettore viene posto a massa $\rightarrow$ l'uscita è allo stesso potenziale dell'ingresso
</right>
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificatore in circuito a collettore comune di un transistor bipolare]
</left>
<right>
* Lo sfasamento è $\qty{0}{\degree}$
* L'impedenza di ingresso è relativamente alta
* $\rightarrow$ Il guadagno di tensione è circa $\num{0,9}$ fino a $\num{0,98}$ (sempre leggermente inferiore a $1$)
* L'impedenza di uscita è molto bassa rispetto all'impedenza di ingresso
</right>

---
[question:AD405]
---
[question:AD402]
---
[question:AD403]
---
### Stadio buffer

* Spesso utilizzato come stadio buffer tra l'oscillatore e altre parti del circuito
* Carica l'oscillatore con un'impedenza elevata
* $\rightarrow$ Meno corrente dall'oscillatore
* $\rightarrow$ Disaccoppiamento
* $\rightarrow$ Migliore stabilizzazione di frequenza dell'oscillatore

---
[question:AD404]