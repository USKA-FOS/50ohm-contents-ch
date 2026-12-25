--- style="font-size: 0.8em;"
## Misura della frequenza nei ricevitori

* La frequenza di ricezione spesso non può essere misurata direttamente, poiché non è presente un punto di misura  
* Per la verifica si collega un oscillatore preciso o un generatore di frequenza alla presa dell'antenna  
* Confronto tra la frequenza del generatore e l'indicazione del ricevitore  
* Gli oscillatori/OCXO sincronizzati GPS offrono una maggiore precisione

<note>
Un generatore di frequenza collegato direttamente può danneggiare facilmente un ingresso del ricevitore. In caso di dubbio, la misurazione dovrebbe essere iniziata con la tensione più bassa del generatore e un attenuatore.
</note>

---

[question:AI511]

---

[question:AI504]

---

## Misura della frequenza nei trasmettitori

* La misura della frequenza nei trasmettitori è più semplice  
* Il frequenzimetro viene collegato alla presa dell'antenna tramite un attenuatore  
* La misurazione è significativa solo con portante non modulata

<note>
I trasmettitori SSB senza modulazione non generano alcun segnale. Per misurare la loro frequenza di trasmissione, si può iniettare un segnale audio di frequenza nota nella presa del microfono. In USB, la frequenza audio viene sottratta dal valore misurato dal frequenzimetro all'uscita del trasmettitore; in LSB viene aggiunta.
</note>

---

[question:AI502]

---

[question:AI501]

---

## Misura con l'oscilloscopio

* La misura della frequenza mediante oscilloscopio è solo un ripiego, poiché questi apparecchi raramente hanno una base dei tempi precisa come i frequenzimetri.

---

[question:AI503]

--- style="font-size: 0.8em;"
## Tempo di porta

* I frequenzimetri semplici spesso lavorano con un cosiddetto *tempo di porta*  
* L'apparecchio attiva l'ingresso per un certo tempo, conta i periodi e calcola da questi la frequenza  
* Un tempo di porta di $\qty{1}{\second}$ fornisce direttamente la frequenza in $\unit{\hertz}$  
* Tempo di porta breve: aggiornamento rapido
* Tempo di porta lungo: risoluzione in frequenza più fine

---

[question:AI505]


