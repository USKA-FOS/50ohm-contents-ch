Il metodo più semplice per il rilevamento degli errori si realizza aggiungendo un bit aggiuntivo, il bit di parità. Viene anche chiamato *Parity Bit*. Esistono due varianti di questa procedura. Con la *Even Parity* (parità pari), il valore di questo bit viene scelto per ogni blocco in modo che il numero di bit impostati a $\num{1}$ sia sempre pari. Con la *Odd Parity* (parità dispari), invece, il numero deve essere sempre dispari. Trasmettitore e ricevitore devono accordarsi prima della trasmissione su quale delle due varianti utilizzare.

<indepth>
Supponiamo di voler trasmettere il seguente byte con Even Parity:

[picture:677:byte:Un byte]

Contiamo 5 uni, quindi un numero dispari. Il bit di parità deve quindi essere impostato a $\num{1}$ per ottenere un numero pari di uni:

[picture:678:even_parity:Il byte con bit di parità pari]

Se ora un errore di trasmissione modifica *un* bit (da $\num{1}$ a $\num{0}$ o viceversa), il numero di uni diventa dispari. Il ricevitore riconosce così che si è verificato un errore.

Un ulteriore esempio segue qui:

[picture:679:even_parity_2:Byte con parità pari]

Nel byte originale contiamo 4 uni, che corrisponde a un numero pari. Pertanto dobbiamo inserire come bit di parità uno $\num{0}$.
</indepth>

Questa procedura raggiunge rapidamente i suoi limiti, ovvero quando si verificano più di un errore durante la trasmissione. Se durante la trasmissione vengono modificati due bit, il numero di uni rimane pari. Il ricevitore non può più rilevare che si sono verificati errori. Se si verificano tre errori durante la trasmissione, si ottiene nuovamente un numero dispari di uni e il ricevitore rileva che c'è un errore.

La Odd Parity funziona in principio allo stesso modo, con una sola differenza: il numero di uni non deve essere pari, ma sempre dispari. Per la Odd Parity, come per la Even Parity, vale che solo un numero dispari di bit trasmessi erroneamente viene rilevato. Una trasmissione priva di errori, invece, non può essere distinta da un numero pari di errori.

[question:AE411]
[question:AE412]

Per rilevare errori a più bit, si possono aggiungere ulteriori bit di controllo. Questo funziona molto bene con messaggi di lunghezza fissa. Se la lunghezza dei dati è variabile, si usano spesso procedure speciali di checksum come il *controllo di ridondanza ciclico (CRC)*, che rileva errori fino a una certa probabilità residua. Procedure simili si incontrano anche nella vita quotidiana, ad esempio nei numeri di documento d'identità o nell'IBAN.

[question:AE410]
