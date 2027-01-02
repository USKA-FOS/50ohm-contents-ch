--- style="font-size: 0.8em;"

## Correzione d’errore in avanti (FEC)

* Se il ricevitore rileva un errore (ad es. tramite bit di controllo), può richiedere una ritrasmissione  
* Nella correzione d’errore in avanti viene aggiunta ridondanza supplementare (ad es. ulteriori bit di controllo)  
* In questo modo non solo si riconosce che c’è un errore, ma anche in quale posizione $\rightarrow$ il bit errato può essere corretto
* In inglese si parla di Forward Error Correction (FEC)

---

[question:AE413]

---

[question:AE414]

---

## Codice di Hamming – Correzione d’errore nel dettaglio

* Il codice di Hamming utilizza più bit di parità per rilevare non solo gli errori, ma anche correggerli  
* Obiettivo: un singolo errore di bit deve essere localizzato e corretto

---

## I bit di dati

<left>
[picture:683:hamming1:Trasmissione di 11 bit]
</left>
<right>
* Esempio: trasmissione di una parola dati di 11 bit  
* Obiettivo: rilevamento e correzione d’errore per un singolo errore di bit
</right>

---

## Denominare le posizioni dei bit

<left>
[picture:682:hamming2:Denominazione alfabetica delle posizioni dei bit]
</left>
<right>
* Le posizioni dei bit vengono denominate alfabeticamente per identificare le singole aree
</right>

---

## Riordinamento con bit di parità

<left>
[picture:684:hamming3:Riordinamento con bit aggiuntivi]
</left>
<right>
* Disposizione dei bit di dati con posizioni di bit aggiuntive per i bit di parità
</right>

---

## Quattro bit di parità

<left>
[picture:685:hamming4:Quattro bit di parità nel codice di Hamming]
</left>
<right>
* Invece di un singolo bit di controllo vengono impiegati quattro bit di parità ($p_1$–$p_4$)  
* Questi coprono diverse aree dei bit di dati – simile a un cruciverba
</right>

---

## Gruppi di controllo

<left>
[picture:686:hamming5:Assegnazione delle aree di parità]
</left>
<right>
* Ogni bit di parità protegge un’area specifica dei dati
</right>

---

## Calcolare i bit di parità

<left>
[picture:687:hamming6:Calcolo dei bit di parità (parità pari)]
</left>
<right>
* Per ogni area il bit di parità viene calcolato tramite parità pari  
* Se si verifica un singolo errore di bit, il bit errato può essere determinato e corretto
</right>

--- style="font-size: 0.8em;"

## Localizzare l’errore

<left>
[picture:687:hamming6_2:Calcolo dei bit di parità (parità pari)]
</left>
<right>
* Tramite la combinazione delle aree di parità è possibile determinare la posizione del bit errato  
* Esempio: se un determinato bit (ad es. bit $k$) viene modificato durante la trasmissione, falliscono tutti i controlli di parità associati – l’errore si trova quindi nel bit $k$
</right>

