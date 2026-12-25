## Modulazione a spostamento di fase (PSK)

* Metodo di modulazione digitale per la trasmissione di dati
* I simboli sono rappresentati da diverse posizioni di fase di una portante
* L'ampiezza e la frequenza della portante rimangono uguali in una PSK ideale
* Al cambio di simbolo, la posizione di fase può cambiare

--- style="font-size: smaller;"

## PSK nella rappresentazione temporale

<left>
[picture:705:a_psk:Modulazione a spostamento di fase (Phase-Shift Keying)]
</left>
<right>
* L'ampiezza rimane costante
* L'informazione è contenuta nella *posizione di fase*
* Al passaggio tra due simboli, la fase può cambiare bruscamente
* Se lo stesso simbolo viene ritrasmesso, anche la posizione di fase rimane uguale
</right>

--- style="font-size: smaller;"

## Modulazione a spostamento di fase binaria (BPSK)

<left>
[picture:1101:a_psk_mapping:BPSK nel diagramma di costellazione]
</left>
<right>
* Due diverse posizioni di fase
* Due simboli possibili
* Con ciò si possono trasmettere $\num{1}$ bit per simbolo
* Esempio: $\qty{0}{\degree}$ → $0$ e $\qty{180}{\degree}$ → $1$
* I due punti del segnale si trovano opposti nel diagramma di costellazione
</right>

<note>
La forma più semplice della modulazione a spostamento di fase è la BPSK. I due simboli possibili hanno la stessa ampiezza, ma le loro fasi differiscono di 180 gradi.

Nota a margine: matematicamente, la BPSK può anche essere generata moltiplicando la portante per +1 o -1 a seconda del valore del bit. La moltiplicazione per -1 corrisponde a uno sfasamento di 180 gradi:

$-\sin(\omega t)=\sin(\omega t+\qty{180}{\degree})$

La scelta di 0 gradi e 180 gradi non è obbligatoria. Sarebbero possibili, ad esempio, anche 90 gradi e 270 gradi.
</note>

---

[question:AE401]

---

## Più posizioni di fase – più simboli

* Con più posizioni di fase si possono rappresentare più simboli diversi
* In questo modo è possibile combinare più bit in un simbolo

<fragment>
* *BPSK*: $\num{2}$ simboli → $\num{1}$ bit per simbolo
* *QPSK*: $\num{4}$ simboli → $\num{2}$ bit per simbolo
* *8-PSK*: $\num{8}$ simboli → $\num{3}$ bit per simbolo
</fragment>

---

[question:AE402]

---

## Modulazione a spostamento di fase in quadratura (QPSK)

* La QPSK utilizza quattro diverse posizioni di fase
* Sono quindi disponibili quattro simboli diversi
* Ogni due bit vengono combinati in un simbolo: $00$, $01$, $10$, $11$
* Con ogni simbolo QPSK vengono così trasmessi $\num{2}$ bit

--- style="font-size: smaller;"

## QPSK nel diagramma di costellazione

<left>
[picture:1059:a_qpsk:Diagramma I/Q per un mapping QPSK]
</left>
<right>
In questo esempio vale:

* $11$ → $\qty{45}{\degree}$
* $01$ → $\qty{135}{\degree}$
* $00$ → $\qty{225}{\degree}$
* $10$ → $\qty{315}{\degree}$

<fragment>
* Tutti i punti del segnale hanno la stessa ampiezza
* Le posizioni di fase sono spostate di $\qty{90}{\degree}$ l'una rispetto all'altra
* I quattro punti si trovano su un cerchio
</fragment>
</right>

<note>
L'assegnazione delle combinazioni di bit alle singole posizioni di fase non è fondamentalmente fissa. Tuttavia, trasmettitore e ricevitore devono utilizzare lo stesso mapping.

Il mapping utilizzato qui corrisponde anche alla rappresentazione nel testo didattico e nel seguente applet.
</note>

--- style="font-size: smaller;"

## Codice Gray nella QPSK

<left>
[picture:1059:a_qpsk_gray:Diagramma I/Q per un mapping QPSK]
</left>
<right>
* I simboli adiacenti differiscono ciascuno solo per *un bit*
* Una tale assegnazione si chiama *codice Gray*

<fragment>
Esempio:

$11 \leftrightarrow 01 \leftrightarrow 00 \leftrightarrow 10$
</fragment>

<fragment>
Se a causa del rumore viene rilevato erroneamente un simbolo adiacente, ciò spesso provoca solo un singolo errore di bit.
</fragment>
</right>

<note>
Il mapping è scelto in modo che i punti adiacenti nel diagramma di costellazione differiscano solo per un bit.

Nel passaggio da 11 a 01, ad esempio, cambia solo il primo bit. Lo stesso vale per i restanti punti del segnale adiacenti, compresi 10 e 11.
</note>

--- style="font-size: smaller;"

<left>
[include:applet_qpsk]
</left>

<right>
### QPSK con rumore
* Il rumore modifica l'ampiezza e la fase del segnale ricevuto
* I valori ricevuti si disperdono attorno ai simboli QPSK ideali
* Il ricevitore decide per il simbolo più vicino
* Se viene superato un limite decisionale, si verifica un errore di simbolo
</right>

<note>
L'applet mostra non solo i simboli QPSK ideali, ma anche la situazione al ricevitore.

Le croci indicano i quattro punti del segnale ideali. I piccoli punti colorati rappresentano valori ricevuti rumorosi. A causa del rumore e di altre interferenze, cambiano sia l'ampiezza che la fase del segnale ricevuto.

Le aree colorate di sfondo sono le regioni decisionali del ricevitore. Il ricevitore assegna un valore ricevuto al simbolo ideale più vicino.

Finché un punto rumoroso si trova nella regione decisionale del simbolo originariamente inviato, il simbolo viene riconosciuto correttamente. Se il punto supera un limite decisionale a causa di un forte rumore, viene invece riconosciuto un altro simbolo.

Con «Trasmettere di nuovo» lo stesso flusso di bit viene ritrasmesso con nuovo rumore. In questo modo si può vedere bene che, nonostante i simboli inviati siano gli stessi, ogni volta si ottengono valori ricevuti leggermente diversi.

Con l'aumentare del rumore, aumenta la probabilità di errori di simbolo e quindi di bit. Attraverso una codifica di canale adeguata, molti di questi errori possono essere rilevati e corretti.
</note>

--- style="font-size: 0.8em;"

## ASK e PSK nel diagramma di costellazione

* Nella *ASK* i simboli differiscono principalmente per la loro ampiezza
  * distanza diversa dall'origine
  * stessa posizione di fase
* Nella *PSK* i simboli differiscono per la loro posizione di fase
  * stessa distanza dall'origine
  * angolo diverso
* Nella PSK i punti del segnale si trovano quindi su un cerchio con la stessa ampiezza
