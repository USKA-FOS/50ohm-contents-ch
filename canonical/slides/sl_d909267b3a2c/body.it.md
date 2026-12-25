## Rilevamento degli errori: Bit di parità

* Un bit di controllo aggiuntivo (bit di parità) viene aggiunto ai dati  
* Due varianti:  
  * *Parità pari*: il numero di uno viene impostato su un numero pari  
  * *Parità dispari*: il numero di uno viene impostato su un numero dispari  
* Trasmettitore e ricevitore devono concordare la procedura utilizzata

---

## Parità pari: Esempio 1

<left>
[picture:677:byte:Un byte]
</left>
<right>
* Byte da trasmettere  
* Vengono contati 5 uno → numero dispari  
* Il bit di parità deve essere impostato a $\num{1}$ per ottenere un numero pari
</right>

---

## Parità pari: Bit di parità impostato

<left>
[picture:678:even_parity:Il byte con bit di parità pari]
</left>
<right>
* Il bit di parità è stato impostato a $\num{1}$  
* La parola dati con il bit di parità ha un numero pari di uno
* In caso di errore di trasmissione, il bit di parità non corrisponde più
</right>

---

## Parità pari: Esempio 2

<left>
[picture:679:even_parity_2:Byte con parità pari]
</left>
<right>
* Byte originale: 4 uno (pari)  
* Il bit di parità viene impostato a $\num{0}$
</right>

---
## Rilevamento degli errori negli errori sui bit

* Con un errore su un singolo bit, la parità si inverte → errore rilevato  
* Con due errori, la parità rimane la stessa → errore non rilevato  
* Con tre errori, la parità cambia di nuovo → errore rilevato

---

[question:AE411]

---

[question:AE412]

---

## Rilevamento degli errori esteso

* Bit di controllo aggiuntivi possono rilevare errori su più bit  
* Per messaggi di lunghezza variabile vengono spesso utilizzate procedure di checksum come il *controllo di ridondanza ciclico (CRC)*  
* Il CRC rileva errori fino a una certa probabilità residua

<note>
Procedure simili di cifra di controllo vengono utilizzate per l'IBAN o per i numeri di identificazione.
</note>

---

[question:AE410]
